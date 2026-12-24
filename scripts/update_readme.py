"""Auto-generate documentation tables from the canonical dual-mode sweep layout."""
import json
import re
import sys
from pathlib import Path
from typing import Any, Callable, Optional

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from io_csv import load_sweep_summary_csv  # noqa: E402
from scoring import compute_control_interval_score  # noqa: E402
from utils import (  # noqa: E402
    mode_results_folder_name,
    pendulum_folder_name,
    pendulum_tuning_sweep_mode_directory,
)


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


def _get_winner(rows: list[dict[str, Any]]) -> Optional[dict[str, Any]]:
    """Score rows and return the recommended winner, or None."""
    if not rows:
        return None
    scoring = compute_control_interval_score(rows)
    return scoring.get("recommended_row")


def _format_winner_row(link_count: int, winner: dict[str, Any]) -> str:
    """Format one winner row for a markdown table."""
    ci_ms = int(winner["control_interval_ms"])
    h = int(winner["horizon"])
    h_time = float(winner.get("horizon_time_s", ci_ms * h / 1000.0))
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


def _build_winners_table(mode_sweeps: dict[int, list[dict[str, Any]]]) -> str:
    """Build a winners table for one persisted dual-mode sweep family."""
    lines = [
        "| Links | Interval | Horizon | Horizon [s] | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Score |",
        "| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for link_count in range(1, 9):
        rows = mode_sweeps.get(link_count)
        winner = _get_winner(rows) if rows else None
        if winner:
            lines.append(_format_winner_row(link_count, winner))
    return "\n".join(lines)


def build_robustness_table(directory: Path) -> str:
    """Build the success-rate table from the robustness benchmark results."""
    payloads = []
    for link_count in range(1, 9):
        path = directory / f"{link_count}_link.json"
        if path.exists():
            payloads.append(json.loads(path.read_text(encoding="utf-8")))
    mass_errors = sorted({row["mass_error"] for payload in payloads for row in payload["summary"]})
    headers = ["exact masses" if error == 0 else f"masses off by up to {100 * error:.0f}%" for error in mass_errors]
    lines = [
        "| Links | " + " | ".join(headers) + " | Median solve [ms] | Late solves |",
        "| ---: | " + " | ".join("---:" for _ in headers) + " | ---: | ---: |",
    ]
    for payload in payloads:
        rows = {row["mass_error"]: row for row in payload["summary"]}
        cells = [
            f"{rows[error]['successes']}/{rows[error]['trials']}" if error in rows else "" for error in mass_errors
        ]
        solve_ms = max(row["median_solve_ms"] for row in payload["summary"])
        late = sum(row["late_solves"] for row in payload["summary"])
        solves = sum(row["solves"] for row in payload["summary"])
        late_text = f"{late} of {solves}" if payload["deadline_enforced"] else f"{late} of {solves}, not charged"
        lines.append(f"| {payload['n_links']} | " + " | ".join(cells) + f" | {solve_ms:.1f} | {late_text} |")
    return "\n".join(lines)


def _build_condition_table(directory: Path, key: str, label: Callable[[Any], str]) -> str:
    """Build a success-rate table with one column for every value of ``key``."""
    payloads = [json.loads(path.read_text(encoding="utf-8")) for path in sorted(directory.glob("*_link.json"))]
    values = list(dict.fromkeys(row[key] for payload in payloads for row in payload["summary"]))
    lines = [
        "| Links | " + " | ".join(label(value) for value in values) + " | Median solve [ms] | Late solves |",
        "| ---: | " + " | ".join("---:" for _ in values) + " | ---: | ---: |",
    ]
    for payload in payloads:
        rows = {row[key]: row for row in payload["summary"]}
        cells = []
        for value in values:
            if value not in rows:
                cells.append("")
                continue
            row = rows[value]
            swaying = row["outcomes"].get("upright_outside_band", 0)
            cells.append(f"{row['successes']}/{row['trials']}" + (f" (+{swaying} swaying)" if swaying else ""))
        solve_ms = max(row["median_solve_ms"] for row in payload["summary"])
        late = sum(row["late_solves"] for row in payload["summary"])
        solves = sum(row["solves"] for row in payload["summary"])
        lines.append(f"| {payload['n_links']} | " + " | ".join(cells) + f" | {solve_ms:.1f} | {late} of {solves} |")
    return "\n".join(lines)


def build_sensor_noise_table(directory: Path) -> str:
    """Build the success-rate table over sensor noise from the benchmark results."""
    return _build_condition_table(directory, "sensor_noise", lambda level: f"noise {level:.0e}")


def build_realism_table(directory: Path) -> str:
    """Build the success-rate table over the flaws of a real chain from the benchmark results."""
    return _build_condition_table(directory, "flaws", str)


def build_published_runs_table(data_directory: Path) -> str:
    """Build the table of the published runs from their run_metrics.json files."""
    lines = [
        "| Links | Mode | Interval | Horizon [s] | Balanced after [s] | P95 solve [ms] | Max solve [ms] | Late solves | Cart max [m] | Force max [N] |",
        "| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for link_count in range(1, 9):
        for mode, label in (("feasible", "Real Time Feasible"), ("nonfeasible", "Non Real Time Feasible")):
            path = (
                data_directory / pendulum_folder_name(link_count) / "Results"
                / mode_results_folder_name(mode) / "run_metrics.json"
            )
            if not path.exists():
                continue
            run = json.loads(path.read_text(encoding="utf-8"))
            timing, convergence = run["timing_metrics"], run["convergence_metrics"]
            balanced = f"{convergence['convergence_time_s']:.2f}" if int(convergence["converged"]) else "did not balance"
            lines.append(
                f"| {link_count} | {label} | {1000 * run['control_interval_s']:.0f} ms | {run['horizon_time_s']:.2f} | "
                f"{balanced} | {timing['p95_ms']:.1f} | {timing['max_ms']:.1f} | "
                f"{timing['missed_deadlines']} of {timing['samples']} | "
                f"{run['trajectory_metrics']['max_cart_excursion_m']:.2f} | "
                f"{run['control_metrics']['peak_force_N']:.0f} |"
            )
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
    readme_path = PROJECT_ROOT / "README.md"
    _patch_markdown_file(readme_path, "ROBUSTNESS_TABLE", build_robustness_table(PROJECT_ROOT / "data" / "robustness"))
    _patch_markdown_file(
        readme_path, "SENSOR_NOISE_TABLE", build_sensor_noise_table(PROJECT_ROOT / "data" / "robustness" / "sensor_noise"),
    )
    _patch_markdown_file(
        readme_path, "REALISM_TABLE", build_realism_table(PROJECT_ROOT / "data" / "robustness" / "realism"),
    )
    _patch_markdown_file(readme_path, "PUBLISHED_RUNS_TABLE", build_published_runs_table(PROJECT_ROOT / "data"))

    feasible_sweeps = _read_mode_sweeps("feasible")
    nonfeasible_sweeps = _read_mode_sweeps("nonfeasible")
    if not feasible_sweeps and not nonfeasible_sweeps:
        print("No sweep data found, so the sweep tables were left as they are.")
        return

    sweep_results_path = PROJECT_ROOT / "docs" / "sweep_results.md"
    _patch_markdown_file(sweep_results_path, "WINNERS_TABLE_FEASIBLE", _build_winners_table(feasible_sweeps))
    _patch_markdown_file(sweep_results_path, "WINNERS_TABLE_QUALITY", _build_winners_table(nonfeasible_sweeps))
    _patch_markdown_file(
        sweep_results_path, "COVERAGE_TABLE", generate_coverage_table(feasible_sweeps, nonfeasible_sweeps)
    )
    print("Documentation updated successfully.")


if __name__ == "__main__":
    main()
