"""Closed-loop simulation, solver management, and post-processing utilities.

This module owns everything related to running one closed-loop simulation:
warm-starting the solver, stepping the plant, logging, and saving outputs.
It is imported by sweep.py (for sweep jobs), defaults_updater.py, and main.py.
"""
from __future__ import annotations

import ctypes
import math
import os
import time
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

from chain_solver import NativeRk4Model, build_chain_solver
from constants import (
    DEADLINE_SAFETY_MARGIN_S,
    PHYSICS_DT_S,
)
from io_csv import load_time_series_csv, save_time_series_csv
from mass_estimator import LinkMassEstimator
from metrics import (
    compute_control_metrics,
    compute_convergence_metrics,
    compute_final_behavior_metrics,
    compute_timing_metrics,
    compute_trajectory_metrics,
)
from metrics import state_within_balance_thresholds as _state_within_balance_thresholds
from params_schema import SimulationParams
from state_estimator import StateEstimator
from swingup_plan import is_hanging_start, load_initial_guess
from template_model import (
    evaluate_auxiliaries,
    get_default_parameters,
    pack_state,
    unpack_state,
)
from template_mpc import template_mpc
from template_simulator import PhysicsSimulator, Rk4Model, Rk4Plant
from utils import pendulum_results_directory, s_to_ms
from visualization.plots import save_visual_outputs

# A finished solve's force is corrected with newer readings while every link is this close to
# upright and this slow.
CORRECTION_MAX_ANGLE_RAD = 0.3
CORRECTION_MAX_RATE_RAD_S = 3.0

PROJECT_ROOT = Path(__file__).resolve().parent


# ---------------------------------------------------------------------------
# Parameter helpers
# ---------------------------------------------------------------------------

def get_output_directory(params: SimulationParams) -> Path:
    """Return the output directory for the selected pendulum count."""
    output_directory = pendulum_results_directory(params.n_links)
    output_directory.mkdir(parents=True, exist_ok=True)
    return output_directory


def build_initial_state(params: SimulationParams) -> np.ndarray:
    """Build a slightly asymmetric hanging initial condition."""
    return pack_state(
        pos=0.0,
        theta=params.initial_theta,
        dpos=0.0,
        dtheta=np.zeros(params.n_links, dtype=float),
    )


def build_runtime_parameters(
    n_links: int,
    horizon_override: Optional[int] = None,
    control_interval_override_s: Optional[float] = None,
    code_export_directory_override: Optional[str] = None,
    parameter_overrides: Optional[Dict[str, Any]] = None,
) -> SimulationParams:
    """Build runtime parameters with optional horizon and control-interval overrides."""
    overrides: Dict[str, Any] = {}
    if horizon_override is not None:
        overrides["n_horizon"] = int(horizon_override)
    if control_interval_override_s is not None:
        overrides["t_step"] = float(control_interval_override_s)
    if code_export_directory_override is not None:
        overrides["code_export_directory"] = str(code_export_directory_override)
    if parameter_overrides:
        overrides.update(parameter_overrides)

    params = get_default_parameters(n_links)
    return params.with_overrides(**overrides) if overrides else params


def build_controller(
    params: SimulationParams,
    verbose: bool = True,
    cache_root: Optional[Path] = None,
    force_deadline: Optional[bool] = None,
    reading_std: Optional[float] = None,
) -> Any:
    """Build the solver ``params.solver_backend`` names, ready for ``compute_control``.

    With ``reading_std`` it is ready for ``control_from_readings`` instead.
    """
    if params.solver_backend == "chain":
        mpc = build_chain_solver(params, force_deadline=force_deadline)
    elif params.solver_backend == "acados":
        mpc = template_mpc(
            params, verbose=verbose, cache_root=cache_root, force_deadline=force_deadline,
        )
    else:
        raise ValueError(f"Unknown solver backend {params.solver_backend!r}: use 'chain' or 'acados'.")
    attach_controller_models(mpc, params, reading_std)
    return mpc


def build_plant(mpc: Any, params: SimulationParams) -> Any:
    """Build the simulated pendulum that the controller drives."""
    if params.solver_backend == "chain":
        return Rk4Plant(params)
    return PhysicsSimulator.build(params, export_directory=getattr(mpc, "export_directory", None))


def initialize_closed_loop_with_params(
    params: SimulationParams,
    verbose: bool = True,
    solver_cache_root: Optional[Path] = None,
    force_deadline: Optional[bool] = None,
) -> Tuple[SimulationParams, Any, Any, np.ndarray]:
    """Instantiate the controller, simulator, and initial state from a full params object."""
    mpc = build_controller(
        params,
        verbose=verbose,
        cache_root=solver_cache_root,
        force_deadline=force_deadline,
    )
    simulator = build_plant(mpc, params)
    x0 = build_initial_state(params)
    simulator.set_initial_state(x0)
    return params, mpc, simulator, x0


def initialize_closed_loop(
    n_links: int,
    horizon_override: Optional[int] = None,
    control_interval_override_s: Optional[float] = None,
    code_export_directory_override: Optional[str] = None,
    verbose: bool = True,
    solver_cache_root: Optional[Path] = None,
    force_deadline: Optional[bool] = None,
) -> Tuple[SimulationParams, Any, Any, np.ndarray]:
    """Instantiate the controller, simulator, and initial state.

    Returns (params, mpc, simulator, x0).
    """
    params = build_runtime_parameters(
        n_links,
        horizon_override=horizon_override,
        control_interval_override_s=control_interval_override_s,
        code_export_directory_override=code_export_directory_override,
    )
    return initialize_closed_loop_with_params(
        params,
        verbose=verbose,
        solver_cache_root=solver_cache_root,
        force_deadline=force_deadline,
    )


def prepare_runtime_assets(n_links: int) -> None:
    """Write the settings file the native C++ runtime reads for one link count."""
    from native_controller import write_runtime_config

    params = get_default_parameters(n_links)
    if params.solver_backend == "acados":
        template_mpc(params)
    path = write_runtime_config(params)
    print(f"Runtime config for {params.system_label} written to {path}")


# ---------------------------------------------------------------------------
# Solver step helpers
# ---------------------------------------------------------------------------


def _read_sweep_best_convergence_time(sweep_abort_state: Optional[Any]) -> float:
    """Return the best convergence time shared across sweep workers."""
    if sweep_abort_state is None:
        return float("nan")
    if isinstance(sweep_abort_state, (str, Path)):
        try:
            raw = Path(sweep_abort_state).read_text(encoding="utf-8").strip()
            return float(raw) if raw else float("nan")
        except (OSError, ValueError):
            return float("nan")
    try:
        value = sweep_abort_state.get("best_conv_s", float("nan"))
        return float(value)
    except Exception:
        return float("nan")

@contextmanager
def _suppress_native_solver_output(enabled: bool):
    """Temporarily silence low-level stdout/stderr emitted by native solver libraries."""
    if not enabled:
        yield
        return

    libc = ctypes.CDLL(None)
    null_fd = os.open(os.devnull, os.O_WRONLY)
    stdout_fd = os.dup(1)
    stderr_fd = os.dup(2)
    try:
        libc.fflush(None)
        os.dup2(null_fd, 1)
        os.dup2(null_fd, 2)
        yield
    finally:
        libc.fflush(None)
        os.dup2(stdout_fd, 1)
        os.dup2(stderr_fd, 2)
        os.close(stdout_fd)
        os.close(stderr_fd)
        os.close(null_fd)


def attach_controller_models(mpc: Any, params: SimulationParams, reading_std: Optional[float] = None) -> None:
    """Give the solver its swing-up plan and the model it predicts and recovers with.

    ``reading_std`` is the noise of the position sensors.  When it is given, the
    controller works from readings (``control_from_readings``) instead of an exactly
    measured state.
    """
    mpc.initial_plan = load_initial_guess(params)
    mpc.recovery_model = NativeRk4Model(params) if params.solver_backend == "chain" else Rk4Model(params)
    # Build the prediction functions now rather than inside the first control interval.
    upright = np.zeros(params.state_size)
    mpc.recovery_model.advance(upright, 0.0, params.t_step)
    mpc.recovery_model.rollout(upright, np.zeros(mpc.N), params.t_step)
    mpc.mass_estimator = None
    mpc.state_estimator = None
    if reading_std is not None:
        if not (params.compensate_solve_time and params.estimate_link_masses):
            raise ValueError("Control from sensor readings needs compensate_solve_time and estimate_link_masses.")
        if params.solver_backend != "chain":
            raise ValueError("Control from sensor readings needs the chain solver.")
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
        raise RuntimeError("acados solver failed and the previous plan diverges from the current state.")
    _set_guess(mpc, *fallback_guess)
    return fallback_guess[1]


# cpp_solver/controller.cpp mirrors this function and compute_control: change them together.
# On an unrecoverable failure this one raises RuntimeError, which sweep.py logs as a
# "failed" row, while the C++ controller returns the planned force and sets `failed`.
def _timed_make_step(
    mpc: Any, x_current: np.ndarray, params: Optional[SimulationParams] = None, time_used_s: float = 0.0,
) -> Tuple[np.ndarray, float, bool]:
    """Solve one acados MPC step and return (command, solve_time, retried).

    retried=True means the first solve failed and a warm-start reset was needed.
    The cumulative retry flag is surfaced in sweep CSVs as the 'retry_count' column
    so sweep analysis can flag winners that depend on frequent solver recovery.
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

    if mpc.reset_state_guess_each_step:
        for stage in range(mpc.N + 1):
            mpc.set(stage, "x", x_vector)

    mpc.command_state = x_vector
    mpc.set(0, "lbx", x_vector)
    mpc.set(0, "ubx", x_vector)
    suppress_output = bool(
        mpc.suppress_solver_output and not getattr(mpc, "native_output_already_suppressed", False)
    )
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
        with _suppress_native_solver_output(suppress_output):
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
        with _suppress_native_solver_output(suppress_output):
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
        with _suppress_native_solver_output(suppress_output):
            recovered = _recover_from_failed_solve(
                mpc, x_vector, planned_inputs, float(params.t_step), give_up_after_s=remaining,
            )
        solve_time += time.perf_counter() - tic2
        u_current = recovered[:1].reshape(1, 1)
        status = 0
    elif failed and mpc.reset_full_guess_on_failure:
        retried = True
        retry_guess = mpc.last_successful_u if mpc.last_successful_u is not None else zero_input
        _reset_full_guess(retry_guess)
        mpc.set(0, "lbx", x_vector)
        mpc.set(0, "ubx", x_vector)
        tic2 = time.perf_counter()
        with _suppress_native_solver_output(suppress_output):
            status = int(mpc.solve())
        solve_time += time.perf_counter() - tic2
        u_current = np.asarray(mpc.get(0, "u"), dtype=float).reshape(1, 1)
    else:
        retried = False

    if not np.all(np.isfinite(u_current)):
        raise RuntimeError(f"acados returned non-finite control with status {status}.")
    if status not in {0, 2, 4}:
        raise RuntimeError(f"acados solver failed to find a solution (status {status}).")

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


# ---------------------------------------------------------------------------
# Logging / display helpers
# ---------------------------------------------------------------------------

def _print_timing_summary(times: np.ndarray, deadline: float, label: str) -> None:
    """Print deadline and percentile statistics for a sequence of solve times."""
    metrics = compute_timing_metrics(times, deadline)
    if metrics["samples"] == 0:
        print(f"{label}: no timing samples available.")
        return

    print(f"{label}:")
    print(f"  samples          = {metrics['samples']}")
    print(f"  avg              = {metrics['avg_ms']:8.3f} ms")
    print(f"  median           = {metrics['median_ms']:8.3f} ms")
    print(f"  p95              = {metrics['p95_ms']:8.3f} ms")
    print(f"  p99              = {metrics['p99_ms']:8.3f} ms")
    print(f"  max              = {metrics['max_ms']:8.3f} ms")
    print(f"  deadline         = {metrics['deadline_ms']:8.3f} ms")
    print(f"  missed deadlines = {metrics['missed_deadlines']}")
    print(f"  real-time safe   = {'yes' if metrics['real_time_safe'] else 'no'}")


def _wrapped_angles(theta: np.ndarray) -> np.ndarray:
    """Wrap angles to [-pi, pi] for readable terminal output."""
    return np.asarray(np.arctan2(np.sin(theta), np.cos(theta)), dtype=float)


def _format_angles(theta: np.ndarray) -> str:
    """Format a vector of angles for compact terminal output."""
    return ", ".join(f"{value:+.3f}" for value in _wrapped_angles(theta))


def _print_step_status(
    step: int,
    sim_time: float,
    wall_elapsed: float,
    solve_time: float,
    force: float,
    state: np.ndarray,
    params: SimulationParams,
) -> None:
    """Print one line of live solver and state information."""
    pos, theta, dpos, _ = unpack_state(state, params=params)
    print(
        f"step {step:03d} | "
        f"sim={sim_time:6.2f}s | "
        f"wall={wall_elapsed:7.2f}s | "
        f"solve={s_to_ms(solve_time):8.2f}ms | "
        f"force={force:+8.3f}N | "
        f"pos={pos:+7.3f}m | "
        f"dpos={dpos:+7.3f}m/s | "
        f"theta_wrapped=[{_format_angles(theta)}]"
    )


def _build_log_row(
    step: int,
    sim_time: float,
    wall_elapsed: float,
    solve_time: float,
    force: float,
    state: np.ndarray,
    aux: Dict[str, float],
    params: SimulationParams,
    retried: bool = False,
    late_control_fallback: bool = False,
    solver_force: float = float("nan"),
) -> Dict[str, Any]:
    """Build one CSV row of state, timing, and auxiliary information."""
    pos, theta, dpos, dtheta = unpack_state(state, params=params)
    wrapped_theta = _wrapped_angles(theta)
    deadline = params.t_step
    deadline_ms = s_to_ms(deadline)
    solve_time_ms = s_to_ms(solve_time) if np.isfinite(solve_time) else float("nan")
    force_limit = float(params.force_limit)
    cart_position_limit = float(params.cart_position_limit)

    row: Dict[str, Any] = {
        "step": step,
        "sim_time_s": sim_time,
        "wall_elapsed_s": wall_elapsed,
        "solve_time_s": solve_time,
        "solve_time_ms": solve_time_ms,
        "deadline_s": deadline,
        "deadline_missed": int(solve_time > deadline),
        "retry_count": int(retried) if retried is not None else 0,
        "late_control_fallback": int(late_control_fallback),
        "solve_time_margin_ms": float(deadline_ms - solve_time_ms) if np.isfinite(solve_time_ms) else float("nan"),
        "solve_time_utilization": float(solve_time / deadline) if np.isfinite(solve_time) and deadline > 0.0 else float("nan"),
        "solver_force_N": solver_force,
        "force_N": force,
        "force_utilization": float(abs(force) / force_limit) if np.isfinite(force) and force_limit > 0.0 else float("nan"),
        "pos_m": pos,
        "cart_position_margin_m": float(cart_position_limit - abs(pos)),
        "cart_position_utilization": float(abs(pos) / cart_position_limit) if cart_position_limit > 0.0 else float("nan"),
        "dpos_m_s": dpos,
        "max_abs_wrapped_theta_rad": float(np.max(np.abs(wrapped_theta))),
        "max_abs_dtheta_rad_s": float(np.max(np.abs(dtheta))),
        "within_balance_band": int(_state_within_balance_thresholds(state, params)),
        "kinetic_energy_J": aux["kinetic_energy"],
        "potential_energy_J": aux["potential_energy"],
        "total_energy_J": aux["total_energy"],
        "energy_error_J": aux["energy_error"],
        "upright_angle_cost": aux["upright_angle_cost"],
        "angular_velocity_cost": aux["angular_velocity_cost"],
        "cart_position_cost": aux["cart_position_cost"],
        "cart_velocity_cost": aux["cart_velocity_cost"],
    }

    for idx in range(params.n_links):
        row[f"theta_{idx + 1}_rad"] = theta[idx]
        row[f"theta_{idx + 1}_wrapped_rad"] = wrapped_theta[idx]
        row[f"dtheta_{idx + 1}_rad_s"] = dtheta[idx]

    return row


def summarize_final_behavior(states: np.ndarray, params: SimulationParams) -> None:
    """Print a compact summary over the final second of the simulation."""
    metrics = compute_final_behavior_metrics(states, params)
    print("\nClosed-loop summary over the final second:")
    print(f"  max wrapped |theta_i| = {metrics['max_wrapped_angle_rad']:8.4f} rad")
    print(f"  max |dtheta_i|    = {metrics['max_angular_rate_rad_s']:8.4f} rad/s")
    print(f"  max |cart pos|    = {metrics['max_cart_position_m']:8.4f} m")


# ---------------------------------------------------------------------------
# Main simulation entry points
# ---------------------------------------------------------------------------

def postprocess_saved_csv(
    n_links: int,
    csv_path: Optional[Path] = None,
    output_directory: Optional[Path] = None,
    print_summary: bool = True,
    save_animation: bool = True,
    quiet: bool = False,
) -> None:
    """Generate plots and animation from a previously saved trajectory CSV."""
    params = get_default_parameters(n_links)
    output_dir = output_directory if output_directory is not None else get_output_directory(params)
    output_dir.mkdir(parents=True, exist_ok=True)
    resolved_csv = csv_path if csv_path is not None else output_dir / "time_series.csv"
    if not resolved_csv.exists():
        raise FileNotFoundError(f"CSV file not found: {resolved_csv}")

    states, inputs, time_grid, solve_times, rows, aux_history = load_time_series_csv(resolved_csv, params)
    total_retries = int(sum(int(float(row.get("retry_count", 0) or 0)) for row in rows[1:]))
    final_metrics = compute_final_behavior_metrics(states, params)
    trajectory_metrics = compute_trajectory_metrics(states)
    trajectory_metrics["max_cart_utilization"] = (
        float(trajectory_metrics["max_cart_excursion_m"] / params.cart_position_limit)
        if params.cart_position_limit > 0.0 else float("nan")
    )
    control_metrics = compute_control_metrics(inputs, params)
    convergence_metrics = compute_convergence_metrics(states, params)
    timing_metrics = compute_timing_metrics(solve_times, params.t_step)
    retry_metrics = {
        "retry_count": total_retries,
        "retry_rate": float(total_retries / max(1, inputs.size)),
    }

    if print_summary:
        summarize_final_behavior(states, params)
        if solve_times.size > 0:
            print()
            _print_timing_summary(solve_times, params.t_step, "All solves")

    save_visual_outputs(
        states, inputs, time_grid, solve_times, aux_history, output_dir, params,
        trajectory_rows=rows,
        final_metrics=final_metrics,
        trajectory_metrics=trajectory_metrics,
        convergence_metrics=convergence_metrics,
        timing_metrics=timing_metrics,
        control_metrics=control_metrics,
        retry_metrics=retry_metrics,
        save_animation=save_animation,
        quiet=quiet,
    )


def benchmark_solver_timing(n_links: int, benchmark_steps: int, benchmark_warmup: int) -> None:
    """Measure wall-clock MPC solve time over a closed-loop rollout."""
    params = build_runtime_parameters(n_links)
    solver_build_start = time.perf_counter()
    mpc = build_controller(params, verbose=False)
    solver_build_time = time.perf_counter() - solver_build_start

    simulator_build_start = time.perf_counter()
    simulator = build_plant(mpc, params)
    simulator_build_time = time.perf_counter() - simulator_build_start

    x_current = build_initial_state(params)
    simulator.set_initial_state(x_current)
    deadline = params.t_step
    benchmark_steps = max(1, int(benchmark_steps))
    benchmark_warmup = max(0, int(benchmark_warmup))

    print(f"Timing benchmark for {params.system_label}")
    print(f"Control interval target: {s_to_ms(deadline):.1f} ms")
    print(f"Measured MPC solves: {benchmark_steps}")
    print(f"Warmup solves excluded from steady-state stats: {benchmark_warmup}")

    solve_times: List[float] = []
    timed_make_step_times: List[float] = []
    u_current = np.zeros((1, 1), dtype=float)
    plant_step_times: List[float] = []
    loop_times: List[float] = []
    for step in range(benchmark_steps):
        timed_make_step_start = time.perf_counter()
        u_next, solve_time, _retried = compute_control(mpc, x_current, float(u_current[0, 0]), params)
        if not params.compensate_solve_time:
            u_current = u_next
        timed_make_step_times.append(time.perf_counter() - timed_make_step_start)
        solve_times.append(solve_time)
        plant_step_start = time.perf_counter()
        x_current = np.asarray(simulator.make_step(u_current), dtype=float).reshape(-1, 1)
        u_current = u_next
        plant_step_times.append(time.perf_counter() - plant_step_start)
        loop_times.append(time.perf_counter() - timed_make_step_start)
        if not np.all(np.isfinite(x_current)):
            raise RuntimeError(f"Non-finite state encountered during timing benchmark at step {step}.")

    solve_times_array = np.asarray(solve_times, dtype=float)
    timed_make_step_array = np.asarray(timed_make_step_times, dtype=float)
    plant_step_array = np.asarray(plant_step_times, dtype=float)
    loop_times_array = np.asarray(loop_times, dtype=float)

    print("\nConstruction:")
    print(f"  solver build      = {s_to_ms(solver_build_time):8.3f} ms")
    print(f"  simulator build   = {s_to_ms(simulator_build_time):8.3f} ms")
    print(f"\nCold-start solve time: {s_to_ms(solve_times_array[0]):.3f} ms")
    _print_timing_summary(solve_times_array, deadline, "Raw solver solves")
    print()
    _print_timing_summary(timed_make_step_array, deadline, "Full timed_make_step")
    print()
    _print_timing_summary(plant_step_array, deadline, "Plant integration")
    print()
    _print_timing_summary(loop_times_array, deadline, "Closed-loop iteration")

    steady_state_times = solve_times_array[benchmark_warmup:]
    if steady_state_times.size > 0:
        print()
        _print_timing_summary(steady_state_times, deadline, "Steady-state raw solver solves")
        print()
        _print_timing_summary(timed_make_step_array[benchmark_warmup:], deadline, "Steady-state timed_make_step")
        print()
        _print_timing_summary(plant_step_array[benchmark_warmup:], deadline, "Steady-state plant integration")
        print()
        _print_timing_summary(loop_times_array[benchmark_warmup:], deadline, "Steady-state closed-loop iteration")
    else:
        print("\nSteady-state solves: no samples left after warmup exclusion.")


def execute_closed_loop(
    params: SimulationParams,
    output_directory: Path,
    save_visuals: bool = True,
    save_animation: bool = True,
    print_steps: bool = True,
    print_summary: bool = True,
    quiet: bool = False,
    summary_only: bool = False,
    save_csv: bool = True,
    collect_aux: bool = True,
    solver_cache_root: Optional[Path] = None,
    sweep_abort_state: Optional[Any] = None,
    sweep_early_abort_grace_s: Optional[float] = None,
    sweep_early_abort_cap_s: Optional[float] = None,
    sweep_max_solve_time_s: Optional[float] = None,
    sweep_balance_hold_time_s: Optional[float] = None,
    force_deadline: Optional[bool] = None,
    native_output_already_suppressed: bool = False,
) -> Dict[str, Any]:
    """Run one closed-loop simulation and return arrays plus summary metrics."""
    if summary_only:
        save_visuals = False
        save_animation = False
        save_csv = False
        collect_aux = False

    params, mpc, simulator, x0 = initialize_closed_loop_with_params(
        params,
        verbose=not quiet,
        solver_cache_root=solver_cache_root,
        force_deadline=force_deadline,
    )

    states_log: List[np.ndarray] = [x0.reshape(-1).copy()]
    need_aux_history = bool(collect_aux or save_visuals or save_csv)
    aux_log: List[Dict[str, float]] = [evaluate_auxiliaries(x0, 0.0, params)] if need_aux_history else []
    inputs_log: List[float] = []
    need_trajectory_rows = bool(save_csv)

    if print_summary:
        print(f"Running {params.system_label}...")
        print("Solving the first open-loop NMPC step from the hanging initial condition...")
        print(f"Saving outputs under: {output_directory}")
    mpc.suppress_solver_output = not print_steps
    mpc.native_output_already_suppressed = native_output_already_suppressed

    wall_clock_start = time.perf_counter()
    solve_times: List[float] = []
    trajectory_rows: Optional[List[Dict[str, Any]]] = None
    if need_trajectory_rows:
        trajectory_rows = [
            _build_log_row(
                step=0,
                sim_time=0.0,
                wall_elapsed=0.0,
                solve_time=float("nan"),
                force=float("nan"),
                state=x0,
                aux=aux_log[0],
                params=params,
            )
        ]

    x_current = x0.copy()
    max_swingup_steps = max(1, int(round(params.max_swingup_time_s / params.t_step)))
    hold_steps_total = max(1, int(round(params.balance_hold_time_s / params.t_step)))
    if sweep_balance_hold_time_s is not None:
        hold_steps_total = max(1, int(round(float(sweep_balance_hold_time_s) / params.t_step)))
    max_steps = max_swingup_steps + hold_steps_total
    convergence_step: Optional[int] = None
    hold_balanced_steps = 0
    hold_steps_elapsed = 0
    total_retries = 0
    total_deadline_terminations = 0
    late_control_fallback_count = 0
    early_abort_reason: Optional[str] = None
    previous_applied_u = np.zeros((1, 1), dtype=float)

    for step in range(max_steps):
        if convergence_step is None and sweep_early_abort_grace_s is not None:
            best_conv_s = _read_sweep_best_convergence_time(sweep_abort_state)
            current_sim_time = step * params.t_step
            cutoff_s = (
                best_conv_s + float(sweep_early_abort_grace_s)
                if np.isfinite(best_conv_s)
                else float(sweep_early_abort_cap_s)
                if sweep_early_abort_cap_s is not None
                else float("inf")
            )
            if np.isfinite(cutoff_s) and current_sim_time > cutoff_s:
                early_abort_reason = (
                    f"early_abort_slow_convergence: sim_time={current_sim_time:.2f}s "
                    f"exceeded cutoff={cutoff_s:.2f}s"
                )
                break

        u_current, solve_time, retried = compute_control(
            mpc, x_current, float(previous_applied_u[0, 0]), params,
        )
        solve_times.append(solve_time)
        if retried:
            total_retries += 1
        if getattr(mpc, "deadline_terminated", False):
            total_deadline_terminations += 1
        if sweep_max_solve_time_s is not None and solve_time > float(sweep_max_solve_time_s):
            early_abort_reason = (
                f"early_abort_max_solve_time: solve_time={solve_time:.2f}s "
                f"exceeded cutoff={float(sweep_max_solve_time_s):.2f}s"
            )
            break

        next_u, late_control_fallback = _resolve_applied_control(
            u_current,
            solve_time,
            params.t_step,
            previous_applied_u,
            force_deadline is True,
            mpc.planned_command,
        )
        if late_control_fallback:
            late_control_fallback_count += 1
        # With solve-time compensation the cart keeps the earlier command during
        # this interval, because the new one is still being computed.
        applied_u = previous_applied_u if params.compensate_solve_time else next_u
        applied_force = float(applied_u[0, 0])
        wall_elapsed_before_sim = time.perf_counter() - wall_clock_start
        sim_time = step * params.t_step
        if print_steps:
            _print_step_status(
                step=step + 1,
                sim_time=sim_time,
                wall_elapsed=wall_elapsed_before_sim,
                solve_time=solve_time,
                force=applied_force,
                state=x_current,
                params=params,
            )

        x_current = np.asarray(simulator.make_step(applied_u), dtype=float).reshape(-1, 1)
        previous_applied_u = next_u.copy()

        states_log.append(x_current.reshape(-1).copy())
        inputs_log.append(applied_force)
        current_aux: Optional[Dict[str, float]] = None
        if need_aux_history:
            current_aux = evaluate_auxiliaries(x_current, applied_force, params)
            aux_log.append(current_aux)
        if trajectory_rows is not None and current_aux is not None:
            trajectory_rows.append(
                _build_log_row(
                    step=step + 1,
                    sim_time=(step + 1) * params.t_step,
                    wall_elapsed=time.perf_counter() - wall_clock_start,
                    solve_time=solve_time,
                    force=applied_force,
                    state=x_current,
                    aux=current_aux,
                    params=params,
                    retried=retried,
                    late_control_fallback=late_control_fallback,
                    solver_force=float(u_current[0, 0]),
                )
            )

        cart_pos = float(x_current.reshape(-1)[0])
        if abs(cart_pos) > params.cart_position_limit:
            early_abort_reason = (
                f"early_abort_cart_limit: cart_pos={cart_pos:.3f}m "
                f"exceeded limit={params.cart_position_limit:.3f}m"
            )
            break

        in_balance = _state_within_balance_thresholds(x_current, params)

        # Phase 1 → Phase 2 transition: first balanced step triggers hold phase
        if convergence_step is None:
            if in_balance:
                convergence_step = step + 1  # 1-indexed step count
            elif step + 1 >= max_swingup_steps:
                break  # never converged within swing-up budget
        else:
            # Phase 2: count hold-phase balance quality
            hold_steps_elapsed += 1
            if in_balance:
                hold_balanced_steps += 1
            if hold_steps_elapsed >= hold_steps_total:
                break  # hold phase complete

    states = np.asarray(states_log, dtype=float)
    inputs = np.asarray(inputs_log, dtype=float)
    solve_times_array = np.asarray(solve_times, dtype=float)
    time_grid = np.arange(states.shape[0], dtype=float) * params.t_step
    aux_history = (
        {
            key: np.asarray([entry[key] for entry in aux_log], dtype=float)
            for key in aux_log[0].keys()
        }
        if aux_log else {}
    )
    final_metrics = compute_final_behavior_metrics(states, params)
    trajectory_metrics = compute_trajectory_metrics(states)
    trajectory_metrics["max_cart_utilization"] = (
        float(trajectory_metrics["max_cart_excursion_m"] / params.cart_position_limit)
        if params.cart_position_limit > 0.0 else float("nan")
    )
    control_metrics = compute_control_metrics(inputs, params)
    convergence_metrics = compute_convergence_metrics(
        states, params, convergence_step=convergence_step,
    )
    # Override balance_fraction with the hold-phase measurement
    if convergence_step is not None and hold_steps_elapsed > 0:
        convergence_metrics["balance_fraction"] = float(hold_balanced_steps / hold_steps_elapsed)
    elif convergence_step is None:
        convergence_metrics["balance_fraction"] = 0.0
    timing_metrics = compute_timing_metrics(solve_times_array, params.t_step)
    retry_metrics = {
        "retry_count": int(total_retries),
        "retry_rate": float(total_retries / max(1, inputs.size)),
    }

    csv_path: Optional[Path] = None
    if save_csv and trajectory_rows is not None:
        output_directory.mkdir(parents=True, exist_ok=True)
        csv_path = save_time_series_csv(trajectory_rows, output_directory)
    if print_summary:
        summarize_final_behavior(states, params)
        print()
        _print_timing_summary(solve_times_array, params.t_step, "All solves")
        if total_deadline_terminations > 0:
            print(f"  deadline early-stops = {total_deadline_terminations}")
        if late_control_fallback_count > 0:
            print(f"  late-control fallbacks = {late_control_fallback_count}")
        if csv_path is not None:
            print(f"Saved CSV data to {csv_path}\n")
    if save_visuals:
        output_directory.mkdir(parents=True, exist_ok=True)
        save_visual_outputs(
            states,
            inputs,
            time_grid,
            solve_times_array,
            aux_history,
            output_directory,
            params,
            trajectory_rows=trajectory_rows,
            final_metrics=final_metrics,
            trajectory_metrics=trajectory_metrics,
            convergence_metrics=convergence_metrics,
            timing_metrics=timing_metrics,
            control_metrics=control_metrics,
            retry_metrics=retry_metrics,
            save_animation=save_animation,
            quiet=quiet,
        )

    return {
        "params": params,
        "states": states,
        "inputs": inputs,
        "time_grid": time_grid,
        "solve_times": solve_times_array,
        "aux_history": aux_history,
        "csv_path": csv_path,
        "final_metrics": final_metrics,
        "trajectory_metrics": trajectory_metrics,
        "convergence_metrics": convergence_metrics,
        "timing_metrics": timing_metrics,
        "control_metrics": control_metrics,
        "retry_metrics": retry_metrics,
        "convergence_step": convergence_step,
        "hold_steps_elapsed": hold_steps_elapsed,
        "hold_balanced_steps": hold_balanced_steps,
        "total_retries": total_retries,
        "late_control_fallback_count": late_control_fallback_count,
        "early_abort_reason": early_abort_reason,
    }
