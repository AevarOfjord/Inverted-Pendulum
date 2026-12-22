"""Diagnostic and timing plots for closed-loop MPC results."""
from __future__ import annotations

import logging
import math
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import matplotlib.pyplot as plt
import numpy as np
from matplotlib import animation
from matplotlib.patches import FancyBboxPatch, Rectangle

from constants import (
    CONVERGENCE_ANGLE_THRESHOLD_RAD,
    CONVERGENCE_CART_POSITION_THRESHOLD_M,
    CONVERGENCE_RATE_THRESHOLD_RAD_S,
    FIG_SIZE_ANIMATION,
    FIG_SIZE_ANIMATION_3D,
    FIG_SIZE_DIAGNOSTIC,
    FIG_SIZE_TIMING,
    GIF_DPI,
    GIF_FPS,
    PLOT_DPI,
    TRACK_HALF_LENGTH_M,
)
from params_schema import SimulationParams
from utils import pendulum_folder_name as _pendulum_label
from utils import s_to_ms as _s_to_ms
from visualization.animation import create_pendulum_panel, panel_artists, update_pendulum_panel
from visualization.theme import (
    HEADER_LAYOUTS,
    add_figure_header,
    apply_theme,
    color,
    format_formatter,
    link_color,
    reserve_header_space,
    save_figure,
    style_axis,
)
from visualization.theme import save_animation as save_animation_file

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

    # Auto-zoom: when solve times are tiny vs deadline, zoom to data range
    # and add a textual deadline annotation instead of wasting axis space.
    max_solve = float(np.max(solve_ms)) if solve_ms.size else 0.0
    if max_solve > 0 and deadline_ms > max_solve * 5:
        # Zoomed view — set y-limit to 3× max solve with deadline annotation
        zoom_top = max_solve * 3.0
        trace_axis.set_ylim(0, zoom_top)
        trace_axis.annotate(
            f"deadline = {deadline_ms:.0f} ms (above)",
            xy=(step_index[-1] * 0.95, zoom_top * 0.92),
            ha="right", va="top", fontsize=8.5, color=color("critical"),
            fontweight=600,
        )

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

        # Auto-zoom histogram x-axis to data range when deadline is far away
        if max_solve > 0 and deadline_ms > max_solve * 5:
            hist_right = max_solve * 2.5
            dist_axis.set_xlim(0, hist_right)
            dist_axis.annotate(
                f"deadline = {deadline_ms:.0f} ms (right)",
                xy=(hist_right * 0.95, dist_axis.get_ylim()[1] * 0.9),
                ha="right", va="top", fontsize=8.5, color=color("critical"),
                fontweight=600,
            )
        else:
            dist_axis.axvline(deadline_ms, color=color("critical"), linestyle="--", linewidth=1.2)
    dist_axis.set_xlabel("solve time [ms]")
    dist_axis.set_ylabel("density")

    reserve_header_space(figure, layout="compact")
    return figure


def animation_stride(t_step: float) -> int:
    """Return how many control steps each GIF frame covers.

    GIFs run at up to GIF_FPS, since one frame per 20 ms step makes them several
    times larger.
    """
    return max(1, math.ceil(1.0 / (GIF_FPS * t_step) - 1.0e-9))


def animate_closed_loop(
    states: np.ndarray,
    inputs: np.ndarray,
    params: SimulationParams,
    solve_times: Optional[np.ndarray] = None,
    run_metrics: Optional[Dict[str, Any]] = None,
) -> animation.FuncAnimation:
    """Animate the cart and pendulum links using Matplotlib only."""
    apply_theme()

    panel_h_in = FIG_SIZE_ANIMATION[1]
    fig_w_in = FIG_SIZE_ANIMATION[0]
    header_inches = HEADER_LAYOUTS["default"].content_top_in + 0.35
    bottom_margin_in = 0.25
    figure_height = header_inches + panel_h_in + bottom_margin_in
    figure = plt.figure(figsize=(fig_w_in, figure_height))
    figure.patch.set_facecolor(color("figure"))

    top_margin = header_inches / figure_height
    bottom_margin = bottom_margin_in / figure_height
    side_margin = 0.015
    axis = figure.add_axes((side_margin, bottom_margin, 1.0 - 2.0 * side_margin, 1.0 - top_margin - bottom_margin))

    add_figure_header(
        figure,
        f"Single Run \u2014 {_pendulum_label(params.n_links)}",
        "Closed-loop trajectory with unified solver telemetry and balance-state overlays.",
        layout="default",
    )
    panel = create_pendulum_panel(
        axis,
        params,
        params.system_label,
        states,
        inputs=inputs,
        solve_times=solve_times,
        summary_metrics=run_metrics,
    )

    def initialize() -> Tuple[Any, ...]:
        update_pendulum_panel(panel, 0)
        return tuple(panel_artists(panel))

    def update(frame: int) -> Tuple[Any, ...]:
        update_pendulum_panel(panel, frame)
        return tuple(panel_artists(panel))

    stride = animation_stride(params.t_step)
    return animation.FuncAnimation(
        figure,
        update,
        init_func=initialize,
        frames=range(0, states.shape[0], stride),
        interval=_s_to_ms(stride * params.t_step),
        blit=False,
        repeat=False,
    )


def _make_box_faces(
    cx: float, cy: float, cz: float,
    sx: float, sy: float, sz: float,
) -> list:
    """Return 6 face vertex lists for an axis-aligned box.

    (cx, cy, cz) is the centre; (sx, sy, sz) are full side lengths.
    """
    hx, hy, hz = sx / 2, sy / 2, sz / 2
    x0, x1 = cx - hx, cx + hx
    y0, y1 = cy - hy, cy + hy
    z0, z1 = cz - hz, cz + hz
    return [
        [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)],  # bottom
        [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)],  # top
        [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)],  # front
        [(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)],  # back
        [(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)],  # left
        [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)],  # right
    ]


def animate_closed_loop_3d(
    states: np.ndarray,
    inputs: np.ndarray,
    params: SimulationParams,
    solve_times: Optional[np.ndarray] = None,
    run_metrics: Optional[Dict[str, Any]] = None,
) -> animation.FuncAnimation:
    """Render a 3D perspective animation of the cart-pendulum on an aluminium rail.

    The physics is planar (x-z plane).  The y-axis provides depth for
    perspective only.  Visual style: 2020 aluminium extrusion rail (silver),
    blue cart block, orange pendulum links with dark joint dots.
    """
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection

    from template_model import compute_link_points, unpack_state

    apply_theme()

    n_links = params.n_links
    total_length = float(np.sum(params.link_lengths))
    track_limit = TRACK_HALF_LENGTH_M
    x_limit = track_limit + total_length + params.track_padding
    z_limit = total_length + 0.35
    hold_steps = max(1, int(round(float(params.balance_hold_time_s) / float(params.t_step))))

    solve_ms_arr = (
        np.asarray(solve_times, dtype=float) * 1000.0
        if solve_times is not None and len(solve_times) > 0
        else np.array([], dtype=float)
    )
    summary = dict(run_metrics or {})
    avg_ms = float(summary.get("avg_ms", np.mean(solve_ms_arr) if solve_ms_arr.size else float("nan")))
    p95_ms = float(summary.get("p95_ms", np.percentile(solve_ms_arr, 95) if solve_ms_arr.size else float("nan")))
    max_ms = float(summary.get("max_ms", np.max(solve_ms_arr) if solve_ms_arr.size else float("nan")))
    conv_time = float(summary.get("convergence_time_s", float("nan")))
    cart_max = float(summary.get("max_cart_excursion_m", float("nan")))
    peak_force = float(summary.get("peak_force_N", float("nan")))
    missed_deadlines = float(summary.get("missed_deadlines", float("nan")))

    tip_error_deg = np.zeros(states.shape[0], dtype=float)
    phase_labels: list[str] = []
    phase_colors: list[str] = []
    balance_streak = 0
    for index, state in enumerate(states):
        pos_i, theta_i, _, dtheta_i = unpack_state(state, params=params)
        wrapped_theta = np.arctan2(np.sin(theta_i), np.cos(theta_i))
        max_abs_wrapped = float(np.max(np.abs(wrapped_theta)))
        tip_error_deg[index] = float(np.rad2deg(max_abs_wrapped))
        is_balanced = bool(
            max_abs_wrapped <= CONVERGENCE_ANGLE_THRESHOLD_RAD
            and np.max(np.abs(dtheta_i)) <= CONVERGENCE_RATE_THRESHOLD_RAD_S
            and abs(pos_i) <= CONVERGENCE_CART_POSITION_THRESHOLD_M
        )
        balance_streak = balance_streak + 1 if is_balanced else 0
        if balance_streak >= hold_steps:
            phase_labels.append("CONVERGED")
            phase_colors.append(color("green"))
        elif max_abs_wrapped <= float(np.deg2rad(30.0)):
            phase_labels.append("BALANCING")
            phase_colors.append("#d89b1d")
        else:
            phase_labels.append("SWING-UP")
            phase_colors.append(color("orange"))

    # Rail cross-section (20 × 20 mm aluminium extrusion, scaled to model)
    rail_h = 0.020          # height of the rail profile
    rail_d = 0.020          # depth (y-axis) of the rail
    rail_slot_h = 0.005     # T-slot groove height
    rail_slot_d = 0.006     # T-slot groove depth
    rail_z = -rail_h / 2    # rail sits on z=0 plane, cart rides on top

    # Cart block
    cw = params.cart_width * 1.1   # slightly wider than 2D for visual weight
    cd = rail_d * 2.5              # depth — wider than rail
    ch = params.cart_height * 0.9  # height
    cart_z_centre = rail_h / 2 + ch / 2  # sits on top of the rail

    # Link rendering
    link_radius = 0.008  # half-width of the link "rod" cross-section

    # Aluminium colours
    alu_light = "#c8cdd3"
    alu_mid = "#a8b0b8"
    alu_dark = "#8a939e"
    alu_edge = "#9aa3ad"

    # ── Figure setup ──────────────────────────────────────────────────────
    figure = plt.figure(figsize=FIG_SIZE_ANIMATION_3D)
    ax = figure.add_subplot(111, projection="3d", computed_zorder=False)
    figure.subplots_adjust(left=0.00, right=0.76, bottom=0.06, top=1.00)
    figure.patch.set_facecolor(color("figure"))
    ax.set_facecolor(color("figure"))

    ax.set_xlim(-x_limit, x_limit)
    ax.set_ylim(-0.35, 0.35)
    ax.set_zlim(-z_limit * 0.6, z_limit)
    ax.set_box_aspect([2 * x_limit, 0.7, 1.6 * z_limit])
    ax.view_init(elev=22, azim=-68)

    # Hide all 3D chrome
    for pane in (ax.xaxis.pane, ax.yaxis.pane, ax.zaxis.pane):
        pane.fill = False
        pane.set_edgecolor("none")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_zticks([])
    ax.grid(False)

    # ── Aluminium extrusion rail ──────────────────────────────────────────
    # Main rail body
    rail_faces = _make_box_faces(0.0, 0.0, rail_z, x_limit * 2, rail_d, rail_h)
    rail_poly = Poly3DCollection(
        rail_faces, facecolors=[alu_light, alu_mid, alu_light, alu_light, alu_dark, alu_dark],
        edgecolor=alu_edge, linewidth=0.3, alpha=0.92,
    )
    ax.add_collection3d(rail_poly)

    # T-slot groove (dark channel along the top centre)
    slot_faces = _make_box_faces(
        0.0, 0.0, rail_z + rail_h / 2 - rail_slot_h / 2,
        x_limit * 2, rail_slot_d, rail_slot_h,
    )
    slot_poly = Poly3DCollection(
        slot_faces, facecolor=alu_dark, edgecolor="none", alpha=0.55,
    )
    ax.add_collection3d(slot_poly)

    # End caps (darker blocks at rail ends)
    for x_end in (-x_limit + 0.01, x_limit - 0.01):
        cap = _make_box_faces(x_end, 0.0, rail_z, 0.018, rail_d * 1.15, rail_h * 1.15)
        ax.add_collection3d(Poly3DCollection(
            cap, facecolor=alu_dark, edgecolor=alu_edge, linewidth=0.2, alpha=0.85,
        ))

    # Track limit markers — small red blocks on the rail
    for x_mark in (-track_limit, track_limit):
        stop = _make_box_faces(x_mark, 0.0, rail_z + rail_h / 2 + 0.004, 0.008, rail_d * 1.1, 0.008)
        ax.add_collection3d(Poly3DCollection(
            stop, facecolor=color("red"), edgecolor="none", alpha=0.7,
        ))
        ax.text(
            x_mark,
            0.032,
            rail_z + rail_h / 2 + 0.01,
            f"{x_mark:+.1f} m",
            color=color("warning"),
            fontsize=8.5,
            ha="center",
            va="bottom",
        )

    # ── Cart block (blue) ─────────────────────────────────────────────────
    cart_blue = color("blue")
    cart_blue_dark = "#2468c2"

    cart_poly = Poly3DCollection(
        _make_box_faces(0.0, 0.0, cart_z_centre, cw, cd, ch),
        facecolors=[cart_blue_dark, cart_blue, cart_blue, cart_blue, cart_blue_dark, cart_blue_dark],
        edgecolor=cart_blue_dark, linewidth=0.4, alpha=0.95,
    )
    ax.add_collection3d(cart_poly)

    # Pivot point — centre of the cart's front face
    pivot_z = cart_z_centre  # vertically centred on the cart
    pivot_y = -cd / 2        # front face of the cart

    # ── Pendulum links (per-link colors with dark joints) ──────────────────
    joint_color = "#333333"

    # Each link is a thin rectangular rod rendered as a Poly3DCollection
    link_polys: List[Poly3DCollection] = []
    joint_polys: List[Poly3DCollection] = []
    for i in range(n_links):
        lc = link_color(i)
        # Darken the edge slightly by mixing with black
        lp = Poly3DCollection([], facecolor=lc, edgecolor=lc, linewidth=0.3, alpha=0.95)
        ax.add_collection3d(lp)
        link_polys.append(lp)

    for _ in range(n_links + 1):
        jp = Poly3DCollection([], facecolor=joint_color, edgecolor="none", alpha=0.9)
        ax.add_collection3d(jp)
        joint_polys.append(jp)

    hud_axis = figure.add_axes([0.77, 0.10, 0.21, 0.80])
    hud_axis.set_xlim(0.0, 1.0)
    hud_axis.set_ylim(0.0, 1.0)
    hud_axis.axis("off")
    hud_axis.set_facecolor("none")

    hud_card = FancyBboxPatch(
        (0.0, 0.0), 1.0, 1.0,
        transform=hud_axis.transAxes,
        boxstyle="round,pad=0.02,rounding_size=0.04",
        facecolor=color("panel_alt"),
        edgecolor=color("line"),
        linewidth=0.8,
        zorder=1,
    )
    hud_axis.add_patch(hud_card)
    title_text = figure.text(0.03, 0.97, params.system_label, va="top", fontsize=14, fontweight=600, color=color("text"))
    figure.text(
        0.97, 0.97,
        f"H={params.n_horizon} | {int(round(_s_to_ms(params.t_step)))}ms | {params.n_links} {'link' if params.n_links == 1 else 'links'}",
        ha="right", va="top", fontsize=8.5, color=color("text"),
        bbox={
            "boxstyle": "round,pad=0.28,rounding_size=0.18",
            "facecolor": color("panel_alt"),
            "edgecolor": color("line"),
            "linewidth": 0.8,
        },
    )

    live_header = hud_axis.text(0.08, 0.97, "Live Metrics", ha="left", va="top", fontsize=9.5, color=color("text"), fontweight=700)
    run_header = hud_axis.text(0.08, 0.43, "Run Stats", ha="left", va="top", fontsize=9.5, color=color("text"), fontweight=700)
    sep_top = hud_axis.plot([0.08, 0.92], [0.91, 0.91], color=color("line"), linewidth=0.9)[0]
    sep_mid = hud_axis.plot([0.08, 0.92], [0.37, 0.37], color=color("line"), linewidth=0.9)[0]

    live_rows = {
        "time": 0.84,
        "control": 0.77,
        "cart": 0.70,
        "tip err": 0.63,
        "solver": 0.56,
    }
    run_rows = [
        ("avg solve", f"{avg_ms:.1f} ms" if np.isfinite(avg_ms) else "\u2014", 0.31),
        ("p95 solve", f"{p95_ms:.1f} ms" if np.isfinite(p95_ms) else "\u2014", 0.25),
        ("max solve", f"{max_ms:.1f} ms" if np.isfinite(max_ms) else "\u2014", 0.19),
        ("conv time", f"{conv_time:.2f} s" if np.isfinite(conv_time) else "\u2014", 0.13),
        ("cart max", f"{cart_max:.3f} m" if np.isfinite(cart_max) else "\u2014", 0.07),
        ("peak force", f"{peak_force:.1f} N" if np.isfinite(peak_force) else "\u2014", 0.01),
    ]
    if np.isfinite(missed_deadlines):
        run_rows[-1] = ("peak force", f"{peak_force:.1f} N" if np.isfinite(peak_force) else "\u2014", 0.04)
        run_rows.append(("misses", f"{missed_deadlines:.0f}", 0.01))

    live_value_texts: Dict[str, Any] = {}
    static_texts: List[Any] = [hud_card, title_text, live_header, run_header, sep_top, sep_mid]
    for label, y_value in live_rows.items():
        static_texts.append(hud_axis.text(0.08, y_value, label, ha="left", va="center", fontsize=8.6, color=color("muted")))
        value_artist = hud_axis.text(0.92, y_value, "", ha="right", va="center", fontsize=8.8, color=color("text"), fontweight=600)
        live_value_texts[label] = value_artist
        static_texts.append(value_artist)
    for label, value, y_value in run_rows:
        static_texts.append(hud_axis.text(0.08, y_value, label, ha="left", va="center", fontsize=8.4, color=color("muted")))
        static_texts.append(hud_axis.text(0.92, y_value, value, ha="right", va="center", fontsize=8.6, color=color("text"), fontweight=600))

    solver_bar_bg = Rectangle((0.08, 0.49), 0.84, 0.018, transform=hud_axis.transAxes, facecolor=color("grid"), edgecolor="none", zorder=2)
    solver_bar_fill = Rectangle((0.08, 0.49), 0.0, 0.018, transform=hud_axis.transAxes, facecolor=color("blue"), edgecolor="none", zorder=3)
    hud_axis.add_patch(solver_bar_bg)
    hud_axis.add_patch(solver_bar_fill)

    phase_badge = FancyBboxPatch(
        (0.05, 0.06), 0.18, 0.045,
        transform=figure.transFigure,
        boxstyle="round,pad=0.01,rounding_size=0.02",
        facecolor=color("orange"),
        edgecolor="none",
        alpha=0.95,
        zorder=20,
    )
    figure.patches.append(phase_badge)
    phase_text = figure.text(0.14, 0.082, "", ha="center", va="center", fontsize=9.2, color="white", fontweight=700)

    progress_bg = Rectangle((0.03, 0.02), 0.94, 0.010, transform=figure.transFigure, facecolor=color("grid"), edgecolor="none", zorder=19)
    progress_fill = Rectangle((0.03, 0.02), 0.0, 0.010, transform=figure.transFigure, facecolor=color("orange"), edgecolor="none", zorder=20)
    figure.patches.extend([progress_bg, progress_fill])

    # pivot_z is set above when the cart geometry is defined

    def _link_rod_faces(p0: np.ndarray, p1: np.ndarray, radius: float) -> list:
        """Build a flat rectangular rod between two 3D points (in x-z plane).

        The rod sits at pivot_y (front face of the cart) in the y-axis.
        """
        dx = p1[0] - p0[0]
        dz = p1[2] - p0[2]
        length = np.sqrt(dx * dx + dz * dz)
        if length < 1e-9:
            return []
        # Normal perpendicular to the link in x-z plane
        nx, nz = -dz / length * radius, dx / length * radius
        hw = radius  # half-width in y
        yf = pivot_y - hw  # front
        yb = pivot_y + hw  # back
        # Four corners of the front face
        a = (p0[0] + nx, yf, p0[2] + nz)
        b = (p1[0] + nx, yf, p1[2] + nz)
        c = (p1[0] - nx, yf, p1[2] - nz)
        d = (p0[0] - nx, yf, p0[2] - nz)
        # Back face
        e = (p0[0] + nx, yb, p0[2] + nz)
        f = (p1[0] + nx, yb, p1[2] + nz)
        g = (p1[0] - nx, yb, p1[2] - nz)
        h = (p0[0] - nx, yb, p0[2] - nz)
        return [
            [a, b, c, d],  # front
            [e, f, g, h],  # back
            [a, b, f, e],  # side 1
            [d, c, g, h],  # side 2
            [a, d, h, e],  # end 1
            [b, c, g, f],  # end 2
        ]

    def _joint_cube(x: float, z: float, size: float) -> list:
        """Small cube at a joint location, centred on pivot_y."""
        return _make_box_faces(x, pivot_y, z, size, size, size)

    def update(frame: int) -> list:
        state = states[frame]
        pos, theta, _, _ = unpack_state(state, params=params)
        points = compute_link_points(pos, theta, params)

        # Cart follows the rail
        cart_poly.set_verts(_make_box_faces(float(pos), 0.0, cart_z_centre, cw, cd, ch))

        # Pendulum links — points[:, 0]=x, points[:, 1]=height
        # Pivot at centre of cart front face
        pts_3d = np.zeros((n_links + 1, 3))
        pts_3d[0] = [float(pos), 0.0, pivot_z]
        for i in range(n_links):
            dx = points[i + 1, 0] - points[i, 0]
            dz = points[i + 1, 1] - points[i, 1]
            pts_3d[i + 1] = [pts_3d[i, 0] + dx, 0.0, pts_3d[i, 2] + dz]

        for i in range(n_links):
            faces = _link_rod_faces(pts_3d[i], pts_3d[i + 1], link_radius)
            if faces:
                link_polys[i].set_verts(faces)

        # Joint cubes
        joint_size = link_radius * 2.5
        for i in range(n_links + 1):
            joint_polys[i].set_verts(_joint_cube(pts_3d[i, 0], pts_3d[i, 2], joint_size))

        t = frame * params.t_step
        f_val = inputs[min(frame, inputs.size - 1)] if inputs.size else 0.0
        solve_ms = _s_to_ms(solve_times[frame]) if solve_times is not None and frame < len(solve_times) else float("nan")
        live_value_texts["time"].set_text(f"{t:5.2f} s")
        live_value_texts["control"].set_text(f"{f_val:+5.1f} N")
        live_value_texts["cart"].set_text(f"{pos:+5.2f} m")
        live_value_texts["tip err"].set_text(f"{tip_error_deg[frame]:5.1f} deg")
        deadline_ms = _s_to_ms(params.t_step)
        live_value_texts["solver"].set_text(
            f"{solve_ms:4.1f} ms / {deadline_ms:.0f} ms" if np.isfinite(solve_ms) else f"\u2014 / {deadline_ms:.0f} ms"
        )
        ratio = solve_ms / deadline_ms if np.isfinite(solve_ms) and deadline_ms > 0.0 else 0.0
        solver_bar_fill.set_width(0.84 * float(np.clip(ratio, 0.0, 1.0)))
        if ratio > 1.0:
            solver_bar_fill.set_facecolor(color("critical"))
        elif ratio > 0.8:
            solver_bar_fill.set_facecolor(color("warning"))
        else:
            solver_bar_fill.set_facecolor(color("blue"))

        phase_color = phase_colors[frame]
        phase_badge.set_facecolor(phase_color)
        phase_badge.set_alpha(float(np.clip(0.88 + 0.08 * np.sin(0.35 * frame), 0.75, 1.0)))
        phase_text.set_text(phase_labels[frame])
        progress_fill.set_width(0.94 * (frame / max(1, states.shape[0] - 1)))
        progress_fill.set_facecolor(phase_color)

        artists = [cart_poly, phase_text, solver_bar_bg, solver_bar_fill, phase_badge, progress_bg, progress_fill] + link_polys + joint_polys + static_texts
        return artists

    stride = animation_stride(params.t_step)
    return animation.FuncAnimation(
        figure,
        update,
        frames=range(0, states.shape[0], stride),
        interval=_s_to_ms(stride * params.t_step),
        blit=False,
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
        save_figure(summary_figure, summary_plot_path, dpi=PLOT_DPI)
        if not quiet:
            print(f"Saved summary plots to {summary_plot_path}\n")
    except Exception as exc:
        logger.warning("Failed to save summary plots: %s", exc)

    try:
        timing_figure = plot_timing_results(solve_times, params, trajectory_rows=trajectory_rows)
        timing_plot_path = output_directory / "solver_timing.png"
        save_figure(timing_figure, timing_plot_path, dpi=PLOT_DPI)
        if not quiet:
            print(f"Saved solver timing plot to {timing_plot_path}\n")
    except Exception as exc:
        logger.warning("Failed to save timing plot: %s", exc)

    try:
        from visualization.reports import (
            save_run_report_artifacts,  # local import avoids circular import
        )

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

    # Phase portrait and energy landscape (non-blocking failures)
    try:
        from visualization.cross_system import plot_energy_decomposition, plot_phase_portrait

        csv_path = output_directory / "time_series.csv"
        if csv_path.exists():
            plot_phase_portrait(csv_path, params.n_links)
            plot_energy_decomposition(csv_path, params.n_links)
    except Exception as exc:
        logger.warning("Failed to save phase/energy plots: %s", exc)

    if not save_animation:
        plt.close("all")
        return

    # The tiny offset keeps the writer from truncating the frame time to the next lower 10 ms.
    fps = 1.0 / (animation_stride(params.t_step) * params.t_step + 1.0e-6)

    if not quiet:
        print(f"Saving 2D animation to {params.gif_filename}...")
    _run_metrics: Dict[str, Any] = {}
    if timing_metrics:
        _run_metrics.update(timing_metrics)
    if convergence_metrics:
        _run_metrics["convergence_time_s"] = convergence_metrics.get("convergence_time_s")
    if trajectory_metrics:
        _run_metrics["max_cart_excursion_m"] = trajectory_metrics.get("max_cart_excursion_m")
    if control_metrics:
        _run_metrics["peak_force_N"] = control_metrics.get("peak_force_N")
    animation_object = animate_closed_loop(
        states, inputs, params,
        solve_times=solve_times,
        run_metrics=_run_metrics or None,
    )
    try:
        gif_path = output_directory / params.gif_filename
        save_animation_file(animation_object, gif_path, fps=fps, dpi=GIF_DPI)
        if not quiet:
            print(f"2D animation saved to {gif_path}\n")
    except Exception as exc:
        if not quiet:
            print(f"2D GIF export failed: {exc}")
    plt.close("all")

    gif_3d_name = params.gif_filename.replace(".gif", "_3d.gif")
    if not quiet:
        print(f"Saving 3D animation to {gif_3d_name}...")
    try:
        anim_3d = animate_closed_loop_3d(states, inputs, params, solve_times=solve_times, run_metrics=_run_metrics or None)
        gif_3d_path = output_directory / gif_3d_name
        save_animation_file(anim_3d, gif_3d_path, fps=fps, dpi=GIF_DPI)
        if not quiet:
            print(f"3D animation saved to {gif_3d_path}\n")
    except Exception as exc:
        if not quiet:
            print(f"3D GIF export failed: {exc}")

    plt.close("all")
