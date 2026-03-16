from __future__ import annotations

import argparse
import contextlib
import csv
import ctypes
import os
import sys
import time
from io import BytesIO
from pathlib import Path
from typing import Any, Dict, List, Tuple

PROJECT_ROOT = Path(__file__).resolve().parent
MPLCONFIG_PATH = PROJECT_ROOT / ".mplconfig"
MPLCONFIG_PATH.mkdir(exist_ok=True)
CACHE_PATH = PROJECT_ROOT / ".cache"
CACHE_PATH.mkdir(exist_ok=True)
os.environ.setdefault("MPLCONFIGDIR", str(MPLCONFIG_PATH))
os.environ.setdefault("XDG_CACHE_HOME", str(CACHE_PATH))
os.environ.setdefault("MPLBACKEND", "Agg")
ROOT_DIR = PROJECT_ROOT.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import matplotlib.pyplot as plt
import numpy as np
from matplotlib import animation
from PIL import Image
from visualization.theme import add_figure_header, apply_theme, color, link_color, reserve_header_space, style_axis

from model import (
    build_symbolic_model,
    compute_arm_tip,
    compute_link_joints,
    get_default_parameters,
    get_state_size,
    pack_state,
    unpack_state,
)
from mpc import template_mpc
from simulator import template_simulator

# ---------------------------------------------------------------------------
# Convergence thresholds
# ---------------------------------------------------------------------------
CONVERGENCE_ANGLE_THRESHOLD_RAD     = 0.05   # pendulum near upright
CONVERGENCE_RATE_THRESHOLD_RAD_S    = 0.25   # pendulum angular velocity settled
CONVERGENCE_ARM_VEL_THRESHOLD_RAD_S = 1.0    # arm velocity settled

# Hard filter for sweep: arm spinning faster than 1.5× limit is uncontrolled
ARM_VEL_EXCURSION_FACTOR = 1.5


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Furuta (rotary inverted) pendulum swing-up and balance via nonlinear MPC.",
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
        help="CSV file to use with --postprocess-only. Defaults to data/Furuta/time_series.csv.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=None,
        help="Override the output directory.",
    )
    parser.add_argument(
        "--prepare-runtime",
        action="store_true",
        help="Generate/update acados solver and runtime config only (no simulation).",
    )
    parser.add_argument(
        "--horizon-override",
        type=int,
        default=None,
        help="Override the default MPC horizon.",
    )
    parser.add_argument(
        "--control-interval-override-ms",
        type=float,
        default=None,
        help="Override the default control interval in milliseconds.",
    )
    parser.add_argument(
        "--sweep-control-intervals",
        action="store_true",
        help="Run a control-interval × horizon matrix sweep.",
    )
    parser.add_argument(
        "--analyze-sweep-results",
        action="store_true",
        help="Score and report on an existing sweep CSV without re-running simulations.",
    )
    parser.add_argument(
        "--n-links",
        type=int,
        default=1,
        help="Number of pendulum links (default: 1).",
    )
    parser.add_argument("--sweep-start",  type=int, default=5,  help="Starting horizon (default: 5).")
    parser.add_argument("--sweep-stop",   type=int, default=75, help="Final horizon (default: 75).")
    parser.add_argument("--sweep-step",   type=int, default=5,  help="Horizon step (default: 5).")
    parser.add_argument("--control-interval-start-ms",  type=int, default=10,  help="Start control interval ms (default: 10).")
    parser.add_argument("--control-interval-stop-ms",   type=int, default=100, help="Stop control interval ms (default: 100).")
    parser.add_argument("--control-interval-step-ms",   type=int, default=10,  help="Step control interval ms (default: 10).")
    return parser.parse_args()


# ---------------------------------------------------------------------------
# Auxiliary evaluation (energy, costs)
# ---------------------------------------------------------------------------

def evaluate_auxiliaries(state: np.ndarray, tau: float, params: Dict[str, Any]) -> Dict[str, float]:
    """Compute energy and cost diagnostics from the current state."""
    n = int(params.get("n_links", 1))
    phi, thetas, dphi, dthetas = unpack_state(state, n)
    sym = build_symbolic_model(params)
    import casadi as ca
    x_val = np.asarray(state, dtype=float).reshape(-1)
    f_energy = ca.Function("energy", [sym["x"]], [sym["total_energy"]])
    f_error  = ca.Function("error",  [sym["x"]], [sym["energy_deficit"]])
    total_energy = float(f_energy(x_val))
    energy_error = float(f_error(x_val))
    result = {
        "total_energy": total_energy,
        "energy_error": energy_error,
        "arm_vel_cost": float(dphi ** 2),
    }
    for k, (th, dth) in enumerate(zip(thetas, dthetas)):
        result[f"upright_cost_{k+1}"]     = float(1.0 - np.cos(th))
        result[f"angular_vel_cost_{k+1}"] = float(dth ** 2)
    return result


# ---------------------------------------------------------------------------
# Timing helpers
# ---------------------------------------------------------------------------

@contextlib.contextmanager
def _suppress_native_solver_output(suppress: bool):
    if not suppress:
        yield
        return
    devnull_fd = os.open(os.devnull, os.O_WRONLY)
    old_stdout = os.dup(1)
    old_stderr = os.dup(2)
    try:
        os.dup2(devnull_fd, 1)
        os.dup2(devnull_fd, 2)
        yield
    finally:
        os.dup2(old_stdout, 1)
        os.dup2(old_stderr, 2)
        os.close(devnull_fd)
        os.close(old_stdout)
        os.close(old_stderr)


def _timed_make_step(
    mpc, x_current: np.ndarray, suppress_output: bool = True
) -> Tuple[np.ndarray, float]:
    """Set the initial state, solve the OCP, warm-start, return (u, solve_time)."""
    x_vector = x_current.reshape(-1)
    mpc.set(0, "lbx", x_vector)
    mpc.set(0, "ubx", x_vector)

    tic = time.perf_counter()
    with _suppress_native_solver_output(suppress_output):
        status = int(mpc.solve())
    solve_time = time.perf_counter() - tic

    u_current = np.asarray(mpc.get(0, "u"), dtype=float).reshape(1, 1)

    if not np.all(np.isfinite(u_current)):
        raise RuntimeError(f"acados returned non-finite control with status {status}.")

    # Warm-start: shift solution forward
    for stage in range(mpc.N - 1):
        mpc.set(stage, "x", np.asarray(mpc.get(stage + 1, "x"), dtype=float).reshape(-1))
        mpc.set(stage, "u", np.asarray(mpc.get(stage + 1, "u"), dtype=float).reshape(-1))
    mpc.set(mpc.N - 1, "u", np.asarray(mpc.get(mpc.N - 1, "u"), dtype=float).reshape(-1))
    mpc.set(mpc.N,     "x", np.asarray(mpc.get(mpc.N, "x"),     dtype=float).reshape(-1))

    return u_current, solve_time


def compute_timing_metrics(times: np.ndarray, deadline: float) -> Dict[str, Any]:
    if times.size == 0:
        return {"samples": 0, "avg_ms": float("nan"), "median_ms": float("nan"),
                "p95_ms": float("nan"), "p99_ms": float("nan"), "max_ms": float("nan"),
                "deadline_ms": 1000.0 * deadline, "missed_deadlines": 0, "real_time_safe": False}
    ms = 1000.0 * times
    missed = int(np.sum(times > deadline))
    return {
        "samples": int(times.size),
        "avg_ms":    float(np.mean(ms)),
        "median_ms": float(np.median(ms)),
        "p95_ms":    float(np.percentile(ms, 95)),
        "p99_ms":    float(np.percentile(ms, 99)),
        "max_ms":    float(np.max(ms)),
        "deadline_ms": float(1000.0 * deadline),
        "missed_deadlines": missed,
        "real_time_safe": missed == 0,
    }


def _print_timing_summary(times: np.ndarray, deadline: float, label: str) -> None:
    m = compute_timing_metrics(times, deadline)
    if m["samples"] == 0:
        print(f"{label}: no timing samples available.")
        return
    print(f"{label}:")
    print(f"  samples          = {m['samples']}")
    print(f"  avg              = {m['avg_ms']:8.3f} ms")
    print(f"  p95              = {m['p95_ms']:8.3f} ms")
    print(f"  max              = {m['max_ms']:8.3f} ms")
    print(f"  deadline         = {m['deadline_ms']:8.3f} ms")
    print(f"  missed deadlines = {m['missed_deadlines']}")
    print(f"  real-time safe   = {'yes' if m['real_time_safe'] else 'no'}")


# ---------------------------------------------------------------------------
# Metrics
# ---------------------------------------------------------------------------

def compute_convergence_metrics(states: np.ndarray, params: Dict[str, Any]) -> Dict[str, float]:
    """Find the earliest time all convergence conditions hold for the rest of the run."""
    n = int(params.get("n_links", 1))
    # phi=0, theta_1..n at 1..n, dphi at n+1, dtheta_1..n at n+2..2n+1
    dphi_col = n + 1

    # All links must be near upright and slow
    angle_ok = np.ones(len(states), dtype=bool)
    rate_ok  = np.ones(len(states), dtype=bool)
    for k in range(n):
        theta_col  = 1 + k
        dtheta_col = n + 2 + k
        wrapped = np.arctan2(np.sin(states[:, theta_col]), np.cos(states[:, theta_col]))
        angle_ok &= np.abs(wrapped) <= CONVERGENCE_ANGLE_THRESHOLD_RAD
        rate_ok  &= np.abs(states[:, dtheta_col]) <= CONVERGENCE_RATE_THRESHOLD_RAD_S

    balanced_mask = (
        angle_ok &
        rate_ok &
        (np.abs(states[:, dphi_col]) <= CONVERGENCE_ARM_VEL_THRESHOLD_RAD_S)
    )

    sustained_mask = np.zeros_like(balanced_mask, dtype=bool)
    sustained = True
    for i in range(balanced_mask.size - 1, -1, -1):
        sustained = sustained and bool(balanced_mask[i])
        sustained_mask[i] = sustained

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
    }


def _state_within_balance_thresholds(state: np.ndarray, n_links: int = 1) -> bool:
    phi, thetas, dphi, dthetas = unpack_state(state, n_links)
    for th, dth in zip(thetas, dthetas):
        wrapped = float(np.arctan2(np.sin(th), np.cos(th)))
        if abs(wrapped) > CONVERGENCE_ANGLE_THRESHOLD_RAD:
            return False
        if abs(dth) > CONVERGENCE_RATE_THRESHOLD_RAD_S:
            return False
    return abs(dphi) <= CONVERGENCE_ARM_VEL_THRESHOLD_RAD_S


# ---------------------------------------------------------------------------
# CSV I/O
# ---------------------------------------------------------------------------

def _build_log_row(
    step: int, sim_time: float, wall_elapsed: float,
    solve_time: float, tau: float, state: np.ndarray,
    params: Dict[str, Any],
) -> Dict[str, Any]:
    n = int(params.get("n_links", 1))
    phi, thetas, dphi, dthetas = unpack_state(state, n)
    deadline = float(params["t_step"])
    row: Dict[str, Any] = {
        "step":            step,
        "sim_time_s":      sim_time,
        "wall_elapsed_s":  wall_elapsed,
        "solve_time_s":    solve_time,
        "solve_time_ms":   1000.0 * solve_time,
        "deadline_s":      deadline,
        "deadline_missed": int(solve_time > deadline),
        "tau_Nm":          tau,
        "phi_rad":         phi,
        "dphi_rad_s":      dphi,
    }
    for k, (th, dth) in enumerate(zip(thetas, dthetas)):
        row[f"theta{k+1}_rad"]       = th
        row[f"theta{k+1}_wrapped_rad"] = float(np.arctan2(np.sin(th), np.cos(th)))
        row[f"dtheta{k+1}_rad_s"]    = dth
    return row


def save_time_series_csv(rows: List[Dict[str, Any]], output_directory: Path) -> Path:
    csv_path = output_directory / "time_series.csv"
    if not rows:
        raise ValueError("No rows to save.")
    with csv_path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    return csv_path


def load_time_series_csv(csv_path: Path) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    rows = []
    with csv_path.open(newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames or []
        for raw in reader:
            parsed: Dict[str, Any] = {}
            for k, v in raw.items():
                if v is None or v == "":
                    parsed[k] = float("nan")
                    continue
                try:
                    parsed[k] = float(v)
                except ValueError:
                    parsed[k] = v
            rows.append(parsed)
    if not rows:
        raise ValueError(f"No rows in {csv_path}.")

    # Detect n_links from column names (theta1_rad, theta2_rad, ...)
    n_links = sum(1 for f in fieldnames if f.startswith("theta") and f.endswith("_rad")
                  and not f.endswith("_wrapped_rad"))
    n_links = max(n_links, 1)

    def _build_state_row(r: Dict[str, Any]) -> List[float]:
        state = [r["phi_rad"]]
        for k in range(1, n_links + 1):
            state.append(r.get(f"theta{k}_rad", float("nan")))
        state.append(r["dphi_rad_s"])
        for k in range(1, n_links + 1):
            state.append(r.get(f"dtheta{k}_rad_s", float("nan")))
        return state

    states = np.array([_build_state_row(r) for r in rows], dtype=float)
    inputs = np.array([r["tau_Nm"] for r in rows[1:] if not np.isnan(float(r["tau_Nm"]))], dtype=float)
    time_grid = np.array([r["sim_time_s"] for r in rows], dtype=float)
    solve_times = np.array([r["solve_time_s"] for r in rows[1:] if not np.isnan(float(r["solve_time_s"]))], dtype=float)
    return states, inputs, time_grid, solve_times


# ---------------------------------------------------------------------------
# Plotting
# ---------------------------------------------------------------------------

def plot_closed_loop_results(
    time_grid: np.ndarray,
    states: np.ndarray,
    inputs: np.ndarray,
    params: Dict[str, Any],
) -> plt.Figure:
    """Diagnostic plot: energy, angles, velocities, torque."""
    apply_theme()
    n = int(params.get("n_links", 1))
    dphi_col = n + 1
    dphi = states[:, dphi_col]

    # Compute energy series numerically
    sym = build_symbolic_model(params)
    import casadi as ca
    f_total = ca.Function("E", [sym["x"]], [sym["total_energy"]])
    f_error = ca.Function("Err", [sym["x"]], [sym["energy_deficit"]])
    total_e = np.array([float(f_total(s)) for s in states])
    error_e = np.array([float(f_error(s)) for s in states])

    n_panels = 2 + n + 1 + 1   # energy, error, n angle panels, velocity panel, torque
    figure, axes = plt.subplots(n_panels, 1, figsize=(12.5, 2.7 * n_panels), sharex=True)
    add_figure_header(
        figure,
        str(params["system_label"]),
        "Closed-loop energy, state, and torque traces.",
        layout="default",
    )

    axes[0].plot(time_grid, total_e, linewidth=2.2, color=color("blue"), label="Total E")
    axes[0].fill_between(time_grid, total_e, color=color("blue"), alpha=0.08)
    axes[0].axhline(float(sym["E_up"]), color=color("muted"), linestyle="--", linewidth=1.0, label="E upright")
    axes[0].set_ylabel("Energy [J]")
    axes[0].legend(loc="upper right")
    style_axis(axes[0])

    axes[1].plot(time_grid, error_e, linewidth=2.0, color=color("green"))
    axes[1].fill_between(time_grid, error_e, 0.0, color=color("green"), alpha=0.10)
    axes[1].axhline(0.0, color=color("muted"), linestyle="--", linewidth=1.0)
    axes[1].set_ylabel("Energy Error [J]")
    style_axis(axes[1])

    for k in range(n):
        theta_col = 1 + k
        theta_k = states[:, theta_col]
        wrapped = np.arctan2(np.sin(theta_k), np.cos(theta_k))
        ax = axes[2 + k]
        ax.plot(time_grid, np.degrees(wrapped), linewidth=2.0, color=link_color(k))
        ax.axhline(0.0, color=color("muted"), linestyle="--", linewidth=1.0)
        ax.set_ylabel(f"θ{k+1} wrapped [deg]")
        style_axis(ax)

    vel_ax = axes[2 + n]
    for k in range(n):
        dtheta_col = n + 2 + k
        vel_ax.plot(time_grid, states[:, dtheta_col], linewidth=2.0,
                    color=link_color(k), label=f"dθ{k+1}")
    vel_ax.plot(time_grid, dphi, linewidth=1.5, color=color("teal"), label="dφ", alpha=0.8)
    vel_ax.axhline(0.0, color=color("muted"), linestyle="--", linewidth=1.0)
    vel_ax.set_ylabel("Angular vel [rad/s]")
    vel_ax.legend(loc="upper right")
    style_axis(vel_ax)

    force_time = time_grid[:-1]
    axes[-1].step(force_time, inputs, where="post", linewidth=2.0, color=color("orange"))
    axes[-1].fill_between(force_time, inputs, step="post", color=color("orange"), alpha=0.10)
    axes[-1].set_ylabel("Torque [N·m]")
    axes[-1].set_xlabel("Time [s]")
    style_axis(axes[-1])
    reserve_header_space(figure, layout="default")
    return figure


def plot_timing_results(solve_times: np.ndarray, params: Dict[str, Any]) -> plt.Figure:
    apply_theme()
    figure, axis = plt.subplots(figsize=(12.5, 4.8))
    deadline_ms = 1000.0 * float(params["t_step"])
    solve_ms = 1000.0 * solve_times
    add_figure_header(
        figure,
        f"Solver Timing — {params['system_label']}",
        "Per-step solve latency against the control deadline.",
        layout="default",
    )
    axis.plot(np.arange(1, solve_times.size + 1), solve_ms,
              marker="o", linewidth=1.8, color=color("blue"))
    axis.fill_between(np.arange(1, solve_times.size + 1), solve_ms, color=color("blue"), alpha=0.10)
    axis.axhline(deadline_ms, color=color("red"), linestyle="--", linewidth=1.2, label="Deadline")
    axis.set_xlabel("MPC solve index")
    axis.set_ylabel("Solve time [ms]")
    style_axis(axis, grid_axis="both")
    axis.legend()
    reserve_header_space(figure, layout="default")
    return figure


def animate_furuta(
    states: np.ndarray,
    inputs: np.ndarray,
    params: Dict[str, Any],
) -> animation.FuncAnimation:
    """Two-panel animation of the Furuta pendulum (supports n links).

    Left panel — top-down XY view: arm sweeps around origin, all link tips
    projected onto the horizontal plane.

    Right panel — pendulum-following side view: camera fixed at the arm tip,
    looking radially inward along the arm. Horizontal axis = arm-perpendicular
    direction [-sin(phi), cos(phi)], vertical axis = Z. All links appear in the
    plane in which they actually swing.
    """
    n  = int(params.get("n_links", 1))
    L0 = float(params["arm_length"])
    L1 = float(params["link_length"])
    pad = 0.05

    apply_theme()

    figure, (ax_top, ax_side) = plt.subplots(
        1, 2, figsize=(12, 6),
        gridspec_kw={"wspace": 0.35},
    )
    figure.patch.set_facecolor(color("figure"))

    # ------------------------------------------------------------------
    # Left panel: top-down XY view
    # ------------------------------------------------------------------
    top_lim = L0 + n * L1 + pad
    ax_top.set_xlim(-top_lim, top_lim)
    ax_top.set_ylim(-top_lim, top_lim)
    ax_top.set_aspect("equal")
    ax_top.set_xlabel("X [m]")
    ax_top.set_ylabel("Y [m]")
    ax_top.set_title("Top view", loc="left")
    style_axis(ax_top, grid_axis="both")
    ax_top.axhline(0, color=color("line"), linewidth=0.8)
    ax_top.axvline(0, color=color("line"), linewidth=0.8)
    theta_circle = np.linspace(0, 2 * np.pi, 200)
    ax_top.plot(L0 * np.cos(theta_circle), L0 * np.sin(theta_circle),
                color=color("grid"), linewidth=1, linestyle="--")
    ax_top.scatter([0], [0], color=color("text"), s=40, zorder=5)

    top_arm_line, = ax_top.plot([], [], "-", linewidth=3, color=color("blue"))
    top_arm_dot   = ax_top.plot([], [], "o", markersize=7, color=color("blue"))[0]
    top_link_lines = [ax_top.plot([], [], "-",  linewidth=2, color=link_color(k))[0] for k in range(n)]
    top_link_dots  = [ax_top.plot([], [], "o",  markersize=6, color=link_color(k))[0] for k in range(n)]
    top_time_text  = ax_top.text(0.03, 0.96, "", transform=ax_top.transAxes,
                                  verticalalignment="top", fontsize=9)

    # ------------------------------------------------------------------
    # Right panel: pendulum-following side view
    # ------------------------------------------------------------------
    side_lim = n * L1 + pad
    ax_side.set_xlim(-side_lim, side_lim)
    ax_side.set_ylim(-side_lim - 0.02, side_lim + 0.02)
    ax_side.set_aspect("equal")
    ax_side.set_xlabel("Arm-perp [m]")
    ax_side.set_ylabel("Z [m]")
    ax_side.set_title("Pendulum view", loc="left")
    style_axis(ax_side, grid_axis="both")
    ax_side.axhline(0, color=color("line"), linewidth=0.8)
    ax_side.axvline(0, color=color("line"), linewidth=0.8)
    ax_side.plot([0, 0], [0, n * L1], color=color("green"), linewidth=1,
                 linestyle="--", label="Upright")
    ax_side.scatter([0], [0], color=color("blue"), s=40, zorder=5)
    ax_side.legend(loc="upper right", fontsize=8)

    side_link_lines = [ax_side.plot([], [], "-", linewidth=3, color=link_color(k))[0] for k in range(n)]
    side_link_dots  = [ax_side.plot([], [], "o", markersize=7, color=link_color(k))[0] for k in range(n)]
    side_info_text  = ax_side.text(0.03, 0.96, "", transform=ax_side.transAxes,
                                    verticalalignment="top", fontsize=9)

    def update(frame: int):
        phi, thetas, _, _ = unpack_state(states[frame], n)
        joints = compute_link_joints(phi, thetas, params)
        # joints = [arm_tip, link1_tip, ..., linkN_tip]
        arm_tip = joints[0]

        # --- top view ---
        top_arm_line.set_data([0, arm_tip[0]], [0, arm_tip[1]])
        top_arm_dot.set_data([arm_tip[0]], [arm_tip[1]])
        prev = arm_tip
        for k in range(n):
            tip = joints[k + 1]
            top_link_lines[k].set_data([prev[0], tip[0]], [prev[1], tip[1]])
            top_link_dots[k].set_data([tip[0]], [tip[1]])
            prev = tip
        top_time_text.set_text(f"t = {frame * float(params['t_step']):.2f} s")

        # --- pendulum-following side view ---
        # Project all points onto arm-perpendicular (perp) and Z axes
        def _proj(pt):
            dp = pt - arm_tip
            return float(-np.sin(phi) * dp[0] + np.cos(phi) * dp[1]), float(dp[2])

        prev_perp, prev_z = 0.0, 0.0  # arm tip in this frame is origin
        for k in range(n):
            perp, z = _proj(joints[k + 1])
            side_link_lines[k].set_data([prev_perp, perp], [prev_z, z])
            side_link_dots[k].set_data([perp], [z])
            prev_perp, prev_z = perp, z

        tau_str = f"τ = {float(inputs[min(frame, len(inputs)-1)]):.2f} Nm"
        theta_strs = "\n".join(f"θ{k+1} = {np.degrees(thetas[k]):.1f}°" for k in range(n))
        side_info_text.set_text(f"{theta_strs}\n{tau_str}")

        artists = [top_arm_line, top_arm_dot, top_time_text, side_info_text]
        artists += top_link_lines + top_link_dots + side_link_lines + side_link_dots
        return artists

    anim = animation.FuncAnimation(
        figure,
        update,
        frames=len(states),
        interval=int(1000.0 * float(params["t_step"])),
        blit=False,
    )
    return anim


def save_visual_outputs(
    states: np.ndarray,
    inputs: np.ndarray,
    time_grid: np.ndarray,
    solve_times: np.ndarray,
    output_directory: Path,
    params: Dict[str, Any],
    save_animation: bool = True,
) -> None:
    summary_fig = plot_closed_loop_results(time_grid, states, inputs, params)
    summary_path = output_directory / "summary_plots.png"
    summary_fig.savefig(summary_path, dpi=150)
    plt.close(summary_fig)
    print(f"Saved summary plots to {summary_path}")

    if solve_times.size > 0:
        timing_fig = plot_timing_results(solve_times, params)
        timing_path = output_directory / "solver_timing.png"
        timing_fig.savefig(timing_path, dpi=150)
        plt.close(timing_fig)
        print(f"Saved timing plot to {timing_path}")

    if not save_animation:
        plt.close("all")
        return

    print("Saving animation...")
    anim = animate_furuta(states, inputs, params)
    gif_path = output_directory / str(params["gif_filename"])
    try:
        writer = animation.PillowWriter(fps=int(round(1.0 / float(params["t_step"]))))
        anim.save(str(gif_path), writer=writer)
        print(f"Animation saved to {gif_path}")
    except Exception as exc:
        print(f"GIF export failed: {exc}")
    plt.close("all")


# ---------------------------------------------------------------------------
# Output directory
# ---------------------------------------------------------------------------

def get_output_directory(params: Dict[str, Any], output_dir: Path = None) -> Path:
    if output_dir is not None:
        return output_dir
    return PROJECT_ROOT / "data" / "Furuta"


def get_sweep_root(output_dir: Path = None) -> Path:
    if output_dir is not None:
        return output_dir
    return PROJECT_ROOT / "data" / "tests" / "Furuta"


# ---------------------------------------------------------------------------
# Simulation loop
# ---------------------------------------------------------------------------

def initialize_closed_loop(
    horizon_override: int = None,
    control_interval_override_s: float = None,
    code_export_directory_override: str = None,
    n_links: int = None,
) -> Tuple[Dict[str, Any], Any, Any, np.ndarray]:
    params = get_default_parameters(n_links if n_links is not None else 1)
    if horizon_override is not None:
        params["n_horizon"] = int(horizon_override)
    if control_interval_override_s is not None:
        params["t_step"] = float(control_interval_override_s)
    if code_export_directory_override is not None:
        params["code_export_directory"] = code_export_directory_override

    mpc = template_mpc(params)
    sim = template_simulator(params)

    n = int(params["n_links"])
    # Asymmetric initial angles break symmetry so Coriolis forces differ per link
    thetas_init = [float(np.pi - 0.10 - 0.05 * k) for k in range(n)]
    initial_state = pack_state(0.0, thetas_init, 0.0, [0.0] * n).reshape(-1)
    sim.set_initial_state(initial_state)
    x0 = initial_state.reshape(-1, 1)
    return params, mpc, sim, x0


def execute_closed_loop(
    params: Dict[str, Any],
    output_directory: Path,
    save_visuals: bool = True,
    save_animation: bool = True,
    print_steps: bool = True,
    print_summary: bool = True,
) -> Dict[str, Any]:
    """Run one closed-loop simulation and return results dict."""
    p, mpc, sim, x0 = initialize_closed_loop(
        horizon_override=int(params["n_horizon"]),
        control_interval_override_s=float(params["t_step"]),
        code_export_directory_override=str(params["code_export_directory"]),
        n_links=int(params.get("n_links", 1)),
    )

    states_log: List[np.ndarray] = [x0.reshape(-1).copy()]
    inputs_log: List[float] = []
    solve_times: List[float] = []
    wall_start = time.perf_counter()

    trajectory_rows: List[Dict[str, Any]] = [
        _build_log_row(0, 0.0, 0.0, float("nan"), float("nan"), x0, params)
    ]

    x_current = x0.copy()
    max_steps = int(params["simulation_steps"])
    hold_steps = max(1, int(round(float(params["balance_hold_time_s"]) / float(params["t_step"]))))
    balanced_steps = 0

    if print_summary:
        print(f"Running {params['system_label']}...")
        print(f"Output: {output_directory}")

    for step in range(max_steps):
        u_current, solve_time = _timed_make_step(mpc, x_current, suppress_output=not print_steps)
        solve_times.append(solve_time)

        tau = float(u_current[0, 0])

        # Enforce arm velocity limit in the simulator for multi-link systems.
        # (Single-link OCP already keeps arm velocity within bounds without a sim clamp.)
        # Hard clamp: zero accelerating torque when arm is clearly over its limit.
        _n_lk = int(params["n_links"])
        if _n_lk > 1:
            _dphi_now = float(np.asarray(x_current, dtype=float).reshape(-1)[_n_lk + 1])
            _arm_lim  = float(params["arm_vel_limit"])
            if abs(_dphi_now) > _arm_lim:
                if (_dphi_now > 0 and tau > 0) or (_dphi_now < 0 and tau < 0):
                    tau = 0.0
                    u_current = np.array([[tau]], dtype=float)

        wall_elapsed = time.perf_counter() - wall_start
        sim_time = step * float(params["t_step"])

        if print_steps:
            n_lk = int(params["n_links"])
            phi, thetas, dphi, _ = unpack_state(x_current, n_lk)
            theta_parts = " | ".join(
                f"θ{k+1}={np.degrees(np.arctan2(np.sin(thetas[k]), np.cos(thetas[k]))):+7.2f}°"
                for k in range(n_lk)
            )
            print(
                f"step {step+1:03d} | sim={sim_time:6.2f}s | wall={wall_elapsed:7.2f}s | "
                f"solve={1000.0*solve_time:8.3f}ms | tau={tau:+7.3f}Nm | "
                f"{theta_parts} | dφ={dphi:+7.3f}rad/s"
            )

        x_current = np.asarray(sim.make_step(u_current), dtype=float).reshape(-1, 1)
        states_log.append(x_current.reshape(-1).copy())
        inputs_log.append(tau)
        trajectory_rows.append(
            _build_log_row(
                step=step + 1,
                sim_time=(step + 1) * float(params["t_step"]),
                wall_elapsed=time.perf_counter() - wall_start,
                solve_time=solve_time,
                tau=tau,
                state=x_current,
                params=params,
            )
        )

        if _state_within_balance_thresholds(x_current, int(params["n_links"])):
            balanced_steps += 1
        else:
            balanced_steps = 0

        if balanced_steps >= hold_steps:
            break

    states       = np.array(states_log, dtype=float)
    inputs       = np.array(inputs_log, dtype=float)
    solve_arr    = np.array(solve_times, dtype=float)
    time_grid    = np.arange(states.shape[0], dtype=float) * float(params["t_step"])
    conv_metrics = compute_convergence_metrics(states, params)
    timing       = compute_timing_metrics(solve_arr, float(params["t_step"]))

    output_directory.mkdir(parents=True, exist_ok=True)
    csv_path = save_time_series_csv(trajectory_rows, output_directory)

    if print_summary:
        n_lk = int(params["n_links"])
        phi, thetas, dphi, dthetas = unpack_state(states[-1], n_lk)
        theta_summary = " ".join(f"θ{k+1}={np.degrees(thetas[k]):.2f}°" for k in range(n_lk))
        dtheta_summary = " ".join(f"dθ{k+1}={dthetas[k]:.3f}rad/s" for k in range(n_lk))
        print(f"\nFinal state: {theta_summary} dphi={dphi:.3f}rad/s {dtheta_summary}")
        print(f"Converged: {bool(conv_metrics['converged'])}")
        if conv_metrics["converged"]:
            print(f"Convergence time: {conv_metrics['convergence_time_s']:.2f} s")
        print()
        _print_timing_summary(solve_arr, float(params["t_step"]), "All solves")
        print(f"Saved CSV to {csv_path}")

    if save_visuals:
        save_visual_outputs(states, inputs, time_grid, solve_arr, output_directory, params, save_animation=save_animation)

    return {
        "params":           params,
        "states":           states,
        "inputs":           inputs,
        "time_grid":        time_grid,
        "solve_times":      solve_arr,
        "csv_path":         csv_path,
        "convergence":      conv_metrics,
        "timing":           timing,
    }


# ---------------------------------------------------------------------------
# Sweep infrastructure
# ---------------------------------------------------------------------------

SWEEP_CSV_COLUMNS = [
    "control_interval_ms", "control_interval_s", "horizon", "horizon_time_s",
    "score", "status", "csv_path", "converged", "convergence_time_s",
    "max_arm_velocity_rad_s", "max_link_velocity_rad_s",
    "avg_solve_ms", "median_solve_ms", "p95_solve_ms", "p99_solve_ms", "max_solve_ms",
    "deadline_ms", "missed_deadlines", "real_time_safe", "error_message",
]


def compute_control_interval_score(rows: List[Dict[str, Any]]) -> None:
    """Hard-filter then score rows in-place. Lower score is better.

    Hard filters:
      - max_solve_ms >= control_interval_ms  (can't keep up on hardware)
      - max_arm_velocity_rad_s > arm_vel_limit * ARM_VEL_EXCURSION_FACTOR  (arm uncontrolled)

    Score = norm(convergence_time_s) + norm(p95_solve_ms)
    """
    params = get_default_parameters()
    arm_vel_hard_limit = float(params["arm_vel_limit"]) * ARM_VEL_EXCURSION_FACTOR

    feasible = []
    for row in rows:
        if row.get("status") != "success":
            continue
        if not np.isfinite(float(row["convergence_time_s"])):
            continue
        if float(row["max_solve_ms"]) >= float(row["control_interval_ms"]):
            continue
        if float(row["max_arm_velocity_rad_s"]) > arm_vel_hard_limit:
            continue
        feasible.append(row)

    if not feasible:
        return

    conv_vals = np.array([float(r["convergence_time_s"]) for r in feasible])
    p95_vals  = np.array([float(r["p95_solve_ms"])       for r in feasible])
    conv_range = float(conv_vals.max() - conv_vals.min())
    p95_range  = float(p95_vals.max() - p95_vals.min())

    for row, cv, pv in zip(feasible, conv_vals, p95_vals):
        norm_conv = (cv - conv_vals.min()) / conv_range if conv_range > 0 else 0.0
        norm_p95  = (pv - p95_vals.min()) / p95_range  if p95_range  > 0 else 0.0
        row["score"] = float(norm_conv + norm_p95)


def get_top_rows(rows: List[Dict[str, Any]], limit: int = 10) -> List[Dict[str, Any]]:
    return sorted(
        (r for r in rows if r.get("status") == "success" and np.isfinite(float(r.get("score", float("nan"))))),
        key=lambda r: float(r["score"]),
    )[:limit]


def _run_single_sweep_sim(
    control_interval_ms: int,
    horizon: int,
    sweep_root: Path,
) -> Dict[str, Any]:
    """Run one simulation for the sweep matrix. Returns a summary dict."""
    t_step = control_interval_ms / 1000.0
    interval_dir = sweep_root / f"{control_interval_ms:03d}ms"
    horizon_dir  = interval_dir / f"horizon_{horizon:03d}"
    horizon_dir.mkdir(parents=True, exist_ok=True)

    code_dir = str(PROJECT_ROOT / "c_generated_code" / f"furuta_ocp_{control_interval_ms}ms_N{horizon}")

    base: Dict[str, Any] = {
        "control_interval_ms": control_interval_ms,
        "control_interval_s":  t_step,
        "horizon":             horizon,
        "horizon_time_s":      horizon * t_step,
        "score":               float("nan"),
        "status":              "error",
        "csv_path":            "",
        "converged":           0,
        "convergence_time_s":  float("nan"),
        "max_arm_velocity_rad_s":  float("nan"),
        "max_link_velocity_rad_s": float("nan"),
        "avg_solve_ms":    float("nan"),
        "median_solve_ms": float("nan"),
        "p95_solve_ms":    float("nan"),
        "p99_solve_ms":    float("nan"),
        "max_solve_ms":    float("nan"),
        "deadline_ms":     float(control_interval_ms),
        "missed_deadlines": 0,
        "real_time_safe":   False,
        "error_message":    "",
    }

    try:
        params = get_default_parameters()
        params["n_horizon"] = horizon
        params["t_step"]    = t_step
        params["code_export_directory"] = code_dir

        result = execute_closed_loop(
            params,
            horizon_dir,
            save_visuals=True,
            save_animation=False,
            print_steps=False,
            print_summary=False,
        )

        states   = result["states"]
        timing   = result["timing"]
        conv     = result["convergence"]

        n_lk = int(result["params"]["n_links"])
        dphi_col = n_lk + 1
        dtheta_cols = [n_lk + 2 + k for k in range(n_lk)]

        base["status"]             = "success"
        base["csv_path"]           = str(result["csv_path"])
        base["converged"]          = int(conv["converged"])
        base["convergence_time_s"] = float(conv["convergence_time_s"])
        base["max_arm_velocity_rad_s"]  = float(np.max(np.abs(states[:, dphi_col])))
        base["max_link_velocity_rad_s"] = float(np.max([np.max(np.abs(states[:, c])) for c in dtheta_cols]))
        base["avg_solve_ms"]       = float(timing["avg_ms"])
        base["median_solve_ms"]    = float(timing["median_ms"])
        base["p95_solve_ms"]       = float(timing["p95_ms"])
        base["p99_solve_ms"]       = float(timing["p99_ms"])
        base["max_solve_ms"]       = float(timing["max_ms"])
        base["deadline_ms"]        = float(timing["deadline_ms"])
        base["missed_deadlines"]   = int(timing["missed_deadlines"])
        base["real_time_safe"]     = bool(timing["real_time_safe"])

    except Exception as exc:
        base["error_message"] = str(exc)
        print(f"  ERROR interval={control_interval_ms}ms horizon={horizon}: {exc}")

    return base


def sweep_control_intervals(
    sweep_start: int, sweep_stop: int, sweep_step: int,
    ci_start_ms: int, ci_stop_ms: int, ci_step_ms: int,
    output_dir: Path = None,
) -> None:
    sweep_root = get_sweep_root(output_dir)
    sweep_root.mkdir(parents=True, exist_ok=True)

    control_intervals = list(range(ci_start_ms, ci_stop_ms + 1, ci_step_ms))
    horizons          = list(range(sweep_start, sweep_stop + 1, sweep_step))
    total = len(control_intervals) * len(horizons)
    print(f"Sweep: {len(control_intervals)} control intervals × {len(horizons)} horizons = {total} runs")

    all_rows: List[Dict[str, Any]] = []
    run = 0
    for ci_ms in control_intervals:
        for N in horizons:
            run += 1
            print(f"[{run}/{total}] interval={ci_ms}ms  horizon={N}", end="  ", flush=True)
            row = _run_single_sweep_sim(ci_ms, N, sweep_root)
            all_rows.append(row)
            print("✓" if row["status"] == "success" else "✗")

    summary_path = sweep_root / "control_interval_sweep_summary.csv"
    with summary_path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=SWEEP_CSV_COLUMNS)
        writer.writeheader()
        writer.writerows(all_rows)

    print(f"\nSweep complete. Raw data saved to {summary_path}")
    print(f"Run `python3 main.py --analyze-sweep-results` to score and generate reports.")


def analyze_control_interval_sweep(output_dir: Path = None) -> None:
    sweep_root   = get_sweep_root(output_dir)
    summary_path = sweep_root / "control_interval_sweep_summary.csv"
    if not summary_path.exists():
        raise FileNotFoundError(f"No sweep summary found at {summary_path}. Run sweep first.")

    rows: List[Dict[str, Any]] = []
    with summary_path.open(newline="") as f:
        for raw in csv.DictReader(f):
            parsed: Dict[str, Any] = {}
            for k, v in raw.items():
                try:
                    parsed[k] = float(v)
                except (ValueError, TypeError):
                    parsed[k] = v
            parsed["score"] = float("nan")
            rows.append(parsed)

    compute_control_interval_score(rows)

    # Re-save with scores
    with summary_path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=SWEEP_CSV_COLUMNS)
        writer.writeheader()
        writer.writerows(rows)

    top_rows = get_top_rows(rows, limit=10)
    feasible = [r for r in rows if r.get("status") == "success" and np.isfinite(float(r.get("score", float("nan"))))]

    print(f"\nFeasible configurations: {len(feasible)} / {len(rows)}")
    print(f"\nTop-10 configurations:")
    print(f"{'Rank':>4}  {'Interval':>10}  {'N':>4}  {'Score':>8}  {'Conv(s)':>8}  {'P95(ms)':>8}  {'MaxSolve':>10}")
    print("-" * 65)
    for rank, row in enumerate(top_rows, 1):
        print(
            f"{rank:>4}  {int(row['control_interval_ms']):>8}ms  {int(row['horizon']):>4}  "
            f"{float(row['score']):>8.4f}  {float(row['convergence_time_s']):>8.2f}  "
            f"{float(row['p95_solve_ms']):>8.3f}  {float(row['max_solve_ms']):>10.3f}"
        )

    # Save heatmaps
    heatmap_path = plot_sweep_heatmaps(rows, sweep_root)
    print(f"\nSaved heatmaps to {heatmap_path}")

    # Save top-10 overlay
    overlay_path = plot_top_combinations(rows, sweep_root)
    print(f"Saved top-10 overlay to {overlay_path}")

    # Save markdown summary
    md_path = save_sweep_summary_markdown(rows, top_rows, sweep_root)
    print(f"Saved markdown summary to {md_path}")


# ---------------------------------------------------------------------------
# Sweep plots
# ---------------------------------------------------------------------------

def plot_sweep_heatmaps(rows: List[Dict[str, Any]], output_directory: Path) -> Path:
    import matplotlib.colors as mcolors

    control_intervals = sorted({int(r["control_interval_ms"]) for r in rows})
    horizons          = sorted({int(r["horizon"]) for r in rows})

    def make_matrix(key: str, fallback: float = float("nan")) -> np.ndarray:
        M = np.full((len(horizons), len(control_intervals)), float("nan"))
        ci_idx = {v: i for i, v in enumerate(control_intervals)}
        h_idx  = {v: i for i, v in enumerate(horizons)}
        for row in rows:
            if row.get("status") != "success":
                continue
            ci = int(row["control_interval_ms"])
            h  = int(row["horizon"])
            try:
                M[h_idx[h], ci_idx[ci]] = float(row[key])
            except (KeyError, ValueError):
                pass
        return M

    conv_M  = make_matrix("convergence_time_s")
    arm_M   = make_matrix("max_arm_velocity_rad_s")
    p95_M   = make_matrix("p95_solve_ms")
    score_M = make_matrix("score")

    figure, axes = plt.subplots(2, 2, figsize=(14, 10))
    axes = axes.flatten()

    specs = [
        (conv_M,  "Convergence time [s]",    "YlOrRd"),
        (arm_M,   "Max arm velocity [rad/s]", "YlOrRd"),
        (p95_M,   "P95 solve time [ms]",      "YlOrRd"),
        (score_M, "Score (lower is better)",  "RdYlGn_r"),
    ]

    for ax, (M, title, cmap) in zip(axes, specs):
        im = ax.imshow(M, aspect="auto", cmap=cmap, origin="lower",
                       extent=[control_intervals[0] - 5, control_intervals[-1] + 5,
                                horizons[0] - 2.5, horizons[-1] + 2.5])
        ax.set_xlabel("Control interval [ms]")
        ax.set_ylabel("Horizon N")
        ax.set_title(title)
        plt.colorbar(im, ax=ax)

    figure.tight_layout()
    path = output_directory / "control_interval_sweep_heatmaps.png"
    figure.savefig(path, dpi=150)
    plt.close(figure)
    return path


def plot_top_combinations(rows: List[Dict[str, Any]], output_directory: Path) -> Path:
    top_rows = get_top_rows(rows, limit=10)
    if not top_rows:
        return output_directory / "control_interval_sweep_top10_overlay.png"

    figure, axes = plt.subplots(4, 1, figsize=(12, 13), sharex=False)
    figure.subplots_adjust(hspace=0.10)

    interval_values = sorted({int(r["control_interval_ms"]) for r in top_rows})
    cmap = plt.cm.get_cmap("tab10", max(1, len(interval_values)))
    color_lookup = {iv: cmap(i) for i, iv in enumerate(interval_values)}

    metric_specs = [
        ("convergence_time_s",    "Convergence time [s]"),
        ("max_arm_velocity_rad_s","Max arm velocity [rad/s]"),
        ("p95_solve_ms",          "P95 solve time [ms]"),
        ("max_solve_ms",          "Max solve time [ms]"),
    ]

    for ax, (key, ylabel) in zip(axes, metric_specs):
        for rank, row in enumerate(top_rows, 1):
            ci  = int(row["control_interval_ms"])
            N   = int(row["horizon"])
            val = float(row[key]) if np.isfinite(float(row.get(key, float("nan")))) else None
            if val is None:
                continue
            ax.scatter([N], [val], color=color_lookup[ci], s=80, zorder=3)
            ax.annotate(
                f"#{rank}\n{ci}ms",
                (N, val),
                textcoords="offset points", xytext=(5, 3),
                fontsize=7, color=color_lookup[ci],
            )
        ax.set_ylabel(ylabel)
        ax.grid(True, alpha=0.3)

    axes[0].set_title("Top-10 Furuta Pendulum Sweep Configurations")
    axes[-1].set_xlabel("Prediction horizon N")

    handles = [
        plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=color_lookup[iv],
                   markersize=8, label=f"{iv} ms")
        for iv in interval_values
    ]
    axes[0].legend(handles=handles, title="Control interval", loc="upper right", fontsize=8)

    figure.tight_layout()
    path = output_directory / "control_interval_sweep_top10_overlay.png"
    figure.savefig(path, dpi=150)
    plt.close(figure)
    return path


def save_sweep_summary_markdown(
    rows: List[Dict[str, Any]],
    top_rows: List[Dict[str, Any]],
    output_directory: Path,
) -> Path:
    feasible    = [r for r in rows if r.get("status") == "success" and np.isfinite(float(r.get("score", float("nan"))))]
    real_time   = [r for r in feasible if int(r.get("real_time_safe", 0)) == 1]
    converged   = [r for r in real_time if int(r.get("converged", 0)) == 1]

    lines = [
        "# Furuta Pendulum — Sweep Summary",
        "",
        "## Overview",
        "",
        f"- Total configurations tested: {len(rows)}",
        f"- Feasible (passed hard filters): {len(feasible)} / {len(rows)}",
        f"- Real-time safe: {len(real_time)}",
        f"- Converged and real-time-safe: {len(converged)}",
        "",
        "## Scoring",
        "",
        "Hard filters applied before scoring:",
        "- `max_solve_ms >= control_interval_ms` — excluded (can't run on hardware)",
        f"- `max_arm_velocity_rad_s > arm_vel_limit × {ARM_VEL_EXCURSION_FACTOR}` — excluded (arm uncontrolled)",
        "",
        "Score = `norm(convergence_time_s) + norm(p95_solve_ms)` — lower is better.",
        "",
        "## Top-10 Configurations",
        "",
        "| Rank | Interval | N | Score | Conv (s) | P95 (ms) | Max solve (ms) | RT safe |",
        "|------|----------|---|-------|----------|----------|----------------|---------|",
    ]

    for rank, row in enumerate(top_rows, 1):
        lines.append(
            f"| {rank} | {int(row['control_interval_ms'])} ms | {int(row['horizon'])} | "
            f"{float(row['score']):.4f} | {float(row['convergence_time_s']):.2f} | "
            f"{float(row['p95_solve_ms']):.3f} | {float(row['max_solve_ms']):.3f} | "
            f"{'✓' if int(row.get('real_time_safe', 0)) else '✗'} |"
        )

    if top_rows:
        best = top_rows[0]
        lines += [
            "",
            "## Recommendation",
            "",
            f"Best configuration: **{int(best['control_interval_ms'])} ms control interval, N = {int(best['horizon'])}**",
            f"- Convergence time: {float(best['convergence_time_s']):.2f} s",
            f"- P95 solve time: {float(best['p95_solve_ms']):.3f} ms",
            f"- Max solve time: {float(best['max_solve_ms']):.3f} ms",
        ]

    path = output_directory / "control_interval_sweep_summary.md"
    path.write_text("\n".join(lines))
    return path


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    args = parse_args()

    n_links = int(args.n_links)

    if args.prepare_runtime:
        params = get_default_parameters(n_links)
        if args.horizon_override is not None:
            params["n_horizon"] = int(args.horizon_override)
        if args.control_interval_override_ms is not None:
            params["t_step"] = float(args.control_interval_override_ms) / 1000.0
        template_mpc(params)
        print(f"Runtime assets prepared for {params['system_label']}")
        return

    if args.postprocess_only:
        output_dir = args.output_dir if args.output_dir is not None else PROJECT_ROOT / "data" / "Furuta"
        output_dir.mkdir(parents=True, exist_ok=True)
        csv_path = args.csv if args.csv is not None else output_dir / "time_series.csv"
        if not csv_path.exists():
            raise FileNotFoundError(f"CSV not found: {csv_path}")
        params = get_default_parameters(n_links)
        states, inputs, time_grid, solve_times = load_time_series_csv(csv_path)
        save_visual_outputs(states, inputs, time_grid, solve_times, output_dir, params, save_animation=True)
        return

    if args.sweep_control_intervals:
        sweep_control_intervals(
            sweep_start=args.sweep_start,
            sweep_stop=args.sweep_stop,
            sweep_step=args.sweep_step,
            ci_start_ms=args.control_interval_start_ms,
            ci_stop_ms=args.control_interval_stop_ms,
            ci_step_ms=args.control_interval_step_ms,
            output_dir=args.output_dir,
        )
        return

    if args.analyze_sweep_results:
        analyze_control_interval_sweep(output_dir=args.output_dir)
        return

    # Default: single run
    params = get_default_parameters(n_links)
    if args.horizon_override is not None:
        params["n_horizon"] = int(args.horizon_override)
    if args.control_interval_override_ms is not None:
        params["t_step"] = float(args.control_interval_override_ms) / 1000.0
    output_dir = get_output_directory(params, args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    execute_closed_loop(
        params,
        output_dir,
        save_visuals=True,
        save_animation=True,
        print_steps=True,
        print_summary=True,
    )


if __name__ == "__main__":
    main()
