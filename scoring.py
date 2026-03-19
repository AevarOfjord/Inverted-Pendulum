"""Sweep scoring and feasibility analysis for control-interval matrix sweeps.

Hard gates filter out unsuitable configs. Survivors are ranked by a weighted
score of convergence time and balance fraction. No fallback tiers — if nothing
passes the gates, the sweep reports no viable config.
"""
from __future__ import annotations

from typing import Any, Dict, List

import numpy as np

from constants import MIN_BALANCE_FRACTION, TRACK_HALF_LENGTH_M


def _is_finite_number(value: Any) -> bool:
    """Return True when value can be interpreted as a finite float."""
    try:
        return bool(np.isfinite(float(value)))
    except (TypeError, ValueError):
        return False


def _compute_row_analysis(row: Dict[str, Any]) -> Dict[str, str]:
    """Return the exclusion reason for a single sweep row.

    Gate order (first failing gate determines the exclusion reason):
      1. status == "success"
      2. convergence_time_s is finite (pendulum balanced)
      3. max_cart_excursion_m <= track limit (cart stayed on track)
      4. balance_fraction >= MIN_BALANCE_FRACTION (sustained balance)
    """
    if row.get("status") != "success":
        return {"exclusion_reason": "failed_run"}

    if not _is_finite_number(row.get("convergence_time_s")):
        return {"exclusion_reason": "nonfinite_convergence"}

    if _is_finite_number(row.get("cart_position_limit")):
        track_limit = float(row["cart_position_limit"])
    else:
        track_limit = TRACK_HALF_LENGTH_M

    max_cart_finite = _is_finite_number(row.get("max_cart_excursion_m"))
    if not max_cart_finite or float(row["max_cart_excursion_m"]) > track_limit:
        return {"exclusion_reason": "track_limit_exceeded"}

    balance_frac = float(row.get("balance_fraction", 0.0) or 0.0)
    if balance_frac < MIN_BALANCE_FRACTION:
        return {"exclusion_reason": "insufficient_balance_fraction"}

    return {"exclusion_reason": "feasible"}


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
            -float(row.get("balance_fraction", 0.0) or 0.0),
            int(row["control_interval_ms"]),
            int(row["horizon"]),
        ),
    )


def get_top_rows(rows: List[Dict[str, Any]], limit: int = 10) -> List[Dict[str, Any]]:
    """Return the best scored control-interval sweep rows."""
    return get_sorted_scored_rows(rows)[:limit]


def get_no_scored_rows_message(scoring_metadata: Dict[str, Any]) -> str:
    """Return a diagnostic message when no rows pass the gates."""
    counts = scoring_metadata.get("exclusion_counts", {})
    total = sum(counts.values())
    feasible = counts.get("feasible", 0)
    if feasible == 0 and total > 0:
        parts = []
        if counts.get("failed_run", 0):
            parts.append(f"{counts['failed_run']} failed")
        if counts.get("nonfinite_convergence", 0):
            parts.append(f"{counts['nonfinite_convergence']} never converged")
        if counts.get("track_limit_exceeded", 0):
            parts.append(f"{counts['track_limit_exceeded']} exceeded track limits")
        if counts.get("insufficient_balance_fraction", 0):
            parts.append(
                f"{counts['insufficient_balance_fraction']} had balance fraction below "
                f"{MIN_BALANCE_FRACTION:.0%}"
            )
        return f"No viable config found: {', '.join(parts)}."
    return "No scoreable rows with a finite score."


def get_plot_title_suffix(scoring_metadata: Dict[str, Any]) -> str:
    """Return an optional plot title suffix."""
    parts = []
    mode_label = str(scoring_metadata.get("mode_label", "")).strip()
    if mode_label:
        parts.append(f"{mode_label} mode")
    if scoring_metadata.get("scoring_mode") == "no_viable_config":
        parts.append("no config passed all gates")
    if not parts:
        return ""
    return " (" + "; ".join(parts) + ")"


def compute_control_interval_score(rows: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Score sweep rows using hard gates and a weighted ranking formula.

    Hard gates (all must pass):
      1. status == "success"
      2. convergence_time_s is finite
      3. cart stayed on track
      4. balance_fraction >= MIN_BALANCE_FRACTION

    Score = 0.7 * norm(convergence_time) + 0.3 * norm(1 - balance_fraction)
    Normalization uses percentile rank (immune to outliers).
    """
    exclusion_counts: Dict[str, int] = {
        "failed_run": 0,
        "nonfinite_convergence": 0,
        "track_limit_exceeded": 0,
        "insufficient_balance_fraction": 0,
        "feasible": 0,
    }
    feasible: List[Dict[str, Any]] = []

    for row in rows:
        row["score"] = float("nan")
        row["strict_feasible"] = 0
        row["relaxed_feasible"] = 0
        row["exclusion_reason"] = ""
        row["ranking_mode"] = "unranked"
        row["rank"] = ""
        row["is_recommended"] = 0

        analysis = _compute_row_analysis(row)
        reason = analysis["exclusion_reason"]
        row["exclusion_reason"] = reason
        exclusion_counts[reason] = exclusion_counts.get(reason, 0) + 1

        is_feasible = reason == "feasible"
        row["strict_feasible"] = int(is_feasible)
        row["relaxed_feasible"] = int(is_feasible)

        if is_feasible:
            feasible.append(row)

    if feasible:
        scoring_mode = "strict"
    else:
        scoring_mode = "no_viable_config"

    metadata: Dict[str, Any] = {
        "scoring_mode": scoring_mode,
        "used_relaxed_max_solve_filter": False,
        "scored_row_count": len(feasible),
        "strict_candidate_count": len(feasible),
        "relaxed_candidate_count": len(feasible),
        "fully_relaxed_candidate_count": len(feasible),
        "exclusion_counts": exclusion_counts,
        "recommended_row": None,
    }

    if not feasible:
        return metadata

    # Average-rank percentile normalization: tied values get the same rank.
    # Normalized to [0, 1] by dividing by (n - 1). Immune to outliers.
    n = len(feasible)
    conv_vals = np.array([float(r["convergence_time_s"]) for r in feasible])
    bal_deficit = np.array([1.0 - float(r.get("balance_fraction", 0.0) or 0.0) for r in feasible])

    def _avg_percentile_rank(values: np.ndarray) -> np.ndarray:
        if len(values) <= 1:
            return np.zeros_like(values)
        order = values.argsort()
        ranks = np.empty_like(order, dtype=float)
        ranks[order] = np.arange(len(values), dtype=float)
        # Average ranks for tied values
        for val in np.unique(values):
            mask = values == val
            ranks[mask] = ranks[mask].mean()
        return ranks / (len(values) - 1)

    conv_ranks = _avg_percentile_rank(conv_vals)
    bal_ranks = _avg_percentile_rank(bal_deficit)

    for row, cr, br in zip(feasible, conv_ranks, bal_ranks):
        row["score"] = float(0.7 * cr + 0.3 * br)

    scored_rows = get_sorted_scored_rows(rows)
    for rank, row in enumerate(scored_rows, start=1):
        row["ranking_mode"] = scoring_mode
        row["rank"] = rank
        row["is_recommended"] = int(rank == 1)

    if scored_rows:
        metadata["recommended_row"] = scored_rows[0]

    return metadata
