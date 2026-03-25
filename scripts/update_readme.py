"""Auto-generate documentation tables from the canonical dual-mode sweep layout."""
import re
from pathlib import Path
from typing import Any, Optional

import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from io_csv import load_sweep_summary_csv
from scoring import compute_control_interval_score
from utils import pendulum_tuning_sweep_mode_directory


def _read_mode_sweeps(mode: str) -> dict[int, list[dict[str, Any]]]:
    """Load the analyzed sweep CSV for one mode across all link counts."""
    sweeps: dict[int, list[dict[str, Any]]] = {}
    for link_count in range(1, 9):
        csv_path = pendulum_tuning_sweep_mode_directory(link_count, mode) / "control_interval_sweep_summary.csv"
        if not csv_path.exists():
            continue
        try:
            sweeps[link_count] = load_sweep_summary_csv(csv_path)
        except Exception as exc:
            print(f"Warning: could not load {mode} sweep {link_count}: {exc}")
    return sweeps


def _get_solver_profile(link_count: int) -> str:
    """Return the architecture string used for the given link count."""
    return "SQP_RTI" if link_count <= 3 else "SQP"


def _get_winner(rows: list[dict[str, Any]]) -> Optional[dict[str, Any]]:
    """Score rows and return the recommended winner, or None."""
    if not rows:
        return None
    scoring = compute_control_interval_score(rows)
    return scoring.get("recommended_row")


def _format_winner_row(link_count: int, winner: dict[str, Any], include_solver: bool = True) -> str:
    """Format one winner row for a markdown table."""
    solver = _get_solver_profile(link_count)
    ci_ms = int(winner["control_interval_ms"])
    h = int(winner["horizon"])
    h_time = float(winner.get("horizon_time_s", ci_ms * h / 1000.0))

    if include_solver:
        return (
            f"| {link_count} | {solver} | {ci_ms} ms | {h} | {h_time:.2f} | "
            f"{float(winner['convergence_time_s']):.3f} | "
            f"{float(winner['avg_solve_ms']):.3f} | "
            f"{float(winner.get('p95_solve_ms', float('nan'))):.3f} | "
            f"{float(winner.get('max_solve_ms', float('nan'))):.3f} | "
            f"{float(winner.get('max_cart_excursion_m', float('nan'))):.3f} | "
            f"{float(winner.get('peak_force_N', float('nan'))):.1f} | "
            f"{float(winner.get('score', float('nan'))):.3f} |"
        )
    return (
        f"| {link_count} | {ci_ms} ms | {h} | {h_time:.2f} | "
        f"{float(winner['convergence_time_s']):.3f} | "
        f"{float(winner['avg_solve_ms']):.3f} | "
        f"{float(winner.get('p95_solve_ms', float('nan'))):.3f} | "
        f"{float(winner.get('max_solve_ms', float('nan'))):.3f} | "
        f"{float(winner.get('max_cart_excursion_m', float('nan'))):.3f} | "
        f"{float(winner.get('peak_force_N', float('nan'))):.1f} | "
        f"{float(winner.get('score', float('nan'))):.3f} |"
    )


def _build_winners_table(
    mode_sweeps: dict[int, list[dict[str, Any]]],
    mode: str,
    include_solver: bool = True,
) -> str:
    """Build a winners table for one persisted dual-mode sweep family."""
    header_cols = (
        "| Links | Solver | Interval | Horizon | Horizon [s] | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Score |"
        if include_solver else
        "| Links | Interval | Horizon | Horizon [s] | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Score |"
    )
    sep_cols = (
        "| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"
        if include_solver else
        "| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"
    )
    lines = [header_cols, sep_cols]

    for link_count in range(1, 9):
        rows = mode_sweeps.get(link_count)
        if not rows:
            continue
        winner = _get_winner(rows)
        if winner:
            lines.append(_format_winner_row(link_count, winner, include_solver=include_solver))

    return "\n".join(lines)


def generate_coverage_table(
    feasible_sweeps: dict[int, list[dict[str, Any]]],
    nonfeasible_sweeps: dict[int, list[dict[str, Any]]],
) -> str:
    """Generate the 'Coverage By Link Count' markdown table for docs/sweep_results.md."""
    lines = [
        "| Links | Mode | Successful | Real-time safe | Converged | Feasible |",
        "| ---: | --- | ---: | ---: | ---: | ---: |"
    ]
    for link_count in range(1, 9):
        for mode_name, rows in (
            ("feasible", feasible_sweeps.get(link_count)),
            ("nonfeasible", nonfeasible_sweeps.get(link_count)),
        ):
            if rows:
                display_mode = "Real Time Feasible" if mode_name == "feasible" else "Non Real Time Feasible"
                _add_coverage_row(lines, link_count, rows, display_mode)

    return "\n".join(lines)


def _add_coverage_row(
    lines: list[str],
    link_count: int,
    rows: list[dict[str, Any]],
    mode_label: str,
) -> None:
    successful = sum(1 for row in rows if row.get("status") == "success")
    safe = sum(1 for row in rows if row.get("status") == "success" and int(row.get("real_time_safe", 0)) == 1)
    converged = sum(1 for row in rows if row.get("status") == "success" and int(row.get("converged", 0)) == 1)
    scoring = compute_control_interval_score(rows)
    strict = scoring.get("strict_candidate_count", 0)
    lines.append(f"| {link_count} | {mode_label} | {successful} | {safe} | {converged} | {strict} |")


def _patch_markdown_file(path: Path, table_name: str, new_content: str) -> None:
    """Surgically replace the text between HTML comment bounds in a markdown file."""
    if not path.exists():
        print(f"Target file {path} not found, skipping patch.")
        return

    text = path.read_text(encoding="utf-8")
    start_marker = f"<!-- {table_name}_START -->"
    end_marker = f"<!-- {table_name}_END -->"

    # Use re.DOTALL to span multiple lines between markers
    pattern = re.compile(rf"({start_marker}\n).*?(\n{end_marker})", flags=re.DOTALL)

    if start_marker not in text or end_marker not in text:
        print(f"Warning: Markers {start_marker} and {end_marker} not found in {path}. Could not patch.")
        return

    patched_text = pattern.sub(rf"\1{new_content}\2", text)
    path.write_text(patched_text, encoding="utf-8")
    print(f"Patched {table_name} in {path.name}")


def main() -> None:
    feasible_sweeps = _read_mode_sweeps("feasible")
    nonfeasible_sweeps = _read_mode_sweeps("nonfeasible")

    if not feasible_sweeps and not nonfeasible_sweeps:
        print("No sweep data found. Have you run any sweeps yet?")
        return

    total_loaded = len(set(feasible_sweeps) | set(nonfeasible_sweeps))
    print(f"Loaded sweep data for {total_loaded} link count(s).")

    readme_path = PROJECT_ROOT / "README.md"

    # Feasible table (hardware-feasible winner from the deadline-enforced pass)
    feasible_table = _build_winners_table(feasible_sweeps, mode="feasible", include_solver=True)
    _patch_markdown_file(readme_path, "WINNERS_TABLE_FEASIBLE", feasible_table)

    # Quality table (best convergence when the solver is allowed to run unbounded)
    quality_table = _build_winners_table(nonfeasible_sweeps, mode="nonfeasible", include_solver=True)
    _patch_markdown_file(readme_path, "WINNERS_TABLE_QUALITY", quality_table)

    # docs/sweep_results.md
    sweep_results_path = PROJECT_ROOT / "docs" / "sweep_results.md"
    docs_feasible = _build_winners_table(feasible_sweeps, mode="feasible", include_solver=False)
    _patch_markdown_file(sweep_results_path, "WINNERS_TABLE_FEASIBLE", docs_feasible)
    docs_quality = _build_winners_table(nonfeasible_sweeps, mode="nonfeasible", include_solver=False)
    _patch_markdown_file(sweep_results_path, "WINNERS_TABLE_QUALITY", docs_quality)

    coverage = generate_coverage_table(feasible_sweeps, nonfeasible_sweeps)
    _patch_markdown_file(sweep_results_path, "COVERAGE_TABLE", coverage)
    print("Documentation updated successfully.")

if __name__ == "__main__":
    main()
