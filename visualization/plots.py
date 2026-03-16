"""Diagnostic and timing plots for closed-loop MPC results."""
from __future__ import annotations

import logging
from pathlib import Path
from typing import Any, Dict, Optional, Tuple

import matplotlib.pyplot as plt
import numpy as np
from matplotlib import animation

from constants import (
    FIG_SIZE_ANIMATION,
    FIG_SIZE_DIAGNOSTIC,
    FIG_SIZE_TIMING,
    GRID_ALPHA,
    PLOT_DPI,
)

logger = logging.getLogger(__name__)


def _s_to_ms(seconds: float) -> float:
    return seconds * 1000.0


def plot_closed_loop_results(
    time_grid: np.ndarray,
    states: np.ndarray,
    inputs: np.ndarray,
    aux_history: Dict[str, np.ndarray],
    params: Dict[str, Any],
) -> Tuple[plt.Figure, np.ndarray]:
    """Create the 5-panel diagnostic plot for a closed-loop run."""
    n_links = int(params["n_links"])
    force_time = time_grid[:-1]
    theta = states[:, 1 : 1 + n_links]

    figure, axes = plt.subplots(5, 1, figsize=FIG_SIZE_DIAGNOSTIC, sharex=True)

    axes[0].plot(time_grid, aux_history["kinetic_energy"], linewidth=2.0, color="tab:blue")
    axes[0].set_ylabel("Kinetic [J]")
    axes[0].grid(True, alpha=GRID_ALPHA)

    axes[1].plot(time_grid, aux_history["potential_energy"], linewidth=2.0, color="tab:orange")
    axes[1].set_ylabel("Potential [J]")
    axes[1].grid(True, alpha=GRID_ALPHA)

    axes[2].plot(time_grid, aux_history["energy_error"], linewidth=2.0, color="tab:green")
    axes[2].axhline(0.0, color="black", linewidth=1.0, linestyle="--")
    axes[2].set_ylabel("Energy Err [J]")
    axes[2].grid(True, alpha=GRID_ALPHA)

    for idx in range(n_links):
        axes[3].plot(time_grid, theta[:, idx], label=rf"$\theta_{idx + 1}$", linewidth=2.0)
    axes[3].axhline(0.0, color="black", linewidth=1.0, linestyle="--")
    axes[3].set_ylabel("Angles [rad]")
    axes[3].legend(loc="upper right")
    axes[3].grid(True, alpha=GRID_ALPHA)

    axes[4].step(force_time, inputs, where="post", linewidth=2.0, color="tab:red")
    axes[4].set_ylabel("Force [N]")
    axes[4].set_xlabel("Time [s]")
    axes[4].grid(True, alpha=GRID_ALPHA)

    figure.suptitle(params["system_label"])
    figure.tight_layout()
    return figure, axes


def plot_timing_results(solve_times: np.ndarray, params: Dict[str, Any]) -> plt.Figure:
    """Plot per-step solver time against the control deadline."""
    figure, axis = plt.subplots(figsize=FIG_SIZE_TIMING)
    step_index = np.arange(1, solve_times.size + 1)
    deadline_ms = _s_to_ms(float(params["t_step"]))

    axis.plot(step_index, _s_to_ms(solve_times), marker="o", linewidth=1.8, color="tab:purple")
    axis.axhline(deadline_ms, color="tab:red", linestyle="--", linewidth=1.2, label="deadline")
    axis.set_xlabel("MPC solve index")
    axis.set_ylabel("Solve time [ms]")
    axis.set_title(f"Solver Timing: {params['system_label']}")
    axis.grid(True, alpha=GRID_ALPHA)
    axis.legend(loc="upper right")
    figure.tight_layout()
    return figure


def animate_closed_loop(
    states: np.ndarray,
    inputs: np.ndarray,
    params: Dict[str, Any],
    solve_times: Optional[np.ndarray] = None,
) -> animation.FuncAnimation:
    """Animate the cart and pendulum links using Matplotlib only."""
    from template_model import compute_link_points, unpack_state
    from matplotlib.patches import Circle, Rectangle

    total_length = float(np.sum(params["link_lengths"]))
    x_limit = float(params["cart_position_limit"]) + total_length + float(params["track_padding"])
    y_limit = total_length + 0.35

    figure, axis = plt.subplots(figsize=FIG_SIZE_ANIMATION)
    axis.set_xlim(-x_limit, x_limit)
    axis.set_ylim(-y_limit, y_limit)
    axis.set_aspect("equal")
    axis.grid(True, alpha=GRID_ALPHA)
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
    pos_text = axis.text(0.02, 0.81, "", transform=axis.transAxes, va="top")
    solver_text = axis.text(0.02, 0.74, "", transform=axis.transAxes, va="top")

    def initialize() -> Tuple[Any, ...]:
        link_line.set_data([], [])
        time_text.set_text("")
        force_text.set_text("")
        pos_text.set_text("")
        solver_text.set_text("")
        return cart, left_wheel, right_wheel, link_line, time_text, force_text, pos_text, solver_text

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
        pos_text.set_text(f"x = {pos:+6.2f} m")
        if solve_times is not None and frame < len(solve_times):
            solver_text.set_text(f"solver = {_s_to_ms(solve_times[frame]):5.1f} ms")
        else:
            solver_text.set_text("")
        return cart, left_wheel, right_wheel, link_line, time_text, force_text, pos_text, solver_text

    return animation.FuncAnimation(
        figure,
        update,
        init_func=initialize,
        frames=states.shape[0],
        interval=_s_to_ms(float(params["t_step"])),
        blit=True,
        repeat=False,
    )


def save_visual_outputs(
    states: np.ndarray,
    inputs: np.ndarray,
    time_grid: np.ndarray,
    solve_times: np.ndarray,
    aux_history: Dict[str, np.ndarray],
    output_directory: Path,
    params: Dict[str, Any],
    save_animation: bool = True,
    quiet: bool = False,
) -> None:
    """Save summary plots, timing plots, and GIF animation."""
    try:
        summary_figure, _ = plot_closed_loop_results(time_grid, states, inputs, aux_history, params)
        summary_plot_path = output_directory / "summary_plots.png"
        summary_figure.savefig(summary_plot_path, dpi=PLOT_DPI)
        if not quiet:
            print(f"Saved summary plots to {summary_plot_path}")
    except Exception as exc:
        logger.warning("Failed to save summary plots: %s", exc)

    try:
        timing_figure = plot_timing_results(solve_times, params)
        timing_plot_path = output_directory / "solver_timing.png"
        timing_figure.savefig(timing_plot_path, dpi=PLOT_DPI)
        if not quiet:
            print(f"Saved solver timing plot to {timing_plot_path}")
    except Exception as exc:
        logger.warning("Failed to save timing plot: %s", exc)

    if not save_animation:
        plt.close("all")
        return

    if not quiet:
        print(f"Saving animation to {params['gif_filename']} if PillowWriter is available...")
    animation_object = animate_closed_loop(states, inputs, params, solve_times=solve_times)
    try:
        gif_path = output_directory / str(params["gif_filename"])
        animation_object.save(str(gif_path), writer=animation.PillowWriter(fps=int(round(1.0 / float(params["t_step"])))))
        if not quiet:
            print(f"Animation saved to {gif_path}")
    except Exception as exc:
        if not quiet:
            print(f"GIF export failed: {exc}")
            print("GIF export failed; plots and CSV were still saved.")

    plt.close("all")
