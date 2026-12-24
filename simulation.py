"""The controller in Python: the readable counterpart of ``cpp_solver/controller.cpp``.

The benchmarks, videos and rig run the C++ controller.  This one does the same steps with
the same solver, and the tests check that both return the same forces.
"""
from __future__ import annotations

import math
import time
from typing import Any, Optional, Tuple

import numpy as np

from chain_solver import NativeRk4Model, build_chain_solver
from constants import (
    CORRECTION_MAX_ANGLE_RAD,
    CORRECTION_MAX_RATE_RAD_S,
    DEADLINE_SAFETY_MARGIN_S,
    PHYSICS_DT_S,
)
from mass_estimator import LinkMassEstimator
from params_schema import SimulationParams
from state_estimator import StateEstimator
from swingup_plan import is_hanging_start, load_initial_guess


def build_controller(
    params: SimulationParams, force_deadline: bool = True, reading_std: Optional[float] = None, verbose: bool = False,
) -> Any:
    """Build the solver, ready for ``compute_control``, or for ``control_from_readings`` with ``reading_std``.

    ``verbose`` does nothing.  rig/ still passes it.
    """
    mpc = build_chain_solver(params, force_deadline=force_deadline)
    attach_controller_models(mpc, params, reading_std)
    return mpc


def attach_controller_models(mpc: Any, params: SimulationParams, reading_std: Optional[float] = None) -> None:
    """Give the solver its swing-up plan and the model it predicts and recovers with.

    ``reading_std`` is the noise of the position sensors.  When it is given, the
    controller works from readings (``control_from_readings``) instead of an exactly
    measured state.
    """
    mpc.initial_plan = load_initial_guess(params)
    mpc.recovery_model = NativeRk4Model(params)
    # Build the prediction functions now rather than inside the first control interval.
    upright = np.zeros(params.state_size)
    mpc.recovery_model.advance(upright, 0.0, params.t_step)
    mpc.recovery_model.rollout(upright, np.zeros(mpc.N), params.t_step)
    mpc.mass_estimator = None
    mpc.state_estimator = None
    if reading_std is not None:
        if not (params.compensate_solve_time and params.estimate_link_masses):
            raise ValueError("Control from sensor readings needs compensate_solve_time and estimate_link_masses.")
        mpc.state_estimator = StateEstimator(params, reading_std)
    elif params.estimate_link_masses:
        mpc.mass_estimator = LinkMassEstimator(params, mpc.recovery_model)


def _set_guess(mpc: Any, states: np.ndarray, inputs: np.ndarray) -> None:
    """Load a full state and input trajectory as the solver's starting point."""
    for stage in range(mpc.N + 1):
        mpc.set(stage, "x", states[stage])
        if stage < mpc.N:
            mpc.set(stage, "u", np.asarray(inputs[stage], dtype=float).reshape(-1))


def _get_solution(mpc: Any) -> Tuple[np.ndarray, np.ndarray]:
    """Return the solver's current state and input trajectories."""
    states = np.asarray([mpc.get(stage, "x") for stage in range(mpc.N + 1)], dtype=float)
    inputs = np.asarray([mpc.get(stage, "u") for stage in range(mpc.N)], dtype=float).reshape(-1)
    return states, inputs


def _recover_from_failed_solve(
    mpc: Any, x_vector: np.ndarray, planned_inputs: np.ndarray, interval_s: float,
    give_up_after_s: float = float("inf"),
) -> np.ndarray:
    """Re-solve from a dynamically consistent guess, or fall back to the previous plan.

    A failed solve can leave NaNs in the solver memory, so it is reset first.  The
    guess is rebuilt by simulating the previous plan, then zero force, from the
    current state.  If neither works, or ``give_up_after_s`` has passed before the
    second attempt, the previous plan's next input is applied.
    """
    began = time.perf_counter()
    fallback_guess: Optional[Tuple[np.ndarray, np.ndarray]] = None
    for inputs in (planned_inputs, np.zeros(mpc.N)):
        if fallback_guess is not None and time.perf_counter() - began > give_up_after_s:
            break
        mpc.reset()
        mpc.initialized_guess = True
        states = mpc.recovery_model.rollout(x_vector, inputs, interval_s)
        if not np.all(np.isfinite(states)):
            continue
        if fallback_guess is None:
            fallback_guess = (states, inputs)
        _set_guess(mpc, states, inputs)
        mpc.set(0, "lbx", x_vector)
        mpc.set(0, "ubx", x_vector)
        if mpc.solve() in (0, 2):
            solution = _get_solution(mpc)
            if all(np.all(np.isfinite(part)) for part in solution):
                return solution[1]
    mpc.reset()
    mpc.initialized_guess = True
    if fallback_guess is None:
        raise RuntimeError("The solver failed and the previous plan diverges from the current state.")
    _set_guess(mpc, *fallback_guess)
    return fallback_guess[1]


# cpp_solver/controller.cpp mirrors this function and compute_control: change them together.
# On an unrecoverable failure this one raises RuntimeError, while the C++ controller returns the planned force and sets `failed`.
def _timed_make_step(
    mpc: Any, x_current: np.ndarray, params: Optional[SimulationParams] = None, time_used_s: float = 0.0,
) -> Tuple[np.ndarray, float, bool]:
    """Solve one MPC step and return (command, solve_time, retried).

    retried=True means the first solve failed and a warm-start reset was needed.
    ``time_used_s`` is the part of the control interval spent before this call.
    """
    x_vector = np.asarray(x_current, dtype=float).reshape(-1)
    zero_input = np.zeros(1, dtype=float)

    def _reset_full_guess(input_guess: np.ndarray) -> None:
        for stage in range(mpc.N + 1):
            mpc.set(stage, "x", x_vector)
            if stage < mpc.N:
                mpc.set(stage, "u", np.asarray(input_guess, dtype=float).reshape(-1))

    recovery_model = getattr(mpc, "recovery_model", None)
    if not mpc.initialized_guess:
        plan = getattr(mpc, "initial_plan", None)
        if plan is not None and params is not None and is_hanging_start(x_vector, params.n_links):
            _set_guess(mpc, *plan)
        else:
            _reset_full_guess(zero_input)
        mpc.initialized_guess = True
    # The guess loaded before a solve is the previous plan shifted by one step.
    previous_plan = _get_solution(mpc) if recovery_model is not None else None
    planned_inputs = None if previous_plan is None else previous_plan[1]
    mpc.planned_command = None if planned_inputs is None else planned_inputs[:1].reshape(1, 1)

    mpc.command_state = x_vector
    mpc.set(0, "lbx", x_vector)
    mpc.set(0, "ubx", x_vector)
    mpc.deadline_terminated = False

    # Deadline-aware iterative solve: for SQP solvers with multiple NLP
    # iterations, run one iteration at a time and check wall time between
    # each.  If the deadline is approaching, stop early and use the best
    # iterate found so far.  A solver capped at one iteration
    # bypasses this loop.
    compiled_max_iter = getattr(mpc, "compiled_max_iter", 1)
    deadline_budget = getattr(mpc, "deadline_s", 0.0)
    use_iterative_solve = compiled_max_iter > 1 and deadline_budget > 0.0

    tic = time.perf_counter()
    if use_iterative_solve:
        wall_budget = deadline_budget - DEADLINE_SAFETY_MARGIN_S - time_used_s
        mpc.options_set("max_iter", 1)
        status = 0
        elapsed = longest_iteration = 0.0
        for _nlp_iter in range(compiled_max_iter):
            status = int(mpc.solve())
            previous_elapsed, elapsed = elapsed, time.perf_counter() - tic
            if status != 2:
                break  # converged, or failed and handled below
            longest_iteration = max(longest_iteration, elapsed - previous_elapsed)
            if elapsed + longest_iteration > wall_budget:
                mpc.deadline_terminated = True
                break
    else:
        status = int(mpc.solve())
    solve_time = time.perf_counter() - tic
    u_current = np.asarray(mpc.get(0, "u"), dtype=float).reshape(1, 1)

    # Status 2 (max iterations) is always acceptable — for iterative solving
    # it simply means "not yet converged" which is expected when we stop early.
    failed = status not in (0, 2) or not np.all(np.isfinite(u_current))
    if failed and recovery_model is not None and params is not None:
        retried = True
        # Under a deadline the solver is still set to one iteration per solve, which
        # keeps the recovery short.  The next control interval refines its result.
        remaining = wall_budget - solve_time if use_iterative_solve else float("inf")
        tic2 = time.perf_counter()
        recovered = _recover_from_failed_solve(
            mpc, x_vector, planned_inputs, float(params.t_step), give_up_after_s=remaining,
        )
        solve_time += time.perf_counter() - tic2
        u_current = recovered[:1].reshape(1, 1)
        status = 0
    else:
        retried = False

    if not np.all(np.isfinite(u_current)):
        raise RuntimeError(f"The solver returned a non-finite control with status {status}.")
    if status not in {0, 2, 4}:
        raise RuntimeError(f"The solver failed to find a solution (status {status}).")

    if previous_plan is not None and deadline_budget > 0.0 and solve_time + time_used_s > deadline_budget:
        # Too late to apply.  The cart follows the previous plan instead, so keep that
        # plan: a warm start that assumes a force the cart never received is far
        # enough off to make the next solve of a long chain fail.
        _set_guess(mpc, *previous_plan)
        u_current = mpc.planned_command.copy()
        mpc.command_state = previous_plan[0][0]

    mpc.last_successful_u = np.asarray(u_current, dtype=float).reshape(-1)

    # Shift the solution forward to warm-start the next receding-horizon solve.
    for stage in range(mpc.N - 1):
        mpc.set(stage, "x", mpc.get(stage + 1, "x"))
        mpc.set(stage, "u", mpc.get(stage + 1, "u"))
    mpc.set(mpc.N - 1, "u", mpc.get(mpc.N - 1, "u"))
    mpc.set(mpc.N, "x", mpc.get(mpc.N, "x"))

    return u_current, solve_time, retried


def compute_control(
    mpc: Any, x_current: np.ndarray, applied_force: float, params: SimulationParams,
) -> Tuple[np.ndarray, float, bool]:
    """Compute the next command, returning (command, computation time, retried).

    With ``compensate_solve_time`` the command takes effect one control interval
    after ``x_current`` is measured.  ``applied_force`` is what the cart receives
    until then, so the solver starts from the state the model predicts for that
    moment.  When the link masses are estimated, the newest measurement updates the
    model first.  Both steps are part of the reported computation time.
    """
    tic = time.perf_counter()
    estimator = getattr(mpc, "mass_estimator", None)
    if estimator is not None:
        # Without compensation the previous force is known only now, because a late
        # solve may have replaced it.  With compensation it was announced below.
        estimator.observe(x_current, None if params.compensate_solve_time else applied_force)
        mpc.set_mass_scale(estimator.scale)
    if params.compensate_solve_time:
        x_solve = mpc.recovery_model.advance(x_current, applied_force, params.t_step).reshape(-1, 1)
        if estimator is not None:
            estimator.announce_force(applied_force)
    else:
        x_solve = x_current
    preparation_time = time.perf_counter() - tic
    u_next, solve_time, retried = _timed_make_step(mpc, x_solve, params=params, time_used_s=preparation_time)
    return u_next, solve_time + preparation_time, retried


def correct_near_upright(mpc: Any, force: float, state: np.ndarray, params: SimulationParams) -> float:
    """Adapt a finished solve's force to readings that arrived since.

    The force was computed for the state predicted one interval earlier.  The solver also
    knows how its first force changes with that state, which corrects the force for the
    newest estimate without another solve.  A chain amplifies noise more for every
    millisecond of delay, so near upright this is what keeps a long one steady.  Farther
    away the force is used unchanged, because there the difference is not a small one.
    """
    if mpc.command_state is None:
        return force
    angles, rates = state[1 : 1 + params.n_links], state[2 + params.n_links :]
    wrapped = np.arctan2(np.sin(angles), np.cos(angles))
    if np.max(np.abs(wrapped)) > CORRECTION_MAX_ANGLE_RAD or np.max(np.abs(rates)) > CORRECTION_MAX_RATE_RAD_S:
        return force
    corrected = force + float(mpc.feedback @ (state - np.asarray(mpc.command_state, dtype=float).reshape(-1)))
    return float(np.clip(corrected, -params.force_limit, params.force_limit)) if math.isfinite(corrected) else force


def control_from_readings(
    mpc: Any, readings: np.ndarray, applied_forces: Any, next_force: float, params: SimulationParams,
) -> Tuple[np.ndarray, np.ndarray, float, bool]:
    """Run one control interval on encoder readings instead of an exact state.

    ``readings`` holds the cart position and joint angles after every physics tick of the
    interval that just ended, during which ``applied_forces`` acted.  ``next_force`` was
    computed during that interval.  The cart gets it until the new estimate is ready, and
    the corrected force from then on.  Both include the estimated friction of the cart,
    which the solver's model leaves out.  Returns (force in each tick of the interval that
    starts now, command for the next interval, computation time, retried).
    """
    tic = time.perf_counter()
    estimator = mpc.state_estimator
    # Until the new estimate is ready, the friction expected from the previous one must do.
    expected = (estimator.state, estimator.acting_force) if mpc.expected_state is None else mpc.expected_state
    _, _, uncorrected = estimator.compensate(*expected, next_force)
    state = estimator.update(readings, applied_forces)
    corrected = correct_near_upright(mpc, next_force, estimator.lead(state, estimator.acting_force), params)
    ready_tick = min(estimator.ticks, math.ceil((time.perf_counter() - tic) / PHYSICS_DT_S))
    planned = np.full(estimator.ticks, corrected)
    planned[:ready_tick] = next_force
    end, acting_force, forces = estimator.compensate(state, estimator.acting_force, planned)
    if ready_tick > 0:
        forces[:ready_tick] = uncorrected[:ready_tick]
        end, acting_force = estimator.predict(forces)
    mpc.expected_state = (end, acting_force)
    command, computation_time, retried = solve_from_estimate(
        mpc, end, acting_force, params, time_used_s=time.perf_counter() - tic,
    )
    return forces, command, computation_time, retried


def solve_from_estimate(
    mpc: Any, state: np.ndarray, acting_force: float, params: SimulationParams, time_used_s: float = 0.0,
) -> Tuple[np.ndarray, float, bool]:
    """Compute the command for the interval that starts at ``state``, with everything learned so far.

    Returns (command, computation time including ``time_used_s``, retried).
    """
    tic = time.perf_counter()
    estimator = mpc.state_estimator
    # The command takes effect a little after the interval starts.
    x_solve = estimator.lead(state, acting_force)
    mpc.set_mass_scale(estimator.scale)
    mpc.set_joint_friction(*estimator.joint_friction)
    preparation_time = time_used_s + time.perf_counter() - tic
    command, solve_time, retried = _timed_make_step(mpc, x_solve, params=params, time_used_s=preparation_time)
    return command, solve_time + preparation_time, retried


def _resolve_applied_control(
    solved_u: np.ndarray,
    solve_time: float,
    deadline_s: float,
    previous_applied_u: np.ndarray,
    enforce_deadline: bool,
    planned_u: Optional[np.ndarray] = None,
) -> Tuple[np.ndarray, bool]:
    """Return the control sent to the plant, falling back when the solve is late.

    ``planned_u`` is what the previous solve planned for this moment.  It is known
    before the interval starts, so it is a better stand-in than holding the
    previous force.
    """
    solved_vector = np.asarray(solved_u, dtype=float).reshape(1, 1)
    fallback_vector = np.asarray(previous_applied_u if planned_u is None else planned_u, dtype=float).reshape(1, 1)
    if not enforce_deadline:
        return solved_vector.copy(), False
    deadline_missed = bool(np.isfinite(solve_time) and solve_time > deadline_s)
    if deadline_missed:
        return fallback_vector.copy(), True
    return solved_vector.copy(), False
