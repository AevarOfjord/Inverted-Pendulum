"""Sweep visualization: top-10 metrics plots, summary table, and GIF."""
from __future__ import annotations

import logging
from io import BytesIO
from pathlib import Path
from typing import Any, Dict, List, Optional

import matplotlib.pyplot as plt
import numpy as np
from matplotlib import animation
from matplotlib.patches import Circle, FancyBboxPatch
from PIL import Image

from constants import (
    FIG_SIZE_ANIMATION,
    FIG_SIZE_HORIZON_SWEEP,
    FIG_SIZE_TOP10_GIF,
    GRID_ALPHA,
    PLOT_DPI,
)
from scoring import get_no_scored_rows_message, get_plot_title_suffix, get_top_rows
from visualization.theme import add_figure_header, apply_theme, color, link_color, reserve_header_space, style_axis

logger = logging.getLogger(__name__)


def _pendulum_label(n_links: int) -> str:
    return f"{n_links} Pendulum" if n_links == 1 else f"{n_links} Pendulums"


def _format_markdown_value(value: Any, digits: int = 3) -> str:
    """Format values for the sweep markdown report."""
    if isinstance(value, str):
        if not value:
            return "-"
        try:
            numeric = float(value)
        except (TypeError, ValueError):
            return value
    else:
        try:
            numeric = float(value)
        except (TypeError, ValueError):
            return str(value)
    if np.isnan(numeric):
        return "-"
    if abs(numeric - round(numeric)) < 1.0e-12:
        return str(int(round(numeric)))
    return f"{numeric:.{digits}f}"


def _interval_colors(rows: List[Dict[str, Any]]) -> Dict[int, str]:
    ordered_intervals = sorted({int(row["control_interval_ms"]) for row in rows})
    palette = [
        color("blue"),
        color("pink"),
        color("green"),
        color("orange"),
        color("indigo"),
        color("teal"),
        color("brown"),
        color("red"),
    ]
    return {
        interval_ms: palette[index % len(palette)]
        for index, interval_ms in enumerate(ordered_intervals)
    }


def _annotate_interval(axis: plt.Axes, horizon: int, value: float, label: str, tone: str) -> None:
    axis.annotate(
        label,
        (horizon, value),
        xytext=(7, 5),
        textcoords="offset points",
        fontsize=7.5,
        color=tone,
        bbox={
            "boxstyle": "round,pad=0.18,rounding_size=0.35",
            "facecolor": color("panel"),
            "edgecolor": "none",
            "alpha": 0.96,
        },
    )


def _metric_panel(axis: plt.Axes, title: str) -> None:
    style_axis(axis, grid_axis="both")
    axis.set_title(title, loc="left", fontsize=11, pad=4, color=color("text"))


def save_placeholder_gif(message: str, output_path: Path) -> Path:
    """Save a single-frame placeholder GIF with a centered message."""
    apply_theme()
    figure, axis = plt.subplots(figsize=FIG_SIZE_ANIMATION)
    axis.axis("off")
    figure.patch.set_facecolor(color("figure"))
    axis.set_facecolor(color("panel"))
    axis.text(0.5, 0.5, message, ha="center", va="center", fontsize=12, color=color("muted"))
    figure.tight_layout()
    buffer = BytesIO()
    figure.savefig(buffer, format="png", dpi=PLOT_DPI)
    plt.close(figure)
    buffer.seek(0)
    image = Image.open(buffer)
    image.save(output_path, format="GIF")
    image.close()
    buffer.close()
    return output_path


def plot_horizon_sweep_results(
    rows: List[Dict[str, Any]],
    output_directory: Path,
    n_links: int,
    title: Optional[str] = None,
    filename: str = "horizon_sweep_comparison.png",
) -> Path:
    """Create one comparison plot for all tested horizons."""
    if not rows:
        raise ValueError("No sweep rows available to plot.")
    apply_theme()

    horizons = np.asarray([int(row["horizon"]) for row in rows], dtype=int)
    success_mask = np.asarray([row["status"] == "success" for row in rows], dtype=bool)
    failed_mask = ~success_mask
    converged_mask = np.asarray([int(row["converged"]) == 1 for row in rows], dtype=bool)

    convergence_metric = np.asarray([float(row["convergence_time_s"]) for row in rows], dtype=float)
    max_cart_metric = np.asarray([float(row["max_cart_excursion_m"]) for row in rows], dtype=float)
    avg_solve_metric = np.asarray([float(row["avg_solve_ms"]) for row in rows], dtype=float)
    max_solve_metric = np.asarray([float(row["max_solve_ms"]) for row in rows], dtype=float)
    deadline_ms = float(rows[0]["deadline_ms"])

    figure, axes = plt.subplots(4, 1, figsize=FIG_SIZE_HORIZON_SWEEP, sharex=True)
    add_figure_header(
        figure,
        title if title is not None else f"Horizon Sweep Comparison: {_pendulum_label(n_links)}",
        "Convergence and runtime tradeoffs across prediction horizons.",
        layout="default",
    )

    finite_convergence = convergence_metric[np.isfinite(convergence_metric)]
    fallback_level = float(np.max(finite_convergence) + 0.5) if finite_convergence.size else 1.0
    axes[0].plot(
        horizons[success_mask & converged_mask],
        convergence_metric[success_mask & converged_mask],
        marker="o", linewidth=2.0, color=color("blue"),
    )
    if np.any(success_mask & ~converged_mask):
        axes[0].scatter(
            horizons[success_mask & ~converged_mask],
            np.full(np.sum(success_mask & ~converged_mask), fallback_level),
            marker="x", s=80, color=color("orange"), label="Not converged",
        )
    if np.any(failed_mask):
        axes[0].scatter(
            horizons[failed_mask],
            np.full(np.sum(failed_mask), fallback_level + 0.5),
            marker="x", s=80, color=color("red"), label="Failed",
        )
    axes[0].set_ylabel("Convergence time [s]")
    style_axis(axes[0])
    if np.any(success_mask & ~converged_mask) or np.any(failed_mask):
        axes[0].legend(loc="upper right")

    axes[1].plot(horizons[success_mask], max_cart_metric[success_mask], marker="o", linewidth=2.0, color=color("orange"))
    if np.any(failed_mask):
        axes[1].scatter(
            horizons[failed_mask],
            np.full(np.sum(failed_mask), np.nanmax(max_cart_metric[success_mask]) if np.any(success_mask) else 0.0),
            marker="x", s=80, color=color("red"), label="Failed",
        )
    axes[1].set_ylabel("Max |cart pos| [m]")
    style_axis(axes[1])
    if np.any(failed_mask):
        axes[1].legend(loc="upper right")

    axes[2].plot(horizons[success_mask], max_solve_metric[success_mask], marker="o", linewidth=2.0, color=color("indigo"))
    if np.any(failed_mask):
        axes[2].scatter(horizons[failed_mask], np.full(np.sum(failed_mask), deadline_ms), marker="x", s=80, color=color("red"))
    axes[2].axhline(deadline_ms, color=color("red"), linestyle="--", linewidth=1.2, label="Deadline")
    axes[2].set_ylabel("Max solve time [ms]")
    style_axis(axes[2])
    axes[2].legend(loc="upper left")

    axes[3].plot(horizons[success_mask], avg_solve_metric[success_mask], marker="o", linewidth=2.0, color=color("green"))
    if np.any(failed_mask):
        axes[3].scatter(horizons[failed_mask], np.full(np.sum(failed_mask), deadline_ms), marker="x", s=80, color=color("red"))
    axes[3].axhline(deadline_ms, color=color("red"), linestyle="--", linewidth=1.2, label="Deadline")
    axes[3].set_xlabel("Prediction horizon")
    axes[3].set_ylabel("Avg solve time [ms]")
    style_axis(axes[3])
    axes[3].legend(loc="upper left")
    reserve_header_space(figure, layout="default")
    plot_path = output_directory / filename
    figure.savefig(plot_path, dpi=PLOT_DPI)
    plt.close(figure)
    return plot_path


def _create_pendulum_animation_panel(
    axis: plt.Axes,
    params: Dict[str, Any],
    title: str,
    x_limit: float,
    y_bounds: tuple[float, float],
) -> Dict[str, Any]:
    """Create one subplot panel for a cart-pendulum animation."""
    axis.set_xlim(-x_limit, x_limit)
    axis.set_ylim(*y_bounds)
    axis.set_aspect("equal")
    axis.set_facecolor(color("panel"))
    axis.set_title(title, fontsize=18, loc="left", color=color("text"))
    axis.set_xticks([])
    axis.set_yticks([])
    for side in axis.spines.values():
        side.set_visible(False)
    axis.plot([-x_limit, x_limit], [0.0, 0.0], color=color("line"), linewidth=1.5)
    track_limit = float(params["cart_position_limit"])
    if track_limit < x_limit:
        axis.axvline(-track_limit, color=color("grid"), linestyle="--", linewidth=0.8)
        axis.axvline(track_limit, color=color("grid"), linestyle="--", linewidth=0.8)

    cart_width = float(params["cart_width"])
    cart_height = float(params["cart_height"])
    wheel_radius = float(params["wheel_radius"])
    wheel_offset_x = 0.35 * cart_width
    wheel_y = -cart_height / 2.0 - wheel_radius

    cart = FancyBboxPatch(
        (-cart_width / 2.0, -cart_height / 2.0), cart_width, cart_height,
        boxstyle=f"round,pad=0.02,rounding_size={cart_height * 0.35}",
        facecolor=color("blue"), edgecolor="none", linewidth=0.0, alpha=0.97,
    )
    shadow = FancyBboxPatch(
        (-cart_width / 2.0, -cart_height / 2.0 - 0.015), cart_width, cart_height,
        boxstyle=f"round,pad=0.02,rounding_size={cart_height * 0.35}",
        facecolor=color("shadow"), edgecolor="none", linewidth=0.0, alpha=0.18,
    )
    left_wheel = Circle((0.0, wheel_y), wheel_radius, facecolor=color("text"), edgecolor="none", alpha=0.88)
    right_wheel = Circle((0.0, wheel_y), wheel_radius, facecolor=color("text"), edgecolor="none", alpha=0.88)
    link_line, = axis.plot([], [], "-o", linewidth=2.8, markersize=4.8, color=color("orange"))
    time_text = axis.text(
        0.03, 0.95, "", transform=axis.transAxes, va="top", fontsize=16, color=color("text"),
        bbox={"boxstyle": "round,pad=0.25", "facecolor": color("panel"), "edgecolor": "none", "alpha": 0.92},
    )

    axis.add_patch(shadow)
    axis.add_patch(cart)
    axis.add_patch(left_wheel)
    axis.add_patch(right_wheel)

    return {
        "axis": axis,
        "shadow": shadow,
        "cart": cart,
        "left_wheel": left_wheel,
        "right_wheel": right_wheel,
        "link_line": link_line,
        "time_text": time_text,
        "cart_width": cart_width,
        "cart_height": cart_height,
        "wheel_offset_x": wheel_offset_x,
        "wheel_y": wheel_y,
    }


def _update_pendulum_animation_panel(
    panel: Dict[str, Any],
    state: np.ndarray,
    sim_time: float,
    params: Dict[str, Any],
) -> None:
    """Update one subplot panel for a cart-pendulum animation."""
    from template_model import compute_link_points, unpack_state

    pos, theta, _, _ = unpack_state(state, params=params)
    points = compute_link_points(pos, theta, params)

    panel["cart"].set_bounds(
        pos - panel["cart_width"] / 2.0,
        -panel["cart_height"] / 2.0,
        panel["cart_width"],
        panel["cart_height"],
    )
    panel["shadow"].set_bounds(
        pos - panel["cart_width"] / 2.0,
        -panel["cart_height"] / 2.0 - 0.015,
        panel["cart_width"],
        panel["cart_height"],
    )
    panel["left_wheel"].center = (pos - panel["wheel_offset_x"], panel["wheel_y"])
    panel["right_wheel"].center = (pos + panel["wheel_offset_x"], panel["wheel_y"])
    panel["link_line"].set_data(points[:, 0], points[:, 1])
    panel["time_text"].set_text(f"t  {sim_time:5.2f} s")


def plot_top10_metrics_vs_horizon(
    rows: List[Dict[str, Any]],
    output_directory: Path,
    n_links: int,
    scoring_metadata: Dict[str, Any],
) -> Path:
    """4-panel scatter: convergence, max cart pos, max solve, avg solve vs horizon."""
    top_rows = get_top_rows(rows, limit=10)
    plot_path = output_directory / "control_interval_sweep_top10_metrics.png"

    if not top_rows:
        return save_placeholder_gif(get_no_scored_rows_message(scoring_metadata), plot_path)

    apply_theme()
    figure, axes = plt.subplots(2, 2, figsize=(12, 9))
    axes = axes.flatten()
    interval_colors = _interval_colors(top_rows)

    metric_specs = [
        ("convergence_time_s", "Convergence time [s]"),
        ("max_cart_excursion_m", "Max cart position [m]"),
        ("max_solve_ms", "Max solve time [ms]"),
        ("avg_solve_ms", "Avg solve time [ms]"),
    ]

    for axis, (metric_key, ylabel) in zip(axes, metric_specs):
        grouped_rows: Dict[int, List[Dict[str, Any]]] = {}
        for row in top_rows:
            grouped_rows.setdefault(int(row["control_interval_ms"]), []).append(row)
        for interval_ms, rows_for_interval in grouped_rows.items():
            sorted_rows = sorted(rows_for_interval, key=lambda row: int(row["horizon"]))
            if len(sorted_rows) > 1:
                axis.plot(
                    [int(row["horizon"]) for row in sorted_rows],
                    [float(row[metric_key]) for row in sorted_rows],
                    color=interval_colors[interval_ms],
                    linewidth=1.2,
                    alpha=0.35,
                )
        for rank_index, row in enumerate(top_rows):
            horizon = int(row["horizon"])
            value = float(row[metric_key])
            ci_ms = int(row["control_interval_ms"])
            point_color = interval_colors[ci_ms]
            label = f"{ci_ms}ms"
            axis.scatter(
                horizon,
                value,
                color=point_color,
                s=110,
                zorder=3,
                edgecolor=color("panel"),
                linewidth=1.6,
            )
            _annotate_interval(axis, horizon, value, label, point_color)
        axis.set_xlabel("Prediction horizon")
        _metric_panel(axis, ylabel)

    add_figure_header(
        figure,
        f"Top 10 Metrics vs Horizon — {_pendulum_label(n_links)}",
        f"Best candidates by score{get_plot_title_suffix(scoring_metadata)}.",
        layout="default",
    )
    reserve_header_space(figure, layout="default")
    figure.savefig(plot_path, dpi=PLOT_DPI)
    plt.close(figure)
    return plot_path


def plot_top10_summary(
    rows: List[Dict[str, Any]],
    output_directory: Path,
    n_links: int,
    scoring_metadata: Dict[str, Any],
) -> Path:
    """2 scatter panels (convergence, p95 solve vs horizon) + ranking table."""
    top_rows = get_top_rows(rows, limit=10)
    plot_path = output_directory / "control_interval_sweep_top10_summary.png"

    if not top_rows:
        return save_placeholder_gif(get_no_scored_rows_message(scoring_metadata), plot_path)

    apply_theme()
    figure = plt.figure(figsize=(12.8, 6.4))
    outer_grid = figure.add_gridspec(1, 2, width_ratios=[2.35, 1.15], wspace=0.16)
    left_grid = outer_grid[0, 0].subgridspec(2, 1, hspace=0.3)
    axes = [figure.add_subplot(left_grid[i, 0]) for i in range(2)]
    table_axis = figure.add_subplot(outer_grid[0, 1])
    interval_colors = _interval_colors(top_rows)
    add_figure_header(
        figure,
        f"Top 10 Summary — {_pendulum_label(n_links)}",
        f"Convergence and p95 latency for the best scored runs{get_plot_title_suffix(scoring_metadata)}.",
        layout="default",
    )

    metric_specs = [
        ("convergence_time_s", "Convergence time [s]"),
        ("p95_solve_ms", "P95 solve time [ms]"),
    ]

    for axis, (metric_key, ylabel) in zip(axes, metric_specs):
        grouped_rows: Dict[int, List[Dict[str, Any]]] = {}
        for row in top_rows:
            grouped_rows.setdefault(int(row["control_interval_ms"]), []).append(row)
        for interval_ms, rows_for_interval in grouped_rows.items():
            sorted_rows = sorted(rows_for_interval, key=lambda row: int(row["horizon"]))
            if len(sorted_rows) > 1:
                axis.plot(
                    [int(row["horizon"]) for row in sorted_rows],
                    [float(row[metric_key]) for row in sorted_rows],
                    color=interval_colors[interval_ms],
                    linewidth=1.2,
                    alpha=0.35,
                )
        for rank_index, row in enumerate(top_rows):
            horizon = int(row["horizon"])
            value = float(row[metric_key])
            ci_ms = int(row["control_interval_ms"])
            label = f"{ci_ms}ms"
            point_color = interval_colors[ci_ms]
            axis.scatter(
                horizon,
                value,
                color=point_color,
                s=110,
                zorder=3,
                edgecolor=color("panel"),
                linewidth=1.6,
            )
            _annotate_interval(axis, horizon, value, label, point_color)
        _metric_panel(axis, ylabel)

    for axis in axes:
        axis.set_xlabel("Prediction horizon")

    # Ranking table.
    table_axis.axis("off")
    table_axis.set_title("Top 10 Ranked", fontsize=11, pad=6, color=color("text"), loc="left")
    table_data = []
    for rank, row in enumerate(top_rows, start=1):
        table_data.append([
            str(rank),
            str(int(row["control_interval_ms"])),
            str(int(row["horizon"])),
            f"{float(row['score']):.3f}",
        ])

    col_labels = ["Rank", "CI (ms)", "Horizon", "Score"]

    ranking_table = table_axis.table(
        cellText=table_data,
        colLabels=col_labels,
        loc="upper center",
        bbox=[0.02, 0.28, 0.96, 0.68],
        cellLoc="center",
        colLoc="center",
    )
    ranking_table.auto_set_font_size(False)
    ranking_table.set_fontsize(9)
    ranking_table.scale(1.0, 1.18)
    for (row_index, col_index), cell in ranking_table.get_celld().items():
        if row_index == 0:
            cell.set_text_props(weight="bold")
            cell.set_facecolor("#eef2f7")
            cell.set_edgecolor(color("line"))
        else:
            point_color = interval_colors[int(top_rows[row_index - 1]["control_interval_ms"])]
            if col_index == 0:
                cell.set_text_props(color=point_color, weight="bold")
            cell.set_facecolor("#f7f8fb" if row_index % 2 == 0 else color("panel"))
            cell.set_edgecolor(color("line"))

    reserve_header_space(figure, layout="default")
    figure.savefig(plot_path, dpi=PLOT_DPI)
    plt.close(figure)
    return plot_path


def save_top_control_interval_gif(
    rows: List[Dict[str, Any]],
    output_directory: Path,
    n_links: int,
    scoring_metadata: Dict[str, Any],
) -> Path:
    """Render a row-packed GIF of the ten best control-interval sweep runs."""
    from io_csv import load_time_series_csv

    top_rows = get_top_rows(rows, limit=10)
    gif_path = output_directory / "control_interval_sweep_top10.gif"

    if not top_rows:
        return save_placeholder_gif(get_no_scored_rows_message(scoring_metadata), gif_path)

    clip_data: List[Dict[str, Any]] = []
    max_sim_time = 0.0
    for row in top_rows:
        from main import build_runtime_parameters  # deferred import to avoid circular dep
        params = build_runtime_parameters(
            n_links,
            horizon_override=int(row["horizon"]),
            control_interval_override_s=float(row["control_interval_s"]),
        )
        csv_path = Path(str(row["csv_path"]))
        states, inputs, time_grid, _, _, _ = load_time_series_csv(csv_path, params)
        clip_data.append({"row": row, "params": params, "states": states, "inputs": inputs, "time_grid": time_grid})
        max_sim_time = max(max_sim_time, float(time_grid[-1]))

    fps = 20
    total_frames = max(1, int(np.ceil(max_sim_time * fps)) + 1)
    common_times = np.linspace(0.0, max_sim_time, total_frames)

    apply_theme()
    clip_count = len(clip_data)
    if clip_count <= 4:
        row_sizes = [clip_count]
    elif clip_count <= 8:
        first_row = min(4, int(np.ceil(clip_count / 2.0)))
        row_sizes = [first_row, clip_count - first_row]
    else:
        remaining = clip_count - 4
        second_row = int(np.ceil(remaining / 2.0))
        row_sizes = [4, second_row, remaining - second_row]

    width, base_height = FIG_SIZE_TOP10_GIF
    figure_height = base_height * (0.34 + 0.20 * len(row_sizes))
    figure = plt.figure(figsize=(width, figure_height))
    top_margin = 0.035
    bottom_margin = 0.035
    side_margin = 0.03
    row_gap = 0.015
    col_gap = 0.008
    max_cols = max(row_sizes)
    panel_width = (1.0 - 2.0 * side_margin - col_gap * (max_cols - 1)) / max_cols
    panel_height = (1.0 - top_margin - bottom_margin - row_gap * (len(row_sizes) - 1)) / len(row_sizes)

    row_axes: List[plt.Axes] = []
    for row_index, row_size in enumerate(row_sizes):
        row_width = row_size * panel_width + (row_size - 1) * col_gap
        start_x = 0.5 - row_width / 2.0
        bottom = 1.0 - top_margin - (row_index + 1) * panel_height - row_index * row_gap
        for column_index in range(row_size):
            left = start_x + column_index * (panel_width + col_gap)
            row_axes.append(figure.add_axes([left, bottom, panel_width, panel_height]))
    panels: List[Dict[str, Any]] = []
    global_x_limit = 0.0
    global_y_min = 0.0
    global_y_max = 0.0
    for clip in clip_data:
        params = clip["params"]
        states = clip["states"]
        total_length = float(np.sum(params["link_lengths"]))
        cart_width = float(params["cart_width"])
        max_cart = float(np.max(np.abs(states[:, 0])))
        clip_x_limit = max(max_cart + total_length * 0.55 + cart_width * 0.8 + 0.08, cart_width * 2.8)
        clip_y_min = -total_length - 0.28
        clip_y_max = total_length + 0.18
        global_x_limit = max(global_x_limit, clip_x_limit)
        global_y_min = min(global_y_min, clip_y_min)
        global_y_max = max(global_y_max, clip_y_max)

    for index, axis in enumerate(row_axes):
        row = clip_data[index]["row"]
        params = clip_data[index]["params"]
        title = f"#{index + 1}  {int(row['control_interval_ms'])} ms  H={int(row['horizon'])}  score={float(row['score']):.2f}"
        panels.append(
            _create_pendulum_animation_panel(
                axis,
                params,
                title,
                x_limit=global_x_limit,
                y_bounds=(global_y_min, global_y_max),
            )
        )

    add_figure_header(
        figure,
        f"Top 10 Control-Interval Sweep Animations: {_pendulum_label(n_links)}",
        f"Best runs ranked by convergence and latency{get_plot_title_suffix(scoring_metadata)}.",
        layout="default",
    )
    reserve_header_space(figure, layout="default")

    def initialize() -> List[Any]:
        artists: List[Any] = []
        for panel, clip in zip(panels, clip_data):
            _update_pendulum_animation_panel(panel, clip["states"][0], 0.0, clip["params"])
            artists.extend([panel["cart"], panel["left_wheel"], panel["right_wheel"], panel["link_line"], panel["time_text"]])
        return artists

    def update(frame_index: int) -> List[Any]:
        artists: List[Any] = []
        current_time = float(common_times[frame_index])
        for panel, clip in zip(panels, clip_data):
            time_grid = clip["time_grid"]
            state_index = int(np.searchsorted(time_grid, current_time, side="right") - 1)
            state_index = max(0, min(state_index, clip["states"].shape[0] - 1))
            state_time = float(time_grid[state_index])
            _update_pendulum_animation_panel(panel, clip["states"][state_index], state_time, clip["params"])
            artists.extend([panel["cart"], panel["left_wheel"], panel["right_wheel"], panel["link_line"], panel["time_text"]])
        return artists

    anim = animation.FuncAnimation(
        figure, update, init_func=initialize,
        frames=total_frames, interval=1000.0 / fps, blit=False, repeat=False,
    )
    anim.save(str(gif_path), writer=animation.PillowWriter(fps=fps))
    plt.close(figure)
    return gif_path
