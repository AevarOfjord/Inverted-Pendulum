"""Sweep visualization: heatmaps, horizon sweep comparisons, top-10 overlays, GIF."""
from __future__ import annotations

import logging
from io import BytesIO
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import matplotlib.pyplot as plt
import numpy as np
from matplotlib import animation, colors
from matplotlib.patches import Circle, Rectangle
from PIL import Image

from constants import (
    FIG_SIZE_ANIMATION,
    FIG_SIZE_HEATMAP,
    FIG_SIZE_HORIZON_SWEEP,
    FIG_SIZE_SCORE,
    FIG_SIZE_TOP10,
    FIG_SIZE_TOP10_GIF,
    GRID_ALPHA,
    PLOT_DPI,
)
from scoring import get_no_scored_rows_message, get_plot_title_suffix, get_top_rows

logger = logging.getLogger(__name__)


def _pendulum_label(n_links: int) -> str:
    return f"{n_links} Pendulum" if n_links == 1 else f"{n_links} Pendulums"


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


def save_placeholder_gif(message: str, output_path: Path) -> Path:
    """Save a single-frame placeholder GIF with a centered message."""
    figure, axis = plt.subplots(figsize=FIG_SIZE_ANIMATION)
    axis.axis("off")
    axis.text(0.5, 0.5, message, ha="center", va="center", fontsize=12)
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

    finite_convergence = convergence_metric[np.isfinite(convergence_metric)]
    fallback_level = float(np.max(finite_convergence) + 0.5) if finite_convergence.size else 1.0
    axes[0].plot(
        horizons[success_mask & converged_mask],
        convergence_metric[success_mask & converged_mask],
        marker="o", linewidth=2.0, color="tab:blue",
    )
    if np.any(success_mask & ~converged_mask):
        axes[0].scatter(
            horizons[success_mask & ~converged_mask],
            np.full(np.sum(success_mask & ~converged_mask), fallback_level),
            marker="x", s=80, color="tab:orange", label="not converged",
        )
    if np.any(failed_mask):
        axes[0].scatter(
            horizons[failed_mask],
            np.full(np.sum(failed_mask), fallback_level + 0.5),
            marker="x", s=80, color="tab:red", label="failed",
        )
    axes[0].set_ylabel("Convergence time [s]")
    default_title = f"Horizon Sweep Comparison: {_pendulum_label(n_links)}"
    axes[0].set_title(title if title is not None else default_title)
    axes[0].grid(True, alpha=GRID_ALPHA)
    if np.any(success_mask & ~converged_mask) or np.any(failed_mask):
        axes[0].legend(loc="upper right")

    axes[1].plot(horizons[success_mask], max_cart_metric[success_mask], marker="o", linewidth=2.0, color="tab:orange")
    if np.any(failed_mask):
        axes[1].scatter(
            horizons[failed_mask],
            np.full(np.sum(failed_mask), np.nanmax(max_cart_metric[success_mask]) if np.any(success_mask) else 0.0),
            marker="x", s=80, color="tab:red", label="failed",
        )
    axes[1].set_ylabel("Max |cart pos| [m]")
    axes[1].grid(True, alpha=GRID_ALPHA)
    if np.any(failed_mask):
        axes[1].legend(loc="upper right")

    axes[2].plot(horizons[success_mask], max_solve_metric[success_mask], marker="o", linewidth=2.0, color="tab:purple")
    if np.any(failed_mask):
        axes[2].scatter(horizons[failed_mask], np.full(np.sum(failed_mask), deadline_ms), marker="x", s=80, color="tab:red")
    axes[2].axhline(deadline_ms, color="tab:red", linestyle="--", linewidth=1.2, label="deadline")
    axes[2].set_ylabel("Max solve time [ms]")
    axes[2].grid(True, alpha=GRID_ALPHA)
    axes[2].legend(loc="upper left")

    axes[3].plot(horizons[success_mask], avg_solve_metric[success_mask], marker="o", linewidth=2.0, color="tab:green")
    if np.any(failed_mask):
        axes[3].scatter(horizons[failed_mask], np.full(np.sum(failed_mask), deadline_ms), marker="x", s=80, color="tab:red")
    axes[3].axhline(deadline_ms, color="tab:red", linestyle="--", linewidth=1.2, label="deadline")
    axes[3].set_xlabel("Prediction horizon")
    axes[3].set_ylabel("Avg solve time [ms]")
    axes[3].grid(True, alpha=GRID_ALPHA)
    axes[3].legend(loc="upper left")

    figure.tight_layout()
    plot_path = output_directory / filename
    figure.savefig(plot_path, dpi=PLOT_DPI)
    plt.close(figure)
    return plot_path


def _build_metric_matrix(
    rows: List[Dict[str, Any]],
    horizons: np.ndarray,
    control_intervals_ms: np.ndarray,
    value_getter,
    default_value: float = np.nan,
) -> np.ndarray:
    """Convert sweep rows into a dense 2-D matrix for plotting."""
    horizon_index = {int(value): idx for idx, value in enumerate(horizons)}
    interval_index = {int(value): idx for idx, value in enumerate(control_intervals_ms)}
    matrix = np.full((control_intervals_ms.size, horizons.size), default_value, dtype=float)
    for row in rows:
        matrix[interval_index[int(row["control_interval_ms"])], horizon_index[int(row["horizon"])]] = float(value_getter(row))
    return matrix


def _plot_matrix_heatmap(
    axis: plt.Axes,
    matrix: np.ndarray,
    horizons: np.ndarray,
    control_intervals_ms: np.ndarray,
    title: str,
    colorbar_label: str,
    cmap,
    norm=None,
) -> Any:
    """Render a heatmap for control-interval matrix results."""
    image = axis.imshow(matrix, origin="lower", aspect="auto", cmap=cmap, norm=norm)
    axis.set_title(title)
    axis.set_xlabel("Prediction horizon")
    axis.set_ylabel("Control interval [ms]")
    axis.set_xticks(np.arange(horizons.size))
    axis.set_xticklabels([str(int(value)) for value in horizons])
    axis.set_yticks(np.arange(control_intervals_ms.size))
    axis.set_yticklabels([str(int(value)) for value in control_intervals_ms])
    axis.grid(False)
    return plt.colorbar(image, ax=axis, label=colorbar_label)


def plot_control_interval_sweep_results(
    rows: List[Dict[str, Any]],
    output_directory: Path,
    n_links: int,
) -> Path:
    """Create a 2-D heatmap summary for the control-interval matrix sweep."""
    if not rows:
        raise ValueError("No sweep rows available to plot.")

    horizons = np.asarray(sorted({int(row["horizon"]) for row in rows}), dtype=int)
    control_intervals_ms = np.asarray(sorted({int(row["control_interval_ms"]) for row in rows}), dtype=int)
    status_matrix = _build_metric_matrix(
        rows, horizons, control_intervals_ms,
        lambda row: (
            -1.0 if row["status"] != "success"
            else 2.0 if int(row["converged"]) == 1 and int(row["real_time_safe"]) == 1
            else 1.0 if int(row["converged"]) == 1
            else 0.0
        ),
        default_value=-1.0,
    )
    avg_solve_matrix = _build_metric_matrix(rows, horizons, control_intervals_ms, lambda row: row["avg_solve_ms"])
    max_solve_matrix = _build_metric_matrix(rows, horizons, control_intervals_ms, lambda row: row["max_solve_ms"])
    score_matrix = _build_metric_matrix(rows, horizons, control_intervals_ms, lambda row: row["score"])

    figure, axes = plt.subplots(2, 2, figsize=FIG_SIZE_HEATMAP)
    status_cmap = colors.ListedColormap(["tab:red", "tab:orange", "tab:blue", "tab:green"])
    status_norm = colors.BoundaryNorm([-1.5, -0.5, 0.5, 1.5, 2.5], status_cmap.N)
    status_colorbar = _plot_matrix_heatmap(
        axes[0, 0], status_matrix, horizons, control_intervals_ms,
        "Run status", "status", status_cmap, norm=status_norm,
    )
    status_colorbar.set_ticks([-1.0, 0.0, 1.0, 2.0])
    status_colorbar.set_ticklabels(["failed", "ran", "converged", "conv+RT"])

    viridis_cmap = plt.cm.viridis.copy()
    viridis_cmap.set_bad("lightgray")
    magma_cmap = plt.cm.magma.copy()
    magma_cmap.set_bad("lightgray")
    score_cmap = plt.cm.RdYlGn_r.copy()
    score_cmap.set_bad("lightgray")

    _plot_matrix_heatmap(axes[0, 1], np.ma.masked_invalid(avg_solve_matrix), horizons, control_intervals_ms, "Average solve time", "ms", viridis_cmap)
    _plot_matrix_heatmap(axes[1, 0], np.ma.masked_invalid(max_solve_matrix), horizons, control_intervals_ms, "Max solve time", "ms", magma_cmap)
    _plot_matrix_heatmap(axes[1, 1], np.ma.masked_invalid(score_matrix), horizons, control_intervals_ms, "Score (lower is better)", "score", score_cmap)

    figure.suptitle(f"Control-Interval Sweep: {_pendulum_label(n_links)}")
    figure.tight_layout()
    plot_path = output_directory / "control_interval_sweep_heatmaps.png"
    figure.savefig(plot_path, dpi=PLOT_DPI)
    plt.close(figure)
    return plot_path


def plot_top_control_interval_combinations(
    rows: List[Dict[str, Any]],
    output_directory: Path,
    n_links: int,
    scoring_metadata: Dict[str, Any],
) -> Path:
    """Overlay the ten best matrix-sweep combinations across the main comparison metrics."""
    top_rows = get_top_rows(rows, limit=10)
    plot_path = output_directory / "control_interval_sweep_top10_overlay.png"
    if not top_rows:
        figure, axis = plt.subplots(figsize=FIG_SIZE_ANIMATION)
        axis.axis("off")
        axis.text(0.5, 0.5, get_no_scored_rows_message(scoring_metadata), ha="center", va="center", fontsize=12)
        figure.tight_layout()
        figure.savefig(plot_path, dpi=PLOT_DPI)
        plt.close(figure)
        return plot_path

    figure, axes = plt.subplots(4, 1, figsize=FIG_SIZE_TOP10, sharex=False)
    figure.subplots_adjust(hspace=0.10)
    interval_values = sorted({int(row["control_interval_ms"]) for row in top_rows})
    color_map = plt.cm.get_cmap("tab10", max(1, len(interval_values)))
    color_lookup = {interval: color_map(index) for index, interval in enumerate(interval_values)}

    metric_specs = [
        ("convergence_time_s", "Convergence time [s]"),
        ("max_cart_excursion_m", "Max |cart pos| [m]"),
        ("max_solve_ms", "Max solve time [ms]"),
        ("avg_solve_ms", "Avg solve time [ms]"),
    ]

    for axis, (metric_key, ylabel) in zip(axes, metric_specs):
        for interval_ms in interval_values:
            interval_rows = sorted(
                (row for row in top_rows if int(row["control_interval_ms"]) == interval_ms),
                key=lambda row: int(row["horizon"]),
            )
            horizons = np.asarray([int(row["horizon"]) for row in interval_rows], dtype=int)
            metric_values = np.asarray([float(row[metric_key]) for row in interval_rows], dtype=float)
            axis.scatter(horizons, metric_values, color=color_lookup[interval_ms], label=f"{interval_ms} ms", s=60)
            for row in interval_rows:
                axis.annotate(
                    f"{interval_ms}ms",
                    (int(row["horizon"]), float(row[metric_key])),
                    textcoords="offset points", xytext=(5, 4), fontsize=7,
                    color=color_lookup[interval_ms],
                )
        axis.set_ylabel(ylabel)
        axis.grid(True, alpha=GRID_ALPHA)

    axes[0].set_title(
        f"Top 10 Control-Interval Sweep Combinations: {_pendulum_label(n_links)}"
        f"{get_plot_title_suffix(scoring_metadata)}"
    )
    axes[-1].set_xlabel("Prediction horizon")
    figure.savefig(plot_path, dpi=PLOT_DPI)
    plt.close(figure)
    return plot_path


def plot_top_control_interval_score_metrics(
    rows: List[Dict[str, Any]],
    output_directory: Path,
    n_links: int,
    scoring_metadata: Dict[str, Any],
) -> Path:
    """Plot the two score metrics with ranking table for the top-10 combinations."""
    top_rows = get_top_rows(rows, limit=10)
    plot_path = output_directory / "control_interval_sweep_top10_score.png"

    if not top_rows:
        return save_placeholder_gif(get_no_scored_rows_message(scoring_metadata), plot_path)

    figure = plt.figure(figsize=FIG_SIZE_SCORE)
    grid_spec = figure.add_gridspec(2, 2, width_ratios=[3.5, 1.5], wspace=0.18, hspace=0.25)
    axes = [figure.add_subplot(grid_spec[row_index, 0]) for row_index in range(2)]
    table_axis = figure.add_subplot(grid_spec[:, 1])
    interval_values = sorted({int(row["control_interval_ms"]) for row in top_rows})
    color_map = plt.cm.get_cmap("tab10", max(1, len(interval_values)))
    color_lookup = {interval: color_map(index) for index, interval in enumerate(interval_values)}

    metric_specs = [
        ("convergence_time_s", "Convergence time [s]"),
        ("p95_solve_ms", "P95 solve time [ms]"),
    ]

    for axis, (metric_key, ylabel) in zip(axes, metric_specs):
        for interval_ms in interval_values:
            interval_rows = sorted(
                (row for row in top_rows if int(row["control_interval_ms"]) == interval_ms),
                key=lambda row: int(row["horizon"]),
            )
            horizons = np.asarray([int(row["horizon"]) for row in interval_rows], dtype=int)
            metric_values = np.asarray([float(row[metric_key]) for row in interval_rows], dtype=float)
            axis.scatter(horizons, metric_values, color=color_lookup[interval_ms], label=f"{interval_ms} ms", s=60)
            for row in interval_rows:
                axis.annotate(
                    f"{interval_ms}ms",
                    (int(row["horizon"]), float(row[metric_key])),
                    textcoords="offset points", xytext=(5, 4), fontsize=7,
                    color=color_lookup[interval_ms],
                )
        axis.set_ylabel(ylabel)
        axis.grid(True, alpha=GRID_ALPHA)

    axes[0].set_title(
        f"Score Metrics — Top 10: {_pendulum_label(n_links)}"
        f"{get_plot_title_suffix(scoring_metadata)}"
    )
    axes[-1].set_xlabel("Prediction horizon")

    table_axis.axis("off")
    table_axis.set_title("Score Ranking", fontsize=11, pad=10)
    table_data = [
        [str(rank), f"{int(row['control_interval_ms'])} ms", str(int(row["horizon"])), f"{float(row['score']):.3f}"]
        for rank, row in enumerate(top_rows, start=1)
    ]
    ranking_table = table_axis.table(
        cellText=table_data,
        colLabels=["Rank", "Interval", "H", "Score"],
        loc="center", cellLoc="center", colLoc="center",
    )
    ranking_table.auto_set_font_size(False)
    ranking_table.set_fontsize(9)
    ranking_table.scale(1.0, 1.45)
    for (row_index, col_index), cell in ranking_table.get_celld().items():
        if row_index == 0:
            cell.set_text_props(weight="bold")
            cell.set_facecolor("#e6e6e6")
        else:
            ranked_interval = int(top_rows[row_index - 1]["control_interval_ms"])
            if col_index == 1:
                cell.set_text_props(color=color_lookup[ranked_interval], weight="bold")
            cell.set_facecolor("#f8f8f8" if row_index % 2 == 0 else "white")

    figure.tight_layout()
    figure.savefig(plot_path, dpi=PLOT_DPI)
    plt.close(figure)
    return plot_path


def _create_pendulum_animation_panel(axis: plt.Axes, params: Dict[str, Any], title: str) -> Dict[str, Any]:
    """Create one subplot panel for a cart-pendulum animation."""
    total_length = float(np.sum(params["link_lengths"]))
    x_limit = float(params["cart_position_limit"]) + total_length + float(params["track_padding"])
    y_limit = total_length + 0.35

    axis.set_xlim(-x_limit, x_limit)
    axis.set_ylim(-y_limit, y_limit)
    axis.set_aspect("equal")
    axis.grid(True, alpha=0.2)
    axis.set_title(title, fontsize=9)
    axis.set_xticks([])
    axis.set_yticks([])
    axis.plot([-x_limit, x_limit], [0.0, 0.0], color="black", linewidth=0.8)
    track_limit = float(params["cart_position_limit"])
    axis.axvline(-track_limit, color="gray", linestyle="--", linewidth=0.8)
    axis.axvline(track_limit, color="gray", linestyle="--", linewidth=0.8)

    cart_width = float(params["cart_width"])
    cart_height = float(params["cart_height"])
    wheel_radius = float(params["wheel_radius"])
    wheel_offset_x = 0.35 * cart_width
    wheel_y = -cart_height / 2.0 - wheel_radius

    cart = Rectangle(
        (-cart_width / 2.0, -cart_height / 2.0), cart_width, cart_height,
        facecolor="tab:blue", edgecolor="black", linewidth=1.0,
    )
    left_wheel = Circle((0.0, wheel_y), wheel_radius, facecolor="dimgray", edgecolor="black")
    right_wheel = Circle((0.0, wheel_y), wheel_radius, facecolor="dimgray", edgecolor="black")
    link_line, = axis.plot([], [], "-o", linewidth=2.0, markersize=4.5, color="tab:red")
    time_text = axis.text(0.02, 0.95, "", transform=axis.transAxes, va="top", fontsize=8)

    axis.add_patch(cart)
    axis.add_patch(left_wheel)
    axis.add_patch(right_wheel)

    return {
        "axis": axis,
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

    panel["cart"].set_x(pos - panel["cart_width"] / 2.0)
    panel["cart"].set_y(-panel["cart_height"] / 2.0)
    panel["left_wheel"].center = (pos - panel["wheel_offset_x"], panel["wheel_y"])
    panel["right_wheel"].center = (pos + panel["wheel_offset_x"], panel["wheel_y"])
    panel["link_line"].set_data(points[:, 0], points[:, 1])
    panel["time_text"].set_text(f"t = {sim_time:5.2f} s")


def save_top_control_interval_gif(
    rows: List[Dict[str, Any]],
    output_directory: Path,
    n_links: int,
    scoring_metadata: Dict[str, Any],
) -> Path:
    """Render a 5x2 GIF of the ten best control-interval sweep runs."""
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

    figure, axes = plt.subplots(5, 2, figsize=FIG_SIZE_TOP10_GIF)
    flat_axes = list(axes.reshape(-1))
    panels: List[Dict[str, Any]] = []
    for index, axis in enumerate(flat_axes):
        if index >= len(clip_data):
            axis.axis("off")
            continue
        row = clip_data[index]["row"]
        title = f"#{index + 1}  {int(row['control_interval_ms'])} ms, H={int(row['horizon'])}, score={float(row['score']):.2f}"
        panels.append(_create_pendulum_animation_panel(axis, clip_data[index]["params"], title))

    figure.suptitle(
        f"Top 10 Control-Interval Sweep Animations: {_pendulum_label(n_links)}"
        f"{get_plot_title_suffix(scoring_metadata)}",
        fontsize=16,
    )
    figure.tight_layout(rect=(0.0, 0.0, 1.0, 0.985))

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
