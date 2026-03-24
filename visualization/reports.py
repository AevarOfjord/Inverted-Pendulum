"""Markdown and JSON report generation for single runs and sweeps."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence

import numpy as np

from constants import (
    CONVERGENCE_ANGLE_THRESHOLD_RAD,
    CONVERGENCE_CART_POSITION_THRESHOLD_M,
    CONVERGENCE_RATE_THRESHOLD_RAD_S,
)
from params_schema import SimulationParams
from scoring import get_no_scored_rows_message, get_top_rows
from utils import pendulum_folder_name as _pendulum_label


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


def _format_markdown_value(value: Any, digits: int = 3) -> str:
    """Format values for markdown tables and summary bullets."""
    if isinstance(value, str):
        if not value:
            return "-"
        try:
            value = float(value)
        except (TypeError, ValueError):
            return value
    numeric = _float(value)
    if np.isnan(numeric):
        return "-"
    if abs(numeric - round(numeric)) < 1.0e-12:
        return str(int(round(numeric)))
    return f"{numeric:.{digits}f}"


def _candidate_label(row: Dict[str, Any]) -> str:
    return f"{_format_markdown_value(row.get('control_interval_ms'), 0)} ms / H={_format_markdown_value(row.get('horizon'), 0)}"


def _feasibility_label(row: Dict[str, Any]) -> str:
    if _int(row.get("strict_feasible")) == 1:
        return "feasible"
    if _int(row.get("relaxed_feasible")) == 1:
        return "relaxed"
    if str(row.get("status")) != "success":
        return f"failed:{row.get('failure_category', 'unknown')}"
    return str(row.get("exclusion_reason", "excluded"))


def _best_row_by(rows: Sequence[Dict[str, Any]], metric: str) -> Optional[Dict[str, Any]]:
    finite_rows = [row for row in rows if np.isfinite(_float(row.get(metric)))]
    if not finite_rows:
        return None
    return min(finite_rows, key=lambda row: _float(row.get(metric)))


def _best_available_row(rows: Sequence[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
    scored = [row for row in rows if np.isfinite(_float(row.get("score")))]
    if scored:
        return min(scored, key=lambda row: (_float(row.get("score")), _float(row.get("convergence_time_s"))))
    converged = [row for row in rows if _int(row.get("converged")) == 1]
    if converged:
        return min(converged, key=lambda row: (_float(row.get("convergence_time_s")), _float(row.get("p95_solve_ms"))))
    successes = [row for row in rows if str(row.get("status")) == "success"]
    if successes:
        return min(successes, key=lambda row: (_float(row.get("p95_solve_ms")), _float(row.get("max_cart_excursion_m"))))
    return None


def _subset_best_table(rows: Sequence[Dict[str, Any]], grouping_key: str) -> List[str]:
    groups = sorted({_int(row.get(grouping_key)) for row in rows})
    label = "Interval [ms]" if grouping_key == "control_interval_ms" else "Horizon"
    lines = [
        f"| {label} | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |",
        "| ---: | --- | --- | ---: | ---: | ---: | ---: |",
    ]
    for group in groups:
        subset = [row for row in rows if _int(row.get(grouping_key)) == group]
        best_row = _best_available_row(subset)
        if best_row is None:
            continue
        lines.append(
            "| " + " | ".join([
                str(group),
                _candidate_label(best_row),
                _feasibility_label(best_row),
                _format_markdown_value(best_row.get("score"), 3),
                _format_markdown_value(best_row.get("convergence_time_s"), 3),
                _format_markdown_value(best_row.get("p95_solve_ms"), 3),
                _format_markdown_value(best_row.get("max_cart_excursion_m"), 3),
            ]) + " |"
        )
    return lines


def save_run_report_artifacts(
    output_directory: Path,
    params: SimulationParams,
    final_metrics: Dict[str, Any],
    trajectory_metrics: Dict[str, Any],
    convergence_metrics: Dict[str, Any],
    timing_metrics: Dict[str, Any],
    control_metrics: Dict[str, Any],
    retry_metrics: Dict[str, Any],
) -> None:
    """Write compact single-run markdown and JSON summaries."""
    metrics_payload = {
        "system_label": params.system_label,
        "n_links": params.n_links,
        "control_interval_s": params.t_step,
        "horizon": params.n_horizon,
        "horizon_time_s": params.t_step * params.n_horizon,
        "final_metrics": final_metrics,
        "trajectory_metrics": trajectory_metrics,
        "convergence_metrics": convergence_metrics,
        "timing_metrics": timing_metrics,
        "control_metrics": control_metrics,
        "retry_metrics": retry_metrics,
    }
    json_path = output_directory / "run_metrics.json"
    json_path.write_text(json.dumps(metrics_payload, indent=2, sort_keys=True))

    summary_lines = [
        f"# Run Summary for {params.system_label}",
        "",
        "## Setup",
        "",
        f"- Control interval: {_format_markdown_value(params.t_step * 1000.0, 1)} ms",
        f"- Horizon: {_format_markdown_value(params.n_horizon, 0)}",
        f"- Horizon time: {_format_markdown_value(params.t_step * params.n_horizon, 3)} s",
        "",
        "## Convergence",
        "",
        f"- Converged: {'yes' if _int(convergence_metrics.get('converged')) == 1 else 'no'}",
        f"- First balance entry: {_format_markdown_value(convergence_metrics.get('first_balance_time_s'), 3)} s",
        f"- Sustained convergence time: {_format_markdown_value(convergence_metrics.get('convergence_time_s'), 3)} s",
        f"- Balance fraction: {_format_markdown_value(convergence_metrics.get('balance_fraction'), 3)}",
        f"- Balance entries / exits: {_format_markdown_value(convergence_metrics.get('balance_entry_count'), 0)} / {_format_markdown_value(convergence_metrics.get('balance_exit_count'), 0)}",
        f"- Final hold duration: {_format_markdown_value(convergence_metrics.get('final_hold_duration_s'), 3)} s",
        "",
        "## Runtime",
        "",
        f"- Avg / P95 / Max solve: {_format_markdown_value(timing_metrics.get('avg_ms'), 3)} / {_format_markdown_value(timing_metrics.get('p95_ms'), 3)} / {_format_markdown_value(timing_metrics.get('max_ms'), 3)} ms",
        f"- Solve-time std: {_format_markdown_value(timing_metrics.get('solve_time_std_ms'), 3)} ms",
        f"- Deadline margin at worst step: {_format_markdown_value(timing_metrics.get('deadline_margin_min_ms'), 3)} ms",
        f"- Missed deadlines: {_format_markdown_value(timing_metrics.get('missed_deadlines'), 0)}",
        f"- Retry count: {_format_markdown_value(retry_metrics.get('retry_count'), 0)}",
        "",
        "## Control and State Usage",
        "",
        f"- Peak / RMS acceleration: {_format_markdown_value(control_metrics.get('peak_cart_accel_m_s2'), 3)} / {_format_markdown_value(control_metrics.get('rms_cart_accel_m_s2'), 3)} m/s^2",
        f"- Peak / RMS derived force: {_format_markdown_value(control_metrics.get('peak_derived_force_N'), 3)} / {_format_markdown_value(control_metrics.get('rms_derived_force_N'), 3)} N",
        f"- Cart max displacement: {_format_markdown_value(trajectory_metrics.get('max_cart_excursion_m'), 4)} m",
        f"- Final max wrapped angle: {_format_markdown_value(final_metrics.get('max_wrapped_angle_rad'), 4)} rad",
        f"- Final max angular rate: {_format_markdown_value(final_metrics.get('max_angular_rate_rad_s'), 4)} rad/s",
    ]
    summary_path = output_directory / "run_summary.md"
    summary_path.write_text("\n".join(summary_lines) + "\n")


def save_control_interval_sweep_summary_markdown(
    rows: List[Dict[str, Any]],
    output_directory: Path,
    n_links: int,
    scoring_metadata: Dict[str, Any],
) -> Path:
    """Write a skimmable markdown report for the control-interval matrix sweep."""
    if not rows:
        raise ValueError("No sweep rows available to save.")

    report_path = output_directory / "control_interval_sweep_summary.md"
    successes = [row for row in rows if str(row.get("status")) == "success"]
    converged = [row for row in successes if _int(row.get("converged")) == 1]
    strict = [row for row in rows if _int(row.get("strict_feasible")) == 1]
    relaxed = [row for row in rows if _int(row.get("relaxed_feasible")) == 1]
    top_scored_rows = get_top_rows(rows, limit=10)
    control_intervals_ms = sorted({_int(row.get("control_interval_ms")) for row in rows})
    horizons = sorted({_int(row.get("horizon")) for row in rows})
    recommended_row = scoring_metadata.get("recommended_row")
    scoring_mode = str(scoring_metadata.get("scoring_mode", "unranked"))
    mode_label = str(scoring_metadata.get("mode_label", "")).strip()
    title_suffix = f" ({mode_label} mode)" if mode_label else ""
    exclusion_counts = dict(scoring_metadata.get("exclusion_counts", {}))
    failure_counts: Dict[str, int] = {}
    for row in rows:
        category = str(row.get("failure_category", "none"))
        failure_counts[category] = failure_counts.get(category, 0) + (_int(row.get("status") == "failed"))

    best_convergence_row = _best_row_by(top_scored_rows, "convergence_time_s")
    best_p95_row = _best_row_by(top_scored_rows, "p95_solve_ms")
    best_cart_row = _best_row_by(converged, "max_cart_excursion_m")
    best_headroom_row = _best_row_by(strict or converged, "max_solve_ms")

    lines = [
        f"# Control-Interval Sweep Summary for {_pendulum_label(n_links)}{title_suffix}",
        "",
        "## Executive Summary",
        "",
        f"- Search space: {len(control_intervals_ms)} intervals × {len(horizons)} horizons = {len(rows)} rows",
        f"- Successful / converged / feasible rows: {len(successes)} / {len(converged)} / {len(strict)}",
        f"- Sweep mode: `{mode_label or 'single'}`",
        f"- Recommendation mode: `{scoring_mode}`",
        (
            f"- Balance thresholds: |theta| <= {CONVERGENCE_ANGLE_THRESHOLD_RAD:.3f} rad, "
            f"|dtheta| <= {CONVERGENCE_RATE_THRESHOLD_RAD_S:.3f} rad/s, "
            f"|cart| <= {CONVERGENCE_CART_POSITION_THRESHOLD_M:.3f} m"
        ),
        "",
        "## Recommendation Card",
        "",
    ]

    if recommended_row is None:
        lines.append(f"- {get_no_scored_rows_message(scoring_metadata)}")
    else:
        ci_ms = _format_markdown_value(recommended_row.get('control_interval_ms'), 0)
        h = _format_markdown_value(recommended_row.get('horizon'), 0)
        h_time = _format_markdown_value(recommended_row.get('horizon_time_s'), 2)
        lines.extend([
            f"- Winner: {_candidate_label(recommended_row)}",
            f"- Feasibility context: {_feasibility_label(recommended_row)}",
            f"- Control interval: {ci_ms} ms, Horizon: {h} ({h_time} s)",
            f"- Score: {_format_markdown_value(recommended_row.get('score'), 3)}",
            f"- Convergence time: {_format_markdown_value(recommended_row.get('convergence_time_s'), 3)} s",
            f"- Avg / P95 / Max solve: {_format_markdown_value(recommended_row.get('avg_solve_ms'), 3)} / {_format_markdown_value(recommended_row.get('p95_solve_ms'), 3)} / {_format_markdown_value(recommended_row.get('max_solve_ms'), 3)} ms",
            f"- Cart max displacement: {_format_markdown_value(recommended_row.get('max_cart_excursion_m'), 3)} m",
            f"- Max acceleration: {_format_markdown_value(recommended_row.get('peak_cart_accel_m_s2'), 2)} m/s^2",
            f"- Peak derived force: {_format_markdown_value(recommended_row.get('peak_derived_force_N'), 1)} N",
        ])

    lines.extend(["", "## Why This Won", ""])
    if recommended_row is not None:
        lines.append(
            f"- Ranked from {_format_markdown_value(scoring_metadata.get('scored_row_count'), 0)} scoreable candidates after `{scoring_mode}` filtering."
        )
        if recommended_row is best_convergence_row:
            lines.append("- It is the fastest-converging row among the scored shortlist.")
        if recommended_row is best_p95_row:
            lines.append("- It also has the lowest P95 solve time among scored rows.")
        if recommended_row is not best_convergence_row and recommended_row is not best_p95_row:
            lines.append("- It offers the best conservative tradeoff between convergence speed and P95 solve time.")
        if scoring_mode == "no_viable_config":
            lines.append("- No config passed all hard gates — this recommendation should not be used.")
    else:
        lines.append("- No row remained scoreable after feasibility filtering.")

    lines.extend(["", "## Landscape Insights", ""])
    if best_headroom_row is not None:
        lines.append(
            f"- Best latency headroom row: {_candidate_label(best_headroom_row)} with max solve time {_format_markdown_value(best_headroom_row.get('max_solve_ms'), 3)} ms."
        )
    if best_cart_row is not None:
        lines.append(
            f"- Smallest cart displacement among converged rows: {_candidate_label(best_cart_row)} with cart max {_format_markdown_value(best_cart_row.get('max_cart_excursion_m'), 3)} m."
        )
    lines.append(
        f"- Feasible coverage is {_format_markdown_value(len(strict) / max(1, len(rows)), 3)} of the explored grid; relaxed-feasible coverage is {_format_markdown_value(len(relaxed) / max(1, len(rows)), 3)}."
    )

    if top_scored_rows:
        lines.extend([
            "",
            "## Top Alternatives",
            "",
            "| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Accel Max [m/s^2] |",
            "| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
        ])
        for row in top_scored_rows[:8]:
            lines.append(
                "| " + " | ".join([
                    _format_markdown_value(row.get("rank"), 0),
                    _candidate_label(row),
                    _feasibility_label(row),
                    _format_markdown_value(row.get("score"), 3),
                    _format_markdown_value(row.get("convergence_time_s"), 3),
                    _format_markdown_value(row.get("avg_solve_ms"), 3),
                    _format_markdown_value(row.get("p95_solve_ms"), 3),
                    _format_markdown_value(row.get("max_solve_ms"), 3),
                    _format_markdown_value(row.get("max_cart_excursion_m"), 3),
                    _format_markdown_value(row.get("peak_cart_accel_m_s2"), 2),
                ]) + " |"
            )

    lines.extend([
        "",
        "## Failure / Exclusion Breakdown",
        "",
        f"- `failed_run`: {int(exclusion_counts.get('failed_run', 0))}",
        f"- `nonfinite_convergence`: {int(exclusion_counts.get('nonfinite_convergence', 0))}",
        f"- `incomplete_hold`: {int(exclusion_counts.get('incomplete_hold', 0))}",
        f"- `track_limit_exceeded`: {int(exclusion_counts.get('track_limit_exceeded', 0))}",
        f"- `deadline_missed`: {int(exclusion_counts.get('deadline_missed', 0))}",
        f"- `feasible`: {int(exclusion_counts.get('feasible', 0))}",
    ])
    for category in sorted(key for key, count in failure_counts.items() if count > 0):
        lines.append(f"- failure category `{category}`: {failure_counts[category]}")

    lines.extend(["", "## Best By Specialty", ""])
    specialty_rows = [
        ("Fastest convergence", best_convergence_row, "convergence_time_s", " s"),
        ("Lowest P95 solve time", best_p95_row, "p95_solve_ms", " ms"),
        ("Smallest cart displacement", best_cart_row, "max_cart_excursion_m", " m"),
    ]
    for label, row, metric, suffix in specialty_rows:
        if row is None:
            continue
        lines.append(
            f"- {label}: {_candidate_label(row)} ({_format_markdown_value(row.get(metric), 3)}{suffix})"
        )

    lines.extend(["", "## Best Row By Control Interval", ""])
    lines.extend(_subset_best_table(rows, "control_interval_ms"))
    lines.extend(["", "## Best Row By Horizon", ""])
    lines.extend(_subset_best_table(rows, "horizon"))

    lines.extend([
        "",
        "## Full Results",
        "",
        "| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Accel Max [m/s^2] | Failure Category | Error |",
        "| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |",
    ])
    sorted_rows = sorted(rows, key=lambda row: (_int(row.get("control_interval_ms")), _int(row.get("horizon"))))
    for row in sorted_rows:
        ci_ms = _float(row.get("control_interval_ms"))
        h = _float(row.get("horizon"))
        h_time = row.get("horizon_time_s") or (ci_ms * h / 1000.0 if ci_ms > 0 and h > 0 else float("nan"))
        lines.append(
            "| " + " | ".join([
                _format_markdown_value(row.get("control_interval_ms"), 0),
                _format_markdown_value(row.get("horizon"), 0),
                _format_markdown_value(h_time, 2),
                str(row.get("status")),
                _feasibility_label(row),
                _format_markdown_value(row.get("score"), 3),
                _format_markdown_value(row.get("convergence_time_s"), 3),
                _format_markdown_value(row.get("avg_solve_ms"), 3),
                _format_markdown_value(row.get("p95_solve_ms"), 3),
                _format_markdown_value(row.get("max_solve_ms"), 3),
                _format_markdown_value(row.get("max_cart_excursion_m"), 3),
                _format_markdown_value(row.get("peak_cart_accel_m_s2"), 2),
                str(row.get("failure_category", "none")),
                str(row.get("error_message") or "-"),
            ]) + " |"
        )

    report_path.write_text("\n".join(lines) + "\n")
    return report_path
