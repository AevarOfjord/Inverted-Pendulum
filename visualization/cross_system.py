"""Cross-system comparison plots: all link counts side-by-side."""
from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any, Dict, List, Optional

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np

from constants import EXPLICIT_INTEGRATOR_MAX_LINKS, PLOT_DPI
from utils import mode_results_folder_name, pendulum_folder_name
from visualization.theme import (
    add_figure_header,
    apply_theme,
    color,
    link_color,
    reserve_header_space,
    save_figure,
    style_axis,
)

logger = logging.getLogger(__name__)


def _load_all_metrics(data_dir: Path, max_links: int = 8) -> List[Dict[str, Any]]:
    """Load canonical final run_metrics.json for each link count that has data.

    Only includes link counts where the run converged (converged == 1).
    Link counts with no convergence data are silently excluded.
    """
    results = []
    for n in range(1, max_links + 1):
        pendulum_dir = data_dir / pendulum_folder_name(n)
        candidate_paths = [
            pendulum_dir / "Results" / mode_results_folder_name("feasible") / "run_metrics.json",
            pendulum_dir / "Results" / mode_results_folder_name("nonfeasible") / "run_metrics.json",
            pendulum_dir / "run_metrics.json",
        ]
        chosen = None
        for path in candidate_paths:
            if not path.exists():
                continue
            with open(path) as f:
                d = json.load(f)
            if int(d.get("convergence_metrics", {}).get("converged", 0)):
                chosen = d
                # Real-time feasible: from the enforced-deadline run, with no late solves
                chosen["_rtf"] = (
                    path.parent.name.lower() == "feasible"
                    and int(d.get("timing_metrics", {}).get("missed_deadlines", 0)) == 0
                )
                break
            logger.debug("Skipping %s for %d-link: run did not converge.", path.parent.name, n)
        if chosen is None:
            continue
        chosen["n_links"] = n
        results.append(chosen)
    return results


def plot_cross_system_comparison(
    data_dir: Path,
    output_path: Optional[Path] = None,
    max_links: int = 8,
) -> Optional[Path]:
    """Generate a comparison dashboard across all link counts using the canonical 10 metrics.

    Layout: config table strip (top) + 5 metric panels (2 rows).
    Metrics: interval, horizon, horizon_time, convergence_time,
             solve/CI ratio (avg/P95/max), cart_max, force_max, horizon_time.
    """
    metrics = _load_all_metrics(data_dir, max_links)
    if not metrics:
        logger.warning("No run_metrics.json files found for cross-system comparison; skipping.")
        return None

    apply_theme()

    n_links_list = [m["n_links"] for m in metrics]
    colors = [link_color(n - 1) for n in n_links_list]

    # Extract the canonical 10 series
    intervals = [m["control_interval_s"] * 1000 for m in metrics]
    horizons = [m["horizon"] for m in metrics]
    horizon_time = [m.get("horizon_time_s", m["control_interval_s"] * m["horizon"]) for m in metrics]
    conv_time = [m["convergence_metrics"]["convergence_time_s"] for m in metrics]
    avg_solve = [m["timing_metrics"]["avg_ms"] for m in metrics]
    p95_solve = [m["timing_metrics"]["p95_ms"] for m in metrics]
    max_solve = [m["timing_metrics"]["max_ms"] for m in metrics]
    cart_max = [m["trajectory_metrics"]["max_cart_excursion_m"] for m in metrics]
    force_max = [m["control_metrics"]["peak_force_N"] for m in metrics]
    # Solve time ratio: solve_ms / CI_ms — fraction of control budget consumed
    avg_ratio = [a / ci for a, ci in zip(avg_solve, intervals)]
    p95_ratio = [p / ci for p, ci in zip(p95_solve, intervals)]
    max_ratio = [mx / ci for mx, ci in zip(max_solve, intervals)]

    fig = plt.figure(figsize=(17, 10.5))
    add_figure_header(
        fig,
        "Cross-System Comparison",
        "Published runs for each link count that balanced, from the fixed start with exact masses.",
        layout="compact",
    )

    n = len(n_links_list)
    x = np.arange(n)
    bar_w = 0.55
    labels = [f"{nl}L" for nl in n_links_list]

    # ── Config table (top strip) ──
    ax_table = fig.add_axes([0.06, 0.78, 0.88, 0.12])
    ax_table.set_xlim(0, 1)
    ax_table.set_ylim(0, 1)
    ax_table.axis("off")

    # Draw a compact table
    col_labels = ["Links"] + labels
    row_labels = ["Interval [ms]", "Horizon", "Horizon [s]"]
    row_data = [
        [f"{v:.0f}" for v in intervals],
        [f"{v:.0f}" for v in horizons],
        [f"{v:.2f}" for v in horizon_time],
    ]

    table_data = [[rl] + rd for rl, rd in zip(row_labels, row_data)]
    tbl = ax_table.table(
        cellText=table_data,
        colLabels=col_labels,
        loc="center",
        cellLoc="center",
    )
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(9)
    tbl.scale(1, 1.4)
    # Style the table
    for (row, col), cell in tbl.get_celld().items():
        cell.set_edgecolor(color("grid"))
        cell.set_linewidth(0.5)
        if row == 0:
            cell.set_facecolor(color("figure"))
            cell.set_text_props(fontweight=600, color=color("text"))
        elif col == 0:
            cell.set_facecolor(color("figure"))
            cell.set_text_props(color=color("muted"))
        else:
            cell.set_facecolor(color("panel"))
            cell.set_text_props(color=color("text"))

    # ── 5 metric panels (arranged 3 top + 2 bottom) ──
    gs = fig.add_gridspec(2, 3, left=0.06, right=0.96, top=0.73, bottom=0.06,
                          hspace=0.38, wspace=0.30)

    # Panel 1: Convergence Time [s]
    ax = fig.add_subplot(gs[0, 0])
    ax.bar(x, conv_time, width=bar_w, color=colors, alpha=0.85, zorder=3)
    for i, (xi, v) in enumerate(zip(x, conv_time)):
        ax.text(xi, v + 0.04, f"{v:.2f}", ha="center", va="bottom", fontsize=8, color=color("muted"))
    ax.set_title("Convergence Time [s]")
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylim(0, max(conv_time) * 1.25)
    style_axis(ax)

    # Panel 2: Solve Time Ratio — solve_ms / CI_ms (fraction of control budget)
    ax = fig.add_subplot(gs[0, 1])
    w = 0.25
    ax.bar(x - w, avg_ratio, width=w, color=colors, alpha=0.85, label="avg", zorder=3)
    ax.bar(x, p95_ratio, width=w, color=colors, alpha=0.55, label="P95", zorder=3,
           edgecolor=colors, linewidth=0.8)
    ax.bar(x + w, max_ratio, width=w, color=colors, alpha=0.25, label="max", zorder=3,
           edgecolor=colors, linewidth=0.8)
    ax.axhline(1.0, color=color("critical"), linewidth=1.2, linestyle="--",
               alpha=0.7, zorder=4, label="CI limit")
    ax.set_title("Solve / CI Ratio  (< 1 = real-time safe)")
    ax.set_ylabel("solve time / control interval")
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.legend(fontsize=8, loc="upper left")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(
        lambda v, _: f"{v:.0%}"
    ))
    style_axis(ax, grid_axis="both")

    # Panel 3: Cart Max Displacement [m]
    ax = fig.add_subplot(gs[0, 2])
    ax.bar(x, cart_max, width=bar_w, color=colors, alpha=0.85, zorder=3)
    for i, (xi, v) in enumerate(zip(x, cart_max)):
        ax.text(xi, v + 0.02, f"{v:.2f}", ha="center", va="bottom", fontsize=8, color=color("muted"))
    ax.set_title("Cart Max Displacement [m]")
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylim(0, max(cart_max) * 1.2)
    style_axis(ax)

    # Panel 4: Max Force [N]
    ax = fig.add_subplot(gs[1, 0])
    ax.bar(x, force_max, width=bar_w, color=colors, alpha=0.85, zorder=3)
    for i, (xi, v) in enumerate(zip(x, force_max)):
        ax.text(xi, v + 0.5, f"{v:.0f}", ha="center", va="bottom", fontsize=8, color=color("muted"))
    ax.set_title("Max Force [N]")
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylim(0, max(force_max) * 1.15)
    style_axis(ax)

    # Panel 5–6: Solver profile table spanning bottom-right two columns
    ax_solver = fig.add_subplot(gs[1, 1:])
    ax_solver.axis("off")

    col_labels = ["Links", "Solver", "Real-Time Feasible", "State Dim", "P95 Solve [ms]", "Max Solve [ms]", "Integrator"]
    table_rows = []
    row_colors = []
    for m, nl, lc in zip(metrics, n_links_list, colors):
        rtf = m.get("_rtf", False)
        state_dim = 2 + 2 * nl
        p95_ms = m["timing_metrics"]["p95_ms"]
        max_ms = m["timing_metrics"]["max_ms"]
        integrator = "explicit RK4" if nl <= EXPLICIT_INTEGRATOR_MAX_LINKS else "implicit RK"
        row = [
            f"{nl}L",
            "SQP",
            "Yes" if rtf else "No",
            str(state_dim),
            f"{p95_ms:.1f}",
            f"{max_ms:.1f}",
            integrator,
        ]
        table_rows.append(row)
        row_colors.append([lc] + [color("panel")] * (len(col_labels) - 1))

    tbl = ax_solver.table(
        cellText=table_rows,
        colLabels=col_labels,
        loc="center",
        cellLoc="center",
        bbox=[0.0, 0.0, 1.0, 1.0],
    )
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(9)
    tbl.scale(1, 1.55)
    rtf_col = col_labels.index("Real-Time Feasible")
    for (row, col), cell in tbl.get_celld().items():
        cell.set_edgecolor(color("grid"))
        cell.set_linewidth(0.5)
        if row == 0:
            cell.set_facecolor(color("figure"))
            cell.set_text_props(fontweight=600, color=color("text"))
        elif col == 0:
            lc = row_colors[row - 1][0]
            cell.set_facecolor(lc)
            cell.set_alpha(0.85)
            cell.set_text_props(fontweight=700, color="white")
        elif col == rtf_col:
            cell.set_facecolor(color("panel"))
            is_rtf = table_rows[row - 1][rtf_col] == "Yes"
            cell.set_text_props(
                color=color("green") if is_rtf else color("critical"),
                fontweight=700,
                fontsize=11,
            )
        else:
            cell.set_facecolor(color("panel"))
            cell.set_text_props(color=color("text"))

    if output_path is None:
        output_path = data_dir / "cross_system_comparison.png"
    save_figure(fig, output_path, dpi=PLOT_DPI)
    plt.close(fig)
    logger.info("Saved cross-system comparison -> %s", output_path)
    return output_path


def plot_scaling_analysis(
    data_dir: Path,
    output_path: Optional[Path] = None,
    max_links: int = 8,
) -> Optional[Path]:
    """Generate a scaling analysis plot showing how complexity grows with link count."""
    metrics = _load_all_metrics(data_dir, max_links)
    if not metrics:
        logger.warning("No run_metrics.json files found for scaling analysis; skipping.")
        return None

    apply_theme()

    n_links_list = [m["n_links"] for m in metrics]
    intervals = [m["control_interval_s"] * 1000.0 for m in metrics]
    avg_solve = [m["timing_metrics"]["avg_ms"] for m in metrics]
    p95_solve = [m["timing_metrics"]["p95_ms"] for m in metrics]
    max_solve = [m["timing_metrics"]["max_ms"] for m in metrics]
    state_dim = [2 * (1 + n) for n in n_links_list]  # pos + N thetas + dpos + N dthetas

    avg_ratio = [a / ci for a, ci in zip(avg_solve, intervals)]
    p95_ratio = [p / ci for p, ci in zip(p95_solve, intervals)]
    max_ratio = [mx / ci for mx, ci in zip(max_solve, intervals)]

    fig, axes = plt.subplots(1, 2, figsize=(12, 5.5))
    add_figure_header(
        fig,
        "Scaling Analysis",
        "How computational cost grows with link count.",
        layout="compact",
    )

    marker_colors = [link_color(n - 1) for n in n_links_list]

    # ── Panel 1: Solve / CI Ratio ──
    ax = axes[0]
    ax.plot(n_links_list, avg_ratio, "o-", color=color("blue"), linewidth=2.5,
            markersize=8, label="avg", zorder=4)
    ax.plot(n_links_list, p95_ratio, "s--", color=color("orange"), linewidth=2,
            markersize=7, label="p95", zorder=4)
    ax.plot(n_links_list, max_ratio, "^:", color=color("red"), linewidth=1.5,
            markersize=6, label="max", alpha=0.7, zorder=3)
    # Color the markers individually
    for i, n in enumerate(n_links_list):
        for series, marker in [(avg_ratio, "o"), (p95_ratio, "s"), (max_ratio, "^")]:
            ax.plot(n, series[i], marker, color=marker_colors[i], markersize=9, zorder=5,
                    markeredgecolor="white", markeredgewidth=1.2)
    ax.axhline(1.0, color=color("critical"), linewidth=1.2, linestyle="--",
               alpha=0.7, zorder=4, label="CI limit")
    ax.set_xlabel("number of links")
    ax.set_ylabel("solve / CI ratio")
    ax.set_title("Solve / CI Ratio  (< 1 = real-time safe)")
    ax.set_xticks(n_links_list)
    ax.legend(fontsize=9)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"{v:.0%}"))
    style_axis(ax, grid_axis="both")

    # ── Panel 2: Problem Size ──
    ax = axes[1]
    nlp_vars = []
    for m in metrics:
        n = m["n_links"]
        h = m["horizon"]
        nx = 2 * (1 + n)
        nu = 1
        # NLP decision variables ≈ (nx + nu) * H + nx (initial state)
        nlp_vars.append((nx + nu) * h + nx)
    ax.bar(range(len(n_links_list)), nlp_vars, color=marker_colors, alpha=0.85, zorder=3)
    for i, (v, n) in enumerate(zip(nlp_vars, n_links_list)):
        ax.text(i, v + max(nlp_vars) * 0.02, f"{v}", ha="center", va="bottom",
                fontsize=8, color=color("muted"))
    ax.set_xlabel("number of links")
    ax.set_ylabel("NLP decision variables")
    ax.set_title("Problem Size")
    ax.set_xticks(range(len(n_links_list)))
    ax.set_xticklabels([str(n) for n in n_links_list])
    ax.set_ylim(0, max(nlp_vars) * 1.15)
    style_axis(ax)

    # Secondary axis for state dimension
    ax2 = ax.twinx()
    ax2.plot(range(len(n_links_list)), state_dim, "D-", color=color("teal"),
             markersize=7, linewidth=2, label="state dim", zorder=4)
    ax2.set_ylabel("state dimension", color=color("teal"))
    ax2.tick_params(axis="y", colors=color("teal"), length=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.spines["left"].set_visible(False)
    ax2.spines["bottom"].set_visible(False)
    ax2.legend(fontsize=8, loc="upper left")

    reserve_header_space(fig, layout="compact")

    if output_path is None:
        output_path = data_dir / "scaling_analysis.png"
    save_figure(fig, output_path, dpi=PLOT_DPI)
    plt.close(fig)
    logger.info("Saved scaling analysis → %s", output_path)
    return output_path


def _load_csv(csv_path: Path) -> Dict[str, np.ndarray]:
    """Load a time_series CSV into a column-name → array dict using numpy."""
    import csv as csv_mod

    with open(csv_path) as f:
        reader = csv_mod.reader(f)
        header = next(reader)
        rows = list(reader)

    data: Dict[str, np.ndarray] = {}
    for col_idx, col_name in enumerate(header):
        vals = []
        for row in rows:
            try:
                vals.append(float(row[col_idx]))
            except (ValueError, IndexError):
                vals.append(float("nan"))
        data[col_name] = np.array(vals)
    return data


def plot_phase_portrait(
    csv_path: Path,
    n_links: int,
    output_path: Optional[Path] = None,
) -> Optional[Path]:
    """Generate a phase portrait (angle vs angular velocity) for the swing-up trajectory."""
    if not csv_path.exists():
        logger.warning("CSV not found: %s", csv_path)
        return None

    df = _load_csv(csv_path)
    apply_theme()

    # Determine how many links to show (up to 4 in a 2×2 grid)
    show_links = min(n_links, 4)
    cols = 2 if show_links > 1 else 1
    rows = (show_links + cols - 1) // cols

    fig_h = 4.5 * rows + 1.2
    fig, axes = plt.subplots(rows, cols, figsize=(12, fig_h), squeeze=False)
    add_figure_header(
        fig,
        f"Phase Portrait — {n_links} Link{'s' if n_links > 1 else ''}",
        "Angle vs angular velocity during swing-up and stabilization.",
        layout="compact",
    )

    # Find convergence time for annotation
    conv_col = "within_balance_band"
    has_balance = conv_col in df
    n_samples = len(df["sim_time_s"])
    if has_balance:
        balance_arr = df[conv_col].astype(bool)
        first_balance_idx = int(np.argmax(balance_arr)) if balance_arr.any() else n_samples
    else:
        first_balance_idx = n_samples

    for link_idx in range(show_links):
        r, c = divmod(link_idx, cols)
        ax = axes[r, c]

        theta_col = f"theta_{link_idx + 1}_wrapped_rad"
        dtheta_col = f"dtheta_{link_idx + 1}_rad_s"

        if theta_col not in df or dtheta_col not in df:
            ax.set_visible(False)
            continue

        theta = df[theta_col]
        dtheta = df[dtheta_col]

        # Color by time using a gradient
        n_points = len(theta)
        segments_per_arrow = max(1, n_points // 80)

        # Draw trajectory colored by phase (swing-up vs tracking)
        swing_end = min(first_balance_idx, n_points)

        # Swing-up phase
        if swing_end > 1:
            ax.plot(theta[:swing_end], dtheta[:swing_end],
                    color=link_color(link_idx), linewidth=1.8, alpha=0.7, zorder=3,
                    label="swing-up")
            # Add direction arrows
            for j in range(0, swing_end - 1, segments_per_arrow):
                mid = min(j + segments_per_arrow // 2, swing_end - 2)
                dx = theta[mid + 1] - theta[mid]
                dy = dtheta[mid + 1] - dtheta[mid]
                if abs(dx) > 1e-6 or abs(dy) > 1e-6:
                    ax.annotate("", xy=(theta[mid + 1], dtheta[mid + 1]),
                                xytext=(theta[mid], dtheta[mid]),
                                arrowprops=dict(arrowstyle="->", color=link_color(link_idx),
                                                lw=1.2, alpha=0.5))

        # Tracking phase
        if swing_end < n_points:
            ax.plot(theta[swing_end:], dtheta[swing_end:],
                    color=color("feasible"), linewidth=1.5, alpha=0.6, zorder=3,
                    label="tracking")

        # Mark start and end
        ax.plot(theta[0], dtheta[0], "o", color=color("critical"), markersize=10,
                zorder=5, label="start", markeredgecolor="white", markeredgewidth=1.5)
        ax.plot(theta[-1], dtheta[-1], "*", color=color("feasible"), markersize=14,
                zorder=5, label="target", markeredgecolor="white", markeredgewidth=1)

        # Mark the equilibrium target at (0, 0)
        ax.plot(0, 0, "+", color=color("muted"), markersize=15, markeredgewidth=2, zorder=4)

        ax.set_xlabel("θ [rad]")
        ax.set_ylabel("dθ/dt [rad/s]")
        ax.set_title(f"Link {link_idx + 1}", fontsize=12)
        if link_idx == 0:
            ax.legend(fontsize=8, loc="best")
        style_axis(ax, grid_axis="both")

    # Hide unused subplots
    for idx in range(show_links, rows * cols):
        r, c = divmod(idx, cols)
        axes[r, c].set_visible(False)

    reserve_header_space(fig, layout="compact")

    if output_path is None:
        output_path = csv_path.parent / "phase_portrait.png"
    save_figure(fig, output_path, dpi=PLOT_DPI)
    plt.close(fig)
    logger.info("Saved phase portrait → %s", output_path)
    return output_path


def plot_energy_decomposition(
    csv_path: Path,
    n_links: int,
    output_path: Optional[Path] = None,
) -> Optional[Path]:
    """Generate an energy decomposition plot showing KE, PE, total during swing-up."""
    if not csv_path.exists():
        logger.warning("CSV not found: %s", csv_path)
        return None

    df = _load_csv(csv_path)
    apply_theme()

    time = df["sim_time_s"]
    ke = df.get("kinetic_energy_J")
    pe = df.get("potential_energy_J")
    te = df.get("total_energy_J")

    if ke is None or pe is None or te is None:
        logger.warning("Energy columns not found in CSV; skipping energy plot.")
        return None

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    add_figure_header(
        fig,
        f"Energy Landscape — {n_links} Link{'s' if n_links > 1 else ''}",
        "Kinetic, potential, and total energy during swing-up and stabilization.",
        layout="compact",
    )

    # ── Left: Stacked area ──
    ax = axes[0]
    ax.fill_between(time, 0, ke, alpha=0.4, color=color("blue"), label="kinetic", zorder=2)
    ax.fill_between(time, 0, pe, alpha=0.4, color=color("orange"), label="potential", zorder=2)
    ax.plot(time, te, color=color("red"), linewidth=2, label="total", zorder=3)

    # Mark convergence
    conv_col = "within_balance_band"
    if conv_col in df:
        balance_arr = df[conv_col].astype(bool)
        if balance_arr.any():
            conv_idx = int(np.argmax(balance_arr))
            conv_t = time[conv_idx]
            ax.axvline(conv_t, color=color("feasible"), linewidth=1.5, linestyle="--",
                       alpha=0.8, zorder=4, label=f"converged @ {conv_t:.2f}s")

    ax.set_xlabel("time [s]")
    ax.set_ylabel("energy [J]")
    ax.set_title("Energy Over Time")
    ax.legend(fontsize=8.5)
    style_axis(ax, grid_axis="both")

    # ── Right: Energy rate of change ──
    ax = axes[1]
    dt = np.diff(time)
    dt[dt == 0] = 1e-6
    de_dt = np.diff(te) / dt
    # Smooth with a simple moving average
    window = min(11, len(de_dt))
    if window > 1:
        kernel = np.ones(window) / window
        de_dt_smooth = np.convolve(de_dt, kernel, mode="same")
    else:
        de_dt_smooth = de_dt
    t_mid = (time[:-1] + time[1:]) / 2

    ax.plot(t_mid, de_dt_smooth, color=color("indigo"), linewidth=1.8, zorder=3)
    ax.axhline(0, color=color("line"), linewidth=0.8, zorder=1)
    ax.fill_between(t_mid, 0, de_dt_smooth,
                    where=de_dt_smooth > 0, alpha=0.25, color=color("critical"),
                    label="energy injection", zorder=2)
    ax.fill_between(t_mid, 0, de_dt_smooth,
                    where=de_dt_smooth < 0, alpha=0.25, color=color("feasible"),
                    label="dissipation", zorder=2)
    ax.set_xlabel("time [s]")
    ax.set_ylabel("dE/dt [W]")
    ax.set_title("Energy Rate of Change")
    ax.legend(fontsize=8.5)
    style_axis(ax, grid_axis="both")

    reserve_header_space(fig, layout="compact")

    if output_path is None:
        output_path = csv_path.parent / "energy_landscape.png"
    save_figure(fig, output_path, dpi=PLOT_DPI)
    plt.close(fig)
    logger.info("Saved energy decomposition → %s", output_path)
    return output_path
