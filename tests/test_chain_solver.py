"""Tests for the project's own MPC solver against independent references."""
from __future__ import annotations

import shutil

import casadi as ca
import numpy as np
import pytest

from pendulum.chain_solver import NativeRk4Model, build_chain_solver
from pendulum.constants import CART_SLACK_LINEAR, CART_SLACK_QUADRATIC
from pendulum.model import build_symbolic_model, get_default_parameters
from pendulum.simulator import Rk4Model, rk4_step
from pendulum.swingup_plan import load_initial_guess

pytestmark = pytest.mark.skipif(
    not any(shutil.which(name) for name in ("c++", "g++", "clang++")), reason="no C++ compiler",
)


def random_state(rng, n_links):
    return np.concatenate((rng.normal(size=1), rng.uniform(-4, 4, n_links), rng.normal(size=1), rng.normal(size=n_links) * 4))


def interval_function(params, steps):
    """Return (x, u, scales) -> (end state, its Jacobian by (x, u)), built with CasADi."""
    symbolic = build_symbolic_model(params)
    x, u, p = symbolic["x"], symbolic["u"], symbolic["p"]
    dynamics = ca.Function("f", [x, u, p], [symbolic["f_expl"]])
    end = x
    for _ in range(steps):
        end = rk4_step(dynamics, end, u, p, params.t_step / steps)
    return ca.Function("interval", [x, u, p], [end, ca.jacobian(end, ca.vertcat(x, u))])


@pytest.mark.parametrize("n_links", range(1, 9))
def test_dynamics_and_derivatives_match_the_symbolic_model(n_links):
    params = get_default_parameters(n_links)
    solver = build_chain_solver(params)
    rng = np.random.default_rng(n_links)
    state, scale = random_state(rng, n_links), 1.0 + 0.05 * rng.uniform(-1, 1, n_links)
    solver.set_mass_scale(scale)
    end, jacobian = solver.one_step_sensitivity(state, 30.0, params.t_step, 2)
    expected_end, expected_jacobian = (np.asarray(v) for v in interval_function(params, 2)(state, 30.0, scale))
    np.testing.assert_allclose(end, expected_end.reshape(-1), rtol=1e-9, atol=1e-9)
    np.testing.assert_allclose(jacobian, expected_jacobian, rtol=1e-8, atol=1e-8)


@pytest.mark.parametrize("n_links", [1, 4, 7])
def test_native_model_matches_the_casadi_model(n_links):
    params = get_default_parameters(n_links)
    native, reference = NativeRk4Model(params), Rk4Model(params)
    rng = np.random.default_rng(0)
    state, forces = random_state(rng, n_links), rng.uniform(-40, 40, 5)
    native.mass_scale = reference.mass_scale = 1.0 + 0.05 * rng.uniform(-1, 1, n_links)
    np.testing.assert_allclose(native.advance(state, 5.0, 0.02), reference.advance(state, 5.0, 0.02), rtol=1e-8, atol=1e-8)
    np.testing.assert_allclose(
        native.rollout(state, forces, 0.02), reference.rollout(state, forces, 0.02), rtol=1e-6, atol=1e-6,
    )


@pytest.mark.parametrize("n_links", [1, 5])
def test_cost_matches_the_residuals_of_the_model(n_links):
    params = get_default_parameters(n_links)
    symbolic = build_symbolic_model(params)
    arguments = [symbolic["x"], symbolic["u"], symbolic["p"]]
    stage = ca.Function("stage", arguments, [0.5 * ca.sumsqr(symbolic["stage_residual"])])
    terminal = ca.Function("terminal", arguments[::2], [0.5 * ca.sumsqr(symbolic["terminal_residual"])])
    solver = build_chain_solver(params)
    scale = 1.0 + 0.03 * np.linspace(-1, 1, n_links)
    solver.set_mass_scale(scale)
    rng = np.random.default_rng(1)
    states = np.asarray([0.3 * random_state(rng, n_links) for _ in range(solver.N + 1)])
    inputs = rng.uniform(-50, 50, solver.N)
    expected = float(terminal(states[-1], scale)) + params.t_step * sum(
        float(stage(x, u, scale)) for x, u in zip(states, inputs)
    )
    solver.states[:], solver.inputs[:] = states, inputs
    solver.options_set("max_iter", 0)
    solver.solve()
    assert solver.get_cost() == pytest.approx(expected, rel=1e-9)


def test_solution_matches_ipopt_with_active_limits():
    """Solve the same problem with a general solver, with force and link rate limits reached.

    With some force limits (11 or 12 N) one force only just touches its limit.  Both solvers are
    interior-point methods and stop a little short of such a limit, each by its own distance, so
    the forces are compared at a limit where that does not happen.
    """
    params = get_default_parameters(1).with_overrides(force_limit=10.0, angular_velocity_limit=6.0)
    solver = build_chain_solver(params)
    states, inputs = load_initial_guess(params)
    # The stored plan moves faster than this problem allows, so only its forces serve as the guess.
    start, inputs = states[0].copy(), np.clip(inputs, -10, 10)
    solver.states[:], solver.inputs[:] = NativeRk4Model(params).rollout(start, inputs, params.t_step), inputs
    solver.set(0, "lbx", start)
    solver.options_set("max_iter", 200)
    assert solver.solve() == 0
    assert np.isclose(np.abs(solver.inputs).max(), 10.0, atol=1e-3)
    assert np.abs(solver.states[:, 3]).max() > 6.0 - 1e-3

    symbolic = build_symbolic_model(params)
    arguments = [symbolic["x"], symbolic["u"], symbolic["p"]]
    interval = interval_function(params, round(params.t_step / 0.01))
    stage = ca.Function("stage", arguments, [0.5 * ca.sumsqr(symbolic["stage_residual"])])
    terminal = ca.Function("terminal", arguments[::2], [0.5 * ca.sumsqr(symbolic["terminal_residual"])])
    problem = ca.Opti()
    x, u, slack = problem.variable(4, solver.N + 1), problem.variable(1, solver.N), problem.variable(3, solver.N)
    linear, quadratic = np.array([CART_SLACK_LINEAR, 100.0, 100.0]), np.array([CART_SLACK_QUADRATIC, 50.0, 50.0])
    bounds = np.array([params.cart_position_limit - params.cart_position_margin, params.cart_velocity_limit, 6.0])
    cost = terminal(x[:, -1], 1.0)
    problem.subject_to(x[:, 0] == start)
    problem.subject_to(problem.bounded(-10.0, u, 10.0))
    problem.subject_to(ca.vec(slack) >= 0)
    for k in range(solver.N):
        problem.subject_to(x[:, k + 1] == interval(x[:, k], u[k], 1.0)[0])
        bounded = ca.vertcat(x[0, k + 1], x[2, k + 1], x[3, k + 1])
        problem.subject_to(bounded <= bounds + slack[:, k])
        problem.subject_to(bounded >= -bounds - slack[:, k])
        weight = params.t_step if k + 1 < solver.N else 1.0
        cost += params.t_step * stage(x[:, k], u[k], 1.0)
        cost += weight * (ca.dot(linear, slack[:, k]) + 0.5 * ca.dot(quadratic, slack[:, k] ** 2))
    problem.minimize(cost)
    problem.set_initial(x, solver.states.T)
    problem.set_initial(u, solver.inputs)
    problem.solver("ipopt", {"print_time": False}, {"print_level": 0, "sb": "yes", "tol": 1e-9})
    reference = problem.solve()
    assert solver.get_cost() == pytest.approx(float(reference.value(cost)), rel=1e-5)
    np.testing.assert_allclose(solver.inputs, reference.value(u), atol=0.05)


def test_infeasible_numbers_are_reported_as_a_failure():
    solver = build_chain_solver(get_default_parameters(2))
    solver.states[3] = np.nan
    assert solver.solve() not in (0, 2)


def test_unsupported_hard_bounds_are_refused():
    with pytest.raises(ValueError, match="soft_state_bounds"):
        build_chain_solver(get_default_parameters(1).with_overrides(soft_state_bounds=False))
