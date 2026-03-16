from __future__ import annotations

import argparse
import concurrent.futures
import csv
import ctypes
import os
import re
import time
try:
    import tomllib  # Python 3.11+
except ImportError:
    try:
        import tomli as tomllib  # type: ignore[no-redef]  # backport for <3.11
    except ImportError:
        tomllib = None  # type: ignore[assignment]
from pathlib import Path
from contextlib import contextmanager
from typing import Any, Dict, List, Tuple


PROJECT_ROOT = Path(__file__).resolve().parent
MPLCONFIG_PATH = PROJECT_ROOT / ".mplconfig"
MPLCONFIG_PATH.mkdir(exist_ok=True)
CACHE_PATH = PROJECT_ROOT / ".cache"
CACHE_PATH.mkdir(exist_ok=True)
os.environ.setdefault("MPLCONFIGDIR", str(MPLCONFIG_PATH))
os.environ.setdefault("XDG_CACHE_HOME", str(CACHE_PATH))
os.environ.setdefault("MPLBACKEND", "Agg")

import matplotlib.pyplot as plt
import numpy as np

from template_model import (
    compute_link_points,
    evaluate_auxiliaries,
    get_default_parameters,
    get_state_size,
    pack_state,
    unpack_state,
)
from template_mpc import template_mpc
from template_simulator import template_simulator

# Import all shared constants from the central constants module.
# This ensures Python analysis and the C++ runtime (which reads runtime_config.json)
# always stay in sync — see the "Unify convergence thresholds" improvement.
from constants import (
    CONVERGENCE_ANGLE_THRESHOLD_RAD,
    CONVERGENCE_CART_POSITION_THRESHOLD_M,
    CONVERGENCE_RATE_THRESHOLD_RAD_S,
    FIG_SIZE_ANIMATION,
    FIG_SIZE_DIAGNOSTIC,
    FIG_SIZE_HEATMAP,
    FIG_SIZE_HORIZON_SWEEP,
    FIG_SIZE_SCORE,
    FIG_SIZE_TIMING,
    FIG_SIZE_TOP10,
    FIG_SIZE_TOP10_GIF,
    GRID_ALPHA,
    PLOT_DPI,
    TRACK_HALF_LENGTH_M,
)

# Re-export from decomposed modules so existing call sites keep working.
from metrics import (
    compute_convergence_metrics,
    compute_final_behavior_metrics,
    compute_timing_metrics,
    compute_trajectory_metrics,
    state_within_balance_thresholds as _state_within_balance_thresholds,
)
from io_csv import load_time_series_csv, save_sweep_summary_csv, save_time_series_csv
from scoring import (
    compute_control_interval_score,
    get_sorted_scored_rows as _get_sorted_scored_rows,
    get_top_rows as get_top_control_interval_rows,
    get_no_scored_rows_message as _get_no_scored_rows_message,
    get_plot_title_suffix as _get_control_interval_plot_title_suffix,
)
from visualization.plots import (
    animate_closed_loop,
    plot_closed_loop_results,
    plot_timing_results,
    save_visual_outputs,
)
from visualization.sweep_plots import (
    plot_top10_metrics_vs_horizon,
    plot_top10_summary,
    save_placeholder_gif,
    save_top_control_interval_gif,
)
from visualization.reports import (
    save_control_interval_sweep_summary_markdown,
    save_sweep_summary_markdown,
)


def _pendulum_folder_name(n_links: int) -> str:
    """Return the canonical folder label for n_links (e.g. '3 Pendulums')."""
    return f"{n_links} Pendulum" if n_links == 1 else f"{n_links} Pendulums"


def _s_to_ms(seconds: float) -> float:
    """Convert seconds to milliseconds."""
    return seconds * 1000.0


def _ms_to_s(milliseconds: float) -> float:
    """Convert milliseconds to seconds."""
    return milliseconds * 0.001


def _load_config_defaults() -> Dict[str, Any]:
    """Load sweep defaults from configs/default.toml (silently ignored if unavailable)."""
    config_path = PROJECT_ROOT / "configs" / "default.toml"
    if tomllib is None or not config_path.exists():
        return {}
    try:
        with config_path.open("rb") as fh:
            return tomllib.load(fh)
    except Exception:
        return {}


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments, using configs/default.toml for sweep defaults."""
    cfg = _load_config_defaults()
    sweep_cfg = cfg.get("sweep", {})

    parser = argparse.ArgumentParser(
        description="Run nonlinear MPC swing-up and stabilization for a cart-pendulum system.",
    )
    parser.add_argument(
        "--links",
        type=int,
        choices=(1, 2, 3, 4, 5, 6, 7),
        default=3,
        help="Number of pendulum links to simulate (default: 3).",
    )
    parser.add_argument(
        "--benchmark-timing",
        action="store_true",
        help="Measure wall-clock MPC solve time instead of plotting and animation.",
    )
    parser.add_argument(
        "--benchmark-steps",
        type=int,
        default=20,
        help="Number of MPC solves to measure in timing benchmark mode (default: 20).",
    )
    parser.add_argument(
        "--benchmark-warmup",
        type=int,
        default=3,
        help="Number of initial solves to exclude from steady-state timing stats (default: 3).",
    )
    parser.add_argument(
        "--postprocess-only",
        action="store_true",
        help="Read an existing CSV trajectory and only generate plots/GIF outputs.",
    )
    parser.add_argument(
        "--csv",
        type=Path,
        default=None,
        help="CSV file to use with --postprocess-only. Defaults to data/<N Pendulum(s)>/time_series.csv.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=None,
        help="Override the output directory used by --postprocess-only, single runs, or sweep modes.",
    )
    parser.add_argument(
        "--prepare-runtime",
        action="store_true",
        help="Generate/update the acados assets and native runtime manifest for the selected link count.",
    )
    parser.add_argument(
        "--horizon-override",
        type=int,
        default=None,
        help="Override the default NMPC horizon for the current run.",
    )
    parser.add_argument(
        "--sweep-horizons",
        action="store_true",
        help="Run a horizon sweep for the selected link count instead of a single closed-loop simulation.",
    )
    parser.add_argument(
        "--sweep-control-intervals",
        action="store_true",
        help="Run a control-interval-by-horizon matrix sweep for the selected link count.",
    )
    parser.add_argument(
        "--analyze-sweep-results",
        action="store_true",
        help="Score and report on an existing control-interval sweep without re-running simulations.",
    )
    parser.add_argument(
        "--update-defaults-from-sweep",
        action="store_true",
        help="Update template_model.py profile defaults (n_horizon, t_step, simulation_steps) with the best sweep result.",
    )
    parser.add_argument(
        "--run-best-from-sweep",
        action="store_true",
        help="Run a single closed-loop simulation using the scored sweep winner for this link count when available.",
    )
    parser.add_argument(
        "--sweep-start",
        type=int,
        default=int(sweep_cfg.get("horizon_start", 5)),
        help="Starting horizon stage count for sweep modes (default from config: %(default)s).",
    )
    parser.add_argument(
        "--sweep-stop",
        type=int,
        default=int(sweep_cfg.get("horizon_stop", 75)),
        help="Final horizon stage count for sweep modes (default from config: %(default)s).",
    )
    parser.add_argument(
        "--sweep-step",
        type=int,
        default=int(sweep_cfg.get("horizon_step", 5)),
        help="Horizon stage increment for sweep modes (default from config: %(default)s).",
    )
    parser.add_argument(
        "--control-interval-start-ms",
        type=int,
        default=int(sweep_cfg.get("interval_start_ms", 10)),
        help="Starting control interval in milliseconds for --sweep-control-intervals (default from config: %(default)s).",
    )
    parser.add_argument(
        "--control-interval-stop-ms",
        type=int,
        default=int(sweep_cfg.get("interval_stop_ms", 100)),
        help="Final control interval in milliseconds for --sweep-control-intervals (default from config: %(default)s).",
    )
    parser.add_argument(
        "--control-interval-step-ms",
        type=int,
        default=int(sweep_cfg.get("interval_step_ms", 10)),
        help="Control interval increment in milliseconds for --sweep-control-intervals (default from config: %(default)s).",
    )
    parser.add_argument(
        "--progress-total",
        type=int,
        default=None,
        help="Override the displayed total number of sweep runs.",
    )
    parser.add_argument(
        "--progress-offset",
        type=int,
        default=0,
        help="Zero-based offset added to the displayed sweep run index.",
    )
    parser.add_argument(
        "--parallel-sweep",
        type=int,
        default=1,
        metavar="N",
        help="Number of worker processes for --sweep-control-intervals (default: 1 = serial).",
    )

    return parser.parse_args()


def summarize_final_behavior(states: np.ndarray, params: Dict[str, Any]) -> None:
    """Print a compact summary over the final second of the simulation."""
    metrics = compute_final_behavior_metrics(states, params)

    print("\nClosed-loop summary over the final second:")
    print(f"  max wrapped |theta_i| = {metrics['max_wrapped_angle_rad']:8.4f} rad")
    print(f"  max |dtheta_i|    = {metrics['max_angular_rate_rad_s']:8.4f} rad/s")
    print(f"  max |cart pos|    = {metrics['max_cart_position_m']:8.4f} m")


def get_output_directory(params: Dict[str, Any]) -> Path:
    """Return the output directory for the selected pendulum count."""
    n_links = int(params["n_links"])
    output_directory = PROJECT_ROOT / "data" / _pendulum_folder_name(n_links)
    output_directory.mkdir(parents=True, exist_ok=True)
    return output_directory


def build_initial_state(params: Dict[str, Any]) -> np.ndarray:
    """Build a slightly asymmetric hanging initial condition."""
    return pack_state(
        pos=0.0,
        theta=params["initial_theta"],
        dpos=0.0,
        dtheta=np.zeros(int(params["n_links"]), dtype=float),
    )


def build_runtime_parameters(
    n_links: int,
    horizon_override: int = None,
    control_interval_override_s: float = None,
    code_export_directory_override: str = None,
) -> Dict[str, Any]:
    """Build runtime parameters with optional horizon and control-interval overrides."""
    params = get_default_parameters(n_links)
    if horizon_override is not None:
        params["n_horizon"] = int(horizon_override)
    if control_interval_override_s is not None:
        params["t_step"] = float(control_interval_override_s)
    if code_export_directory_override is not None:
        params["code_export_directory"] = str(code_export_directory_override)
    return params


def initialize_closed_loop(
    n_links: int,
    horizon_override: int = None,
    control_interval_override_s: float = None,
    code_export_directory_override: str = None,
    verbose: bool = True,
) -> Tuple[Dict[str, Any], Any, Any, Any, Any, np.ndarray]:
    """Instantiate the controller, simulator, and initial state."""
    params = build_runtime_parameters(
        n_links,
        horizon_override=horizon_override,
        control_interval_override_s=control_interval_override_s,
        code_export_directory_override=code_export_directory_override,
    )
    mpc = template_mpc(params, verbose=verbose)
    simulator = template_simulator(params)

    x0 = build_initial_state(params)
    simulator.set_initial_state(x0)
    return params, None, mpc, simulator, None, x0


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


def _timed_make_step(mpc: Any, x_current: np.ndarray) -> Tuple[np.ndarray, float]:
    """Solve one acados MPC step and return the command plus wall-clock solve time."""
    x_vector = np.asarray(x_current, dtype=float).reshape(-1)
    zero_input = np.zeros(1, dtype=float)

    def _reset_full_guess(input_guess: np.ndarray) -> None:
        for stage in range(mpc.N + 1):
            mpc.set(stage, "x", x_vector)
            if stage < mpc.N:
                mpc.set(stage, "u", np.asarray(input_guess, dtype=float).reshape(-1))

    if not getattr(mpc, "_initialized_guess", False):
        _reset_full_guess(zero_input)
        mpc._initialized_guess = True

    if getattr(mpc, "_reset_state_guess_each_step", False):
        for stage in range(mpc.N + 1):
            mpc.set(stage, "x", x_vector)

    mpc.set(0, "lbx", x_vector)
    mpc.set(0, "ubx", x_vector)
    suppress_output = bool(getattr(mpc, "_suppress_solver_output", False))
    tic = time.perf_counter()
    with _suppress_native_solver_output(suppress_output):
        status = int(mpc.solve())
    solve_time = time.perf_counter() - tic
    u_current = np.asarray(mpc.get(0, "u"), dtype=float).reshape(1, 1)

    if (status not in (0, 2) or not np.all(np.isfinite(u_current))) and getattr(
        mpc, "_reset_full_guess_on_failure", False
    ):
        retry_guess = getattr(mpc, "_last_successful_u", zero_input)
        _reset_full_guess(retry_guess)
        mpc.set(0, "lbx", x_vector)
        mpc.set(0, "ubx", x_vector)
        tic = time.perf_counter()
        with _suppress_native_solver_output(suppress_output):
            status = int(mpc.solve())
        solve_time += time.perf_counter() - tic
        u_current = np.asarray(mpc.get(0, "u"), dtype=float).reshape(1, 1)

    if not np.all(np.isfinite(u_current)):
        raise RuntimeError(f"acados returned non-finite control with status {status}.")
    if status not in (0, 2):
        raise RuntimeError(f"acados solver failed to find a solution (status {status}).")

    mpc._last_successful_u = np.asarray(u_current, dtype=float).reshape(-1)

    # Shift the solution forward to warm-start the next receding-horizon solve.
    for stage in range(mpc.N - 1):
        mpc.set(stage, "x", np.asarray(mpc.get(stage + 1, "x"), dtype=float).reshape(-1))
        mpc.set(stage, "u", np.asarray(mpc.get(stage + 1, "u"), dtype=float).reshape(-1))
    mpc.set(mpc.N - 1, "u", np.asarray(mpc.get(mpc.N - 1, "u"), dtype=float).reshape(-1))
    mpc.set(mpc.N, "x", np.asarray(mpc.get(mpc.N, "x"), dtype=float).reshape(-1))

    return u_current, solve_time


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
    return np.arctan2(np.sin(theta), np.cos(theta))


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
    params: Dict[str, Any],
) -> None:
    """Print one line of live solver and state information."""
    pos, theta, dpos, _ = unpack_state(state, params=params)
    print(
        f"step {step:03d} | "
        f"sim={sim_time:6.2f}s | "
        f"wall={wall_elapsed:7.2f}s | "
        f"solve={_s_to_ms(solve_time):8.2f}ms | "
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
    params: Dict[str, Any],
) -> Dict[str, Any]:
    """Build one CSV row of state, timing, and auxiliary information."""
    pos, theta, dpos, dtheta = unpack_state(state, params=params)
    wrapped_theta = _wrapped_angles(theta)
    deadline = float(params["t_step"])

    row: Dict[str, Any] = {
        "step": step,
        "sim_time_s": sim_time,
        "wall_elapsed_s": wall_elapsed,
        "solve_time_s": solve_time,
        "solve_time_ms": _s_to_ms(solve_time),
        "deadline_s": deadline,
        "deadline_missed": int(solve_time > deadline),
        "force_N": force,
        "pos_m": pos,
        "dpos_m_s": dpos,
        "kinetic_energy_J": aux["kinetic_energy"],
        "potential_energy_J": aux["potential_energy"],
        "total_energy_J": aux["total_energy"],
        "energy_error_J": aux["energy_error"],
        "upright_angle_cost": aux["upright_angle_cost"],
        "angular_velocity_cost": aux["angular_velocity_cost"],
        "cart_position_cost": aux["cart_position_cost"],
        "cart_velocity_cost": aux["cart_velocity_cost"],
    }

    for idx in range(int(params["n_links"])):
        row[f"theta_{idx + 1}_rad"] = theta[idx]
        row[f"theta_{idx + 1}_wrapped_rad"] = wrapped_theta[idx]
        row[f"dtheta_{idx + 1}_rad_s"] = dtheta[idx]

    return row


def postprocess_saved_csv(
    n_links: int,
    csv_path: Path = None,
    output_directory: Path = None,
    print_summary: bool = True,
    save_animation: bool = True,
) -> None:
    """Generate plots and animation from a previously saved trajectory CSV."""
    params = get_default_parameters(n_links)
    output_dir = output_directory if output_directory is not None else get_output_directory(params)
    output_dir.mkdir(parents=True, exist_ok=True)
    resolved_csv = csv_path if csv_path is not None else output_dir / "time_series.csv"
    if not resolved_csv.exists():
        raise FileNotFoundError(f"CSV file not found: {resolved_csv}")

    states, inputs, time_grid, solve_times, _, aux_history = load_time_series_csv(resolved_csv, params)
    if print_summary:
        summarize_final_behavior(states, params)
        if solve_times.size > 0:
            print()
            _print_timing_summary(solve_times, float(params["t_step"]), "All solves")

    save_visual_outputs(states, inputs, time_grid, solve_times, aux_history, output_dir, params, save_animation=save_animation)


def prepare_runtime_assets(n_links: int) -> None:
    """Generate/update acados code and the native runtime manifest for one link count."""
    params = get_default_parameters(n_links)
    template_mpc(params)
    runtime_config_path = PROJECT_ROOT / params["code_export_directory"] / "runtime_config.json"
    print(f"Prepared runtime assets for {params['system_label']}")
    print(f"Runtime config written to {runtime_config_path}")


def benchmark_solver_timing(n_links: int, benchmark_steps: int, benchmark_warmup: int) -> None:
    """Measure wall-clock MPC solve time over a closed-loop rollout."""
    params, _, mpc, simulator, _, x_current = initialize_closed_loop(n_links)
    deadline = float(params["t_step"])
    benchmark_steps = max(1, int(benchmark_steps))
    benchmark_warmup = max(0, int(benchmark_warmup))

    print(f"Timing benchmark for {params['system_label']}")
    print(f"Control interval target: {_s_to_ms(deadline):.1f} ms")
    print(f"Measured MPC solves: {benchmark_steps}")
    print(f"Warmup solves excluded from steady-state stats: {benchmark_warmup}")

    solve_times: List[float] = []
    for step in range(benchmark_steps):
        u_current, solve_time = _timed_make_step(mpc, x_current)
        solve_times.append(solve_time)

        x_current = np.asarray(simulator.make_step(u_current), dtype=float).reshape(-1, 1)
        if not np.all(np.isfinite(x_current)):
            raise RuntimeError(f"Non-finite state encountered during timing benchmark at step {step}.")

    solve_times_array = np.asarray(solve_times, dtype=float)
    print(f"\nCold-start solve time: {_s_to_ms(solve_times_array[0]):.3f} ms")
    _print_timing_summary(solve_times_array, deadline, "All solves")

    steady_state_times = solve_times_array[benchmark_warmup:]
    if steady_state_times.size > 0:
        print()
        _print_timing_summary(steady_state_times, deadline, "Steady-state solves")
    else:
        print("\nSteady-state solves: no samples left after warmup exclusion.")


def execute_closed_loop(
    params: Dict[str, Any],
    output_directory: Path,
    save_visuals: bool = True,
    save_animation: bool = True,
    print_steps: bool = True,
    print_summary: bool = True,
    quiet: bool = False,
) -> Dict[str, Any]:
    """Run one closed-loop simulation and return arrays plus summary metrics."""
    _, _, mpc, simulator, _, x0 = initialize_closed_loop(
        int(params["n_links"]),
        horizon_override=int(params["n_horizon"]),
        control_interval_override_s=float(params["t_step"]),
        code_export_directory_override=str(params["code_export_directory"]),
        verbose=not quiet,
    )

    states_log: List[np.ndarray] = [x0.reshape(-1).copy()]
    aux_log: List[Dict[str, float]] = [evaluate_auxiliaries(x0, 0.0, params)]
    inputs_log: List[float] = []

    if print_summary:
        print(f"Running {params['system_label']}...")
        print("Solving the first open-loop NMPC step from the hanging initial condition...")
        print(f"Saving outputs under: {output_directory}")
    mpc._suppress_solver_output = not print_steps

    wall_clock_start = time.perf_counter()
    solve_times: List[float] = []
    trajectory_rows: List[Dict[str, Any]] = [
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
    max_steps = int(params["simulation_steps"])
    hold_steps_required = max(1, int(round(float(params["balance_hold_time_s"]) / float(params["t_step"]))))
    balanced_steps = 0
    terminated_on_balance_hold = False

    for step in range(max_steps):
        u_current, solve_time = _timed_make_step(mpc, x_current)
        solve_times.append(solve_time)

        applied_force = float(u_current[0, 0])
        wall_elapsed_before_sim = time.perf_counter() - wall_clock_start
        sim_time = step * float(params["t_step"])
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

        x_current = np.asarray(simulator.make_step(u_current), dtype=float).reshape(-1, 1)

        states_log.append(x_current.reshape(-1).copy())
        inputs_log.append(applied_force)
        current_aux = evaluate_auxiliaries(x_current, applied_force, params)
        aux_log.append(current_aux)
        trajectory_rows.append(
            _build_log_row(
                step=step + 1,
                sim_time=(step + 1) * float(params["t_step"]),
                wall_elapsed=time.perf_counter() - wall_clock_start,
                solve_time=solve_time,
                force=applied_force,
                state=x_current,
                aux=current_aux,
                params=params,
            )
        )

        if _state_within_balance_thresholds(x_current, params):
            balanced_steps += 1
        else:
            balanced_steps = 0

        if balanced_steps >= hold_steps_required:
            terminated_on_balance_hold = True
            break

    states = np.asarray(states_log, dtype=float)
    inputs = np.asarray(inputs_log, dtype=float)
    solve_times_array = np.asarray(solve_times, dtype=float)
    time_grid = np.arange(states.shape[0], dtype=float) * float(params["t_step"])
    aux_history = {
        key: np.asarray([entry[key] for entry in aux_log], dtype=float)
        for key in aux_log[0].keys()
    }
    final_metrics = compute_final_behavior_metrics(states, params)
    trajectory_metrics = compute_trajectory_metrics(states)
    convergence_metrics = compute_convergence_metrics(states, params)
    timing_metrics = compute_timing_metrics(solve_times_array, float(params["t_step"]))

    output_directory.mkdir(parents=True, exist_ok=True)
    csv_path = save_time_series_csv(trajectory_rows, output_directory)
    if print_summary:
        summarize_final_behavior(states, params)
        print()
        _print_timing_summary(solve_times_array, float(params["t_step"]), "All solves")
        print(f"Saved CSV data to {csv_path}")
    if save_visuals:
        save_visual_outputs(
            states,
            inputs,
            time_grid,
            solve_times_array,
            aux_history,
            output_directory,
            params,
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
        "terminated_on_balance_hold": terminated_on_balance_hold,
        "hold_steps_required": hold_steps_required,
    }


def get_sweep_output_directory(n_links: int, output_directory: Path = None) -> Path:
    """Return the root directory for horizon sweep artifacts."""
    if output_directory is not None:
        root = output_directory
    else:
        root = PROJECT_ROOT / "data" / "tests" / _pendulum_folder_name(n_links)
    root.mkdir(parents=True, exist_ok=True)
    return root


def get_control_interval_sweep_output_directory(n_links: int, output_directory: Path = None) -> Path:
    """Return the root directory for control-interval sweep artifacts."""
    if output_directory is not None:
        root = output_directory
    else:
        root = get_sweep_output_directory(n_links)
    root.mkdir(parents=True, exist_ok=True)
    return root


def format_control_interval_directory_name(control_interval_ms: int) -> str:
    """Format one control-interval directory name."""
    return f"{int(control_interval_ms):03d}ms"


def _run_sweep_job(
    n_links: int,
    control_interval_ms: int,
    horizon: int,
    sweep_root: Path,
) -> Dict[str, Any]:
    """Run one fully independent sweep job.

    Each call builds a fresh solver and simulator — no state reuse between
    runs.  The solver cache in ``template_mpc`` avoids recompilation when
    the (ci, h, links) triple has already been compiled.

    Must be a top-level function so that ProcessPoolExecutor can serialize it
    on platforms that use the spawn multiprocessing start method (macOS/Python 3.9+).
    """
    params = build_runtime_parameters(
        n_links,
        horizon_override=horizon,
        control_interval_override_s=_ms_to_s(float(control_interval_ms)),
        code_export_directory_override=(
            f"c_generated_code/pendulum_{n_links}link_ocp_ci{control_interval_ms:03d}ms_h{horizon:03d}"
        ),
    )

    interval_root = sweep_root / format_control_interval_directory_name(control_interval_ms)
    run_output_dir = interval_root / f"horizon_{horizon:03d}"
    horizon_time_s = float(params["t_step"]) * int(params["n_horizon"])

    try:
        result = execute_closed_loop(
            params=params,
            output_directory=run_output_dir,
            save_visuals=False,
            save_animation=False,
            print_steps=False,
            print_summary=False,
            quiet=True,
        )
        row = {
            "control_interval_ms": control_interval_ms,
            "control_interval_s": float(params["t_step"]),
            "horizon": horizon,
            "horizon_time_s": horizon_time_s,
            "score": float("nan"),
            "status": "success",
            "csv_path": str(result["csv_path"]),
            "converged": result["convergence_metrics"]["converged"],
            "convergence_time_s": result["convergence_metrics"]["convergence_time_s"],
            "max_wrapped_angle_rad": result["final_metrics"]["max_wrapped_angle_rad"],
            "max_angular_rate_rad_s": result["final_metrics"]["max_angular_rate_rad_s"],
            "max_cart_position_m": result["final_metrics"]["max_cart_position_m"],
            "max_cart_excursion_m": result["trajectory_metrics"]["max_cart_excursion_m"],
            "avg_solve_ms": result["timing_metrics"]["avg_ms"],
            "median_solve_ms": result["timing_metrics"]["median_ms"],
            "p95_solve_ms": result["timing_metrics"]["p95_ms"],
            "p99_solve_ms": result["timing_metrics"]["p99_ms"],
            "max_solve_ms": result["timing_metrics"]["max_ms"],
            "deadline_ms": result["timing_metrics"]["deadline_ms"],
            "missed_deadlines": result["timing_metrics"]["missed_deadlines"],
            "real_time_safe": int(result["timing_metrics"]["real_time_safe"]),
            "error_message": "",
        }
    except Exception as exc:
        row = _make_failed_row(control_interval_ms, params, horizon, horizon_time_s, exc)

    return row





def _make_failed_row(
    control_interval_ms: int,
    params: Dict[str, Any],
    horizon: int,
    horizon_time_s: float,
    exc: Exception,
) -> Dict[str, Any]:
    """Build a standard failure row for a sweep job."""
    return {
        "control_interval_ms": control_interval_ms,
        "control_interval_s": float(params["t_step"]),
        "horizon": horizon,
        "horizon_time_s": horizon_time_s,
        "score": float("nan"),
        "status": "failed",
        "csv_path": "",
        "converged": 0,
        "convergence_time_s": float("nan"),
        "max_wrapped_angle_rad": float("nan"),
        "max_angular_rate_rad_s": float("nan"),
        "max_cart_position_m": float("nan"),
        "max_cart_excursion_m": float("nan"),
        "avg_solve_ms": float("nan"),
        "median_solve_ms": float("nan"),
        "p95_solve_ms": float("nan"),
        "p99_solve_ms": float("nan"),
        "max_solve_ms": float("nan"),
        "deadline_ms": _s_to_ms(float(params["t_step"])),
        "missed_deadlines": -1,
        "real_time_safe": 0,
        "error_message": str(exc),
    }



def sweep_control_intervals(
    n_links: int,
    horizon_start: int,
    horizon_stop: int,
    horizon_step: int,
    interval_start_ms: int,
    interval_stop_ms: int,
    interval_step_ms: int,
    output_directory: Path = None,
    progress_total: int = None,
    progress_offset: int = 0,
    parallel_workers: int = 1,
) -> None:
    """Run a matrix sweep over control intervals and horizons.

    Every (ci, h) pair is a fully independent job with its own fresh solver
    and simulator.  The solver cache in ``template_mpc`` avoids recompilation
    when the same (ci, h, links) triple has already been built.
    """
    if horizon_step <= 0:
        raise ValueError("--sweep-step must be positive.")
    if horizon_stop < horizon_start:
        raise ValueError("--sweep-stop must be greater than or equal to --sweep-start.")
    if interval_step_ms <= 0:
        raise ValueError("--control-interval-step-ms must be positive.")
    if interval_stop_ms < interval_start_ms:
        raise ValueError("--control-interval-stop-ms must be greater than or equal to --control-interval-start-ms.")

    sweep_root = get_control_interval_sweep_output_directory(n_links, output_directory=output_directory)
    horizons = list(range(int(horizon_start), int(horizon_stop) + 1, int(horizon_step)))
    control_intervals_ms = list(range(int(interval_start_ms), int(interval_stop_ms) + 1, int(interval_step_ms)))
    local_total = len(control_intervals_ms) * len(horizons)
    displayed_total = int(progress_total) if progress_total is not None else local_total
    progress_offset = int(progress_offset)
    summary_rows: List[Dict[str, Any]] = []

    print(f"Control-interval sweep for {n_links} link(s)")
    print(f"Control intervals [ms]: {control_intervals_ms}")
    print(f"Horizons: {horizons}")
    print(f"Total simulation runs: {local_total}")
    print(f"Saving sweep outputs under: {sweep_root}")

    jobs = [
        (ci_ms, h)
        for ci_ms in control_intervals_ms
        for h in horizons
    ]

    workers = max(1, int(parallel_workers))
    if workers > 1:
        print(f"Running sweep in parallel with {workers} worker processes.")
    completed = 0

    if workers == 1:
        for job_index, (control_interval_ms, horizon) in enumerate(jobs):
            displayed_index = progress_offset + job_index + 1
            row = _run_sweep_job(n_links, control_interval_ms, horizon, sweep_root)
            status = "FAILED" if row["status"] == "failed" else "OK"
            print(f"[{displayed_index}/{displayed_total}] links={n_links} ci={control_interval_ms}ms h={horizon} {status}")
            summary_rows.append(row)
    else:
        futures_to_job: Dict[Any, tuple] = {}
        with concurrent.futures.ProcessPoolExecutor(max_workers=workers) as executor:
            for ci_ms, h in jobs:
                future = executor.submit(
                    _run_sweep_job, n_links, ci_ms, h, sweep_root,
                )
                futures_to_job[future] = (ci_ms, h)
            for future in concurrent.futures.as_completed(futures_to_job):
                completed += 1
                ci_ms, h = futures_to_job[future]
                try:
                    row = future.result()
                except Exception as exc:
                    row = {
                        "control_interval_ms": ci_ms,
                        "horizon": h,
                        "status": "failed",
                        "error_message": str(exc),
                    }
                status = "FAILED" if row["status"] == "failed" else "OK"
                print(f"[{completed}/{displayed_total}] ci={ci_ms}ms h={h} {status}")
                summary_rows.append(row)

    summary_csv = save_sweep_summary_csv(summary_rows, sweep_root, filename="control_interval_sweep_summary.csv")
    print(f"\nSaved control-interval sweep summary to {summary_csv}")
    print("Run 'make results<N>' to score and generate top-10 outputs.")


def analyze_control_interval_sweep(
    n_links: int,
    output_directory: Path = None,
) -> None:
    """Score an existing control-interval sweep and generate top-10 outputs.

    Reads control_interval_sweep_summary.csv written by sweep_control_intervals(),
    applies strict scoring with an automatic relaxed fallback if needed, then saves
    the updated CSV plus all reporting outputs (markdown, heatmaps, top-10 overlay,
    top-10 GIF).
    """
    sweep_root = get_control_interval_sweep_output_directory(n_links, output_directory=output_directory)
    summary_csv = sweep_root / "control_interval_sweep_summary.csv"
    if not summary_csv.exists():
        raise FileNotFoundError(
            f"No sweep summary found at {summary_csv}. Run 'make test{n_links}' first."
        )

    rows: List[Dict[str, Any]] = []
    with summary_csv.open(newline="") as csv_file:
        for raw in csv.DictReader(csv_file):
            row: Dict[str, Any] = dict(raw)
            row["score"] = float("nan")
            rows.append(row)

    scoring_metadata = compute_control_interval_score(rows)

    updated_csv = save_sweep_summary_csv(rows, sweep_root, filename="control_interval_sweep_summary.csv")
    summary_md = save_control_interval_sweep_summary_markdown(rows, sweep_root, n_links, scoring_metadata)
    top10_metrics = plot_top10_metrics_vs_horizon(rows, sweep_root, n_links, scoring_metadata)
    top10_summary = plot_top10_summary(rows, sweep_root, n_links, scoring_metadata)
    top10_gif = save_top_control_interval_gif(rows, sweep_root, n_links, scoring_metadata)
    print(f"Saved scored summary to {updated_csv}")
    print(f"Saved sweep report to {summary_md}")
    print(f"Saved top-10 metrics to {top10_metrics}")
    print(f"Saved top-10 summary to {top10_summary}")
    print(f"Saved top-10 animation to {top10_gif}")


def update_defaults_from_sweep(
    n_links: int,
    output_directory: Path = None,
) -> None:
    """Update template_model.py profile defaults with the best sweep result.

    Reads the sweep summary CSV, scores it, finds the rank-1 row, and patches
    n_horizon, t_step, and simulation_steps in _get_profile_overrides().
    Then regenerates the C++ runtime config via prepare_runtime_assets().
    """
    sweep_root = get_control_interval_sweep_output_directory(n_links, output_directory=output_directory)
    summary_csv = sweep_root / "control_interval_sweep_summary.csv"
    if not summary_csv.exists():
        raise FileNotFoundError(
            f"No sweep summary found at {summary_csv}. Run 'make test{n_links}' first."
        )

    rows: List[Dict[str, Any]] = []
    with summary_csv.open(newline="") as csv_file:
        for raw in csv.DictReader(csv_file):
            row: Dict[str, Any] = dict(raw)
            row["score"] = float("nan")
            rows.append(row)

    scoring_metadata = compute_control_interval_score(rows)
    best = scoring_metadata.get("recommended_row")
    if best is None:
        print("No scorable rows found in the sweep results — cannot update defaults.")
        return

    new_horizon = int(best["horizon"])
    new_t_step = float(best["control_interval_s"])

    # Read current values from the profile to compute simulation_steps adjustment.
    old_params = get_default_parameters(n_links)
    old_horizon = int(old_params["n_horizon"])
    old_t_step = float(old_params["t_step"])
    old_sim_steps = int(old_params.get("simulation_steps", 300))
    old_duration = old_sim_steps * old_t_step
    new_sim_steps = max(1, round(old_duration / new_t_step))

    if new_horizon == old_horizon and new_t_step == old_t_step:
        print(f"Best sweep result matches current defaults (n_horizon={old_horizon}, t_step={old_t_step}) — nothing to update.")
        return

    # Patch template_model.py source code within the specific link-count block.
    model_path = PROJECT_ROOT / "template_model.py"
    source = model_path.read_text()

    # Find the block for this link count: "N: {" ... "}," at the profile-dict level.
    # We anchor on "N: {" and replace only within that block to avoid touching other profiles.
    block_pattern = re.compile(
        rf"(\b{n_links}:\s*\{{)(.*?)(\}},)",
        re.DOTALL,
    )
    match = block_pattern.search(source)
    if not match:
        raise RuntimeError(f"Could not locate profile block for {n_links} links in {model_path}")

    block = match.group(2)
    updated_block = re.sub(r'("n_horizon":\s*)\d+', rf'\g<1>{new_horizon}', block)
    updated_block = re.sub(r'("t_step":\s*)[\d.]+', rf'\g<1>{new_t_step:.2f}', updated_block)
    updated_block = re.sub(r'("simulation_steps":\s*)\d+', rf'\g<1>{new_sim_steps}', updated_block)

    updated_source = source[:match.start(2)] + updated_block + source[match.end(2):]
    model_path.write_text(updated_source)

    print(f"Updated {n_links}-link profile in template_model.py:")
    print(f"  n_horizon:       {old_horizon} -> {new_horizon}")
    print(f"  t_step:          {old_t_step} -> {new_t_step:.2f}")
    print(f"  simulation_steps: {old_sim_steps} -> {new_sim_steps}  (preserving ~{old_duration:.1f}s duration)")

    # Regenerate C++ runtime config.
    prepare_runtime_assets(n_links)


def get_best_sweep_parameters(
    n_links: int,
    sweep_output_directory: Path = None,
) -> Tuple[Dict[str, Any], Dict[str, Any] | None]:
    """Return runtime parameters for the scored sweep winner, or defaults if unavailable."""
    sweep_root = get_control_interval_sweep_output_directory(n_links, output_directory=sweep_output_directory)
    summary_csv = sweep_root / "control_interval_sweep_summary.csv"
    if not summary_csv.exists():
        return build_runtime_parameters(n_links), None

    rows: List[Dict[str, Any]] = []
    with summary_csv.open(newline="") as csv_file:
        for raw in csv.DictReader(csv_file):
            row: Dict[str, Any] = dict(raw)
            row["score"] = float("nan")
            rows.append(row)

    scoring_metadata = compute_control_interval_score(rows)
    best = scoring_metadata.get("recommended_row")
    if best is None:
        return build_runtime_parameters(n_links), None

    params = build_runtime_parameters(
        n_links,
        horizon_override=int(best["horizon"]),
        control_interval_override_s=float(best["control_interval_s"]),
    )
    return params, best


def run_best_from_sweep(n_links: int, output_directory: Path = None) -> None:
    """Run one closed-loop simulation using the scored sweep winner when available."""
    params, best = get_best_sweep_parameters(n_links)
    if best is not None:
        print(
            "Using scored sweep winner: "
            f"CI={int(best['control_interval_ms'])} ms, "
            f"H={int(best['horizon'])}, "
            f"score={float(best['score']):.3f}"
        )
    else:
        print("No scored sweep winner found; using current default profile.")

    resolved_output_directory = output_directory if output_directory is not None else get_output_directory(params)
    execute_closed_loop(
        params=params,
        output_directory=resolved_output_directory,
        save_visuals=True,
        print_steps=True,
        print_summary=True,
    )


def sweep_horizons(
    n_links: int,
    start: int,
    stop: int,
    step: int,
    output_directory: Path = None,
) -> None:
    """Run a closed-loop sweep over several horizon lengths."""
    if step <= 0:
        raise ValueError("--sweep-step must be positive.")
    if stop < start:
        raise ValueError("--sweep-stop must be greater than or equal to --sweep-start.")

    sweep_root = get_sweep_output_directory(n_links, output_directory=output_directory)
    horizons = list(range(int(start), int(stop) + 1, int(step)))
    summary_rows: List[Dict[str, Any]] = []

    print(f"Horizon sweep for {n_links} link(s): {horizons}")
    print(f"Saving sweep outputs under: {sweep_root}")

    for horizon in horizons:
        params = build_runtime_parameters(n_links, horizon_override=horizon)
        run_output_dir = sweep_root / f"horizon_{horizon:03d}"
        print(f"\n=== Horizon {horizon} ===")
        try:
            result = execute_closed_loop(
                params=params,
                output_directory=run_output_dir,
                save_visuals=False,
                print_steps=False,
                print_summary=True,
            )
            summary_rows.append(
                {
                    "horizon": horizon,
                    "status": "success",
                    "csv_path": str(result["csv_path"]),
                    "converged": result["convergence_metrics"]["converged"],
                    "convergence_time_s": result["convergence_metrics"]["convergence_time_s"],
                    "max_wrapped_angle_rad": result["final_metrics"]["max_wrapped_angle_rad"],
                    "max_angular_rate_rad_s": result["final_metrics"]["max_angular_rate_rad_s"],
                    "max_cart_position_m": result["final_metrics"]["max_cart_position_m"],
                    "max_cart_excursion_m": result["trajectory_metrics"]["max_cart_excursion_m"],
                    "avg_solve_ms": result["timing_metrics"]["avg_ms"],
                    "median_solve_ms": result["timing_metrics"]["median_ms"],
                    "p95_solve_ms": result["timing_metrics"]["p95_ms"],
                    "p99_solve_ms": result["timing_metrics"]["p99_ms"],
                    "max_solve_ms": result["timing_metrics"]["max_ms"],
                    "deadline_ms": result["timing_metrics"]["deadline_ms"],
                    "missed_deadlines": result["timing_metrics"]["missed_deadlines"],
                    "real_time_safe": int(result["timing_metrics"]["real_time_safe"]),
                    "error_message": "",
                }
            )
        except Exception as exc:
            print(f"Horizon {horizon} failed: {exc}")
            deadline_ms = _s_to_ms(float(build_runtime_parameters(n_links, horizon_override=horizon)["t_step"]))
            summary_rows.append(
                {
                    "horizon": horizon,
                    "status": "failed",
                    "csv_path": "",
                    "converged": 0,
                    "convergence_time_s": float("nan"),
                    "max_wrapped_angle_rad": float("nan"),
                    "max_angular_rate_rad_s": float("nan"),
                    "max_cart_position_m": float("nan"),
                    "max_cart_excursion_m": float("nan"),
                    "avg_solve_ms": float("nan"),
                    "median_solve_ms": float("nan"),
                    "p95_solve_ms": float("nan"),
                    "p99_solve_ms": float("nan"),
                    "max_solve_ms": float("nan"),
                    "deadline_ms": deadline_ms,
                    "missed_deadlines": -1,
                    "real_time_safe": 0,
                    "error_message": str(exc),
                }
            )

    summary_csv = save_sweep_summary_csv(summary_rows, sweep_root)
    summary_md = save_sweep_summary_markdown(summary_rows, sweep_root, n_links)
    comparison_plot = plot_horizon_sweep_results(summary_rows, sweep_root, n_links)
    print(f"\nSaved horizon sweep summary to {summary_csv}")
    print(f"Saved horizon sweep report to {summary_md}")
    print(f"Saved horizon sweep comparison plot to {comparison_plot}")

    successful_rows = [row for row in summary_rows if row["status"] == "success" and row["csv_path"]]
    if successful_rows:
        print("\nGenerating plots and GIFs for successful horizons...")
        for row in successful_rows:
            horizon = int(row["horizon"])
            csv_path = Path(str(row["csv_path"]))
            run_output_dir = csv_path.parent
            print(f"Rendering horizon {horizon} artifacts in {run_output_dir}")
            postprocess_saved_csv(
                n_links,
                csv_path=csv_path,
                output_directory=run_output_dir,
                print_summary=False,
            )


def run_closed_loop(n_links: int = 3, horizon_override: int = None, output_directory: Path = None) -> None:
    """Instantiate the project components and execute the closed-loop simulation."""
    params = build_runtime_parameters(n_links, horizon_override=horizon_override)
    resolved_output_directory = output_directory if output_directory is not None else get_output_directory(params)
    execute_closed_loop(
        params=params,
        output_directory=resolved_output_directory,
        save_visuals=True,
        print_steps=True,
        print_summary=True,
    )


if __name__ == "__main__":
    arguments = parse_args()
    if arguments.prepare_runtime:
        prepare_runtime_assets(arguments.links)
    elif arguments.run_best_from_sweep:
        run_best_from_sweep(arguments.links, output_directory=arguments.output_dir)
    elif arguments.postprocess_only:
        postprocess_saved_csv(arguments.links, csv_path=arguments.csv, output_directory=arguments.output_dir)
    elif arguments.update_defaults_from_sweep:
        update_defaults_from_sweep(
            n_links=arguments.links,
            output_directory=arguments.output_dir,
        )
    elif arguments.analyze_sweep_results:
        analyze_control_interval_sweep(
            n_links=arguments.links,
            output_directory=arguments.output_dir,
        )
    elif arguments.sweep_control_intervals:
        sweep_control_intervals(
            n_links=arguments.links,
            horizon_start=arguments.sweep_start,
            horizon_stop=arguments.sweep_stop,
            horizon_step=arguments.sweep_step,
            interval_start_ms=arguments.control_interval_start_ms,
            interval_stop_ms=arguments.control_interval_stop_ms,
            interval_step_ms=arguments.control_interval_step_ms,
            output_directory=arguments.output_dir,
            progress_total=arguments.progress_total,
            progress_offset=arguments.progress_offset,
            parallel_workers=arguments.parallel_sweep,
        )
    elif arguments.sweep_horizons:
        sweep_horizons(
            n_links=arguments.links,
            start=arguments.sweep_start,
            stop=arguments.sweep_stop,
            step=arguments.sweep_step,
            output_directory=arguments.output_dir,
        )
    elif arguments.benchmark_timing:
        benchmark_solver_timing(
            n_links=arguments.links,
            benchmark_steps=arguments.benchmark_steps,
            benchmark_warmup=arguments.benchmark_warmup,
        )
    else:
        run_closed_loop(
            arguments.links,
            horizon_override=arguments.horizon_override,
            output_directory=arguments.output_dir,
        )
