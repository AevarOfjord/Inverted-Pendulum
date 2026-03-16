"""Sweep visualization: top-10 metrics plots, summary table, and GIF."""
from __future__ import annotations

import logging
from io import BytesIO
from pathlib import Path
from typing import Any, Dict, List, Optional

import matplotlib.pyplot as plt
import numpy as np
from matplotlib import animation
from matplotlib.patches import Circle, Rectangle
from PIL import Image

from constants import (
    FIG_SIZE_ANIMATION,
    FIG_SIZE_HORIZON_SWEEP,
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

    figure, axes = plt.subplots(2, 2, figsize=(12, 9))
    axes = axes.flatten()

    metric_specs = [
        ("convergence_time_s", "Convergence time [s]"),
        ("max_cart_position_m", "Max cart position [m]"),
        ("max_solve_ms", "Max solve time [ms]"),
        ("avg_solve_ms", "Avg solve time [ms]"),
    ]

    rank_colors = plt.cm.get_cmap("tab10", 10)

    for axis, (metric_key, ylabel) in zip(axes, metric_specs):
        for rank_index, row in enumerate(top_rows):
            horizon = int(row["horizon"])
            value = float(row[metric_key])
            ci_ms = int(row["control_interval_ms"])
            color = rank_colors(rank_index)
            label = f"{ci_ms}ms"
            axis.scatter(horizon, value, color=color, s=70, zorder=3)
            axis.annotate(
                label,
                (horizon, value),
                textcoords="offset points", xytext=(5, 4), fontsize=7,
                color=color,
            )
        axis.set_ylabel(ylabel)
        axis.set_xlabel("Prediction horizon")
        axis.grid(True, alpha=GRID_ALPHA)

    axes[0].set_title(
        f"Top 10 Metrics vs Horizon — {_pendulum_label(n_links)}"
        f"{get_plot_title_suffix(scoring_metadata)}"
    )

    figure.tight_layout()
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

    figure = plt.figure(figsize=(13, 8))
    grid_spec = figure.add_gridspec(2, 2, width_ratios=[2.5, 1.5], wspace=0.25, hspace=0.30)
    axes = [figure.add_subplot(grid_spec[i, 0]) for i in range(2)]
    table_axis = figure.add_subplot(grid_spec[:, 1])

    rank_colors = plt.cm.get_cmap("tab10", 10)

    metric_specs = [
        ("convergence_time_s", "Convergence time [s]"),
        ("p95_solve_ms", "P95 solve time [ms]"),
    ]

    for axis, (metric_key, ylabel) in zip(axes, metric_specs):
        for rank_index, row in enumerate(top_rows):
            horizon = int(row["horizon"])
            value = float(row[metric_key])
            ci_ms = int(row["control_interval_ms"])
            label = f"{ci_ms}ms"
            color = rank_colors(rank_index)
            axis.scatter(horizon, value, color=color, s=70, zorder=3)
            axis.annotate(
                label,
                (horizon, value),
                textcoords="offset points", xytext=(5, 4), fontsize=7,
                color=color,
            )
        axis.set_ylabel(ylabel)
        axis.grid(True, alpha=GRID_ALPHA)

    axes[0].set_title(
        f"Top 10 Summary — {_pendulum_label(n_links)}"
        f"{get_plot_title_suffix(scoring_metadata)}"
    )
    axes[-1].set_xlabel("Prediction horizon")

    # Ranking table.
    table_axis.axis("off")
    table_axis.set_title("Top 10 Ranked", fontsize=11, pad=10)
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
            color = rank_colors(row_index - 1)
            if col_index == 0:
                cell.set_text_props(color=color, weight="bold")
            cell.set_facecolor("#f8f8f8" if row_index % 2 == 0 else "white")

    figure.tight_layout()
    figure.savefig(plot_path, dpi=PLOT_DPI)
    plt.close(figure)
    return plot_path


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
