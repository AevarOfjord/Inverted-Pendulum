"""Auto-generates Documentation tables (README.md, sweep_results.md) from sweep CSVs."""
import re
from pathlib import Path
from typing import Any, Optional

import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from io_csv import load_sweep_summary_csv
from scoring import compute_control_interval_score

DUAL_MODE_MIN_LINKS = 4


def _read_all_sweeps() -> dict[int, list[dict[str, Any]]]:
    """Load the single-mode sweep CSV for every available link count."""
    data_dir = PROJECT_ROOT / "data" / "tests"
    sweeps = {}
    for link_count in range(1, 9):
        folder_name = f"{link_count} Pendulum{'s' if link_count > 1 else ''}"
        csv_path = data_dir / folder_name / "control_interval_sweep_summary.csv"
        if csv_path.exists():
            try:
                sweeps[link_count] = load_sweep_summary_csv(csv_path)
            except Exception as exc:
                print(f"Warning: could not load sweep {link_count}: {exc}")
    return sweeps


def _read_dual_mode_sweeps() -> dict[int, dict[str, list[dict[str, Any]]]]:
    """Load deadline-enforced and unbounded CSVs for dual-mode link counts.

    Returns {link_count: {"feasible": rows, "nonfeasible": rows}}.
    """
    data_dir = PROJECT_ROOT / "data" / "tests"
    dual = {}
    for link_count in range(DUAL_MODE_MIN_LINKS, 9):
        folder_name = f"{link_count} Pendulum{'s' if link_count > 1 else ''}"
        folder = data_dir / folder_name
        modes = {}
        for mode in ["feasible", "nonfeasible"]:
            csv_path = folder / f"control_interval_sweep_summary_{mode}.csv"
            if csv_path.exists():
                try:
                    modes[mode] = load_sweep_summary_csv(csv_path)
                except Exception as exc:
                    print(f"Warning: could not load {mode} sweep {link_count}: {exc}")
        if modes:
            dual[link_count] = modes
    return dual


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
            f"{float(winner.get('peak_cart_accel_m_s2', float('nan'))):.2f} | "
            f"{float(winner.get('score', float('nan'))):.3f} |"
        )
    return (
        f"| {link_count} | {ci_ms} ms | {h} | {h_time:.2f} | "
        f"{float(winner['convergence_time_s']):.3f} | "
        f"{float(winner['avg_solve_ms']):.3f} | "
        f"{float(winner.get('p95_solve_ms', float('nan'))):.3f} | "
        f"{float(winner.get('max_solve_ms', float('nan'))):.3f} | "
        f"{float(winner.get('max_cart_excursion_m', float('nan'))):.3f} | "
        f"{float(winner.get('peak_cart_accel_m_s2', float('nan'))):.2f} | "
        f"{float(winner.get('score', float('nan'))):.3f} |"
    )


def _build_winners_table(
    single_sweeps: dict[int, list[dict[str, Any]]],
    dual_sweeps: dict[int, dict[str, list[dict[str, Any]]]],
    mode: str,
    include_solver: bool = True,
) -> str:
    """Build a winners table using single-mode for 1-3 links and dual-mode for 4-7.

    ``mode`` is the persisted CSV suffix ("feasible" or "nonfeasible").
    """
    header_cols = (
        "| Links | Solver | Interval | Horizon | Horizon [s] | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Accel Max [m/s^2] | Score |"
        if include_solver else
        "| Links | Interval | Horizon | Horizon [s] | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Accel Max [m/s^2] | Score |"
    )
    sep_cols = (
        "| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"
        if include_solver else
        "| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"
    )
    lines = [header_cols, sep_cols]

    for link_count in range(1, 9):
        if link_count < DUAL_MODE_MIN_LINKS:
            rows = single_sweeps.get(link_count)
            if not rows:
                continue
            winner = _get_winner(rows)
        else:
            dual = dual_sweeps.get(link_count, {})
            rows = dual.get(mode)
            if rows:
                winner = _get_winner(rows)
            else:
                # Fall back to single-mode CSV
                rows = single_sweeps.get(link_count)
                winner = _get_winner(rows) if rows else None

        if winner:
            lines.append(_format_winner_row(link_count, winner, include_solver=include_solver))

    return "\n".join(lines)


def generate_coverage_table(
    single_sweeps: dict[int, list[dict[str, Any]]],
    dual_sweeps: dict[int, dict[str, list[dict[str, Any]]]],
) -> str:
    """Generate the 'Coverage By Link Count' markdown table for docs/sweep_results.md."""
    lines = [
        "| Links | Mode | Successful | Real-time safe | Converged | Feasible |",
        "| ---: | --- | ---: | ---: | ---: | ---: |"
    ]
    for link_count in range(1, 9):
        if link_count < DUAL_MODE_MIN_LINKS:
            rows = single_sweeps.get(link_count)
            if not rows:
                continue
            _add_coverage_row(lines, link_count, rows, "—")
        else:
            dual = dual_sweeps.get(link_count, {})
            for mode_name in ["feasible", "nonfeasible"]:
                rows = dual.get(mode_name)
                if rows:
                    display_mode = "deadline_enforced" if mode_name == "feasible" else "unbounded"
                    _add_coverage_row(lines, link_count, rows, display_mode)
            if not dual:
                rows = single_sweeps.get(link_count)
                if rows:
                    _add_coverage_row(lines, link_count, rows, "legacy")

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
    single_sweeps = _read_all_sweeps()
    dual_sweeps = _read_dual_mode_sweeps()

    if not single_sweeps and not dual_sweeps:
        print("No sweep data found. Have you run any sweeps yet?")
        return

    total_loaded = len(single_sweeps) + len(dual_sweeps)
    print(f"Loaded sweep data for {total_loaded} link count(s).")

    readme_path = PROJECT_ROOT / "README.md"

    # Feasible table (hardware-feasible winner from the deadline-enforced pass)
    feasible_table = _build_winners_table(single_sweeps, dual_sweeps, mode="feasible", include_solver=True)
    _patch_markdown_file(readme_path, "WINNERS_TABLE_FEASIBLE", feasible_table)

    # Quality table (best convergence when the solver is allowed to run unbounded)
    quality_table = _build_winners_table(single_sweeps, dual_sweeps, mode="nonfeasible", include_solver=True)
    _patch_markdown_file(readme_path, "WINNERS_TABLE_QUALITY", quality_table)

    # docs/sweep_results.md
    sweep_results_path = PROJECT_ROOT / "docs" / "sweep_results.md"
    docs_feasible = _build_winners_table(single_sweeps, dual_sweeps, mode="feasible", include_solver=False)
    _patch_markdown_file(sweep_results_path, "WINNERS_TABLE_FEASIBLE", docs_feasible)
    docs_quality = _build_winners_table(single_sweeps, dual_sweeps, mode="nonfeasible", include_solver=False)
    _patch_markdown_file(sweep_results_path, "WINNERS_TABLE_QUALITY", docs_quality)

    coverage = generate_coverage_table(single_sweeps, dual_sweeps)
    _patch_markdown_file(sweep_results_path, "COVERAGE_TABLE", coverage)
    print("Documentation updated successfully.")

if __name__ == "__main__":
    main()
