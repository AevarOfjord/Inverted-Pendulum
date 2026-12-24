"""Tests for delay compensation, swing-up plans, solve recovery and the robustness benchmark."""
from __future__ import annotations

from pathlib import Path

import casadi as ca
import numpy as np
import pytest

import simulation
from balance_feedback import MAX_ANGLE_RAD, BalanceFeedback
from mass_estimator import MAX_SCALE, MIN_SCALE, LinkMassEstimator
from robustness import TrialResult, sample_scenario, summarize, wilson_interval
from state_estimator import StateEstimator
from swingup_plan import is_hanging_start, load_initial_guess, plan_path, resample_plan
from template_model import (
    _upright_lqr_square_root,
    build_dynamics_function,
    build_symbolic_model,
    compute_upright_lqr_cost,
    get_default_parameters,
    pack_state,
)
from template_simulator import Rk4Model, _build_cvodes_simulator


class FakeSolver:
    """Stands in for the acados wrapper and returns a scripted status per solve."""

    def __init__(self, statuses, n_links=1, horizon=4, solution=None):
        self.N = horizon
        self.statuses = list(statuses)
        self.x = np.zeros((horizon + 1, 2 * (n_links + 1)))
        self.u = np.zeros((horizon, 1))
        self.solution = solution
        self.initialized_guess = True
        self.initial_plan = None
        self.recovery_model = None
        self.last_successful_u = None
        self.reset_state_guess_each_step = False
        self.reset_full_guess_on_failure = True
        self.suppress_solver_output = False
        self.compiled_max_iter = 1
        self.deadline_s = 0.0
        self.resets = 0
        self.initial_state = None

    def reset(self):
        self.x[:] = 0.0
        self.u[:] = 0.0
        self.resets += 1
        self.initialized_guess = False

    def set(self, stage, field, value):
        if field in ("lbx", "ubx"):
            self.initial_state = np.asarray(value, dtype=float).reshape(-1)
        else:
            getattr(self, field)[stage] = np.asarray(value, dtype=float).reshape(-1)

    def get(self, stage, field):
        return getattr(self, field)[stage].copy()

    def solve(self):
        status = self.statuses.pop(0)
        if status in (0, 2) and self.solution is not None:
            self.u[:, 0] = self.solution
        elif status not in (0, 2):
            self.u[:] = np.nan
        return status


def hanging(n_links, offset=0.0):
    return pack_state(0.0, (np.pi + offset) * np.ones(n_links), 0.0, np.zeros(n_links)).reshape(-1)


# --- Prediction model -------------------------------------------------------


@pytest.mark.parametrize("n_links", [1, 3])
def test_rk4_model_matches_the_reference_integrator(n_links):
    params = get_default_parameters(n_links).with_overrides(t_step=0.02)
    reference = _build_cvodes_simulator(params)
    state = hanging(n_links, 0.3)
    reference.set_initial_state(state)
    model = Rk4Model(params)
    for force in (20.0, -35.0, 10.0):
        state = model.advance(state, force, 0.02)
        expected = reference.make_step(np.array([[force]])).reshape(-1)
        np.testing.assert_allclose(state, expected, atol=1.0e-5)


# --- Delay compensation -----------------------------------------------------


def test_compute_control_solves_from_the_state_predicted_one_interval_ahead():
    params = get_default_parameters(1)
    assert params.compensate_solve_time
    solver = FakeSolver([0], solution=np.array([3.0, 2.0, 1.0, 0.0]))
    solver.recovery_model = Rk4Model(params)
    state = hanging(1, 0.2)

    command, _, retried = simulation.compute_control(solver, state, 15.0, params)

    np.testing.assert_allclose(solver.initial_state, solver.recovery_model.advance(state, 15.0, params.t_step))
    assert command[0, 0] == pytest.approx(3.0)
    assert not retried


def test_compute_control_without_compensation_uses_the_measured_state():
    params = get_default_parameters(1).with_overrides(compensate_solve_time=False)
    solver = FakeSolver([0], solution=np.ones(4))
    solver.recovery_model = Rk4Model(params)
    state = hanging(1, 0.2)
    simulation.compute_control(solver, state, 15.0, params)
    np.testing.assert_allclose(solver.initial_state, state)


# --- Recovery from failed solves --------------------------------------------


def test_failed_solve_is_retried_from_a_simulated_guess():
    params = get_default_parameters(1)
    solver = FakeSolver([4, 0], solution=np.array([7.0, 6.0, 5.0, 4.0]))
    solver.recovery_model = Rk4Model(params)
    command, _, retried = simulation._timed_make_step(solver, hanging(1, 0.1), params=params)
    assert retried
    assert solver.resets == 1
    assert command[0, 0] == pytest.approx(7.0)


def test_previous_plan_is_applied_when_every_solve_fails():
    params = get_default_parameters(1)
    solver = FakeSolver([4, 4, 4])
    solver.recovery_model = Rk4Model(params)
    solver.u[:, 0] = [9.0, 8.0, 7.0, 6.0]
    command, _, retried = simulation._timed_make_step(solver, hanging(1, 0.1), params=params)
    assert retried
    assert command[0, 0] == pytest.approx(9.0)
    assert np.all(np.isfinite(solver.x)) and np.all(np.isfinite(solver.u))


# --- Terminal cost ----------------------------------------------------------


@pytest.mark.parametrize("n_links", [1, 4])
def test_lqr_terminal_cost_is_symmetric_positive_definite(n_links):
    params = get_default_parameters(n_links)
    symbolic = build_symbolic_model(params)
    dynamics = ca.Function("f", [symbolic["x"], symbolic["u"], symbolic["p"]], [symbolic["f_expl"]])
    matrix = compute_upright_lqr_cost(params, dynamics)
    np.testing.assert_allclose(matrix, matrix.T, rtol=1.0e-6)
    assert np.min(np.linalg.eigvalsh(matrix)) > 0.0


# --- Swing-up plans ---------------------------------------------------------


def test_resample_plan_interpolates_and_holds_the_end():
    states = np.array([[0.0], [1.0], [2.0]])
    inputs = np.array([10.0, 20.0])
    new_states, new_inputs = resample_plan(states, inputs, 0.1, 0.05, 6)
    np.testing.assert_allclose(new_states[:, 0], [0.0, 0.5, 1.0, 1.5, 2.0, 2.0, 2.0])
    np.testing.assert_allclose(new_inputs, [10.0, 10.0, 20.0, 20.0, 0.0, 0.0])


@pytest.mark.parametrize("n_links", range(1, 9))
def test_stored_plans_fit_the_default_grid(n_links):
    params = get_default_parameters(n_links)
    assert plan_path(n_links).exists()
    states, inputs = load_initial_guess(params)
    assert states.shape == (params.n_horizon + 1, params.state_size)
    assert inputs.shape == (params.n_horizon,)
    np.testing.assert_allclose(states[0], hanging(n_links), atol=1.0e-5)
    assert np.max(np.abs(inputs)) <= params.force_limit + 1.0e-3


def test_plan_is_only_used_near_the_hanging_rest_position():
    assert is_hanging_start(hanging(2, 0.2), 2)
    assert is_hanging_start(hanging(2, -2.0 * np.pi), 2)
    assert not is_hanging_start(hanging(2, 1.0), 2)
    spinning = hanging(2)
    spinning[-1] = 10.0
    assert not is_hanging_start(spinning, 2)


# --- Robustness benchmark ---------------------------------------------------


def test_scenarios_repeat_and_share_starts_across_mass_errors():
    params = get_default_parameters(3)
    start, plant = sample_scenario(params, 7, 0.05)
    again, plant_again = sample_scenario(params, 7, 0.05)
    exact_start, exact_plant = sample_scenario(params, 7, 0.0)
    np.testing.assert_array_equal(start, again)
    np.testing.assert_array_equal(plant.link_masses, plant_again.link_masses)
    np.testing.assert_array_equal(start, exact_start)
    np.testing.assert_allclose(exact_plant.link_masses, params.link_masses)
    ratio = np.asarray(plant.link_masses) / np.asarray(params.link_masses)
    assert np.all(np.abs(ratio - 1.0) <= 0.05) and np.any(ratio != 1.0)
    assert np.all(np.abs(start[1:4] - np.pi) <= 0.2)


@pytest.mark.parametrize("n_links", range(1, 9))
def test_plan_is_used_for_the_predicted_state_of_every_random_start(n_links):
    params = get_default_parameters(n_links)
    model = Rk4Model(params)
    for seed in range(20):
        start, _ = sample_scenario(params, seed, 0.0)
        assert is_hanging_start(model.advance(start, 0.0, params.t_step), n_links)


def test_wilson_interval_known_values():
    low, high = wilson_interval(50, 50)
    assert low == pytest.approx(0.9287, abs=1.0e-3)
    assert high == pytest.approx(1.0)
    assert wilson_interval(0, 0) == (0.0, 1.0)


def test_summarize_counts_each_mass_error():
    base = dict(balance_time_s=1.0, max_cart_m=0.5, solves=10, late_solves=1, recovered_solves=0,
                solve_ms_p50=1.0, solve_ms_p99=2.0, solve_ms_max=3.0)
    results = [
        TrialResult(seed=0, mass_error=0.0, success=True, outcome="balanced", **base),
        TrialResult(seed=1, mass_error=0.0, success=False, outcome="left_track", **{**base, "balance_time_s": None}),
        TrialResult(seed=0, mass_error=0.05, success=True, outcome="balanced", **base),
    ]
    first, second = summarize(results)
    assert (first["successes"], first["trials"], first["late_solves"]) == (1, 2, 2)
    assert first["outcomes"] == {"balanced": 1, "left_track": 1}
    assert second["success_rate"] == 1.0


def test_summarize_separates_sensor_noise_levels():
    base = dict(mass_error=0.05, balance_time_s=1.0, max_cart_m=0.5, solves=10, late_solves=0, recovered_solves=0,
                solve_ms_p50=1.0, solve_ms_p99=2.0, solve_ms_max=3.0)
    results = [
        TrialResult(seed=0, success=False, outcome="upright_outside_band", sensor_noise=1.0e-3, **base),
        TrialResult(seed=0, success=True, outcome="balanced", sensor_noise=1.0e-5, **base),
        TrialResult(seed=0, success=True, outcome="balanced", **base),
    ]
    assert [(row["sensor_noise"], row["successes"]) for row in summarize(results)] == [(None, 1), (1.0e-5, 1), (1.0e-3, 0)]


# --- Closed loop with the real solver ---------------------------------------


@pytest.mark.parametrize("backend", ["chain", "acados"])
def test_random_start_with_wrong_masses_is_balanced(backend, tmp_path, monkeypatch):
    """End-to-end check.  The acados case needs a local acados build."""
    template_mpc = pytest.importorskip("template_mpc")
    params = get_default_parameters(1)
    acados_library = list(Path(params.acados_lib_path).glob("libacados.*"))
    if backend == "acados" and (template_mpc.AcadosOcp is None or not acados_library):
        pytest.skip("acados is not installed")
    import robustness

    monkeypatch.setattr(robustness, "SOLVER_CACHE", tmp_path)
    mpc, params = robustness._build_controller(1, enforce_deadline=False, backend=backend)
    result = robustness.run_trial(mpc, params, seed=0, mass_error=0.05, enforce_deadline=False)
    assert result.success, result.outcome

    mpc, params = robustness._build_controller(1, enforce_deadline=False, sensor_noise=1.0e-3)
    result = robustness.run_trial(mpc, params, seed=0, mass_error=0.05, enforce_deadline=False, sensor_noise=1.0e-3)
    assert result.success, result.outcome
    with pytest.raises(ValueError):
        robustness.run_trial(mpc, params, seed=0, mass_error=0.05, enforce_deadline=False)


# --- Link mass estimation ---------------------------------------------------


@pytest.mark.parametrize("n_links", [1, 3, 5])
def test_dynamics_function_matches_the_symbolic_model_and_its_derivatives(n_links):
    symbolic = build_symbolic_model(get_default_parameters(n_links))
    arguments = [symbolic["x"], symbolic["u"], symbolic["p"]]
    reference = ca.Function("reference", arguments, [
        symbolic["f_expl"], ca.jacobian(symbolic["f_expl"], symbolic["x"]), ca.jacobian(symbolic["f_expl"], symbolic["u"]),
    ])
    dynamics = build_dynamics_function(symbolic)
    x, u, p = (ca.MX.sym(name, value.numel()) for name, value in zip("xup", arguments))
    seeds = ca.DM.eye(x.numel())
    # Forward sensitivities, which is what acados generates code from.
    candidate = ca.Function("candidate", [x, u, p], [
        dynamics(x, u, p), ca.jtimes(dynamics(x, u, p), x, seeds), ca.jacobian(dynamics(x, u, p), u),
    ])
    rng = np.random.default_rng(0)
    point = (rng.normal(size=x.numel()) * 3.0, 7.0, 1.0 + 0.05 * rng.uniform(-1.0, 1.0, n_links))
    for expected, actual in zip(reference(*point), candidate(*point)):
        np.testing.assert_allclose(np.asarray(actual), np.asarray(expected), rtol=1.0e-8, atol=1.0e-8)


def test_mass_scales_give_the_same_motion_as_a_model_built_for_those_masses():
    params = get_default_parameters(3)
    _, plant_params = sample_scenario(params, 3, 0.05)
    model = Rk4Model(params)
    model.mass_scale = np.asarray(plant_params.link_masses) / np.asarray(params.link_masses)
    state = hanging(3, 0.3)
    np.testing.assert_allclose(
        model.advance(state, 20.0, 0.02), Rk4Model(plant_params).advance(state, 20.0, 0.02), rtol=1.0e-9,
    )


def test_lqr_factor_follows_the_masses():
    """The first-order factor must track the true cost much better than the nominal one does."""
    params = get_default_parameters(5)
    symbolic = build_symbolic_model(params)
    arguments = [symbolic["x"], symbolic["u"], symbolic["p"]]
    dynamics = ca.Function("f", arguments, [symbolic["f_expl"]])
    factor = ca.Function("factor", [symbolic["p"]], [_upright_lqr_square_root(params, dynamics, symbolic["p"])])
    scale = np.array([1.04, 0.97, 1.05, 0.95, 1.03])
    true_cost = compute_upright_lqr_cost(params, dynamics, scale)[0]
    whitening = np.linalg.inv(np.linalg.cholesky(true_cost))

    def worst_ratio(masses):
        root = np.asarray(factor(masses))
        ratios = np.linalg.eigvalsh(whitening @ root.T @ root @ whitening.T)
        return max(ratios[-1], 1.0 / ratios[0])

    assert worst_ratio(scale) < 1.5
    assert worst_ratio(np.ones(5)) > 2.0


@pytest.mark.parametrize("n_links", [1, 3, 5])
def test_estimator_finds_wrong_masses_within_a_quarter_second(n_links):
    params = get_default_parameters(n_links)
    estimator = LinkMassEstimator(params, Rk4Model(params))
    forces = load_initial_guess(params)[1]
    for seed in range(3):
        state, plant_params = sample_scenario(params, seed, 0.05)
        plant = Rk4Model(plant_params)
        estimator.reset()
        for force in forces[:12]:
            estimator.observe(state)
            estimator.announce_force(force)
            state = plant.advance(state, force, params.t_step)
        truth = np.asarray(plant_params.link_masses) / np.asarray(params.link_masses)
        np.testing.assert_allclose(estimator.observe(state), truth, atol=2.0e-3)


def test_estimator_keeps_its_estimate_within_limits_and_survives_bad_measurements():
    params = get_default_parameters(2)
    estimator = LinkMassEstimator(params, Rk4Model(params))
    estimator.observe(hanging(2, 0.2), 0.0)
    estimator.observe(np.full(6, np.nan), 0.0)
    np.testing.assert_array_equal(estimator.scale, np.ones(2))
    estimator.reset()
    estimator.observe(hanging(2, 0.2), 0.0)
    estimator.observe(hanging(2, 0.2) + 50.0, 0.0)
    assert np.all((estimator.scale >= MIN_SCALE) & (estimator.scale <= MAX_SCALE))


# --- Sensor noise -----------------------------------------------------------


@pytest.mark.parametrize("n_links", [1, 3, 5])
def test_state_and_masses_are_found_from_noisy_positions(n_links):
    params = get_default_parameters(n_links)
    noise = 1.0e-4
    estimator = StateEstimator(params, noise)
    state, plant_params = sample_scenario(params, 1, 0.05)
    plant = Rk4Model(plant_params)
    rng = np.random.default_rng(0)
    n_positions = 1 + n_links
    estimator.reset(state[:n_positions] + noise * rng.standard_normal(n_positions))
    for force in load_initial_guess(params)[1][:30]:
        # The force changes within an interval when a correction arrives.
        forces = np.r_[np.full(2, force), np.full(estimator.ticks - 2, 0.9 * force)]
        states = plant.tick_states(state, forces, params.t_step)
        state = states[-1]
        positions = states[:, :n_positions]
        estimator.update(positions + noise * rng.standard_normal(positions.shape), forces)
    truth = np.asarray(plant_params.link_masses) / np.asarray(params.link_masses)
    np.testing.assert_allclose(estimator.scale, truth, atol=2.0e-3)
    # Better than one reading, and far better than differencing two (0.1 rad/s).
    assert np.max(np.abs(estimator.state - state)[:n_positions]) < noise
    assert np.max(np.abs(estimator.state - state)[n_positions:]) < 0.01


def test_state_estimator_reports_unusable_readings():
    params = get_default_parameters(2)
    estimator = StateEstimator(params, 1.0e-4)
    with pytest.raises(FloatingPointError):
        estimator.update(np.full((estimator.ticks, 3), np.nan), 0.0)


@pytest.mark.parametrize("missing", ["compensate_solve_time", "estimate_link_masses"])
def test_control_from_readings_needs_the_settings_it_builds_on(missing):
    params = get_default_parameters(1).with_overrides(**{missing: False})
    with pytest.raises(ValueError):
        simulation.attach_controller_models(FakeSolver([]), params, reading_std=1.0e-4)


def test_tick_states_end_where_advance_does():
    model = Rk4Model(get_default_parameters(2))
    states = model.tick_states(hanging(2, 0.3), 12.0, 0.02)
    assert states.shape == (20, 6)
    np.testing.assert_allclose(states[-1], model.advance(hanging(2, 0.3), 12.0, 0.02), rtol=1.0e-12)


@pytest.mark.parametrize("n_links", [1, 5])
def test_balance_feedback_stabilizes_the_upright_chain(n_links):
    params = get_default_parameters(n_links)
    feedback = BalanceFeedback(params)
    masses = np.linspace(0.96, 1.04, n_links)
    model = Rk4Model(params)
    model.mass_scale = masses
    upright = np.zeros(params.state_size)
    state = pack_state(0.0, 1.0e-3 * np.ones(n_links), 0.0, np.zeros(n_links)).reshape(-1)
    for _ in range(300):
        state = model.advance(state, feedback.correct(0.0, upright, state, masses), params.t_step)
    assert np.max(np.abs(state[1 : 1 + n_links])) < 1.0e-4


def test_balance_feedback_leaves_the_force_alone_away_from_upright():
    params = get_default_parameters(2)
    feedback = BalanceFeedback(params)
    tilted = pack_state(0.0, 1.1 * MAX_ANGLE_RAD * np.ones(2), 0.0, np.zeros(2)).reshape(-1)
    assert feedback.correct(7.0, np.zeros(6), tilted, np.ones(2)) == 7.0
    assert feedback.correct(7.0, None, np.zeros(6), np.ones(2)) == 7.0
    # A full turn is upright too, and the force limit always holds.
    turned = pack_state(1.0, 2.0 * np.pi + 0.2 * np.ones(2), 0.0, np.zeros(2)).reshape(-1)
    planned = pack_state(0.0, 2.0 * np.pi * np.ones(2), 0.0, np.zeros(2)).reshape(-1)
    assert abs(feedback.correct(0.0, planned, turned, np.ones(2))) <= params.force_limit


def test_control_from_readings_applies_the_old_force_until_the_estimate_is_ready():
    params = get_default_parameters(1)
    solver = FakeSolver([0], solution=np.array([3.0, 2.0, 1.0, 0.0]))
    solver.set_mass_scale = lambda scale: None
    simulation.attach_controller_models(solver, params, reading_std=1.0e-4)
    solver.state_estimator.reset(np.zeros(2))
    solver.command_state = np.array([0.0, 0.05, 0.0, 0.0])
    readings = np.zeros((solver.state_estimator.ticks, 2))
    forces, command, solve_time, _ = simulation.control_from_readings(solver, readings, 0.0, 5.0, params)
    assert forces[0] == 5.0 and forces[-1] != 5.0
    assert command[0, 0] == pytest.approx(3.0)
    np.testing.assert_allclose(
        solver.initial_state, solver.recovery_model.tick_states(solver.state_estimator.state, forces, params.t_step)[-1],
    )
    assert solve_time > 0.0


# --- Late solves ------------------------------------------------------------


def test_late_solve_is_discarded_and_the_previous_plan_continues():
    params = get_default_parameters(1)
    solver = FakeSolver([0], solution=np.array([50.0, 50.0, 50.0, 50.0]))
    solver.recovery_model = Rk4Model(params)
    solver.deadline_s = params.t_step
    solver.u[:, 0] = [9.0, 8.0, 7.0, 6.0]
    command, _, _ = simulation._timed_make_step(solver, hanging(1, 0.1), params=params, time_used_s=1.0)
    assert command[0, 0] == pytest.approx(9.0)
    np.testing.assert_allclose(solver.u[:, 0], [8.0, 7.0, 6.0, 6.0])


def test_late_command_falls_back_to_the_planned_one():
    applied, late = simulation._resolve_applied_control(
        np.array([[5.0]]), 0.03, 0.02, np.array([[1.0]]), True, np.array([[2.0]]),
    )
    assert late and applied[0, 0] == 2.0
