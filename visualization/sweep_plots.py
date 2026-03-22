"""Sweep visualization: heatmaps, tradeoff plots, shortlist summaries, and GIFs."""
from __future__ import annotations

import logging
from io import BytesIO
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import matplotlib.pyplot as plt
import numpy as np
from matplotlib import animation
from matplotlib.colors import ListedColormap
from matplotlib.patches import Circle, FancyBboxPatch
from PIL import Image

from constants import (
    FIG_SIZE_ANIMATION,
    FIG_SIZE_SWEEP_LANDSCAPE,
    FIG_SIZE_SWEEP_TRADEOFFS,
    FIG_SIZE_TOP10_GIF,
    PLOT_DPI,
)
from params_schema import SimulationParams
from scoring import get_no_scored_rows_message, get_plot_title_suffix, get_top_rows
from utils import pendulum_folder_name as _pendulum_label
from visualization.theme import (
    HEADER_LAYOUTS,
    add_figure_header,
    apply_theme,
    color,
    format_milliseconds,
    format_seconds,
    link_color,
    reserve_header_space,
    status_color,
    style_axis,
)

logger = logging.getLogger(__name__)


def _float(value: Any) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return float("nan")


def _int(value: Any) -> int:
    try:
        return int(float(value))
    except (TypeError, ValueError):
        return 0


def _candidate_label(row: Dict[str, Any]) -> str:
    return f"{_int(row.get('control_interval_ms'))} ms | H={_int(row.get('horizon'))}"


def _row_mode(row: Dict[str, Any]) -> str:
    if _int(row.get("strict_feasible")) == 1:
        return "feasible"
    if str(row.get("status")) != "success":
        return "failed"
    reason = str(row.get("exclusion_reason", ""))
    if reason == "nonfinite_convergence":
        return "nonfinite_convergence"
    if reason == "incomplete_hold":
        return "incomplete_hold"
    if reason == "track_limit_exceeded":
        return "track_limit_exceeded"
    if reason == "deadline_missed":
        return "deadline_missed"
    return reason or "warning"


def _sort_key(row: Dict[str, Any]) -> Tuple[float, float, float]:
    return (
        _float(row.get("score")),
        _float(row.get("convergence_time_s")),
        _float(row.get("p95_solve_ms")),
    )


def _p95_slack_ms(row: Dict[str, Any]) -> float:
    deadline_ms = _float(row.get("control_interval_ms"))
    p95_solve_ms = _float(row.get("p95_solve_ms"))
    if not np.isfinite(deadline_ms) or not np.isfinite(p95_solve_ms):
        return float("nan")
    return float(deadline_ms - p95_solve_ms)


def save_placeholder_artifact(message: str, output_path: Path) -> Path:
    """Save a single-frame placeholder artifact that matches the target suffix."""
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
    save_format = "GIF" if output_path.suffix.lower() == ".gif" else "PNG"
    image.save(output_path, format=save_format)
    image.close()
    buffer.close()
    return output_path


def _build_metric_grid(rows: Sequence[Dict[str, Any]], metric: str) -> Tuple[np.ndarray, List[int], List[int]]:
    intervals = sorted({_int(row.get("control_interval_ms")) for row in rows})
    horizons = sorted({_int(row.get("horizon")) for row in rows})
    grid = np.full((len(intervals), len(horizons)), np.nan, dtype=float)
    for row in rows:
        i = intervals.index(_int(row.get("control_interval_ms")))
        j = horizons.index(_int(row.get("horizon")))
        grid[i, j] = _float(row.get(metric))
    return grid, intervals, horizons


def _add_recommendation_marker(axis: plt.Axes, recommended_row: Optional[Dict[str, Any]], intervals: List[int], horizons: List[int]) -> None:
    if recommended_row is None:
        return
    try:
        i = intervals.index(_int(recommended_row.get("control_interval_ms")))
        j = horizons.index(_int(recommended_row.get("horizon")))
    except ValueError:
        return
    axis.scatter([j], [i], marker="*", s=180, color=color("gold"), edgecolor=color("text"), linewidth=0.8, zorder=5)


def _style_heatmap_axis(axis: plt.Axes, intervals: List[int], horizons: List[int], title: str) -> None:
    axis.set_title(title, loc="left")
    axis.set_xlabel("Prediction horizon")
    axis.set_ylabel("Control interval [ms]")
    axis.set_xticks(range(len(horizons)))
    axis.set_xticklabels(horizons, rotation=0)
    axis.set_yticks(range(len(intervals)))
    axis.set_yticklabels(intervals)


def plot_control_interval_sweep_landscape(
    rows: List[Dict[str, Any]],
    output_directory: Path,
    n_links: int,
    scoring_metadata: Dict[str, Any],
) -> Path:
    """Render a 2×2 dashboard covering the full sweep landscape."""
    plot_path = output_directory / "control_interval_sweep_landscape.png"
    if not rows:
        return save_placeholder_artifact("No sweep rows available.", plot_path)

    apply_theme()
    figure, axes = plt.subplots(2, 2, figsize=FIG_SIZE_SWEEP_LANDSCAPE)
    axes = axes.flatten()
    add_figure_header(
        figure,
        f"Sweep Landscape — {_pendulum_label(n_links)}",
        f"Full-grid view of score, convergence, P95 solve time, and failure structure{get_plot_title_suffix(scoring_metadata)}.",
        layout="default",
    )

    score_grid, intervals, horizons = _build_metric_grid(rows, "score")
    conv_grid, _, _ = _build_metric_grid(rows, "convergence_time_s")
    deadline_grid, _, _ = _build_metric_grid(rows, "p95_solve_ms")

    category_grid = np.full_like(score_grid, np.nan)
    category_labels = [
        "feasible",
        "incomplete_hold",
        "track_exceeded",
        "deadline_missed",
        "no_convergence",
        "failed",
    ]
    category_colors = [
        color("recommended"),
        color("warning"),
        color("pink"),
        color("brown"),
        color("muted"),
        color("critical"),
    ]
    for row in rows:
        i = intervals.index(_int(row.get("control_interval_ms")))
        j = horizons.index(_int(row.get("horizon")))
        reason = str(row.get("exclusion_reason", ""))
        if reason == "feasible":
            category_grid[i, j] = 0
        elif reason == "incomplete_hold":
            category_grid[i, j] = 1
        elif reason == "track_limit_exceeded":
            category_grid[i, j] = 2
        elif reason == "deadline_missed":
            category_grid[i, j] = 3
        elif reason == "nonfinite_convergence":
            category_grid[i, j] = 4
        else:
            category_grid[i, j] = 5

    heatmaps = [
        (axes[0], score_grid, "Score", "viridis_r"),
        (axes[1], conv_grid, "Convergence Time [s]", "YlGnBu_r"),
        (axes[2], deadline_grid, "P95 Solve Time [ms]", "magma_r"),
    ]
    for axis, grid, title, cmap_name in heatmaps:
        grid_masked = np.ma.masked_invalid(grid)
        image = axis.imshow(grid_masked, aspect="auto", cmap=cmap_name)
        _style_heatmap_axis(axis, intervals, horizons, title)
        _add_recommendation_marker(axis, scoring_metadata.get("recommended_row"), intervals, horizons)
        figure.colorbar(image, ax=axis, fraction=0.046, pad=0.04)

    category_axis = axes[3]
    category_image = category_axis.imshow(
        np.ma.masked_invalid(category_grid),
        aspect="auto",
        cmap=ListedColormap(category_colors),
        vmin=0,
        vmax=len(category_colors) - 1,
    )
    _style_heatmap_axis(category_axis, intervals, horizons, "Feasibility / Failure Map")
    _add_recommendation_marker(category_axis, scoring_metadata.get("recommended_row"), intervals, horizons)
    cbar = figure.colorbar(category_image, ax=category_axis, fraction=0.046, pad=0.04, ticks=range(len(category_labels)))
    cbar.ax.set_yticklabels(category_labels)

    reserve_header_space(figure, layout="default")
    figure.savefig(plot_path, dpi=PLOT_DPI)
    plt.close(figure)
    return plot_path


def plot_control_interval_sweep_tradeoffs(
    rows: List[Dict[str, Any]],
    output_directory: Path,
    n_links: int,
    scoring_metadata: Dict[str, Any],
) -> Path:
    """Render a full-sweep tradeoff scatter with feasibility-aware encoding."""
    plot_path = output_directory / "control_interval_sweep_tradeoffs.png"
    converged_rows = [row for row in rows if str(row.get("status")) == "success" and _int(row.get("converged")) == 1]
    if not converged_rows:
        return save_placeholder_artifact(get_no_scored_rows_message(scoring_metadata), plot_path)

    apply_theme()
    figure, axis = plt.subplots(figsize=FIG_SIZE_SWEEP_TRADEOFFS)
    add_figure_header(
        figure,
        f"Tradeoff Map — {_pendulum_label(n_links)}",
        "All converged runs: convergence time versus P95 solve time, with cart displacement encoded in marker size.",
        layout="compact",
    )
    style_axis(axis, grid_axis="both")

    grouped: Dict[str, List[Dict[str, Any]]] = {}
    for row in converged_rows:
        grouped.setdefault(_row_mode(row), []).append(row)

    for mode, grouped_rows in grouped.items():
        sizes = [90 + 160 * min(2.0, max(0.0, _float(row.get("max_cart_excursion_m")))) for row in grouped_rows]
        axis.scatter(
            [_float(row.get("convergence_time_s")) for row in grouped_rows],
            [_float(row.get("p95_solve_ms")) for row in grouped_rows],
            s=sizes,
            color=status_color(mode),
            alpha=0.72,
            edgecolor=color("panel"),
            linewidth=0.8,
            label=mode.replace("_", " "),
        )

    recommended_row = scoring_metadata.get("recommended_row")
    if recommended_row is not None:
        axis.scatter(
            [_float(recommended_row.get("convergence_time_s"))],
            [_float(recommended_row.get("p95_solve_ms"))],
            marker="*",
            s=260,
            color=color("gold"),
            edgecolor=color("text"),
            linewidth=0.9,
            zorder=5,
            label="recommended",
        )

    for row in sorted(get_top_rows(rows, limit=5), key=_sort_key):
        axis.annotate(
            _candidate_label(row),
            (_float(row.get("convergence_time_s")), _float(row.get("p95_solve_ms"))),
            xytext=(6, 4),
            textcoords="offset points",
            fontsize=8,
            color=color("text"),
        )

    axis.set_xlabel("Convergence time [s]")
    axis.set_ylabel("P95 solve time [ms]")
    axis.legend(loc="upper right", ncol=2)
    reserve_header_space(figure, layout="compact")
    figure.savefig(plot_path, dpi=PLOT_DPI)
    plt.close(figure)
    return plot_path


def plot_top3_metrics_vs_horizon(
    rows: List[Dict[str, Any]],
    output_directory: Path,
    n_links: int,
    scoring_metadata: Dict[str, Any],
) -> Path:
    """Render a shortlist comparison chart using absolute engineering metrics."""
    top_rows = get_top_rows(rows, limit=3)
    plot_path = output_directory / "control_interval_sweep_top3_metrics.png"
    if not top_rows:
        return save_placeholder_artifact(get_no_scored_rows_message(scoring_metadata), plot_path)

    apply_theme()
    figure, axes = plt.subplots(2, 3, figsize=(16, 8), sharey=True)
    add_figure_header(
        figure,
        f"Shortlist Metrics — {_pendulum_label(n_links)}",
        f"Top candidates compared on absolute runtime and motion diagnostics{get_plot_title_suffix(scoring_metadata)}.",
        layout="default",
    )
    y_positions = np.arange(len(top_rows))
    labels = [_candidate_label(row) for row in top_rows]
    metric_specs = [
        {
            "title": "Convergence Time [s]",
            "value": lambda row: _float(row.get("convergence_time_s")),
            "formatter": lambda value: format_seconds(value, 2),
        },
        {
            "title": "Avg Solve [ms]",
            "value": lambda row: _float(row.get("avg_solve_ms")),
            "formatter": lambda value: format_milliseconds(value, 1),
        },
        {
            "title": "P95 Solve [ms]",
            "value": lambda row: _float(row.get("p95_solve_ms")),
            "formatter": lambda value: format_milliseconds(value, 1),
        },
        {
            "title": "Max Solve [ms]",
            "value": lambda row: _float(row.get("max_solve_ms")),
            "formatter": lambda value: format_milliseconds(value, 1),
        },
        {
            "title": "Cart Max [m]",
            "value": lambda row: _float(row.get("max_cart_excursion_m")),
            "formatter": lambda value: f"{value:.3f} m",
        },
        {
            "title": "Force Max [N]",
            "value": lambda row: _float(row.get("peak_force_N")),
            "formatter": lambda value: f"{value:.1f} N",
        },
    ]
    axes_flat = axes.flatten()
    for axis, spec in zip(axes_flat, metric_specs):
        style_axis(axis, grid_axis="x")
        values = np.asarray([spec["value"](row) for row in top_rows], dtype=float)
        finite_values = np.where(np.isfinite(values))[0]
        best_index = None
        if finite_values.size:
            best_index = int(finite_values[np.argmin(values[finite_values])])

        for index, (y_pos, row, value) in enumerate(zip(y_positions, top_rows, values)):
            if not np.isfinite(value):
                axis.text(
                    0.02,
                    y_pos,
                    "n/a",
                    transform=axis.get_yaxis_transform(),
                    va="center",
                    ha="left",
                    fontsize=9,
                    color=color("muted"),
                )
                continue
            axis.plot(
                [0.0, value],
                [y_pos, y_pos],
                color=color("line"),
                linewidth=1.3,
                zorder=1,
            )
            axis.scatter(
                [value],
                [y_pos],
                s=120 if _int(row.get("is_recommended")) == 1 else 80,
                marker="*" if _int(row.get("is_recommended")) == 1 else "o",
                color=status_color(_row_mode(row)),
                edgecolor=color("panel"),
                linewidth=1.0,
                zorder=3,
            )
            if index == best_index:
                axis.scatter(
                    [value],
                    [y_pos],
                    s=210,
                    facecolors="none",
                    edgecolors=color("gold"),
                    linewidths=1.4,
                    zorder=4,
                )
            axis.text(
                value,
                y_pos,
                f"  {spec['formatter'](value)}",
                va="center",
                ha="left",
                fontsize=8.5,
                color=color("text"),
            )
        axis.set_title(spec["title"], loc="left")
        axis.set_xlabel(spec["title"])
        axis.invert_yaxis()
        if finite_values.size:
            max_value = float(np.nanmax(values[finite_values]))
            axis.set_xlim(left=0.0, right=max_value * 1.28 if max_value > 0.0 else 1.0)

    axes_flat[0].set_yticks(y_positions)
    axes_flat[0].set_yticklabels(labels)
    axes_flat[3].set_yticks(y_positions)
    axes_flat[3].set_yticklabels(labels)
    for axis in (axes_flat[1], axes_flat[2], axes_flat[4], axes_flat[5]):
        axis.tick_params(labelleft=False)

    reserve_header_space(figure, layout="default")
    figure.savefig(plot_path, dpi=PLOT_DPI)
    plt.close(figure)
    return plot_path


def plot_top3_summary(
    rows: List[Dict[str, Any]],
    output_directory: Path,
    n_links: int,
    scoring_metadata: Dict[str, Any],
) -> Path:
    """Render a briefing panel for the recommended run and nearest alternatives."""
    top_rows = get_top_rows(rows, limit=3)
    plot_path = output_directory / "control_interval_sweep_top3_summary.png"
    if not top_rows:
        return save_placeholder_artifact(get_no_scored_rows_message(scoring_metadata), plot_path)

    apply_theme()
    figure = plt.figure(figsize=(14, 8))
    grid = figure.add_gridspec(2, 2, width_ratios=[1.1, 1.3], height_ratios=[0.75, 1.25], wspace=0.18, hspace=0.28)
    card_axis = figure.add_subplot(grid[0, 0])
    table_axis = figure.add_subplot(grid[0, 1])
    scatter_axis = figure.add_subplot(grid[1, 0])
    delta_axis = figure.add_subplot(grid[1, 1])
    add_figure_header(
        figure,
        f"Shortlist Briefing — {_pendulum_label(n_links)}",
        f"Winner card, tradeoff view, and delta-to-winner comparison{get_plot_title_suffix(scoring_metadata)}.",
        layout="default",
    )

    recommended_row = scoring_metadata.get("recommended_row") or top_rows[0]

    # Winner card
    card_axis.axis("off")
    card_axis.text(0.0, 0.95, "Recommended Configuration", fontsize=12, fontweight="bold", color=color("text"), va="top")
    ci_ms = _float(recommended_row.get("control_interval_ms"))
    h = _int(recommended_row.get("horizon"))
    h_time = ci_ms * h / 1000.0
    card_axis.text(
        0.0,
        0.80,
        "\n".join([
            _candidate_label(recommended_row),
            f"interval: {ci_ms:.0f} ms  |  horizon: {h}  |  {h_time:.2f} s",
            f"conv: {_float(recommended_row.get('convergence_time_s')):.3f} s",
            f"avg solve: {_float(recommended_row.get('avg_solve_ms')):.3f} ms",
            f"p95 solve: {_float(recommended_row.get('p95_solve_ms')):.1f} ms",
            f"max solve: {_float(recommended_row.get('max_solve_ms')):.1f} ms",
            f"cart max: {_float(recommended_row.get('max_cart_excursion_m')):.3f} m",
            f"force max: {_float(recommended_row.get('peak_force_N')):.1f} N",
            f"score: {_float(recommended_row.get('score')):.3f}",
        ]),
        fontsize=10.5,
        color=color("text"),
        va="top",
        linespacing=1.5,
        bbox={"boxstyle": "round,pad=0.5", "facecolor": color("panel_alt"), "edgecolor": color("line")},
    )

    # Shortlist table
    table_axis.axis("off")
    table_axis.set_title("Top Alternatives", loc="left")
    cell_text = [
        [
            str(index + 1),
            _candidate_label(row),
            f"{_float(row.get('avg_solve_ms')):.1f}",
            f"{_float(row.get('p95_solve_ms')):.1f}",
            f"{_float(row.get('max_cart_excursion_m')):.3f}",
            f"{_float(row.get('score')):.3f}",
        ]
        for index, row in enumerate(top_rows[:6])
    ]
    table = table_axis.table(
        cellText=cell_text,
        colLabels=["Rank", "Candidate", "Avg [ms]", "P95 [ms]", "Cart Max [m]", "Score"],
        loc="center",
        cellLoc="center",
        colLoc="center",
        bbox=[0.0, 0.05, 1.0, 0.82],
    )
    table.auto_set_font_size(False)
    table.set_fontsize(9)
    for (row_index, _col_index), cell in table.get_celld().items():
        cell.set_edgecolor(color("line"))
        if row_index == 0:
            cell.set_facecolor(color("panel_alt"))
            cell.set_text_props(weight="bold")

    # Tradeoff scatter
    style_axis(scatter_axis, grid_axis="both")
    scatter_axis.set_title("Tradeoff Scatter", loc="left")
    for row in top_rows:
        scatter_axis.scatter(
            _float(row.get("convergence_time_s")),
            _float(row.get("p95_solve_ms")),
            s=110 if _int(row.get("is_recommended")) == 1 else 80,
            marker="*" if _int(row.get("is_recommended")) == 1 else "o",
            color=status_color(_row_mode(row)),
            edgecolor=color("panel"),
            linewidth=1.0,
        )
        scatter_axis.annotate(_candidate_label(row), (_float(row.get("convergence_time_s")), _float(row.get("p95_solve_ms"))), xytext=(6, 4), textcoords="offset points", fontsize=8)
    scatter_axis.set_xlabel("Convergence time [s]")
    scatter_axis.set_ylabel("P95 solve [ms]")

    # Delta to winner
    style_axis(delta_axis, grid_axis="x")
    delta_axis.set_title("Delta to Winner", loc="left")
    comparison_rows = top_rows[1:6]
    metrics = ["convergence_time_s", "p95_solve_ms", "max_cart_excursion_m"]
    metric_colors = [color("nominal"), color("warning"), color("indigo")]
    y_positions = np.arange(len(comparison_rows))
    delta_axis.axvline(0.0, color=color("threshold"), linestyle="--", linewidth=1.0)
    for metric, metric_color in zip(metrics, metric_colors):
        deltas = [_float(row.get(metric)) - _float(recommended_row.get(metric)) for row in comparison_rows]
        delta_axis.scatter(deltas, y_positions, s=70, color=metric_color, label=metric)
    delta_axis.set_yticks(y_positions)
    delta_axis.set_yticklabels([_candidate_label(row) for row in comparison_rows])
    delta_axis.invert_yaxis()
    delta_axis.legend(loc="lower right")

    reserve_header_space(figure, layout="default")
    figure.savefig(plot_path, dpi=PLOT_DPI)
    plt.close(figure)
    return plot_path


def _create_pendulum_animation_panel(
    axis: plt.Axes,
    params: SimulationParams,
    title: str,
    x_limit: float,
    y_bounds: tuple[float, float],
) -> Dict[str, Any]:
    """Create one subplot panel for a cart-pendulum animation."""
    axis.set_xlim(-x_limit, x_limit)
    axis.set_ylim(*y_bounds)
    axis.set_aspect("equal")
    axis.set_facecolor(color("panel"))
    axis.set_title(title, fontsize=11, loc="left", color=color("text"))
    axis.set_xticks([])
    axis.set_yticks([])
    for side in axis.spines.values():
        side.set_visible(False)

    # Track line and limit markers — match individual run GIF style
    axis.plot([-x_limit, x_limit], [0.0, 0.0], color=color("line"), linewidth=2.0)
    track_limit = params.cart_position_limit
    if track_limit < x_limit:
        axis.axvline(-track_limit, color=color("warning"), linestyle="--", linewidth=1.8, alpha=0.75)
        axis.axvline( track_limit, color=color("warning"), linestyle="--", linewidth=1.8, alpha=0.75)
        label_y = y_bounds[1] * 0.06
        axis.text(-track_limit, label_y, f"\u2212{track_limit:.1f} m",
                  ha="center", fontsize=8.5, color=color("warning"), va="bottom", fontweight="semibold")
        axis.text( track_limit, label_y, f"+{track_limit:.1f} m",
                  ha="center", fontsize=8.5, color=color("warning"), va="bottom", fontweight="semibold")

    cart_width = params.cart_width
    cart_height = params.cart_height
    wheel_radius = params.wheel_radius
    wheel_offset_x = 0.35 * cart_width
    wheel_y = -cart_height / 2.0 - wheel_radius

    cart = FancyBboxPatch(
        (-cart_width / 2.0, -cart_height / 2.0), cart_width, cart_height,
        boxstyle=f"round,pad=0.02,rounding_size={cart_height * 0.35}",
        facecolor=color("blue"), edgecolor="none", linewidth=0.0, alpha=0.95,
    )
    left_wheel = Circle((0.0, wheel_y), wheel_radius, facecolor=color("text"), edgecolor="none", alpha=0.88)
    right_wheel = Circle((0.0, wheel_y), wheel_radius, facecolor=color("text"), edgecolor="none", alpha=0.88)
    n_links = params.n_links
    link_lines = []
    for i in range(n_links):
        line, = axis.plot([], [], "-o", linewidth=3.4, markersize=6.0, color=link_color(i))
        link_lines.append(line)
    pivot_dot, = axis.plot([], [], "o", markersize=6.0, color=link_color(0), zorder=5)

    info_box = {"boxstyle": "round,pad=0.25", "facecolor": color("panel"), "edgecolor": "none", "alpha": 0.92}
    time_text  = axis.text(0.03, 0.95, "", transform=axis.transAxes, va="top",
                           fontsize=13, color=color("text"), bbox=info_box)
    force_text = axis.text(0.03, 0.86, "", transform=axis.transAxes, va="top", color=color("muted"))
    pos_text   = axis.text(0.03, 0.79, "", transform=axis.transAxes, va="top", color=color("muted"))

    axis.add_patch(cart)
    axis.add_patch(left_wheel)
    axis.add_patch(right_wheel)

    return {
        "cart": cart,
        "left_wheel": left_wheel,
        "right_wheel": right_wheel,
        "link_lines": link_lines,
        "pivot_dot": pivot_dot,
        "time_text": time_text,
        "force_text": force_text,
        "pos_text": pos_text,
        "cart_width": cart_width,
        "cart_height": cart_height,
        "wheel_offset_x": wheel_offset_x,
        "wheel_y": wheel_y,
        "n_links": n_links,
    }


def _update_pendulum_animation_panel(
    panel: Dict[str, Any],
    state: np.ndarray,
    sim_time: float,
    params: SimulationParams,
    force: float = float("nan"),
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
    panel["left_wheel"].center = (pos - panel["wheel_offset_x"], panel["wheel_y"])
    panel["right_wheel"].center = (pos + panel["wheel_offset_x"], panel["wheel_y"])
    panel["pivot_dot"].set_data([points[0, 0]], [points[0, 1]])
    n_links = panel["n_links"]
    for i in range(n_links):
        panel["link_lines"][i].set_data(points[i:i+2, 0], points[i:i+2, 1])
    panel["time_text"].set_text(f"t {sim_time:5.2f} s")
    if np.isfinite(force):
        panel["force_text"].set_text(f"control  {force:+6.2f} N")
        panel["pos_text"].set_text(f"cart      {pos:+6.2f} m")
    else:
        panel["force_text"].set_text(f"cart      {pos:+6.2f} m")
        panel["pos_text"].set_text("")


def save_top_control_interval_gif(
    rows: List[Dict[str, Any]],
    output_directory: Path,
    n_links: int,
    scoring_metadata: Dict[str, Any],
) -> Path:
    """Render a row-packed GIF of the ten best control-interval sweep runs."""
    from io_csv import load_time_series_csv

    top_rows = get_top_rows(rows, limit=3)
    gif_path = output_directory / "control_interval_sweep_top3.gif"
    if not top_rows:
        return save_placeholder_artifact(get_no_scored_rows_message(scoring_metadata), gif_path)

    clip_data: List[Dict[str, Any]] = []
    max_sim_time = 0.0
    for row in top_rows:
        from simulation import build_runtime_parameters  # local import avoids circular import

        params = build_runtime_parameters(
            n_links,
            horizon_override=_int(row.get("horizon")),
            control_interval_override_s=_float(row.get("control_interval_s")),
        )
        csv_path_str = str(row.get("csv_path", "")).strip()
        if not csv_path_str:
            continue
        csv_path = Path(csv_path_str)
        if not csv_path.is_file():
            continue
        states, inputs, time_grid, _, _, _ = load_time_series_csv(csv_path, params)
        clip_data.append({"row": row, "params": params, "states": states, "inputs": inputs, "time_grid": time_grid})
        max_sim_time = max(max_sim_time, float(time_grid[-1]))

    if not clip_data:
        return save_placeholder_artifact("No saved time-series CSVs available for top sweep rows.", gif_path)

    fps = 20
    total_frames = max(1, int(np.ceil(max_sim_time * fps)) + 1)
    common_times = np.linspace(0.0, max_sim_time, total_frames)

    apply_theme()
    clip_count = len(clip_data)
    # Single-column layout: one row per clip, matching individual run GIF width
    row_sizes = [1] * clip_count

    panel_h_in = FIG_SIZE_ANIMATION[1]          # ~5.8 in per panel
    fig_w_in = FIG_SIZE_ANIMATION[0]            # 12.5 in
    header_inches = HEADER_LAYOUTS["default"].content_top_in + 0.35
    bottom_margin_in = 0.25
    row_gap_in = 0.12
    figure_height = header_inches + clip_count * panel_h_in + (clip_count - 1) * row_gap_in + bottom_margin_in
    figure = plt.figure(figsize=(fig_w_in, figure_height))

    top_margin = header_inches / figure_height
    bottom_margin = bottom_margin_in / figure_height
    row_gap = row_gap_in / figure_height
    side_margin = 0.025
    panel_width = 1.0 - 2.0 * side_margin
    panel_height = (1.0 - top_margin - bottom_margin - row_gap * (clip_count - 1)) / clip_count

    row_axes: List[plt.Axes] = []
    for row_index in range(clip_count):
        bottom = 1.0 - top_margin - (row_index + 1) * panel_height - row_index * row_gap
        row_axes.append(figure.add_axes((side_margin, bottom, panel_width, panel_height)))
    panels: List[Dict[str, Any]] = []
    global_x_limit = 0.0
    global_y_min = 0.0
    global_y_max = 0.0
    for clip in clip_data:
        params = clip["params"]
        states = clip["states"]
        total_length = float(np.sum(params.link_lengths))
        cart_width = params.cart_width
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
        title = f"#{index + 1} {_candidate_label(row)} | {_row_mode(row)} | score={_float(row.get('score')):.2f}"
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
        f"Top Sweep Animations: {_pendulum_label(n_links)}",
        f"Best runs ranked by conservative score{get_plot_title_suffix(scoring_metadata)}.",
        layout="default",
    )
    # Skip reserve_header_space — panels are manually positioned via add_axes
    # and top_margin already accounts for the header.

    def initialize() -> List[Any]:
        artists: List[Any] = []
        for panel, clip in zip(panels, clip_data):
            _update_pendulum_animation_panel(panel, clip["states"][0], 0.0, clip["params"])
            artists.extend(
                [panel["cart"], panel["left_wheel"], panel["right_wheel"]]
                + panel["link_lines"]
                + [panel["time_text"], panel["force_text"], panel["pos_text"]]
            )
        return artists

    def update(frame_index: int) -> List[Any]:
        artists: List[Any] = []
        current_time = float(common_times[frame_index])
        for panel, clip in zip(panels, clip_data):
            time_grid = clip["time_grid"]
            state_index = int(np.searchsorted(time_grid, current_time, side="right") - 1)
            state_index = max(0, min(state_index, clip["states"].shape[0] - 1))
            state_time = float(time_grid[state_index])
            force_index = max(0, state_index - 1)
            force = float(clip["inputs"][force_index]) if clip["inputs"].size > 0 else float("nan")
            _update_pendulum_animation_panel(panel, clip["states"][state_index], state_time, clip["params"], force=force)
            artists.extend(
                [panel["cart"], panel["left_wheel"], panel["right_wheel"]]
                + panel["link_lines"]
                + [panel["time_text"], panel["force_text"], panel["pos_text"]]
            )
        return artists

    anim = animation.FuncAnimation(
        figure, update, init_func=initialize,
        frames=total_frames, interval=1000.0 / fps, blit=False, repeat=False,
    )
    anim.save(str(gif_path), writer=animation.PillowWriter(fps=fps))
    plt.close(figure)
    return gif_path


def save_comparison_gif(
    feasible_meta: Dict[str, Any],
    nonfeasible_meta: Dict[str, Any],
    output_dir: Path,
    n_links: int,
) -> Path:
    """Render a side-by-side GIF: deadline-enforced winner vs unbounded winner."""
    from io_csv import load_time_series_csv
    from simulation import build_runtime_parameters

    gif_path = output_dir / "control_interval_comparison.gif"

    clips: List[Dict[str, Any]] = []
    panel_labels: List[str] = []
    for meta, label in [(feasible_meta, "Deadline-Enforced"), (nonfeasible_meta, "Unbounded")]:
        row = (meta or {}).get("recommended_row")
        if row is None:
            continue
        params = build_runtime_parameters(
            n_links,
            horizon_override=_int(row.get("horizon")),
            control_interval_override_s=_float(row.get("control_interval_s")),
        )
        csv_path = Path(str(row.get("csv_path", "")).strip())
        if not csv_path.is_file():
            continue
        states, inputs, time_grid, _, _, _ = load_time_series_csv(csv_path, params)
        clips.append({"row": row, "params": params, "states": states,
                      "inputs": inputs, "time_grid": time_grid})
        panel_labels.append(label)

    if not clips:
        return save_placeholder_artifact("No winners found for comparison GIF.", gif_path)

    # Shared spatial bounds across both panels
    global_x_limit = 0.0
    global_y_min = 0.0
    global_y_max = 0.0
    for clip in clips:
        p = clip["params"]
        tl = float(np.sum(p.link_lengths))
        max_cart = float(np.max(np.abs(clip["states"][:, 0])))
        global_x_limit = max(global_x_limit, max_cart + tl * 0.55 + p.cart_width * 0.8 + 0.08)
        global_y_min = min(global_y_min, -tl - 0.28)
        global_y_max = max(global_y_max, tl + 0.18)

    fps = 20
    max_time = max(float(c["time_grid"][-1]) for c in clips)
    total_frames = max(1, int(np.ceil(max_time * fps)) + 1)
    common_times = np.linspace(0.0, max_time, total_frames)

    apply_theme()
    n_panels = len(clips)
    # 1 row × N columns — each panel sized like the individual run GIF.
    panel_h_in = FIG_SIZE_ANIMATION[1]
    fig_w_in = FIG_SIZE_ANIMATION[0] * n_panels
    header_inches = HEADER_LAYOUTS["default"].content_top_in + 0.35
    bottom_margin_in = 0.25
    figure_height = header_inches + panel_h_in + bottom_margin_in
    figure = plt.figure(figsize=(fig_w_in, figure_height))

    top_margin = header_inches / figure_height
    bottom_margin = bottom_margin_in / figure_height
    side_margin = 0.015
    col_gap = 0.01
    panel_width = (1.0 - 2.0 * side_margin - col_gap * (n_panels - 1)) / n_panels
    panel_height = 1.0 - top_margin - bottom_margin
    axes_list = []
    for i in range(n_panels):
        left = side_margin + i * (panel_width + col_gap)
        axes_list.append(figure.add_axes((left, bottom_margin, panel_width, panel_height)))

    panels: List[Dict[str, Any]] = []
    for axis, clip, label in zip(axes_list, clips, panel_labels):
        row = clip["row"]
        conv_s = _float(row.get("convergence_time_s"))
        p95_ms = _float(row.get("p95_solve_ms"))
        title = (
            f"{label}  \u2014  {_candidate_label(row)}\n"
            f"conv {conv_s:.2f} s  |  p95 {p95_ms:.1f} ms"
        )
        panels.append(_create_pendulum_animation_panel(
            axis, clip["params"], title,
            x_limit=global_x_limit,
            y_bounds=(global_y_min, global_y_max),
        ))

    add_figure_header(
        figure,
        f"Mode Comparison \u2014 {_pendulum_label(n_links)}",
        "Deadline-enforced winner vs unbounded winner \u2014 same physics, different solver budget.",
        layout="default",
    )

    def initialize() -> List[Any]:
        artists: List[Any] = []
        for panel, clip in zip(panels, clips):
            _update_pendulum_animation_panel(panel, clip["states"][0], 0.0, clip["params"])
            artists.extend(
                [panel["cart"], panel["left_wheel"], panel["right_wheel"]]
                + panel["link_lines"]
                + [panel["time_text"], panel["force_text"], panel["pos_text"]]
            )
        return artists

    def update(frame_index: int) -> List[Any]:
        artists: List[Any] = []
        t = float(common_times[frame_index])
        for panel, clip in zip(panels, clips):
            idx = int(np.searchsorted(clip["time_grid"], t, side="right") - 1)
            idx = max(0, min(idx, clip["states"].shape[0] - 1))
            force_index = max(0, idx - 1)
            force = float(clip["inputs"][force_index]) if clip["inputs"].size > 0 else float("nan")
            _update_pendulum_animation_panel(
                panel, clip["states"][idx], float(clip["time_grid"][idx]), clip["params"], force=force
            )
            artists.extend(
                [panel["cart"], panel["left_wheel"], panel["right_wheel"]]
                + panel["link_lines"]
                + [panel["time_text"], panel["force_text"], panel["pos_text"]]
            )
        return artists

    anim = animation.FuncAnimation(
        figure, update, init_func=initialize,
        frames=total_frames, interval=1000.0 / fps, blit=False, repeat=False,
    )
    anim.save(str(gif_path), writer=animation.PillowWriter(fps=fps))
    plt.close(figure)
    return gif_path
