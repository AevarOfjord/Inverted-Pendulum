"""Auto-generates Documentation tables (README.md, sweep_results.md) from sweep CSVs."""
import re
from pathlib import Path
from typing import Any

import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from io_csv import load_sweep_summary_csv
from scoring import compute_control_interval_score

def _read_all_sweeps() -> dict[int, list[dict[str, Any]]]:
    """Load sweep summary CSV rows for every available link count."""
    data_dir = PROJECT_ROOT / "data" / "tests"
    sweeps = {}
    for link_count in range(1, 8):
        # Look for e.g. "1 Pendulum", "2 Pendulums", etc.
        folder_name = f"{link_count} Pendulum{'s' if link_count > 1 else ''}"
        csv_path = data_dir / folder_name / "control_interval_sweep_summary.csv"
        if csv_path.exists():
            try:
                sweeps[link_count] = load_sweep_summary_csv(csv_path)
            except Exception as exc:
                print(f"Warning: could not load sweep {link_count}: {exc}")
    return sweeps

def _get_solver_profile(link_count: int) -> str:
    """Return the architecture string used for the given link count."""
    return "SQP_RTI" if link_count <= 3 else "SQP"

def _format_winner_note(link_count: int, scoring_mode: str) -> str:
    """Provide a human-readable note explaining the score mode context."""
    if scoring_mode == "strict":
        if link_count <= 2:
            return "Converged with sustained balance and wide real-time margin"
        elif link_count <= 4:
            return "Converged with sustained balance"
        else:
            return "Converged with sustained balance, challenging solve times"
    return "No viable config found"


def generate_readme_winners_table(sweeps: dict[int, list[dict[str, Any]]]) -> str:
    """Generate the 'Current Recommended Winners' markdown table for README.md."""
    lines = [
        "| Links | Solver | Interval | Horizon | Horizon [s] | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Score |",
        "| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"
    ]
    for link_count in sorted(sweeps.keys()):
        rows = sweeps[link_count]
        if not rows:
            continue
        scoring = compute_control_interval_score(rows)
        winner = scoring.get("recommended_row")
        if not winner:
            continue

        solver = _get_solver_profile(link_count)
        ci_ms = int(winner["control_interval_ms"])
        h = int(winner["horizon"])
        h_time = float(winner.get("horizon_time_s", ci_ms * h / 1000.0))

        lines.append(
            f"| {link_count} | {solver} | {ci_ms} ms | {h} | {h_time:.2f} | "
            f"{float(winner['convergence_time_s']):.3f} | "
            f"{float(winner['avg_solve_ms']):.3f} | "
            f"{float(winner.get('p95_solve_ms', float('nan'))):.3f} | "
            f"{float(winner.get('max_solve_ms', float('nan'))):.3f} | "
            f"{float(winner.get('max_cart_excursion_m', float('nan'))):.3f} | "
            f"{float(winner.get('peak_force_N', float('nan'))):.1f} | "
            f"{float(winner.get('score', float('nan'))):.3f} |"
        )
    return "\n".join(lines)


def generate_docs_winners_table(sweeps: dict[int, list[dict[str, Any]]]) -> str:
    """Generate the 'Current Winners' markdown table for docs/sweep_results.md."""
    lines = [
        "| Links | Interval | Horizon | Horizon [s] | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Score |",
        "| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"
    ]
    for link_count in sorted(sweeps.keys()):
        rows = sweeps[link_count]
        if not rows:
            continue
        scoring = compute_control_interval_score(rows)
        winner = scoring.get("recommended_row")
        if not winner:
            continue

        ci_ms = int(winner["control_interval_ms"])
        h = int(winner["horizon"])
        h_time = float(winner.get("horizon_time_s", ci_ms * h / 1000.0))

        lines.append(
            f"| {link_count} | {ci_ms} ms | {h} | {h_time:.2f} | "
            f"{float(winner['convergence_time_s']):.3f} | "
            f"{float(winner['avg_solve_ms']):.3f} | "
            f"{float(winner.get('p95_solve_ms', float('nan'))):.3f} | "
            f"{float(winner.get('max_solve_ms', float('nan'))):.3f} | "
            f"{float(winner.get('max_cart_excursion_m', float('nan'))):.3f} | "
            f"{float(winner.get('peak_force_N', float('nan'))):.1f} | "
            f"{float(winner.get('score', float('nan'))):.3f} |"
        )
    return "\n".join(lines)


def generate_coverage_table(sweeps: dict[int, list[dict[str, Any]]]) -> str:
    """Generate the 'Coverage By Link Count' markdown table for docs/sweep_results.md."""
    lines = [
        "| Links | Successful | Real-time safe | Converged | Strict-feasible |",
        "| ---: | ---: | ---: | ---: | ---: |"
    ]
    for link_count in sorted(sweeps.keys()):
        rows = sweeps[link_count]
        if not rows:
            continue

        successful = sum(1 for row in rows if row.get("status") == "success")
        safe = sum(1 for row in rows if row.get("status") == "success" and int(row.get("real_time_safe", 0)) == 1)
        converged = sum(1 for row in rows if row.get("status") == "success" and int(row.get("converged", 0)) == 1)

        scoring = compute_control_interval_score(rows)
        strict = scoring.get("strict_candidate_count", 0)
        
        lines.append(
            f"| {link_count} | {successful} | {safe} | {converged} | {strict} |"
        )
    return "\n".join(lines)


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
    sweeps = _read_all_sweeps()
    if not sweeps:
        print("No sweep data found. Have you run any sweeps yet?")
        return

    print(f"Loaded sweep data for {len(sweeps)} link counts.")

    readme_path = PROJECT_ROOT / "README.md"
    readme_winners = generate_readme_winners_table(sweeps)
    _patch_markdown_file(readme_path, "WINNERS_TABLE", readme_winners)

    sweep_results_path = PROJECT_ROOT / "docs" / "sweep_results.md"
    docs_winners = generate_docs_winners_table(sweeps)
    _patch_markdown_file(sweep_results_path, "WINNERS_TABLE", docs_winners)

    coverage = generate_coverage_table(sweeps)
    _patch_markdown_file(sweep_results_path, "COVERAGE_TABLE", coverage)
    print("Documentation updated successfully.")

if __name__ == "__main__":
    main()
