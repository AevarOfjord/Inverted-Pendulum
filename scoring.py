"""Sweep scoring and feasibility analysis for control-interval matrix sweeps.

Contains the three-tier filtering logic: strict → relax-max-solve →
relax-track, and the min-max normalized ranking formula.
"""
from __future__ import annotations

from typing import Any, Dict, List

import numpy as np

from constants import TRACK_HALF_LENGTH_M


def _is_finite_number(value: Any) -> bool:
    """Return True when value can be interpreted as a finite float."""
    try:
        return bool(np.isfinite(float(value)))
    except (TypeError, ValueError):
        return False


def _compute_row_analysis(row: Dict[str, Any]) -> Dict[str, Any]:
    """Return row-level feasibility and exclusion metadata for sweep analysis."""
    status_success = row.get("status") == "success"
    convergence_finite = _is_finite_number(row.get("convergence_time_s"))
    max_cart_finite = _is_finite_number(row.get("max_cart_excursion_m"))
    max_solve_finite = _is_finite_number(row.get("max_solve_ms"))
    control_interval_finite = _is_finite_number(row.get("control_interval_ms"))

    # Use the per-run OCP cart constraint if available (added in N1 fix);
    # fall back to the global visualization constant for legacy CSVs.
    if _is_finite_number(row.get("cart_position_limit")):
        track_limit = float(row["cart_position_limit"])
    else:
        track_limit = TRACK_HALF_LENGTH_M

    track_ok = max_cart_finite and float(row["max_cart_excursion_m"]) <= track_limit
    relaxed_feasible = status_success and convergence_finite and track_ok
    strict_feasible = (
        relaxed_feasible
        and max_solve_finite
        and control_interval_finite
        and float(row["max_solve_ms"]) < float(row["control_interval_ms"])
    )

    if strict_feasible:
        exclusion_reason = "strict_feasible"
    elif not status_success:
        exclusion_reason = "failed_run"
    elif not convergence_finite:
        exclusion_reason = "nonfinite_convergence"
    elif not track_ok:
        exclusion_reason = "track_limit_exceeded"
    else:
        exclusion_reason = "max_solve_exceeds_interval"

    return {
        "strict_feasible": strict_feasible,
        "relaxed_feasible": relaxed_feasible,
        "exclusion_reason": exclusion_reason,
        "success_and_finite_convergence": status_success and convergence_finite,
    }


def get_sorted_scored_rows(rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Return all finite-score rows in ranking order."""
    return sorted(
        (
            row
            for row in rows
            if row["status"] == "success" and np.isfinite(float(row["score"]))
        ),
        key=lambda row: (
            float(row["score"]),
            float(row["convergence_time_s"]),
            float(row["p95_solve_ms"]),
            int(row["control_interval_ms"]),
            int(row["horizon"]),
        ),
    )


def get_top_rows(rows: List[Dict[str, Any]], limit: int = 10) -> List[Dict[str, Any]]:
    """Return the best scored control-interval sweep rows."""
    return get_sorted_scored_rows(rows)[:limit]


def get_no_scored_rows_message(scoring_metadata: Dict[str, Any]) -> str:
    """Return the shared no-ranked-rows message used by reports and placeholders."""
    if int(scoring_metadata.get("strict_candidate_count", 0)) == 0:
        return (
            "No scoreable rows: strict filtering removed all candidates, "
            "relaxing max-solve still found none, and relaxing track excursion still found none."
        )
    return "No scoreable rows with a finite score."


def get_plot_title_suffix(scoring_metadata: Dict[str, Any]) -> str:
    """Return an optional plot title suffix for fallback-ranked outputs."""
    if scoring_metadata.get("scoring_mode") == "relaxed_max_solve":
        return " (relaxed max-solve scoring)"
    if scoring_metadata.get("scoring_mode") == "relaxed_max_solve_and_track":
        return " (relaxed max-solve + track scoring)"
    return ""


def compute_control_interval_score(rows: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Apply strict scoring first, then relax max-solve filtering if needed.

    Strict candidate filters:
      - max_solve_ms >= control_interval_ms  (solver can't keep up on hardware)
      - max_cart_excursion_m > TRACK_HALF_LENGTH_M  (cart leaves the track)

    If strict filtering yields no scoreable rows, the max-solve filter is dropped
    and scoring is recomputed across successful in-track rows only. If that still
    yields no scoreable rows, the track-excursion filter is also dropped and
    scoring is recomputed across all successful rows with finite convergence.

    Score = norm(convergence_time_s) + norm(p95_solve_ms)
    Both metrics are min-max normalized across the final scored subset only.
    """
    exclusion_counts = {
        "failed_run": 0,
        "nonfinite_convergence": 0,
        "max_solve_exceeds_interval": 0,
        "track_limit_exceeded": 0,
        "strict_feasible": 0,
    }
    strict_candidates: List[Dict[str, Any]] = []
    relaxed_candidates: List[Dict[str, Any]] = []
    fully_relaxed_candidates: List[Dict[str, Any]] = []

    for row in rows:
        row["score"] = float("nan")
        row["strict_feasible"] = 0
        row["relaxed_feasible"] = 0
        row["exclusion_reason"] = ""
        row["ranking_mode"] = "unranked"
        row["rank"] = ""
        row["is_recommended"] = 0

        analysis = _compute_row_analysis(row)
        row["strict_feasible"] = int(analysis["strict_feasible"])
        row["relaxed_feasible"] = int(analysis["relaxed_feasible"])
        row["exclusion_reason"] = analysis["exclusion_reason"]
        exclusion_counts[analysis["exclusion_reason"]] += 1

        if analysis["success_and_finite_convergence"]:
            fully_relaxed_candidates.append(row)
        if analysis["relaxed_feasible"]:
            relaxed_candidates.append(row)
        if analysis["strict_feasible"]:
            strict_candidates.append(row)

    if strict_candidates:
        feasible = strict_candidates
        scoring_mode = "strict"
    elif relaxed_candidates:
        feasible = relaxed_candidates
        scoring_mode = "relaxed_max_solve"
    elif fully_relaxed_candidates:
        feasible = fully_relaxed_candidates
        scoring_mode = "relaxed_max_solve_and_track"
    else:
        feasible = []
        scoring_mode = "unranked"
    used_relaxed_max_solve_filter = scoring_mode in ("relaxed_max_solve", "relaxed_max_solve_and_track")

    metadata: Dict[str, Any] = {
        "scoring_mode": scoring_mode,
        "used_relaxed_max_solve_filter": used_relaxed_max_solve_filter,
        "scored_row_count": len(feasible),
        "strict_candidate_count": len(strict_candidates),
        "relaxed_candidate_count": len(relaxed_candidates),
        "fully_relaxed_candidate_count": len(fully_relaxed_candidates),
        "exclusion_counts": exclusion_counts,
        "recommended_row": None,
    }

    if not feasible:
        return metadata

    conv_vals = np.array([float(r["convergence_time_s"]) for r in feasible])
    p95_vals = np.array([float(r["p95_solve_ms"]) for r in feasible])
    conv_range = float(conv_vals.max() - conv_vals.min())
    p95_range = float(p95_vals.max() - p95_vals.min())

    for row, cv, pv in zip(feasible, conv_vals, p95_vals):
        norm_conv = (cv - conv_vals.min()) / conv_range if conv_range > 0 else 0.0
        norm_p95 = (pv - p95_vals.min()) / p95_range if p95_range > 0 else 0.0
        row["score"] = float(norm_conv + norm_p95)

    scored_rows = get_sorted_scored_rows(rows)
    for rank, row in enumerate(scored_rows, start=1):
        row["ranking_mode"] = scoring_mode
        row["rank"] = rank
        row["is_recommended"] = int(rank == 1)

    if scored_rows:
        metadata["recommended_row"] = scored_rows[0]

    return metadata
