"""Refresh the result tables in README.md and docs/robustness.md from data/robustness/."""
import json
import re
from pathlib import Path
from typing import Any, Callable

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RESULTS = PROJECT_ROOT / "data" / "robustness"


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


def _patch_markdown_file(path: Path, table_name: str, new_content: str) -> None:
    """Surgically replace the text between HTML comment bounds in a markdown file."""
    if not path.exists():
        print(f"Target file {path} not found, skipping patch.")
        return

    text = path.read_text(encoding="utf-8")
    start_marker = f"<!-- {table_name}_START -->"
    end_marker = f"<!-- {table_name}_END -->"

    # Use re.DOTALL to span multiple lines between markers
    pattern = re.compile(rf"({start_marker}\n).*?({end_marker})", flags=re.DOTALL)

    if start_marker not in text or end_marker not in text:
        print(f"Warning: Markers {start_marker} and {end_marker} not found in {path}. Could not patch.")
        return

    patched_text = pattern.sub(rf"\1{new_content}\n\2", text)
    path.write_text(patched_text, encoding="utf-8")
    print(f"Patched {table_name} in {path.name}")


def main() -> None:
    readme, details = PROJECT_ROOT / "README.md", PROJECT_ROOT / "docs" / "robustness.md"
    _patch_markdown_file(readme, "ROBUSTNESS_TABLE", build_robustness_table(RESULTS))
    _patch_markdown_file(details, "SENSOR_NOISE_TABLE", build_sensor_noise_table(RESULTS / "sensor_noise"))
    _patch_markdown_file(details, "REALISM_TABLE", build_realism_table(RESULTS / "realism"))


if __name__ == "__main__":
    main()
