"""Unified 2D pendulum GIF panel renderer."""
from __future__ import annotations

from typing import Any, Dict, Mapping, Optional

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle

from constants import (
    CONVERGENCE_ANGLE_THRESHOLD_RAD,
    CONVERGENCE_CART_POSITION_THRESHOLD_M,
    CONVERGENCE_RATE_THRESHOLD_RAD_S,
    TRACK_HALF_LENGTH_M,
)
from params_schema import SimulationParams
from utils import s_to_ms as _s_to_ms
from visualization.theme import color, link_color

SWING_UP_THRESHOLD_RAD = float(np.deg2rad(30.0))
TIP_TRAIL_FRAMES = 40
TRAIL_ALPHA = 0.28
TRAIL_LINEWIDTH = 2.4
DISPLAY_TRACK_LIMIT_M = TRACK_HALF_LENGTH_M


def _float(value: Any) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return float("nan")


def _fmt(value: float, fmt: str, suffix: str = "") -> str:
    return f"{format(value, fmt)}{suffix}" if np.isfinite(value) else "\u2014"


def _metric_value(summary_metrics: Mapping[str, Any], *keys: str) -> float:
    for key in keys:
        value = _float(summary_metrics.get(key))
        if np.isfinite(value):
            return value
    return float("nan")


def _normalize_summary_metrics(
    summary_metrics: Optional[Mapping[str, Any]],
    solve_times: np.ndarray,
) -> Dict[str, float]:
    summary = dict(summary_metrics or {})
    solve_ms = np.asarray(solve_times, dtype=float) * 1000.0
    avg_ms = _metric_value(summary, "avg_ms", "avg_solve_ms")
    p95_ms = _metric_value(summary, "p95_ms", "p95_solve_ms")
    max_ms = _metric_value(summary, "max_ms", "max_solve_ms")
    if solve_ms.size:
        if not np.isfinite(avg_ms):
            avg_ms = float(np.mean(solve_ms))
        if not np.isfinite(p95_ms):
            p95_ms = float(np.percentile(solve_ms, 95))
        if not np.isfinite(max_ms):
            max_ms = float(np.max(solve_ms))
    return {
        "avg_ms": avg_ms,
        "p95_ms": p95_ms,
        "max_ms": max_ms,
        "convergence_time_s": _metric_value(summary, "convergence_time_s"),
        "max_cart_excursion_m": _metric_value(summary, "max_cart_excursion_m"),
        "peak_force_N": _metric_value(summary, "peak_force_N"),
    }


def _expand_step_series(series: Optional[np.ndarray], n_states: int) -> np.ndarray:
    values = np.asarray(series if series is not None else [], dtype=float).reshape(-1)
    expanded = np.full(n_states, float("nan"), dtype=float)
    if values.size == 0 or n_states <= 0:
        return expanded
    if values.size >= n_states:
        expanded[:] = values[:n_states]
        return expanded
    if values.size == n_states - 1:
        expanded[0] = values[0]
        expanded[1:] = values
        return expanded
    expanded[: values.size] = values
    if values.size > 0 and values.size < n_states:
        expanded[values.size :] = values[-1]
    return expanded


def _precompute_panel_series(
    states: np.ndarray,
    params: SimulationParams,
) -> Dict[str, np.ndarray]:
    from template_model import compute_link_points, unpack_state

    n_states = states.shape[0]
    link_points = np.zeros((n_states, params.n_links + 1, 2), dtype=float)
    cart_positions = np.zeros(n_states, dtype=float)
    max_abs_wrapped_theta = np.zeros(n_states, dtype=float)
    max_abs_dtheta = np.zeros(n_states, dtype=float)

    for index, state in enumerate(states):
        pos, theta, _, dtheta = unpack_state(state, params=params)
        wrapped_theta = np.arctan2(np.sin(theta), np.cos(theta))
        link_points[index] = compute_link_points(pos, theta, params)
        cart_positions[index] = pos
        max_abs_wrapped_theta[index] = float(np.max(np.abs(wrapped_theta)))
        max_abs_dtheta[index] = float(np.max(np.abs(dtheta)))

    balance_mask = (
        (max_abs_wrapped_theta <= CONVERGENCE_ANGLE_THRESHOLD_RAD)
        & (max_abs_dtheta <= CONVERGENCE_RATE_THRESHOLD_RAD_S)
        & (np.abs(cart_positions) <= CONVERGENCE_CART_POSITION_THRESHOLD_M)
    )
    hold_steps = max(1, int(round(float(params.balance_hold_time_s) / float(params.t_step))))
    balance_streak = np.zeros(n_states, dtype=int)
    for index, is_balanced in enumerate(balance_mask):
        if is_balanced:
            balance_streak[index] = 1 if index == 0 else balance_streak[index - 1] + 1

    phase_labels = np.empty(n_states, dtype=object)
    phase_colors = np.empty(n_states, dtype=object)
    for index in range(n_states):
        if balance_streak[index] >= hold_steps:
            phase_labels[index] = "CONVERGED"
            phase_colors[index] = color("green")
        elif max_abs_wrapped_theta[index] <= SWING_UP_THRESHOLD_RAD:
            phase_labels[index] = "BALANCING"
            phase_colors[index] = "#d89b1d"
        else:
            phase_labels[index] = "SWING-UP"
            phase_colors[index] = color("orange")

    return {
        "link_points": link_points,
        "link_end_positions": link_points[:, 1:, :],
        "tip_positions": link_points[:, -1, :],
        "cart_positions": cart_positions,
        "tip_error_deg": np.rad2deg(max_abs_wrapped_theta),
        "balance_mask": balance_mask,
        "balance_streak": balance_streak,
        "hold_steps": np.full(n_states, hold_steps, dtype=int),
        "phase_labels": phase_labels,
        "phase_colors": phase_colors,
    }


def _compute_bounds(states: np.ndarray, params: SimulationParams) -> tuple[float, tuple[float, float]]:
    total_length = float(np.sum(params.link_lengths))
    cart_width = float(params.cart_width)
    max_cart = float(np.max(np.abs(states[:, 0])))
    x_limit = max(
        max_cart + total_length * 0.55 + cart_width * 0.8 + 0.08,
        cart_width * 2.8,
        DISPLAY_TRACK_LIMIT_M + cart_width * 0.9,
    )
    y_bounds = (-total_length - 0.28, total_length + 0.18)
    return x_limit, y_bounds


def _densify_linear_points(points: np.ndarray, samples_per_segment: int) -> np.ndarray:
    """Return a denser polyline without adding visible point markers."""
    trail = np.asarray(points, dtype=float)
    if trail.shape[0] < 2:
        return trail

    densified: list[np.ndarray] = [trail[0]]
    for start, end in zip(trail[:-1], trail[1:]):
        for step in range(1, samples_per_segment + 1):
            t = step / float(samples_per_segment)
            densified.append((1.0 - t) * start + t * end)
    return np.asarray(densified, dtype=float)


def _smooth_trail_points(points: np.ndarray, samples_per_segment: int = 12) -> np.ndarray:
    """Return a densified Catmull-Rom trail for smoother ghost paths."""
    trail = np.asarray(points, dtype=float)
    if trail.shape[0] < 4:
        return _densify_linear_points(trail, samples_per_segment)

    padded = np.vstack([trail[0], trail, trail[-1]])
    smoothed: list[np.ndarray] = [trail[0]]
    for index in range(1, padded.shape[0] - 2):
        p0 = padded[index - 1]
        p1 = padded[index]
        p2 = padded[index + 1]
        p3 = padded[index + 2]
        for step in range(1, samples_per_segment + 1):
            t = step / float(samples_per_segment)
            t2 = t * t
            t3 = t2 * t
            sample = 0.5 * (
                (2.0 * p1)
                + (-p0 + p2) * t
                + (2.0 * p0 - 5.0 * p1 + 4.0 * p2 - p3) * t2
                + (-p0 + 3.0 * p1 - 3.0 * p2 + p3) * t3
            )
            smoothed.append(sample)
    return np.asarray(smoothed, dtype=float)


def create_pendulum_panel(
    axis: plt.Axes,
    params: SimulationParams,
    title: str,
    states: np.ndarray,
    *,
    time_grid: Optional[np.ndarray] = None,
    inputs: Optional[np.ndarray] = None,
    solve_times: Optional[np.ndarray] = None,
    summary_metrics: Optional[Mapping[str, Any]] = None,
    x_limit: Optional[float] = None,
    y_bounds: Optional[tuple[float, float]] = None,
) -> Dict[str, Any]:
    """Create a unified 2D pendulum animation panel."""
    axis.set_facecolor(color("panel"))
    axis.set_xticks([])
    axis.set_yticks([])
    for side in axis.spines.values():
        side.set_visible(False)

    if x_limit is None or y_bounds is None:
        default_x_limit, default_y_bounds = _compute_bounds(states, params)
        x_limit = default_x_limit if x_limit is None else x_limit
        y_bounds = default_y_bounds if y_bounds is None else y_bounds

    n_states = int(states.shape[0])
    time_values = (
        np.asarray(time_grid, dtype=float).reshape(-1)
        if time_grid is not None
        else np.arange(n_states, dtype=float) * float(params.t_step)
    )
    input_series = _expand_step_series(inputs, n_states)
    solve_time_series = _expand_step_series(solve_times, n_states)
    summary = _normalize_summary_metrics(summary_metrics, np.asarray(solve_times if solve_times is not None else [], dtype=float))
    precomputed = _precompute_panel_series(states, params)

    motion_axis = axis.inset_axes([0.02, 0.07, 0.70, 0.87])
    stats_axis = axis.inset_axes([0.75, 0.08, 0.23, 0.84])

    motion_axis.set_xlim(-float(x_limit), float(x_limit))
    motion_axis.set_ylim(*y_bounds)
    motion_axis.set_aspect("equal")
    motion_axis.set_facecolor(color("panel"))
    motion_axis.set_xticks([])
    motion_axis.set_yticks([])
    for side in motion_axis.spines.values():
        side.set_visible(False)

    stats_axis.set_facecolor(color("panel_alt"))
    stats_axis.set_xticks([])
    stats_axis.set_yticks([])
    for side in stats_axis.spines.values():
        side.set_visible(False)

    axis.text(
        0.02, 0.985, title,
        transform=axis.transAxes, ha="left", va="top",
        fontsize=13, color=color("text"), fontweight=600,
    )
    axis.text(
        0.98, 0.985,
        f"H={params.n_horizon} | {int(round(_s_to_ms(params.t_step)))}ms | {params.n_links} {'link' if params.n_links == 1 else 'links'}",
        transform=axis.transAxes, ha="right", va="top",
        fontsize=8.5, color=color("text"),
        bbox={
            "boxstyle": "round,pad=0.28,rounding_size=0.18",
            "facecolor": color("panel_alt"),
            "edgecolor": color("line"),
            "linewidth": 0.8,
        },
    )

    motion_axis.plot(
        [-float(x_limit), float(x_limit)], [0.0, 0.0],
        color=color("line"), linewidth=2.0, zorder=1,
    )
    track_limit = DISPLAY_TRACK_LIMIT_M
    track_marker_half_height = max(0.12, 0.10 * float(np.sum(params.link_lengths)))
    track_marker_half_width = max(0.03, 0.03 * track_limit)
    track_end_markers = []
    for marker_x in (-track_limit, track_limit):
        post = Line2D(
            [marker_x, marker_x],
            [-track_marker_half_height, track_marker_half_height],
            color=color("warning"),
            linewidth=2.2,
            alpha=0.85,
            zorder=2,
        )
        top_cap = Line2D(
            [marker_x - track_marker_half_width, marker_x + track_marker_half_width],
            [track_marker_half_height, track_marker_half_height],
            color=color("warning"),
            linewidth=2.2,
            alpha=0.85,
            zorder=2,
        )
        bottom_cap = Line2D(
            [marker_x - track_marker_half_width, marker_x + track_marker_half_width],
            [-track_marker_half_height, -track_marker_half_height],
            color=color("warning"),
            linewidth=2.2,
            alpha=0.85,
            zorder=2,
        )
        motion_axis.add_line(post)
        motion_axis.add_line(top_cap)
        motion_axis.add_line(bottom_cap)
        track_end_markers.extend([post, top_cap, bottom_cap])
        motion_axis.text(
            marker_x, track_marker_half_height + 0.05,
            f"{marker_x:+.1f} m",
            ha="center", va="bottom", fontsize=7.5, color=color("warning"),
            alpha=0.90, zorder=2,
        )

    cart_width = float(params.cart_width)
    cart_height = float(params.cart_height)
    wheel_radius = float(params.wheel_radius)
    wheel_offset_x = 0.35 * cart_width
    wheel_y = -cart_height / 2.0 - wheel_radius

    trails = []
    for index in range(params.n_links):
        trail = Line2D(
            [],
            [],
            linewidth=TRAIL_LINEWIDTH,
            color=link_color(index),
            alpha=TRAIL_ALPHA,
            solid_capstyle="round",
            solid_joinstyle="round",
            zorder=2,
        )
        motion_axis.add_line(trail)
        trails.append(trail)

    cart = FancyBboxPatch(
        (-cart_width / 2.0, -cart_height / 2.0),
        cart_width,
        cart_height,
        boxstyle=f"round,pad=0.02,rounding_size={cart_height * 0.35}",
        facecolor=color("blue"),
        edgecolor="none",
        linewidth=0.0,
        alpha=0.95,
        zorder=4,
    )
    left_wheel = Circle((0.0, wheel_y), wheel_radius, facecolor=color("text"), edgecolor="none", alpha=0.88, zorder=3)
    right_wheel = Circle((0.0, wheel_y), wheel_radius, facecolor=color("text"), edgecolor="none", alpha=0.88, zorder=3)
    motion_axis.add_patch(cart)
    motion_axis.add_patch(left_wheel)
    motion_axis.add_patch(right_wheel)

    link_lines = []
    for index in range(params.n_links):
        line, = motion_axis.plot([], [], "-o", linewidth=3.4, markersize=5.8, color=link_color(index), zorder=5)
        link_lines.append(line)
    pivot_dot, = motion_axis.plot([], [], "o", markersize=5.8, color=link_color(0), zorder=6)

    phase_badge = FancyBboxPatch(
        (0.08, 0.05), 0.24, 0.06,
        transform=motion_axis.transAxes,
        boxstyle="round,pad=0.018,rounding_size=0.03",
        facecolor=color("orange"),
        edgecolor="none",
        alpha=0.95,
        zorder=7,
    )
    motion_axis.add_patch(phase_badge)
    phase_text = motion_axis.text(
        0.20, 0.08, "",
        transform=motion_axis.transAxes, ha="center", va="center",
        fontsize=9.4, color="white", fontweight=700, zorder=8,
    )

    progress_bg = Rectangle(
        (0.02, 0.015), 0.96, 0.014,
        transform=axis.transAxes,
        facecolor=color("grid"),
        edgecolor="none",
        zorder=3,
    )
    progress_fill = Rectangle(
        (0.02, 0.015), 0.0, 0.014,
        transform=axis.transAxes,
        facecolor=color("orange"),
        edgecolor="none",
        zorder=4,
    )
    axis.add_patch(progress_bg)
    axis.add_patch(progress_fill)

    stats_card = FancyBboxPatch(
        (0.0, 0.0), 1.0, 1.0,
        transform=stats_axis.transAxes,
        boxstyle="round,pad=0.02,rounding_size=0.04",
        facecolor=color("panel_alt"),
        edgecolor=color("line"),
        linewidth=0.8,
        zorder=1,
    )
    stats_axis.add_patch(stats_card)
    live_header = stats_axis.text(0.07, 0.96, "Live Metrics", ha="left", va="top", fontsize=11.5, color=color("text"), fontweight=700, zorder=2)
    run_header = stats_axis.text(0.07, 0.42, "Run Stats", ha="left", va="top", fontsize=11.5, color=color("text"), fontweight=700, zorder=2)

    separators = []
    for y_value in (0.90, 0.36):
        separator = Line2D([0.07, 0.93], [y_value, y_value], transform=stats_axis.transAxes, color=color("line"), linewidth=0.9, zorder=2)
        stats_axis.add_line(separator)
        separators.append(separator)

    live_label_specs = [
        ("time", "", 0.84),
        ("control", "", 0.79),
        ("cart", "", 0.74),
        ("tip err", "", 0.69),
        ("solver", "", 0.64),
    ]
    run_label_specs = [
        ("avg solve", _fmt(summary["avg_ms"], ".1f", " ms"), 0.30),
        ("p95 solve", _fmt(summary["p95_ms"], ".1f", " ms"), 0.25),
        ("max solve", _fmt(summary["max_ms"], ".1f", " ms"), 0.20),
        ("conv time", _fmt(summary["convergence_time_s"], ".2f", " s"), 0.15),
        ("cart max", _fmt(summary["max_cart_excursion_m"], ".3f", " m"), 0.10),
        ("peak force", _fmt(summary["peak_force_N"], ".1f", " N"), 0.05),
    ]
    stats_texts = []
    live_value_texts: Dict[str, Any] = {}
    for label, value, y_value in live_label_specs:
        label_artist = stats_axis.text(0.07, y_value, label, ha="left", va="center", fontsize=10.6, color=color("muted"), zorder=2)
        value_artist = stats_axis.text(0.90, y_value, value, ha="right", va="center", fontsize=10.8, color=color("text"), fontweight=600, zorder=2)
        live_value_texts[label] = value_artist
        stats_texts.extend([label_artist, value_artist])
    for label, value, y_value in run_label_specs:
        label_artist = stats_axis.text(0.07, y_value, label, ha="left", va="center", fontsize=10.4, color=color("muted"), zorder=2)
        value_artist = stats_axis.text(0.90, y_value, value, ha="right", va="center", fontsize=10.6, color=color("text"), fontweight=600, zorder=2)
        stats_texts.extend([label_artist, value_artist])

    solver_bar_bg = Rectangle(
        (0.07, 0.49), 0.86, 0.018,
        transform=stats_axis.transAxes,
        facecolor=color("grid"),
        edgecolor="none",
        zorder=2,
    )
    solver_bar_fill = Rectangle(
        (0.07, 0.49), 0.0, 0.018,
        transform=stats_axis.transAxes,
        facecolor=color("blue"),
        edgecolor="none",
        zorder=3,
    )
    stats_axis.add_patch(solver_bar_bg)
    stats_axis.add_patch(solver_bar_fill)

    artists = [
        cart,
        left_wheel,
        right_wheel,
        pivot_dot,
        *track_end_markers,
        *trails,
        solver_bar_bg,
        solver_bar_fill,
        phase_badge,
        progress_bg,
        progress_fill,
        stats_card,
        live_header,
        run_header,
        phase_text,
        *link_lines,
        *separators,
        *stats_texts,
    ]

    return {
        "axis": axis,
        "motion_axis": motion_axis,
        "stats_axis": stats_axis,
        "params": params,
        "states": states,
        "time_values": time_values,
        "input_series": input_series,
        "solve_time_series": solve_time_series,
        "summary_metrics": summary,
        "link_points": precomputed["link_points"],
        "link_end_positions": precomputed["link_end_positions"],
        "tip_positions": precomputed["tip_positions"],
        "cart_positions": precomputed["cart_positions"],
        "tip_error_deg": precomputed["tip_error_deg"],
        "balance_mask": precomputed["balance_mask"],
        "balance_streak": precomputed["balance_streak"],
        "hold_steps": int(precomputed["hold_steps"][0]) if n_states else 1,
        "phase_labels": precomputed["phase_labels"],
        "phase_colors": precomputed["phase_colors"],
        "cart": cart,
        "left_wheel": left_wheel,
        "right_wheel": right_wheel,
        "link_lines": link_lines,
        "pivot_dot": pivot_dot,
        "track_end_markers": track_end_markers,
        "trails": trails,
        "trail": trails[-1] if trails else None,
        "cart_width": cart_width,
        "cart_height": cart_height,
        "wheel_offset_x": wheel_offset_x,
        "wheel_y": wheel_y,
        "time_text": live_value_texts["time"],
        "force_text": live_value_texts["control"],
        "pos_text": live_value_texts["cart"],
        "tip_text": live_value_texts["tip err"],
        "solver_text": live_value_texts["solver"],
        "solver_bar_fill": solver_bar_fill,
        "phase_badge": phase_badge,
        "phase_text": phase_text,
        "progress_fill": progress_fill,
        "artists": artists,
    }


def update_pendulum_panel(
    panel: Dict[str, Any],
    state_index: int,
    *,
    sim_time: Optional[float] = None,
    force: Optional[float] = None,
    solve_time_s: Optional[float] = None,
) -> None:
    """Update a unified 2D pendulum animation panel."""
    if panel["states"].shape[0] == 0:
        return

    state_index = max(0, min(int(state_index), panel["states"].shape[0] - 1))
    points = panel["link_points"][state_index]
    pos = float(panel["cart_positions"][state_index])

    panel["cart"].set_bounds(
        pos - panel["cart_width"] / 2.0,
        -panel["cart_height"] / 2.0,
        panel["cart_width"],
        panel["cart_height"],
    )
    panel["left_wheel"].center = (pos - panel["wheel_offset_x"], panel["wheel_y"])
    panel["right_wheel"].center = (pos + panel["wheel_offset_x"], panel["wheel_y"])
    panel["pivot_dot"].set_data([points[0, 0]], [points[0, 1]])
    for index, line in enumerate(panel["link_lines"]):
        line.set_data(points[index : index + 2, 0], points[index : index + 2, 1])

    start_index = max(0, state_index - TIP_TRAIL_FRAMES + 1)
    end_point_history = panel["link_end_positions"][start_index : state_index + 1]
    for index, trail in enumerate(panel["trails"]):
        trail_points = end_point_history[:, index, :]
        if trail_points.shape[0] > 1:
            smoothed_trail = _smooth_trail_points(trail_points)
            trail.set_data(smoothed_trail[:, 0], smoothed_trail[:, 1])
        else:
            trail.set_data([], [])

    current_time = float(panel["time_values"][state_index]) if sim_time is None else float(sim_time)
    current_force = float(panel["input_series"][state_index]) if force is None else float(force)
    current_solve_time_s = float(panel["solve_time_series"][state_index]) if solve_time_s is None else float(solve_time_s)
    tip_error_deg = float(panel["tip_error_deg"][state_index])
    phase_label = str(panel["phase_labels"][state_index])
    phase_color = str(panel["phase_colors"][state_index])

    panel["time_text"].set_text(f"{current_time:5.2f} s")
    panel["force_text"].set_text(_fmt(current_force, "+6.3f", " N") if np.isfinite(current_force) else "\u2014")
    panel["pos_text"].set_text(f"{pos:+6.3f} m")
    panel["tip_text"].set_text(f"{tip_error_deg:6.3f} deg")

    deadline_ms = _s_to_ms(panel["params"].t_step)
    solve_ms = _s_to_ms(current_solve_time_s) if np.isfinite(current_solve_time_s) else float("nan")
    panel["solver_text"].set_text(
        f"{_fmt(solve_ms, '5.1f', ' ms')} / {deadline_ms:.0f} ms"
        if np.isfinite(solve_ms) else
        f"\u2014 / {deadline_ms:.0f} ms"
    )
    ratio = solve_ms / deadline_ms if np.isfinite(solve_ms) and deadline_ms > 0.0 else 0.0
    fill_ratio = float(np.clip(ratio, 0.0, 1.0))
    panel["solver_bar_fill"].set_width(0.24 * fill_ratio)
    if ratio > 1.0:
        pulse = 0.72 + 0.28 * np.sin(0.45 * state_index)
        panel["solver_bar_fill"].set_facecolor(color("critical"))
        panel["solver_bar_fill"].set_alpha(float(np.clip(pulse, 0.35, 1.0)))
    elif ratio > 0.8:
        panel["solver_bar_fill"].set_facecolor(color("warning"))
        panel["solver_bar_fill"].set_alpha(0.95)
    else:
        panel["solver_bar_fill"].set_facecolor(color("blue"))
        panel["solver_bar_fill"].set_alpha(0.95)

    badge_alpha = 0.88 + 0.08 * np.sin(0.35 * state_index)
    panel["phase_badge"].set_facecolor(phase_color)
    panel["phase_badge"].set_alpha(float(np.clip(badge_alpha, 0.75, 1.0)))
    panel["phase_text"].set_text(phase_label)

    progress_ratio = 0.0 if panel["states"].shape[0] <= 1 else state_index / float(panel["states"].shape[0] - 1)
    panel["progress_fill"].set_width(0.96 * progress_ratio)
    panel["progress_fill"].set_facecolor(phase_color)


def panel_artists(panel: Mapping[str, Any]) -> list[Any]:
    """Return the artist list for animation init/update hooks."""
    return list(panel.get("artists", []))
