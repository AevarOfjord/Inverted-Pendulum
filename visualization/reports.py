"""Markdown report generation for horizon and control-interval sweeps."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List

from constants import (
    CONVERGENCE_ANGLE_THRESHOLD_RAD,
    CONVERGENCE_CART_POSITION_THRESHOLD_M,
    CONVERGENCE_RATE_THRESHOLD_RAD_S,
)
from scoring import get_top_rows
from visualization.sweep_plots import _format_markdown_value


def _pendulum_label(n_links: int) -> str:
    return f"{n_links} Pendulum" if n_links == 1 else f"{n_links} Pendulums"


def save_sweep_summary_markdown(
    rows: List[Dict[str, Any]],
    output_directory: Path,
    n_links: int,
) -> Path:
    """Write a human-readable markdown report for the horizon sweep."""
    if not rows:
        raise ValueError("No sweep rows available to save.")

    report_path = output_directory / "horizon_sweep_summary.md"
    successes = [row for row in rows if row["status"] == "success"]
    real_time_safe = [row for row in successes if int(row["real_time_safe"]) == 1]
    converged = [row for row in successes if int(row["converged"]) == 1]
    best_success = min(successes, key=lambda row: float(row["max_wrapped_angle_rad"])) if successes else None
    fastest_real_time = min(real_time_safe, key=lambda row: float(row["avg_solve_ms"])) if real_time_safe else None
    converged_rt = [row for row in real_time_safe if int(row["converged"]) == 1]
    recommended_horizon = (
        min(converged_rt, key=lambda row: float(row["convergence_time_s"])) if converged_rt else None
    )

    lines = [
        f"# Horizon Sweep Summary for {_pendulum_label(n_links)}",
        "",
        "## Overview",
        "",
        f"- Horizons tested: {rows[0]['horizon']} to {rows[-1]['horizon']} in fixed increments",
        f"- Successful runs: {len(successes)} / {len(rows)}",
        f"- Real-time-safe runs: {len(real_time_safe)} / {len(rows)}",
        f"- Converged runs: {len(converged)} / {len(rows)}",
        f"- Converged and real-time-safe runs: {len(converged_rt)} / {len(rows)}",
        (
            f"- Balance thresholds: |theta| <= {CONVERGENCE_ANGLE_THRESHOLD_RAD:.3f} rad, "
            f"|dtheta| <= {CONVERGENCE_RATE_THRESHOLD_RAD_S:.3f} rad/s, "
            f"|cart pos| <= {CONVERGENCE_CART_POSITION_THRESHOLD_M:.3f} m"
        ),
    ]

    if recommended_horizon is not None:
        lines.append(
            f"- Recommended horizon: {int(recommended_horizon['horizon'])} "
            f"(converges in {_format_markdown_value(recommended_horizon['convergence_time_s'], 3)} s, "
            f"p95 solve {_format_markdown_value(recommended_horizon['p95_solve_ms'], 3)} ms)"
        )
    if best_success is not None:
        lines.append(
            f"- Best final-angle result: horizon {int(best_success['horizon'])} "
            f"with max wrapped angle {_format_markdown_value(best_success['max_wrapped_angle_rad'], 4)} rad"
        )
    if fastest_real_time is not None:
        lines.append(
            f"- Fastest real-time-safe result: horizon {int(fastest_real_time['horizon'])} "
            f"with average solve time {_format_markdown_value(fastest_real_time['avg_solve_ms'], 3)} ms"
        )

    lines.extend([
        "",
        "## Results",
        "",
        "| Horizon | Status | Converged | Convergence Time [s] | Max Wrapped Angle [rad] | Max Angular Rate [rad/s] | Max |cart pos| over run [m] | Avg Solve [ms] | P95 [ms] | Max [ms] | Missed Deadlines | Real-Time Safe | Error |",
        "| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |",
    ])

    for row in rows:
        lines.append(
            "| " + " | ".join([
                _format_markdown_value(row["horizon"], 0),
                str(row["status"]),
                "yes" if int(row["converged"]) == 1 else "no",
                _format_markdown_value(row["convergence_time_s"], 3),
                _format_markdown_value(row["max_wrapped_angle_rad"], 4),
                _format_markdown_value(row["max_angular_rate_rad_s"], 4),
                _format_markdown_value(row["max_cart_excursion_m"], 4),
                _format_markdown_value(row["avg_solve_ms"], 3),
                _format_markdown_value(row["p95_solve_ms"], 3),
                _format_markdown_value(row["max_solve_ms"], 3),
                _format_markdown_value(row["missed_deadlines"], 0),
                "yes" if int(row["real_time_safe"]) == 1 else "no",
                str(row["error_message"]) if row["error_message"] else "-",
            ]) + " |"
        )

    report_path.write_text("\n".join(lines) + "\n")
    return report_path


def save_control_interval_sweep_summary_markdown(
    rows: List[Dict[str, Any]],
    output_directory: Path,
    n_links: int,
    scoring_metadata: Dict[str, Any],
) -> Path:
    """Write a human-readable markdown report for the control-interval matrix sweep."""
    if not rows:
        raise ValueError("No sweep rows available to save.")

    report_path = output_directory / "control_interval_sweep_summary.md"
    successes = [row for row in rows if row["status"] == "success"]
    real_time_safe = [row for row in successes if int(row["real_time_safe"]) == 1]
    converged = [row for row in successes if int(row["converged"]) == 1]
    top_scored_rows = get_top_rows(rows, limit=10)
    control_intervals_ms = sorted({int(row["control_interval_ms"]) for row in rows})
    horizons = sorted({int(row["horizon"]) for row in rows})
    best_success = min(successes, key=lambda row: float(row["max_wrapped_angle_rad"])) if successes else None
    fastest_real_time = min(real_time_safe, key=lambda row: float(row["avg_solve_ms"])) if real_time_safe else None
    recommended_row = scoring_metadata.get("recommended_row")
    scoring_mode = str(scoring_metadata.get("scoring_mode", "unranked"))
    scored_row_count = int(scoring_metadata.get("scored_row_count", 0))
    strict_candidate_count = int(scoring_metadata.get("strict_candidate_count", 0))
    relaxed_candidate_count = int(scoring_metadata.get("relaxed_candidate_count", 0))
    fully_relaxed_candidate_count = int(scoring_metadata.get("fully_relaxed_candidate_count", 0))
    exclusion_counts = dict(scoring_metadata.get("exclusion_counts", {}))
    best_convergence_row = (min(top_scored_rows, key=lambda row: float(row["convergence_time_s"])) if top_scored_rows else None)
    best_p95_row = (min(top_scored_rows, key=lambda row: float(row["p95_solve_ms"])) if top_scored_rows else None)

    from scoring import get_no_scored_rows_message

    lines = [
        f"# Control-Interval Sweep Summary for {_pendulum_label(n_links)}",
        "",
        "## Overview",
        "",
        f"- Control intervals tested [ms]: {', '.join(str(value) for value in control_intervals_ms)}",
        f"- Horizons tested: {', '.join(str(value) for value in horizons)}",
        (
            f"- Sweep shape: {len(control_intervals_ms)} control intervals × "
            f"{len(horizons)} horizons = {len(rows)} combinations"
        ),
    ]
    lines.extend([
        f"- Total combinations: {len(rows)}",
        f"- Successful runs: {len(successes)} / {len(rows)}",
        f"- Real-time-safe runs: {len(real_time_safe)} / {len(rows)}",
        f"- Converged runs: {len(converged)} / {len(rows)}",
        f"- Strict-feasible runs: {strict_candidate_count} / {len(rows)}",
        f"- Relaxed-feasible runs: {relaxed_candidate_count} / {len(rows)}",
        (
            f"- Balance thresholds: |theta| <= {CONVERGENCE_ANGLE_THRESHOLD_RAD:.3f} rad, "
            f"|dtheta| <= {CONVERGENCE_RATE_THRESHOLD_RAD_S:.3f} rad/s, "
            f"|cart pos| <= {CONVERGENCE_CART_POSITION_THRESHOLD_M:.3f} m"
        ),
    ])

    lines.extend(["", "## Recommendation", ""])
    if recommended_row is not None:
        heading = "Recommended" if scoring_mode == "strict" else "Fallback recommendation"
        rec_lines = [
            f"- {heading}:",
            f"  interval = {_format_markdown_value(recommended_row['control_interval_ms'], 0)} ms",
            f"  horizon = {_format_markdown_value(recommended_row['horizon'], 0)}",
            f"  horizon time = {_format_markdown_value(recommended_row['horizon_time_s'], 3)} s",
            f"  score = {_format_markdown_value(recommended_row['score'], 3)}",
            f"  convergence time = {_format_markdown_value(recommended_row['convergence_time_s'], 3)} s",
            f"  p95 solve = {_format_markdown_value(recommended_row['p95_solve_ms'], 3)} ms",
            f"  max solve = {_format_markdown_value(recommended_row['max_solve_ms'], 3)} ms",
            f"  max cart excursion = {_format_markdown_value(recommended_row['max_cart_excursion_m'], 4)} m",
        ]
        lines.extend(rec_lines)
    else:
        lines.append(f"- {get_no_scored_rows_message(scoring_metadata)}")

    lines.extend(["", "## Why This Won", ""])
    if recommended_row is not None:
        lines.append(
            f"- Ranked in `{scoring_mode}` mode from {scored_row_count} scored candidate"
            f"{'' if scored_row_count == 1 else 's'}."
        )
        if recommended_row is best_convergence_row and recommended_row is best_p95_row:
            lines.append("- It is simultaneously the best row on convergence time and p95 solve time within the scored set.")
        elif recommended_row is best_convergence_row:
            lines.append("- It is the fastest-converging scored row and still maintains a competitive p95 solve time.")
        elif recommended_row is best_p95_row:
            lines.append("- It has the lowest p95 solve time among scored rows while still converging competitively.")
        else:
            lines.append("- It is the best overall tradeoff between convergence time and p95 solve time after normalization.")
        if scoring_mode == "relaxed_max_solve":
            lines.append("- Strict real-time feasibility eliminated all candidates, so ranking fell back to successful in-track rows only.")
        elif scoring_mode == "relaxed_max_solve_and_track":
            lines.append(
                "- Strict real-time feasibility and then the in-track fallback both eliminated all candidates, "
                "so ranking fell back to all successful runs with finite convergence."
            )
    else:
        lines.append("- No row remained scoreable after applying the configured ranking rules.")

    lines.extend([
        "",
        "## Failure / Exclusion Breakdown",
        "",
        f"- `failed_run`: {int(exclusion_counts.get('failed_run', 0))}",
        f"- `nonfinite_convergence`: {int(exclusion_counts.get('nonfinite_convergence', 0))}",
        f"- `max_solve_exceeds_interval`: {int(exclusion_counts.get('max_solve_exceeds_interval', 0))}",
        f"- `track_limit_exceeded`: {int(exclusion_counts.get('track_limit_exceeded', 0))}",
        f"- `strict_feasible`: {int(exclusion_counts.get('strict_feasible', 0))}",
        f"- fully relaxed candidates (success + finite convergence): {fully_relaxed_candidate_count}",
    ])

    if top_scored_rows:
        lines.extend([
            "",
            "## Top Ranked Alternatives",
            "",
            "| Rank | Interval [ms] | Horizon | Score | Mode | Convergence Time [s] | Max \\|cart pos\\| [m] | Max Solve [ms] |",
            "| ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: |",
        ])
        for row in top_scored_rows[:5]:
            lines.append(
                "| " + " | ".join([
                    _format_markdown_value(row["rank"], 0),
                    _format_markdown_value(row["control_interval_ms"], 0),
                    _format_markdown_value(row["horizon"], 0),
                    _format_markdown_value(row["score"], 3),
                    str(row["ranking_mode"]),
                    _format_markdown_value(row["convergence_time_s"], 3),
                    _format_markdown_value(row["max_cart_excursion_m"], 4),
                    _format_markdown_value(row["max_solve_ms"], 3),
                ]) + " |"
            )

    lines.extend(["", "## Best Special Cases", ""])
    if best_success is not None:
        lines.append(
            f"- Best final-angle result: {int(best_success['control_interval_ms'])} ms, horizon {int(best_success['horizon'])} "
            f"with max wrapped angle {_format_markdown_value(best_success['max_wrapped_angle_rad'], 4)} rad"
        )
    if fastest_real_time is not None:
        lines.append(
            f"- Fastest real-time-safe result: {int(fastest_real_time['control_interval_ms'])} ms, horizon {int(fastest_real_time['horizon'])} "
            f"with average solve time {_format_markdown_value(fastest_real_time['avg_solve_ms'], 3)} ms"
        )

    lines.extend([
        "",
        "## Full Results",
        "",
        "| Interval [ms] | Horizon | Horizon Time [s] | Score | Status | Converged | Convergence Time [s] | Strict Feasible | Relaxed Feasible | Exclusion | Ranking Mode | Rank | Max Wrapped Angle [rad] | Max Angular Rate [rad/s] | Max \\|cart pos\\| [m] | Avg Solve [ms] | P95 [ms] | Max [ms] | Missed Deadlines | Real-Time Safe | Error |",
        "| ---: | ---: | ---: | ---: | --- | --- | ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |",
    ])

    sorted_rows = sorted(rows, key=lambda row: (int(row["control_interval_ms"]), int(row["horizon"])))
    for row in sorted_rows:
        lines.append(
            "| " + " | ".join([
                _format_markdown_value(row["control_interval_ms"], 0),
                _format_markdown_value(row["horizon"], 0),
                _format_markdown_value(row["horizon_time_s"], 3),
                _format_markdown_value(row["score"], 3),
                str(row["status"]),
                "yes" if int(row["converged"]) == 1 else "no",
                _format_markdown_value(row["convergence_time_s"], 3),
                "yes" if int(row["strict_feasible"]) == 1 else "no",
                "yes" if int(row["relaxed_feasible"]) == 1 else "no",
                str(row["exclusion_reason"]),
                str(row["ranking_mode"]),
                _format_markdown_value(row["rank"], 0),
                _format_markdown_value(row["max_wrapped_angle_rad"], 4),
                _format_markdown_value(row["max_angular_rate_rad_s"], 4),
                _format_markdown_value(row["max_cart_excursion_m"], 4),
                _format_markdown_value(row["avg_solve_ms"], 3),
                _format_markdown_value(row["p95_solve_ms"], 3),
                _format_markdown_value(row["max_solve_ms"], 3),
                _format_markdown_value(row["missed_deadlines"], 0),
                "yes" if int(row["real_time_safe"]) == 1 else "no",
                str(row["error_message"]) if row["error_message"] else "-",
            ]) + " |"
        )

    report_path.write_text("\n".join(lines) + "\n")
    return report_path
