"""Defaults patching: reads the best sweep winner and writes configs/profiles.json.

This module is intentionally small. All sweep/scoring logic lives in sweep.py.
"""
from __future__ import annotations

from pathlib import Path
from typing import Optional

from io_csv import load_sweep_summary_csv
from scoring import compute_control_interval_score
from simulation import prepare_runtime_assets
from sweep import DUAL_MODE_MIN_LINKS, get_control_interval_sweep_output_directory

PROJECT_ROOT = Path(__file__).resolve().parent
MODEL_PATH = PROJECT_ROOT / "template_model.py"


def _load_and_score(csv_path: Path) -> Optional[dict]:
    """Load a CSV, score it, return the recommended row or None."""
    if not csv_path.exists():
        return None
    rows = load_sweep_summary_csv(csv_path)
    if not rows:
        return None
    meta = compute_control_interval_score(rows)
    return meta.get("recommended_row")


def update_defaults_from_sweep(n_links: int) -> None:
    """Update the per-link profile override in configs/profiles.json.

    Reads the sweep summary CSV(s), finds the top-ranked row, writes n_horizon
    and t_step into configs/profiles.json for the selected link count, then
    re-generates the runtime assets so Python and the C++ binary pick up the
    new defaults from the shared config file.

    For n_links >= DUAL_MODE_MIN_LINKS, prefers the feasible (deadline-enforced)
    winner. Falls back to nonfeasible, then to the legacy single CSV.
    """
    sweep_dir = get_control_interval_sweep_output_directory(n_links)
    dual_mode = n_links >= DUAL_MODE_MIN_LINKS

    best = None
    if dual_mode:
        for csv_name in [
            "control_interval_sweep_summary_feasible.csv",
            "control_interval_sweep_summary_nonfeasible.csv",
            "control_interval_sweep_summary.csv",
        ]:
            best = _load_and_score(sweep_dir / csv_name)
            if best is not None:
                print(f"Using winner from {csv_name}")
                break
    else:
        summary_csv = sweep_dir / "control_interval_sweep_summary.csv"
        if not summary_csv.exists():
            raise FileNotFoundError(
                f"No sweep summary at {summary_csv}. Run `make test{n_links}` first."
            )
        rows = load_sweep_summary_csv(summary_csv)
        if not rows:
            raise RuntimeError(f"Sweep summary at {summary_csv} is empty.")
        scoring_metadata = compute_control_interval_score(rows)
        best = scoring_metadata.get("recommended_row")

    if best is None:
        print(f"Skipping defaults update for {n_links} links: no viable winner found in any sweep CSV.")
        print(f"Keeping current profile — run `make test{n_links}` with different settings to find a viable config.")
        return

    new_horizon = int(best["horizon"])
    new_t_step = float(best["control_interval_s"])

    profiles_json_path = PROJECT_ROOT / "configs" / "profiles.json"
    profiles = {}
    if profiles_json_path.exists():
        import json
        with open(profiles_json_path, "r", encoding="utf-8") as f:
            profiles = json.load(f)

    link_key = str(n_links)
    if link_key not in profiles:
        profiles[link_key] = {}

    current_profile = profiles[link_key]
    if current_profile.get("n_horizon") == new_horizon and current_profile.get("t_step") == new_t_step:
        print(f"No changes needed: {n_links}-link defaults already match the sweep winner.")
    else:
        current_profile["n_horizon"] = new_horizon
        current_profile["t_step"] = float(round(new_t_step, 5))

        import json
        with open(profiles_json_path, "w", encoding="utf-8") as f:
            json.dump(profiles, f, indent=2)
            f.write("\n")

        print(
            f"Updated {n_links}-link defaults in profiles.json: n_horizon={new_horizon}, "
            f"t_step={new_t_step:.4f} s ({new_t_step * 1000:.0f} ms)"
        )

    print(f"Regenerating runtime assets for {n_links} links...")
    prepare_runtime_assets(n_links)
