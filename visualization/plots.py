"""Diagnostic and timing plots for closed-loop MPC results."""
from __future__ import annotations

import logging
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import matplotlib.pyplot as plt
import numpy as np
from matplotlib import animation

from constants import (
    CONVERGENCE_ANGLE_THRESHOLD_RAD,
    CONVERGENCE_CART_POSITION_THRESHOLD_M,
    FIG_SIZE_ANIMATION,
    FIG_SIZE_DIAGNOSTIC,
    FIG_SIZE_TIMING,
    PLOT_DPI,
)
from params_schema import SimulationParams
from utils import s_to_ms as _s_to_ms
from visualization.theme import (
    add_figure_header,
    apply_theme,
    color,
    format_formatter,
    format_milliseconds,
    link_color,
    reserve_header_space,
    status_color,
    style_axis,
)

logger = logging.getLogger(__name__)


def _series_from_rows(rows: Sequence[Dict[str, Any]], key: str) -> np.ndarray:
    """Extract an optional numeric series from trajectory rows."""
    if not rows:
        return np.asarray([], dtype=float)
    values: List[float] = []
    for row in rows:
        raw = row.get(key, float("nan"))
        try:
            values.append(float(raw))
        except (TypeError, ValueError):
            values.append(float("nan"))
    return np.asarray(values, dtype=float)


def _step_series_from_rows(rows: Sequence[Dict[str, Any]], key: str) -> np.ndarray:
    """Extract a per-control-step series aligned with solve_times / inputs."""
    if len(rows) <= 1:
        return np.asarray([], dtype=float)
    return _series_from_rows(rows[1:], key)


def _shade_balance_regions(axis: plt.Axes, time_grid: np.ndarray, balance_mask: np.ndarray) -> None:
    """Add subtle background shading where the system is within the balance envelope."""
    if balance_mask.size == 0:
        return
    start_index: Optional[int] = None
    for index, is_balanced in enumerate(balance_mask):
        if is_balanced and start_index is None:
            start_index = index
        if start_index is not None and (not is_balanced or index == balance_mask.size - 1):
            end_index = index if not is_balanced else index + 1
            axis.axvspan(
                time_grid[start_index],
                time_grid[min(end_index, time_grid.size - 1)],
                color=color("recommended"),
                alpha=0.08,
                zorder=0,
            )
            start_index = None


def plot_closed_loop_results(
    time_grid: np.ndarray,
    states: np.ndarray,
    inputs: np.ndarray,
    solve_times: np.ndarray,
    aux_history: Dict[str, np.ndarray],
    params: SimulationParams,
    trajectory_rows: Optional[Sequence[Dict[str, Any]]] = None,
    convergence_metrics: Optional[Dict[str, Any]] = None,
) -> Tuple[plt.Figure, np.ndarray]:
    """Create a 6-panel engineering dashboard for a closed-loop run."""
    apply_theme()
    n_links = params.n_links
    theta = states[:, 1 : 1 + n_links]
    wrapped_theta = np.arctan2(np.sin(theta), np.cos(theta))
    max_abs_wrapped = np.max(np.abs(wrapped_theta), axis=1)
    dtheta = states[:, 2 + n_links :]
    max_abs_dtheta = np.max(np.abs(dtheta), axis=1)
    total_energy = aux_history["kinetic_energy"] + aux_history["potential_energy"]
    cart_position = states[:, 0]
    force_time = time_grid[1:]
    solve_ms = np.asarray(solve_times, dtype=float) * 1000.0
    retry_mask = (
        _step_series_from_rows(trajectory_rows or [], "retry_count") > 0.0
        if trajectory_rows is not None else np.zeros_like(solve_ms, dtype=bool)
    )
    balance_mask = (
        _series_from_rows(trajectory_rows or [], "within_balance_band") > 0.0
        if trajectory_rows is not None else np.zeros_like(time_grid, dtype=bool)
    )
    convergence_time = float(convergence_metrics.get("convergence_time_s", float("nan"))) if convergence_metrics else float("nan")
    first_balance_time = float(convergence_metrics.get("first_balance_time_s", float("nan"))) if convergence_metrics else float("nan")

    figure, axes = plt.subplots(3, 2, figsize=FIG_SIZE_DIAGNOSTIC, sharex="col")
    axes = axes.flatten()
    add_figure_header(
        figure,
        params.system_label,
        "Closed-loop dashboard with balance, cart, control, energy, and timing diagnostics.",
        layout="default",
    )

    for axis in axes:
        style_axis(axis, grid_axis="both")
        _shade_balance_regions(axis, time_grid, balance_mask)

    # Balance envelope
    axes[0].fill_between(
        time_grid,
        0.0,
        CONVERGENCE_ANGLE_THRESHOLD_RAD,
        color=color("recommended"),
        alpha=0.14,
        label="Balance angle band",
    )
    axes[0].plot(time_grid, max_abs_wrapped, color=color("nominal"), label="max |wrapped theta|")
    axes[0].axhline(CONVERGENCE_ANGLE_THRESHOLD_RAD, color=color("threshold"), linestyle="--", linewidth=1.2)
    envelope_rate_axis = axes[0].twinx()
    envelope_rate_axis.plot(time_grid, max_abs_dtheta, color=color("warning"), linewidth=1.6, alpha=0.8, label="max |dtheta|")
    envelope_rate_axis.axhline(params.angular_velocity_limit, color=color("line"), linestyle=":", linewidth=1.0)
    envelope_rate_axis.set_ylabel("max |dtheta| [rad/s]", color=color("muted"))
    envelope_rate_axis.tick_params(length=0, colors=color("muted"))
    envelope_rate_axis.spines["top"].set_visible(False)
    envelope_rate_axis.spines["right"].set_visible(False)
    axes[0].set_title("Balance Envelope", loc="left")
    axes[0].set_ylabel("max |theta| [rad]")
    if np.isfinite(first_balance_time):
        axes[0].axvline(first_balance_time, color=color("recommended"), linestyle="--", linewidth=1.1)
    if np.isfinite(convergence_time):
        axes[0].axvline(convergence_time, color=color("feasible"), linestyle="-.", linewidth=1.1)
    axes[0].legend(loc="upper right")

    # Wrapped angles
    for idx in range(n_links):
        axes[1].plot(time_grid, wrapped_theta[:, idx], color=link_color(idx), label=rf"$\theta_{{{idx + 1}}}$")
    axes[1].axhline(0.0, color=color("threshold"), linestyle="--", linewidth=1.0)
    axes[1].axhline(CONVERGENCE_ANGLE_THRESHOLD_RAD, color=color("line"), linestyle=":", linewidth=0.9)
    axes[1].axhline(-CONVERGENCE_ANGLE_THRESHOLD_RAD, color=color("line"), linestyle=":", linewidth=0.9)
    axes[1].set_title("Wrapped Link Angles", loc="left")
    axes[1].set_ylabel("angle [rad]")
    axes[1].legend(loc="upper right", ncol=min(4, n_links))

    # Cart position
    axes[2].fill_between(
        time_grid,
        -CONVERGENCE_CART_POSITION_THRESHOLD_M,
        CONVERGENCE_CART_POSITION_THRESHOLD_M,
        color=color("recommended"),
        alpha=0.14,
    )
    axes[2].plot(time_grid, cart_position, color=color("indigo"), label="cart position")
    axes[2].axhline(params.cart_position_limit, color=color("critical"), linestyle="--", linewidth=1.0)
    axes[2].axhline(-params.cart_position_limit, color=color("critical"), linestyle="--", linewidth=1.0)
    axes[2].set_title("Cart Position and Margin", loc="left")
    axes[2].set_ylabel("cart [m]")
    axes[2].legend(loc="upper right")

    # Force usage
    axes[3].fill_between(
        force_time,
        -params.force_limit,
        params.force_limit,
        color=color("warning"),
        alpha=0.10,
    )
    axes[3].step(force_time, inputs, where="post", color=color("orange"), label="control force")
    axes[3].axhline(params.force_limit, color=color("threshold"), linestyle="--", linewidth=1.0)
    axes[3].axhline(-params.force_limit, color=color("threshold"), linestyle="--", linewidth=1.0)
    axes[3].set_title("Force and Actuation Headroom", loc="left")
    axes[3].set_ylabel("force [N]")
    axes[3].legend(loc="upper right")

    # Energy / energy error
    axes[4].plot(time_grid, total_energy, color=color("teal"), label="total energy")
    axes[4].plot(time_grid, aux_history["energy_error"], color=color("green"), label="energy error", alpha=0.85)
    axes[4].axhline(0.0, color=color("threshold"), linestyle="--", linewidth=1.0)
    axes[4].set_title("Energy and Error", loc="left")
    axes[4].set_ylabel("energy [J]")
    axes[4].legend(loc="upper right")

    # Solve time with retries
    axes[5].plot(force_time, solve_ms, color=color("nominal"), label="solve time")
    axes[5].fill_between(force_time, solve_ms, color=color("nominal"), alpha=0.10)
    axes[5].axhline(_s_to_ms(params.t_step), color=color("critical"), linestyle="--", linewidth=1.2, label="deadline")
    if retry_mask.size:
        retry_times = force_time[retry_mask[: force_time.size]]
        retry_values = solve_ms[retry_mask[: solve_ms.size]]
        axes[5].scatter(
            retry_times,
            retry_values,
            color=color("warning"),
            edgecolor=color("panel"),
            linewidth=1.0,
            s=34,
            zorder=4,
            label="retry",
        )
    axes[5].set_title("Solver Latency and Recovery", loc="left")
    axes[5].set_ylabel("solve [ms]")
    axes[5].legend(loc="upper right")

    axes[4].set_xlabel("time [s]")
    axes[5].set_xlabel("time [s]")
    axes[4].xaxis.set_major_formatter(format_formatter(1))
    axes[5].xaxis.set_major_formatter(format_formatter(1))
    reserve_header_space(figure, layout="default")
    return figure, axes


def plot_timing_results(
    solve_times: np.ndarray,
    params: SimulationParams,
    trajectory_rows: Optional[Sequence[Dict[str, Any]]] = None,
) -> plt.Figure:
    """Plot solve-time trace plus latency distribution / CDF."""
    apply_theme()
    figure, axes = plt.subplots(1, 2, figsize=FIG_SIZE_TIMING)
    trace_axis, dist_axis = axes
    step_index = np.arange(1, solve_times.size + 1)
    deadline_ms = _s_to_ms(params.t_step)
    solve_ms = np.asarray(solve_times, dtype=float) * 1000.0
    retry_mask = (
        _step_series_from_rows(trajectory_rows or [], "retry_count") > 0.0
        if trajectory_rows is not None else np.zeros_like(solve_ms, dtype=bool)
    )

    add_figure_header(
        figure,
        f"Solver Timing: {params.system_label}",
        "Per-step latency, deadline pressure, and solve-time distribution.",
        layout="compact",
    )
    style_axis(trace_axis, grid_axis="both")
    style_axis(dist_axis, grid_axis="both")

    trace_axis.plot(step_index, solve_ms, color=color("nominal"), label="solve time")
    trace_axis.fill_between(step_index, solve_ms, color=color("nominal"), alpha=0.10)
    trace_axis.axhline(deadline_ms, color=color("critical"), linestyle="--", linewidth=1.2, label="deadline")
    if retry_mask.size:
        trace_axis.scatter(
            step_index[retry_mask[: step_index.size]],
            solve_ms[retry_mask[: solve_ms.size]],
            color=color("warning"),
            s=28,
            edgecolor=color("panel"),
            linewidth=0.8,
            zorder=4,
            label="retry",
        )
    trace_axis.set_xlabel("solve index")
    trace_axis.set_ylabel("solve time [ms]")
    trace_axis.legend(loc="upper right")

    if solve_ms.size:
        bins = min(18, max(8, int(np.sqrt(solve_ms.size))))
        dist_axis.hist(solve_ms, bins=bins, color=color("teal"), alpha=0.45, density=True, label="density")
        sorted_ms = np.sort(solve_ms)
        cdf_axis = dist_axis.twinx()
        cdf_axis.plot(sorted_ms, np.linspace(0.0, 1.0, sorted_ms.size), color=color("nominal"), linewidth=2.0, label="CDF")
        cdf_axis.set_ylabel("CDF", color=color("muted"))
        cdf_axis.tick_params(length=0, colors=color("muted"))
        cdf_axis.spines["top"].set_visible(False)
        cdf_axis.spines["right"].set_visible(False)
        dist_axis.axvline(deadline_ms, color=color("critical"), linestyle="--", linewidth=1.2)
    dist_axis.set_xlabel("solve time [ms]")
    dist_axis.set_ylabel("density")

    reserve_header_space(figure, layout="compact")
    return figure


def animate_closed_loop(
    states: np.ndarray,
    inputs: np.ndarray,
    params: SimulationParams,
    solve_times: Optional[np.ndarray] = None,
) -> animation.FuncAnimation:
    """Animate the cart and pendulum links using Matplotlib only."""
    from template_model import compute_link_points, unpack_state
    from matplotlib.patches import Circle, FancyBboxPatch

    apply_theme()

    total_length = float(np.sum(params.link_lengths))
    x_limit = params.cart_position_limit + total_length + params.track_padding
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
    axis.set_title(params.system_label, loc="left", pad=18)

    axis.plot([-x_limit, x_limit], [0.0, 0.0], color=color("line"), linewidth=2.0)
    track_limit = params.cart_position_limit
    axis.axvline(-track_limit, color=color("grid"), linestyle="--", linewidth=1.0)
    axis.axvline(track_limit, color=color("grid"), linestyle="--", linewidth=1.0)

    cart_width = params.cart_width
    cart_height = params.cart_height
    wheel_radius = params.wheel_radius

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

        current_time = frame * params.t_step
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
        interval=_s_to_ms(params.t_step),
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
    params: SimulationParams,
    trajectory_rows: Optional[Sequence[Dict[str, Any]]] = None,
    final_metrics: Optional[Dict[str, Any]] = None,
    trajectory_metrics: Optional[Dict[str, Any]] = None,
    convergence_metrics: Optional[Dict[str, Any]] = None,
    timing_metrics: Optional[Dict[str, Any]] = None,
    control_metrics: Optional[Dict[str, Any]] = None,
    retry_metrics: Optional[Dict[str, Any]] = None,
    save_animation: bool = True,
    quiet: bool = False,
) -> None:
    """Save summary plots, timing plots, GIF animation, and run-report artifacts."""
    try:
        summary_figure, _ = plot_closed_loop_results(
            time_grid,
            states,
            inputs,
            solve_times,
            aux_history,
            params,
            trajectory_rows=trajectory_rows,
            convergence_metrics=convergence_metrics,
        )
        summary_plot_path = output_directory / "summary_plots.png"
        summary_figure.savefig(summary_plot_path, dpi=PLOT_DPI)
        if not quiet:
            print(f"Saved summary plots to {summary_plot_path}")
    except Exception as exc:
        logger.warning("Failed to save summary plots: %s", exc)

    try:
        timing_figure = plot_timing_results(solve_times, params, trajectory_rows=trajectory_rows)
        timing_plot_path = output_directory / "solver_timing.png"
        timing_figure.savefig(timing_plot_path, dpi=PLOT_DPI)
        if not quiet:
            print(f"Saved solver timing plot to {timing_plot_path}")
    except Exception as exc:
        logger.warning("Failed to save timing plot: %s", exc)

    try:
        from visualization.reports import save_run_report_artifacts  # local import avoids circular import

        if all(metric_block is not None for metric_block in (final_metrics, trajectory_metrics, convergence_metrics, timing_metrics, control_metrics, retry_metrics)):
            save_run_report_artifacts(
                output_directory=output_directory,
                params=params,
                final_metrics=final_metrics or {},
                trajectory_metrics=trajectory_metrics or {},
                convergence_metrics=convergence_metrics or {},
                timing_metrics=timing_metrics or {},
                control_metrics=control_metrics or {},
                retry_metrics=retry_metrics or {},
            )
    except Exception as exc:
        logger.warning("Failed to save run summary artifacts: %s", exc)

    if not save_animation:
        plt.close("all")
        return

    if not quiet:
        print(f"Saving animation to {params.gif_filename} if PillowWriter is available...")
    animation_object = animate_closed_loop(states, inputs, params, solve_times=solve_times)
    try:
        gif_path = output_directory / params.gif_filename
        animation_object.save(str(gif_path), writer=animation.PillowWriter(fps=int(round(1.0 / params.t_step))))
        if not quiet:
            print(f"Animation saved to {gif_path}")
    except Exception as exc:
        if not quiet:
            print(f"GIF export failed: {exc}")
            print("GIF export failed; plots and CSV were still saved.")

    plt.close("all")
