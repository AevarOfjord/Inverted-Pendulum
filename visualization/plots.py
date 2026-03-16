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
from visualization.theme import add_figure_header, apply_theme, color, link_color, reserve_header_space, style_axis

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
    apply_theme()
    n_links = int(params["n_links"])
    force_time = time_grid[:-1]
    theta = states[:, 1 : 1 + n_links]
    total_energy = aux_history["kinetic_energy"] + aux_history["potential_energy"]

    figure, axes = plt.subplots(5, 1, figsize=FIG_SIZE_DIAGNOSTIC, sharex=True)
    add_figure_header(
        figure,
        str(params["system_label"]),
        "Closed-loop energy, state, and control traces.",
        layout="default",
    )

    axes[0].plot(time_grid, aux_history["kinetic_energy"], linewidth=2.4, color=color("blue"), label="Kinetic")
    axes[0].plot(time_grid, aux_history["potential_energy"], linewidth=2.2, color=color("teal"), label="Potential")
    axes[0].plot(time_grid, total_energy, linewidth=1.4, color=color("muted"), alpha=0.9, label="Total")
    axes[0].fill_between(time_grid, total_energy, color=color("blue"), alpha=0.06)
    axes[0].set_ylabel("Energy [J]")
    axes[0].legend(loc="upper right", ncol=3)
    style_axis(axes[0])

    axes[1].plot(time_grid, aux_history["energy_error"], linewidth=2.2, color=color("green"))
    axes[1].fill_between(time_grid, aux_history["energy_error"], 0.0, color=color("green"), alpha=0.10)
    axes[1].axhline(0.0, color=color("line"), linewidth=1.0, linestyle="--")
    axes[1].set_ylabel("Energy Err [J]")
    style_axis(axes[1])

    angle_axis = axes[2]
    for idx in range(n_links):
        angle_axis.plot(time_grid, theta[:, idx], label=rf"$\theta_{idx + 1}$", linewidth=2.0, color=link_color(idx))
    angle_axis.axhline(0.0, color=color("line"), linewidth=1.0, linestyle="--")
    angle_axis.set_ylabel("Angles [rad]")
    angle_axis.legend(loc="upper right", ncol=min(4, n_links))
    style_axis(angle_axis)

    cart_position = states[:, 0]
    axes[3].plot(time_grid, cart_position, linewidth=2.2, color=color("indigo"))
    axes[3].fill_between(time_grid, cart_position, 0.0, color=color("indigo"), alpha=0.10)
    axes[3].axhline(0.0, color=color("line"), linewidth=1.0, linestyle="--")
    axes[3].set_ylabel("Cart [m]")
    style_axis(axes[3])

    axes[4].step(force_time, inputs, where="post", linewidth=2.2, color=color("orange"))
    axes[4].fill_between(force_time, inputs, step="post", color=color("orange"), alpha=0.10)
    axes[4].set_ylabel("Force [N]")
    axes[4].set_xlabel("Time [s]")
    style_axis(axes[4])
    reserve_header_space(figure, layout="default")
    return figure, axes


def plot_timing_results(solve_times: np.ndarray, params: Dict[str, Any]) -> plt.Figure:
    """Plot per-step solver time against the control deadline."""
    apply_theme()
    figure, axis = plt.subplots(figsize=FIG_SIZE_TIMING)
    step_index = np.arange(1, solve_times.size + 1)
    deadline_ms = _s_to_ms(float(params["t_step"]))
    solve_ms = _s_to_ms(solve_times)

    add_figure_header(
        figure,
        f"Solver Timing: {params['system_label']}",
        "Per-step solve latency against the control deadline.",
        layout="compact",
    )
    axis.plot(step_index, solve_ms, marker="o", markersize=4.0, linewidth=2.0, color=color("blue"))
    axis.fill_between(step_index, solve_ms, color=color("blue"), alpha=0.10)
    axis.axhline(deadline_ms, color=color("red"), linestyle="--", linewidth=1.4, label="Deadline")
    axis.set_xlabel("MPC solve index")
    axis.set_ylabel("Solve time [ms]")
    style_axis(axis, grid_axis="both")
    axis.legend(loc="upper right")
    reserve_header_space(figure, layout="compact")
    return figure


def animate_closed_loop(
    states: np.ndarray,
    inputs: np.ndarray,
    params: Dict[str, Any],
    solve_times: Optional[np.ndarray] = None,
) -> animation.FuncAnimation:
    """Animate the cart and pendulum links using Matplotlib only."""
    from template_model import compute_link_points, unpack_state
    from matplotlib.patches import Circle, FancyBboxPatch

    apply_theme()

    total_length = float(np.sum(params["link_lengths"]))
    x_limit = float(params["cart_position_limit"]) + total_length + float(params["track_padding"])
    y_limit = total_length + 0.35

    figure, axis = plt.subplots(figsize=FIG_SIZE_ANIMATION)
    axis.set_xlim(-x_limit, x_limit)
    axis.set_ylim(-y_limit, y_limit)
    axis.set_aspect("equal")
    figure.patch.set_facecolor(color("figure"))
    axis.set_facecolor(color("panel"))
    axis.set_xticks([])
    axis.set_yticks([])
    for side in axis.spines.values():
        side.set_visible(False)
    axis.set_title(str(params["system_label"]), loc="left", pad=18)

    axis.plot([-x_limit, x_limit], [0.0, 0.0], color=color("line"), linewidth=2.0)
    track_limit = float(params["cart_position_limit"])
    axis.axvline(-track_limit, color=color("grid"), linestyle="--", linewidth=1.0)
    axis.axvline(track_limit, color=color("grid"), linestyle="--", linewidth=1.0)

    cart_width = float(params["cart_width"])
    cart_height = float(params["cart_height"])
    wheel_radius = float(params["wheel_radius"])

    cart = FancyBboxPatch(
        (-cart_width / 2.0, -cart_height / 2.0),
        cart_width,
        cart_height,
        boxstyle=f"round,pad=0.02,rounding_size={cart_height * 0.35}",
        facecolor=color("blue"),
        edgecolor="none",
        linewidth=0.0,
        alpha=0.95,
    )
    axis.add_patch(cart)

    wheel_offset_x = 0.35 * cart_width
    wheel_y = -cart_height / 2.0 - wheel_radius
    left_wheel = Circle((0.0, wheel_y), wheel_radius, facecolor=color("text"), edgecolor="none", alpha=0.88)
    right_wheel = Circle((0.0, wheel_y), wheel_radius, facecolor=color("text"), edgecolor="none", alpha=0.88)
    axis.add_patch(left_wheel)
    axis.add_patch(right_wheel)

    link_line, = axis.plot([], [], "-o", linewidth=3.4, markersize=6.0, color=color("orange"))
    info_box = dict(boxstyle="round,pad=0.35", facecolor=color("panel"), edgecolor="none", alpha=0.92)
    time_text = axis.text(0.03, 0.95, "", transform=axis.transAxes, va="top", color=color("text"), bbox=info_box)
    force_text = axis.text(0.03, 0.86, "", transform=axis.transAxes, va="top", color=color("muted"))
    pos_text = axis.text(0.03, 0.79, "", transform=axis.transAxes, va="top", color=color("muted"))
    solver_text = axis.text(0.03, 0.72, "", transform=axis.transAxes, va="top", color=color("muted"))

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

        cart.set_bounds(pos - cart_width / 2.0, -cart_height / 2.0, cart_width, cart_height)
        left_wheel.center = (pos - wheel_offset_x, wheel_y)
        right_wheel.center = (pos + wheel_offset_x, wheel_y)
        link_line.set_data(points[:, 0], points[:, 1])

        current_time = frame * float(params["t_step"])
        current_force = inputs[min(frame, inputs.size - 1)] if inputs.size else 0.0
        time_text.set_text(f"t {current_time:5.2f} s")
        force_text.set_text(f"control  {current_force:6.2f} N")
        pos_text.set_text(f"cart      {pos:+6.2f} m")
        if solve_times is not None and frame < len(solve_times):
            solver_text.set_text(f"solver    {_s_to_ms(solve_times[frame]):5.1f} ms")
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
