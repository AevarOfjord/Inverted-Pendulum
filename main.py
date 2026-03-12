from __future__ import annotations

import argparse
import csv
import ctypes
import os
import time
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
from matplotlib import animation
from matplotlib.patches import Circle, Rectangle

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

CONVERGENCE_ANGLE_THRESHOLD_RAD = 0.05
CONVERGENCE_RATE_THRESHOLD_RAD_S = 0.25
CONVERGENCE_CART_POSITION_THRESHOLD_M = 0.10


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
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
        help="Override the output directory used by --postprocess-only, single runs, or horizon sweeps.",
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
        "--sweep-start",
        type=int,
        default=5,
        help="Starting horizon for --sweep-horizons (default: 5).",
    )
    parser.add_argument(
        "--sweep-stop",
        type=int,
        default=75,
        help="Final horizon for --sweep-horizons (default: 75).",
    )
    parser.add_argument(
        "--sweep-step",
        type=int,
        default=5,
        help="Increment for --sweep-horizons (default: 5).",
    )
    return parser.parse_args()


def plot_closed_loop_results(
    time_grid: np.ndarray,
    states: np.ndarray,
    inputs: np.ndarray,
    aux_history: Dict[str, np.ndarray],
    params: Dict[str, Any],
) -> Tuple[plt.Figure, np.ndarray]:
    """Create the requested diagnostic plots."""
    n_links = int(params["n_links"])
    force_time = time_grid[:-1]
    theta = states[:, 1 : 1 + n_links]

    figure, axes = plt.subplots(5, 1, figsize=(11, 14), sharex=True)

    axes[0].plot(time_grid, aux_history["kinetic_energy"], linewidth=2.0, color="tab:blue")
    axes[0].set_ylabel("Kinetic [J]")
    axes[0].grid(True, alpha=0.3)

    axes[1].plot(time_grid, aux_history["potential_energy"], linewidth=2.0, color="tab:orange")
    axes[1].set_ylabel("Potential [J]")
    axes[1].grid(True, alpha=0.3)

    axes[2].plot(time_grid, aux_history["energy_error"], linewidth=2.0, color="tab:green")
    axes[2].axhline(0.0, color="black", linewidth=1.0, linestyle="--")
    axes[2].set_ylabel("Energy Err [J]")
    axes[2].grid(True, alpha=0.3)

    for idx in range(n_links):
        axes[3].plot(time_grid, theta[:, idx], label=rf"$\theta_{idx + 1}$", linewidth=2.0)
    axes[3].axhline(0.0, color="black", linewidth=1.0, linestyle="--")
    axes[3].set_ylabel("Angles [rad]")
    axes[3].legend(loc="upper right")
    axes[3].grid(True, alpha=0.3)

    axes[4].step(force_time, inputs, where="post", linewidth=2.0, color="tab:red")
    axes[4].set_ylabel("Force [N]")
    axes[4].set_xlabel("Time [s]")
    axes[4].grid(True, alpha=0.3)

    figure.suptitle(params["system_label"])
    figure.tight_layout()
    return figure, axes


def animate_closed_loop(
    states: np.ndarray,
    inputs: np.ndarray,
    params: Dict[str, Any],
) -> animation.FuncAnimation:
    """Animate the cart and pendulum links using Matplotlib only."""
    total_length = float(np.sum(params["link_lengths"]))
    x_limit = float(params["cart_position_limit"]) + total_length + float(params["track_padding"])
    y_limit = total_length + 0.35

    figure, axis = plt.subplots(figsize=(11, 5))
    axis.set_xlim(-x_limit, x_limit)
    axis.set_ylim(-y_limit, y_limit)
    axis.set_aspect("equal")
    axis.grid(True, alpha=0.3)
    axis.set_xlabel("x [m]")
    axis.set_ylabel("y [m]")
    axis.set_title(params["system_label"])

    axis.plot([-x_limit, x_limit], [0.0, 0.0], color="black", linewidth=1.0)
    track_limit = float(params["cart_position_limit"])
    axis.axvline(-track_limit, color="gray", linestyle="--", linewidth=1.0)
    axis.axvline(track_limit, color="gray", linestyle="--", linewidth=1.0)

    cart_width = float(params["cart_width"])
    cart_height = float(params["cart_height"])
    wheel_radius = float(params["wheel_radius"])

    cart = Rectangle(
        (-cart_width / 2.0, -cart_height / 2.0),
        cart_width,
        cart_height,
        facecolor="tab:blue",
        edgecolor="black",
        linewidth=1.5,
    )
    axis.add_patch(cart)

    wheel_offset_x = 0.35 * cart_width
    wheel_y = -cart_height / 2.0 - wheel_radius
    left_wheel = Circle((0.0, wheel_y), wheel_radius, facecolor="dimgray", edgecolor="black")
    right_wheel = Circle((0.0, wheel_y), wheel_radius, facecolor="dimgray", edgecolor="black")
    axis.add_patch(left_wheel)
    axis.add_patch(right_wheel)

    link_line, = axis.plot([], [], "-o", linewidth=3.0, markersize=6.0, color="tab:red")
    time_text = axis.text(0.02, 0.95, "", transform=axis.transAxes, va="top")
    force_text = axis.text(0.02, 0.88, "", transform=axis.transAxes, va="top")

    def initialize() -> Tuple[Any, ...]:
        link_line.set_data([], [])
        time_text.set_text("")
        force_text.set_text("")
        return cart, left_wheel, right_wheel, link_line, time_text, force_text

    def update(frame: int) -> Tuple[Any, ...]:
        state = states[frame]
        pos, theta, _, _ = unpack_state(state, params=params)
        points = compute_link_points(pos, theta, params)

        cart.set_x(pos - cart_width / 2.0)
        cart.set_y(-cart_height / 2.0)
        left_wheel.center = (pos - wheel_offset_x, wheel_y)
        right_wheel.center = (pos + wheel_offset_x, wheel_y)
        link_line.set_data(points[:, 0], points[:, 1])

        current_time = frame * float(params["t_step"])
        current_force = inputs[min(frame, inputs.size - 1)] if inputs.size else 0.0
        time_text.set_text(f"t = {current_time:5.2f} s")
        force_text.set_text(f"u = {current_force:6.2f} N")
        return cart, left_wheel, right_wheel, link_line, time_text, force_text

    return animation.FuncAnimation(
        figure,
        update,
        init_func=initialize,
        frames=states.shape[0],
        interval=1000.0 * float(params["t_step"]),
        blit=True,
        repeat=False,
    )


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
    folder_name = f"{n_links} Pendulum" if n_links == 1 else f"{n_links} Pendulums"
    output_directory = PROJECT_ROOT / "data" / folder_name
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


def build_runtime_parameters(n_links: int, horizon_override: int = None) -> Dict[str, Any]:
    """Build runtime parameters with an optional horizon override."""
    params = get_default_parameters(n_links)
    if horizon_override is not None:
        params["n_horizon"] = int(horizon_override)
    return params


def initialize_closed_loop(
    n_links: int,
    horizon_override: int = None,
) -> Tuple[Dict[str, Any], Any, Any, Any, Any, np.ndarray]:
    """Instantiate the controller, simulator, and initial state."""
    params = build_runtime_parameters(n_links, horizon_override=horizon_override)
    mpc = template_mpc(params)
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
        raise RuntimeError(f"acados solver failed with status {status}.")

    mpc._last_successful_u = np.asarray(u_current, dtype=float).reshape(-1)

    # Shift the solution forward to warm-start the next receding-horizon solve.
    for stage in range(mpc.N - 1):
        mpc.set(stage, "x", np.asarray(mpc.get(stage + 1, "x"), dtype=float).reshape(-1))
        mpc.set(stage, "u", np.asarray(mpc.get(stage + 1, "u"), dtype=float).reshape(-1))
    mpc.set(mpc.N - 1, "u", np.asarray(mpc.get(mpc.N - 1, "u"), dtype=float).reshape(-1))
    mpc.set(mpc.N, "x", np.asarray(mpc.get(mpc.N, "x"), dtype=float).reshape(-1))

    return u_current, solve_time


def compute_timing_metrics(times: np.ndarray, deadline: float) -> Dict[str, Any]:
    """Compute timing statistics for reporting and horizon sweeps."""
    if times.size == 0:
        return {
            "samples": 0,
            "avg_ms": float("nan"),
            "median_ms": float("nan"),
            "p95_ms": float("nan"),
            "p99_ms": float("nan"),
            "max_ms": float("nan"),
            "deadline_ms": 1000.0 * deadline,
            "missed_deadlines": 0,
            "real_time_safe": False,
        }

    milliseconds = 1000.0 * times
    missed_deadlines = int(np.sum(times > deadline))
    return {
        "samples": int(times.size),
        "avg_ms": float(np.mean(milliseconds)),
        "median_ms": float(np.median(milliseconds)),
        "p95_ms": float(np.percentile(milliseconds, 95)),
        "p99_ms": float(np.percentile(milliseconds, 99)),
        "max_ms": float(np.max(milliseconds)),
        "deadline_ms": float(1000.0 * deadline),
        "missed_deadlines": missed_deadlines,
        "real_time_safe": missed_deadlines == 0,
    }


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


def compute_final_behavior_metrics(states: np.ndarray, params: Dict[str, Any]) -> Dict[str, float]:
    """Compute final-second behavior metrics for comparisons across runs."""
    n_links = int(params["n_links"])
    samples_in_final_second = max(1, int(round(1.0 / float(params["t_step"]))))
    final_window = states[-samples_in_final_second:]
    theta_window = final_window[:, 1 : 1 + n_links]
    dtheta_window = final_window[:, 2 + n_links :]
    wrapped_theta_error = np.arctan2(np.sin(theta_window), np.cos(theta_window))
    return {
        "max_wrapped_angle_rad": float(np.max(np.abs(wrapped_theta_error))),
        "max_angular_rate_rad_s": float(np.max(np.abs(dtheta_window))),
        "max_cart_position_m": float(np.max(np.abs(final_window[:, 0]))),
    }


def compute_trajectory_metrics(states: np.ndarray) -> Dict[str, float]:
    """Compute whole-trajectory metrics for sweep comparisons."""
    return {
        "max_cart_excursion_m": float(np.max(np.abs(states[:, 0]))),
    }


def compute_convergence_metrics(states: np.ndarray, params: Dict[str, Any]) -> Dict[str, float]:
    """Find the earliest time the system enters a balanced region and stays there."""
    n_links = int(params["n_links"])
    theta = states[:, 1 : 1 + n_links]
    dtheta = states[:, 2 + n_links :]
    wrapped_theta = np.arctan2(np.sin(theta), np.cos(theta))

    balanced_mask = (
        np.max(np.abs(wrapped_theta), axis=1) <= CONVERGENCE_ANGLE_THRESHOLD_RAD
    ) & (
        np.max(np.abs(dtheta), axis=1) <= CONVERGENCE_RATE_THRESHOLD_RAD_S
    ) & (
        np.abs(states[:, 0]) <= CONVERGENCE_CART_POSITION_THRESHOLD_M
    )

    sustained_mask = np.zeros_like(balanced_mask, dtype=bool)
    sustained = True
    for index in range(balanced_mask.size - 1, -1, -1):
        sustained = sustained and bool(balanced_mask[index])
        sustained_mask[index] = sustained

    if np.any(sustained_mask):
        first_index = int(np.argmax(sustained_mask))
        convergence_time_s = first_index * float(params["t_step"])
        converged = True
    else:
        convergence_time_s = float("nan")
        converged = False

    return {
        "converged": int(converged),
        "convergence_time_s": float(convergence_time_s),
        "balance_angle_threshold_rad": float(CONVERGENCE_ANGLE_THRESHOLD_RAD),
        "balance_rate_threshold_rad_s": float(CONVERGENCE_RATE_THRESHOLD_RAD_S),
        "balance_cart_position_threshold_m": float(CONVERGENCE_CART_POSITION_THRESHOLD_M),
    }


def _state_within_balance_thresholds(state: np.ndarray, params: Dict[str, Any]) -> bool:
    """Return True when the current state is inside the upright hold region."""
    _, theta, _, dtheta = unpack_state(state, params=params)
    wrapped_theta = _wrapped_angles(theta)
    return bool(
        np.max(np.abs(wrapped_theta)) <= CONVERGENCE_ANGLE_THRESHOLD_RAD
        and np.max(np.abs(dtheta)) <= CONVERGENCE_RATE_THRESHOLD_RAD_S
        and abs(float(state.reshape(-1)[0])) <= CONVERGENCE_CART_POSITION_THRESHOLD_M
    )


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
        f"solve={1000.0 * solve_time:8.2f}ms | "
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
        "solve_time_ms": 1000.0 * solve_time,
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


def save_time_series_csv(rows: List[Dict[str, Any]], output_directory: Path) -> Path:
    """Save per-step simulation and solver data to CSV."""
    csv_path = output_directory / "time_series.csv"
    if not rows:
        raise ValueError("No rows available to save.")

    fieldnames = list(rows[0].keys())
    with csv_path.open("w", newline="") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    return csv_path


def load_time_series_csv(csv_path: Path, params: Dict[str, Any]) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, List[Dict[str, Any]], Dict[str, np.ndarray]]:
    """Load a saved trajectory CSV and reconstruct arrays for post-processing."""
    rows: List[Dict[str, Any]] = []
    with csv_path.open(newline="") as csv_file:
        reader = csv.DictReader(csv_file)
        for raw_row in reader:
            parsed_row: Dict[str, Any] = {}
            for key, value in raw_row.items():
                if value is None or value == "":
                    parsed_row[key] = float("nan")
                    continue
                try:
                    parsed_row[key] = float(value)
                except ValueError:
                    parsed_row[key] = value
            rows.append(parsed_row)

    if not rows:
        raise ValueError(f"No rows found in {csv_path}.")

    n_links = int(params["n_links"])
    state_size = int(params["state_size"])
    states = np.zeros((len(rows), state_size), dtype=float)
    for index, row in enumerate(rows):
        states[index, 0] = float(row["pos_m"])
        for link_index in range(n_links):
            states[index, 1 + link_index] = float(row[f"theta_{link_index + 1}_rad"])
        states[index, 1 + n_links] = float(row["dpos_m_s"])
        for link_index in range(n_links):
            states[index, 2 + n_links + link_index] = float(row[f"dtheta_{link_index + 1}_rad_s"])

    inputs = np.asarray(
        [float(row["force_N"]) for row in rows[1:] if not np.isnan(float(row["force_N"]))],
        dtype=float,
    )
    time_grid = np.asarray([float(row["sim_time_s"]) for row in rows], dtype=float)
    solve_times = np.asarray(
        [float(row["solve_time_s"]) for row in rows[1:] if not np.isnan(float(row["solve_time_s"]))],
        dtype=float,
    )

    aux_columns = (
        "kinetic_energy_J",
        "potential_energy_J",
        "total_energy_J",
        "energy_error_J",
        "upright_angle_cost",
        "angular_velocity_cost",
        "cart_position_cost",
        "cart_velocity_cost",
    )
    have_auxiliaries = all(column in rows[0] for column in aux_columns)

    if have_auxiliaries:
        aux_history = {
            "kinetic_energy": np.asarray([float(row["kinetic_energy_J"]) for row in rows], dtype=float),
            "potential_energy": np.asarray([float(row["potential_energy_J"]) for row in rows], dtype=float),
            "total_energy": np.asarray([float(row["total_energy_J"]) for row in rows], dtype=float),
            "energy_error": np.asarray([float(row["energy_error_J"]) for row in rows], dtype=float),
            "upright_angle_cost": np.asarray([float(row["upright_angle_cost"]) for row in rows], dtype=float),
            "angular_velocity_cost": np.asarray([float(row["angular_velocity_cost"]) for row in rows], dtype=float),
            "cart_position_cost": np.asarray([float(row["cart_position_cost"]) for row in rows], dtype=float),
            "cart_velocity_cost": np.asarray([float(row["cart_velocity_cost"]) for row in rows], dtype=float),
        }
    else:
        auxiliary_rows = []
        for index, row in enumerate(rows):
            force = 0.0 if index == 0 or np.isnan(float(row["force_N"])) else float(row["force_N"])
            auxiliary_rows.append(evaluate_auxiliaries(states[index], force, params))
        aux_history = {
            key: np.asarray([entry[key] for entry in auxiliary_rows], dtype=float)
            for key in auxiliary_rows[0].keys()
            if key != "force"
        }

    return states, inputs, time_grid, solve_times, rows, aux_history


def plot_timing_results(solve_times: np.ndarray, params: Dict[str, Any]) -> plt.Figure:
    """Plot per-step solver time against the control deadline."""
    figure, axis = plt.subplots(figsize=(11, 4))
    step_index = np.arange(1, solve_times.size + 1)
    deadline_ms = 1000.0 * float(params["t_step"])

    axis.plot(step_index, 1000.0 * solve_times, marker="o", linewidth=1.8, color="tab:purple")
    axis.axhline(deadline_ms, color="tab:red", linestyle="--", linewidth=1.2, label="deadline")
    axis.set_xlabel("MPC solve index")
    axis.set_ylabel("Solve time [ms]")
    axis.set_title(f"Solver Timing: {params['system_label']}")
    axis.grid(True, alpha=0.3)
    axis.legend(loc="upper right")
    figure.tight_layout()
    return figure


def save_visual_outputs(
    states: np.ndarray,
    inputs: np.ndarray,
    time_grid: np.ndarray,
    solve_times: np.ndarray,
    aux_history: Dict[str, np.ndarray],
    output_directory: Path,
    params: Dict[str, Any],
) -> None:
    """Save summary plots, timing plots, and GIF animation."""
    summary_figure, _ = plot_closed_loop_results(time_grid, states, inputs, aux_history, params)
    summary_plot_path = output_directory / "summary_plots.png"
    summary_figure.savefig(summary_plot_path, dpi=150)
    print(f"Saved summary plots to {summary_plot_path}")

    timing_figure = plot_timing_results(solve_times, params)
    timing_plot_path = output_directory / "solver_timing.png"
    timing_figure.savefig(timing_plot_path, dpi=150)
    print(f"Saved solver timing plot to {timing_plot_path}")

    print(f"Saving animation to {params['gif_filename']} if PillowWriter is available...")
    animation_object = animate_closed_loop(states, inputs, params)
    try:
        writer = animation.PillowWriter(fps=int(round(1.0 / float(params["t_step"]))))
        gif_path = output_directory / str(params["gif_filename"])
        animation_object.save(str(gif_path), writer=writer)
        print(f"Animation saved to {gif_path}")
    except Exception as exc:  # pragma: no cover
        print(f"GIF export failed: {exc}")
        print("GIF export failed; plots and CSV were still saved.")

    plt.close("all")


def postprocess_saved_csv(
    n_links: int,
    csv_path: Path = None,
    output_directory: Path = None,
    print_summary: bool = True,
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

    save_visual_outputs(states, inputs, time_grid, solve_times, aux_history, output_dir, params)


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
    print(f"Control interval target: {1000.0 * deadline:.1f} ms")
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
    print(f"\nCold-start solve time: {1000.0 * solve_times_array[0]:.3f} ms")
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
    print_steps: bool = True,
    print_summary: bool = True,
) -> Dict[str, Any]:
    """Run one closed-loop simulation and return arrays plus summary metrics."""
    _, _, mpc, simulator, _, x0 = initialize_closed_loop(
        int(params["n_links"]),
        horizon_override=int(params["n_horizon"]),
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
        save_visual_outputs(states, inputs, time_grid, solve_times_array, aux_history, output_directory, params)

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
        folder_name = f"{n_links} Pendulum" if n_links == 1 else f"{n_links} Pendulums"
        root = PROJECT_ROOT / "data" / "tests" / folder_name
    root.mkdir(parents=True, exist_ok=True)
    return root


def save_sweep_summary_csv(rows: List[Dict[str, Any]], output_directory: Path) -> Path:
    """Persist aggregate horizon sweep results."""
    if not rows:
        raise ValueError("No sweep rows available to save.")
    csv_path = output_directory / "horizon_sweep_summary.csv"
    fieldnames = list(rows[0].keys())
    with csv_path.open("w", newline="") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    return csv_path


def _format_markdown_value(value: Any, digits: int = 3) -> str:
    """Format values for the sweep markdown report."""
    if isinstance(value, str):
        return value if value else "-"
    try:
        numeric = float(value)
    except (TypeError, ValueError):
        return str(value)
    if np.isnan(numeric):
        return "-"
    if abs(numeric - round(numeric)) < 1.0e-12:
        return str(int(round(numeric)))
    return f"{numeric:.{digits}f}"


def save_sweep_summary_markdown(rows: List[Dict[str, Any]], output_directory: Path, n_links: int) -> Path:
    """Write a human-readable markdown report for the horizon sweep."""
    if not rows:
        raise ValueError("No sweep rows available to save.")

    report_path = output_directory / "horizon_sweep_summary.md"
    successes = [row for row in rows if row["status"] == "success"]
    real_time_safe = [row for row in successes if int(row["real_time_safe"]) == 1]
    converged = [row for row in successes if int(row["converged"]) == 1]
    converged_real_time = [row for row in real_time_safe if int(row["converged"]) == 1]
    best_success = min(successes, key=lambda row: float(row["max_wrapped_angle_rad"])) if successes else None
    fastest_real_time = min(real_time_safe, key=lambda row: float(row["avg_solve_ms"])) if real_time_safe else None
    recommended_horizon = (
        min(
            converged_real_time,
            key=lambda row: (
                float(row["convergence_time_s"]),
                float(row["avg_solve_ms"]),
                float(row["max_wrapped_angle_rad"]),
            ),
        )
        if converged_real_time
        else None
    )

    lines = [
        f"# Horizon Sweep Summary for {n_links} Pendulum{'s' if n_links != 1 else ''}",
        "",
        "## Overview",
        "",
        f"- Horizons tested: {rows[0]['horizon']} to {rows[-1]['horizon']} in fixed increments",
        f"- Successful runs: {len(successes)} / {len(rows)}",
        f"- Real-time-safe runs: {len(real_time_safe)} / {len(rows)}",
        f"- Converged runs: {len(converged)} / {len(rows)}",
        f"- Converged and real-time-safe runs: {len(converged_real_time)} / {len(rows)}",
        (
            f"- Balance thresholds: |theta| <= {CONVERGENCE_ANGLE_THRESHOLD_RAD:.3f} rad, "
            f"|dtheta| <= {CONVERGENCE_RATE_THRESHOLD_RAD_S:.3f} rad/s, "
            f"|cart pos| <= {CONVERGENCE_CART_POSITION_THRESHOLD_M:.3f} m"
        ),
    ]

    if recommended_horizon is not None:
        lines.append(
            f"- Recommended horizon: {int(recommended_horizon['horizon'])} "
            f"(converges in {_format_markdown_value(recommended_horizon['convergence_time_s'], 3)} s, "
            f"avg solve {_format_markdown_value(recommended_horizon['avg_solve_ms'], 3)} ms)"
        )
    if best_success is not None:
        lines.append(
            f"- Best final-angle result: horizon {int(best_success['horizon'])} "
            f"with max wrapped angle {_format_markdown_value(best_success['max_wrapped_angle_rad'], 4)} rad"
        )
    if fastest_real_time is not None:
        lines.append(
            f"- Fastest real-time-safe result: horizon {int(fastest_real_time['horizon'])} "
            f"with average solve time {_format_markdown_value(fastest_real_time['avg_solve_ms'], 3)} ms"
        )

    lines.extend(
        [
            "",
            "## Results",
            "",
            "| Horizon | Status | Converged | Convergence Time [s] | Max Wrapped Angle [rad] | Max Angular Rate [rad/s] | Max |cart pos| over run [m] | Avg Solve [ms] | P95 [ms] | Max [ms] | Missed Deadlines | Real-Time Safe | Error |",
            "| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |",
        ]
    )

    for row in rows:
        lines.append(
            "| "
            + " | ".join(
                [
                    _format_markdown_value(row["horizon"], 0),
                    str(row["status"]),
                    "yes" if int(row["converged"]) == 1 else "no",
                    _format_markdown_value(row["convergence_time_s"], 3),
                    _format_markdown_value(row["max_wrapped_angle_rad"], 4),
                    _format_markdown_value(row["max_angular_rate_rad_s"], 4),
                    _format_markdown_value(row["max_cart_excursion_m"], 4),
                    _format_markdown_value(row["avg_solve_ms"], 3),
                    _format_markdown_value(row["p95_solve_ms"], 3),
                    _format_markdown_value(row["max_solve_ms"], 3),
                    _format_markdown_value(row["missed_deadlines"], 0),
                    "yes" if int(row["real_time_safe"]) == 1 else "no",
                    str(row["error_message"]) if row["error_message"] else "-",
                ]
            )
            + " |"
        )

    report_path.write_text("\n".join(lines) + "\n")
    return report_path


def plot_horizon_sweep_results(rows: List[Dict[str, Any]], output_directory: Path, n_links: int) -> Path:
    """Create one comparison plot for all tested horizons."""
    if not rows:
        raise ValueError("No sweep rows available to plot.")

    horizons = np.asarray([int(row["horizon"]) for row in rows], dtype=int)
    success_mask = np.asarray([row["status"] == "success" for row in rows], dtype=bool)
    failed_mask = ~success_mask
    converged_mask = np.asarray([int(row["converged"]) == 1 for row in rows], dtype=bool)

    convergence_metric = np.asarray([float(row["convergence_time_s"]) for row in rows], dtype=float)
    max_cart_metric = np.asarray([float(row["max_cart_excursion_m"]) for row in rows], dtype=float)
    avg_solve_metric = np.asarray([float(row["avg_solve_ms"]) for row in rows], dtype=float)
    max_solve_metric = np.asarray([float(row["max_solve_ms"]) for row in rows], dtype=float)
    deadline_ms = float(rows[0]["deadline_ms"])

    figure, axes = plt.subplots(4, 1, figsize=(11, 13), sharex=True)

    finite_convergence = convergence_metric[np.isfinite(convergence_metric)]
    fallback_level = float(np.max(finite_convergence) + 0.5) if finite_convergence.size else 1.0
    axes[0].plot(
        horizons[success_mask & converged_mask],
        convergence_metric[success_mask & converged_mask],
        marker="o",
        linewidth=2.0,
        color="tab:blue",
    )
    if np.any(success_mask & ~converged_mask):
        axes[0].scatter(
            horizons[success_mask & ~converged_mask],
            np.full(np.sum(success_mask & ~converged_mask), fallback_level),
            marker="x",
            s=80,
            color="tab:orange",
            label="not converged",
        )
    if np.any(failed_mask):
        axes[0].scatter(
            horizons[failed_mask],
            np.full(np.sum(failed_mask), fallback_level + 0.5),
            marker="x",
            s=80,
            color="tab:red",
            label="failed",
        )
    axes[0].set_ylabel("Convergence time [s]")
    axes[0].set_title(f"Horizon Sweep Comparison: {n_links} Pendulum{'s' if n_links != 1 else ''}")
    axes[0].grid(True, alpha=0.3)
    if np.any(success_mask & ~converged_mask) or np.any(failed_mask):
        axes[0].legend(loc="upper right")

    axes[1].plot(horizons[success_mask], max_cart_metric[success_mask], marker="o", linewidth=2.0, color="tab:orange")
    if np.any(failed_mask):
        axes[1].scatter(
            horizons[failed_mask],
            np.full(np.sum(failed_mask), np.nanmax(max_cart_metric[success_mask]) if np.any(success_mask) else 0.0),
            marker="x",
            s=80,
            color="tab:red",
            label="failed",
        )
    axes[1].set_ylabel("Max |cart pos| [m]")
    axes[1].grid(True, alpha=0.3)
    if np.any(failed_mask):
        axes[1].legend(loc="upper right")

    axes[2].plot(horizons[success_mask], max_solve_metric[success_mask], marker="o", linewidth=2.0, color="tab:purple")
    if np.any(failed_mask):
        axes[2].scatter(horizons[failed_mask], np.full(np.sum(failed_mask), deadline_ms), marker="x", s=80, color="tab:red")
    axes[2].axhline(deadline_ms, color="tab:red", linestyle="--", linewidth=1.2, label="deadline")
    axes[2].set_ylabel("Max solve time [ms]")
    axes[2].grid(True, alpha=0.3)
    axes[2].legend(loc="upper left")

    axes[3].plot(horizons[success_mask], avg_solve_metric[success_mask], marker="o", linewidth=2.0, color="tab:green")
    if np.any(failed_mask):
        axes[3].scatter(horizons[failed_mask], np.full(np.sum(failed_mask), deadline_ms), marker="x", s=80, color="tab:red")
    axes[3].axhline(deadline_ms, color="tab:red", linestyle="--", linewidth=1.2, label="deadline")
    axes[3].set_xlabel("Prediction horizon")
    axes[3].set_ylabel("Avg solve time [ms]")
    axes[3].grid(True, alpha=0.3)
    axes[3].legend(loc="upper left")

    figure.tight_layout()
    plot_path = output_directory / "horizon_sweep_comparison.png"
    figure.savefig(plot_path, dpi=150)
    plt.close(figure)
    return plot_path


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
            deadline_ms = 1000.0 * float(build_runtime_parameters(n_links, horizon_override=horizon)["t_step"])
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
    elif arguments.postprocess_only:
        postprocess_saved_csv(arguments.links, csv_path=arguments.csv, output_directory=arguments.output_dir)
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
