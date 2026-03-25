"""compare_sweep_results — combined ranking of Updated vs Restore sweep variants.

Loads the top-5 rows from each variant (Updated, Restore) for each mode
(Feasible, Nonfeasible), merges them into a single 10-row pool, re-scores
using fresh cross-variant percentile ranks, then declares a winner.

Winning rule (feasibility-first, settings-consistent):
  - Winning variant = whichever produced the rank-1 Feasible entry.
  - Best nonfeasible = highest-ranked Nonfeasible entry whose variant matches
    the winning variant (enforces settings consistency across modes).

Output: compare_dir/comparison_report.md
"""

from __future__ import annotations

import math
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from io_csv import load_sweep_summary_csv
from scoring import compute_control_interval_score, get_sorted_scored_rows, get_top_rows
from utils import mode_display_name, mode_results_folder_name, pendulum_folder_name


def compare_sweep_results(n_links: int, compare_dir: Path) -> None:
    """Merge top-5 from each variant per mode, re-score, declare winner.

    Reads:
      compare_dir/Updated/{Feasible,Nonfeasible}/control_interval_sweep_summary.csv
      compare_dir/Restore/{Feasible,Nonfeasible}/control_interval_sweep_summary.csv

    Writes:
      compare_dir/comparison_report.md
    """
    compare_dir = Path(compare_dir)

    feasible_folder = mode_results_folder_name("feasible")
    nonfeasible_folder = mode_results_folder_name("nonfeasible")

    feasible_combined = _load_and_merge(compare_dir, feasible_folder, nonfeasible_folder, top_n=5)
    nonfeasible_combined = _load_and_merge(compare_dir, nonfeasible_folder, nonfeasible_folder, top_n=5)

    # Determine winner from feasible rank-1
    winning_variant: Optional[str] = None
    if feasible_combined:
        winning_variant = feasible_combined[0].get("variant")

    # Best nonfeasible entry that matches the winning variant (settings consistency)
    best_nonfeasible: Optional[Dict[str, Any]] = None
    if winning_variant and nonfeasible_combined:
        for row in nonfeasible_combined:
            if row.get("variant") == winning_variant:
                best_nonfeasible = row
                break

    report_path = compare_dir / "comparison_report.md"
    _write_report(
        report_path=report_path,
        n_links=n_links,
        feasible_combined=feasible_combined,
        nonfeasible_combined=nonfeasible_combined,
        winning_variant=winning_variant,
        best_nonfeasible=best_nonfeasible,
    )
    print(f"Comparison report saved to {report_path}")


# ── internals ──────────────────────────────────────────────────────────────────


def _load_near_miss_candidates(
    compare_dir: Path, variant: str, nonfeasible_folder: str, needed: int
) -> List[Dict[str, Any]]:
    """From the nonfeasible CSV, return up to `needed` near-miss candidates.

    Candidates are rows that passed quality gates 1–4 (converged, held balance,
    on track) AND missed at least one deadline. Sorted by average ms over deadline
    per missed step (deadline_overrun_total_ms / missed_deadlines) ascending —
    smallest average overage = most likely caused by parallel CPU contention.
    """
    csv_path = compare_dir / variant / nonfeasible_folder
    try:
        rows = load_sweep_summary_csv(csv_path)
    except FileNotFoundError:
        return []
    if not rows:
        return []

    compute_control_interval_score(rows)

    candidates = []
    for row in rows:
        if not math.isfinite(float(row.get("score") or "nan")):
            continue  # failed quality gates 1–4
        missed = float(row.get("missed_deadlines") or 0)
        total_overrun = float(row.get("deadline_overrun_total_ms") or 0)
        if missed <= 0 or total_overrun <= 0:
            continue
        row["_avg_overrun_ms"] = total_overrun / missed
        row["near_miss"] = True
        candidates.append(row)

    candidates.sort(key=lambda r: r["_avg_overrun_ms"])
    return candidates[:needed]


def _load_variant_top_rows(
    compare_dir: Path, variant: str, mode_folder: str, nonfeasible_folder: str, top_n: int
) -> List[Dict[str, Any]]:
    """Load top_n rows from one variant/mode CSV.

    If confirmed feasible entries number fewer than top_n, fills remaining slots
    with near-miss candidates from the nonfeasible CSV, sorted by smallest average
    deadline overrun per step.
    """
    csv_path = compare_dir / variant / mode_folder
    try:
        rows = load_sweep_summary_csv(csv_path)
    except FileNotFoundError:
        rows = []

    confirmed: List[Dict[str, Any]] = []
    if rows:
        compute_control_interval_score(rows)
        confirmed = get_top_rows(rows, limit=top_n)

    shortfall = top_n - len(confirmed)
    if shortfall > 0:
        candidates = _load_near_miss_candidates(
            compare_dir, variant, nonfeasible_folder, needed=shortfall
        )
        confirmed = confirmed + candidates

    return confirmed


def _load_and_merge(
    compare_dir: Path, mode_folder: str, nonfeasible_folder: str, top_n: int
) -> List[Dict[str, Any]]:
    """Load top_n from each variant, tag, merge, re-score, return sorted list."""
    updated_rows = _load_variant_top_rows(compare_dir, "Updated", mode_folder, nonfeasible_folder, top_n)
    restore_rows = _load_variant_top_rows(compare_dir, "Restore", mode_folder, nonfeasible_folder, top_n)

    for row in updated_rows:
        row["variant"] = "Updated"
    for row in restore_rows:
        row["variant"] = "Restore"

    merged = updated_rows + restore_rows
    if not merged:
        return []

    # Re-score the merged pool so percentile ranks are cross-variant fair
    compute_control_interval_score(merged)
    sorted_rows = get_sorted_scored_rows(merged)

    for combined_rank, row in enumerate(sorted_rows, start=1):
        row["combined_rank"] = combined_rank

    return sorted_rows


def _fmt_score(val: Any) -> str:
    try:
        f = float(val)
        return f"{f:.4f}" if math.isfinite(f) else "—"
    except (TypeError, ValueError):
        return "—"


def _fmt_float(val: Any, decimals: int = 3) -> str:
    try:
        f = float(val)
        return f"{f:.{decimals}f}" if math.isfinite(f) else "—"
    except (TypeError, ValueError):
        return "—"


def _row_summary(row: Dict[str, Any]) -> str:
    ci = row.get("control_interval_ms", "?")
    h = row.get("horizon", "?")
    return f"CI={ci}ms, Horizon={h}"


def _ranking_table(rows: List[Dict[str, Any]]) -> str:
    if not rows:
        return "_No viable configurations found._\n"

    has_near_miss = any(row.get("near_miss") for row in rows)

    header = "| Rank | Type | Variant | CI (ms) | Horizon | Score | Conv. Time (s) | p95 Ratio | Avg Overrun (ms) |"
    sep    = "|------|------|---------|---------|---------|-------|----------------|-----------|------------------|"
    lines = [header, sep]
    for row in rows:
        rank       = row.get("combined_rank", "?")
        row_type   = "Candidate†" if row.get("near_miss") else "Feasible"
        variant    = row.get("variant", "?")
        ci         = row.get("control_interval_ms", "?")
        horizon    = row.get("horizon", "?")
        score      = _fmt_score(row.get("score"))
        conv       = _fmt_float(row.get("convergence_time_s"))
        p95        = _fmt_float(row.get("p95_deadline_ratio"))
        avg_over   = _fmt_float(row.get("_avg_overrun_ms")) if row.get("near_miss") else "—"
        lines.append(f"| {rank} | {row_type} | {variant} | {ci} | {horizon} | {score} | {conv} | {p95} | {avg_over} |")

    table = "\n".join(lines) + "\n"
    if has_near_miss:
        table += "\n† Candidate: missed deadline in parallel sweep by small avg margin. Rerun serially to confirm.\n"
    return table


def _write_report(
    report_path: Path,
    n_links: int,
    feasible_combined: List[Dict[str, Any]],
    nonfeasible_combined: List[Dict[str, Any]],
    winning_variant: Optional[str],
    best_nonfeasible: Optional[Dict[str, Any]],
) -> None:
    folder_label = pendulum_folder_name(n_links)
    date_str = datetime.now().strftime("%Y-%m-%d %H:%M")

    lines: List[str] = []
    lines.append(f"# Comparison Report — {folder_label}")
    lines.append("")
    lines.append(f"Generated: {date_str}")
    lines.append("")
    lines.append(
        "Top 5 rows from each variant (Updated, Restore) are merged into a single "
        "10-entry pool and re-scored using cross-variant percentile ranks."
    )
    lines.append("")

    lines.append(f"## {mode_display_name('feasible')} Mode")
    lines.append("")
    lines.append(_ranking_table(feasible_combined))

    lines.append(f"## {mode_display_name('nonfeasible')} Mode")
    lines.append("")
    lines.append(_ranking_table(nonfeasible_combined))

    lines.append("## Winner Declaration")
    lines.append("")

    if winning_variant is None:
        lines.append("_No feasible configurations found in either variant — no winner can be declared._")
    else:
        best_feasible = feasible_combined[0] if feasible_combined else None

        lines.append(f"**Winning variant: {winning_variant}**")
        lines.append("")
        lines.append(
            f"Winner determined by the rank-1 {mode_display_name('feasible')} entry."
        )
        lines.append("")

        if best_feasible:
            lines.append(
                f"**Best {mode_display_name('feasible')} config ({winning_variant}):** "
                f"{_row_summary(best_feasible)}"
            )
        if best_nonfeasible:
            lines.append(
                f"**Best {mode_display_name('nonfeasible')} config ({winning_variant}):** "
                f"{_row_summary(best_nonfeasible)}"
            )
        elif nonfeasible_combined:
            other_variant = "Restore" if winning_variant == "Updated" else "Updated"
            lines.append(
                f"_Note: No {mode_display_name('nonfeasible')} entry found for the winning "
                f"variant ({winning_variant}). Best nonfeasible belongs to {other_variant}._"
            )

    lines.append("")
    report_path.write_text("\n".join(lines) + "\n")
