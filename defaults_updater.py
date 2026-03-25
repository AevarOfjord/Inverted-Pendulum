"""Defaults patching utilities for sweep winners and CMA-ES tuning results."""
from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any, Mapping, Optional

from io_csv import load_sweep_summary_csv
from scoring import compute_control_interval_score
from simulation import prepare_runtime_assets
from template_model import _default_integrator_settings, _get_profile_overrides
from template_mpc import _solver_profile
from sweep import get_control_interval_sweep_output_directory
from tuning_cmaes import TUNABLE_WEIGHT_NAMES, get_cmaes_output_directory
from utils import pendulum_tuning_sweep_mode_directory

PROJECT_ROOT = Path(__file__).resolve().parent
MODEL_PATH = PROJECT_ROOT / "template_model.py"
SOLVER_OVERRIDE_KEYS = (
    "qp_solver",
    "cost_type",
    "hessian_approx",
    "nlp_solver_type",
    "nlp_solver_max_iter",
    "globalization",
    "globalization_line_search_use_sufficient_descent",
    "regularize_method",
    "levenberg_marquardt",
    "qp_solver_iter_max",
    "qp_solver_cond_N",
    "tol",
    "tol_stat",
    "tol_eq",
    "tol_ineq",
    "tol_comp",
    "reset_state_guess_each_step",
    "reset_full_guess_on_failure",
    "slack_zl",
    "slack_Zl",
    "sim_method_num_stages",
    "sim_method_num_steps",
)
WEIGHT_OVERRIDE_KEYS = (
    "input_regularization",
    "w_energy_stage",
    "include_energy_stage_residual",
    "w_upright_stage",
    "w_angular_velocity_stage",
    "w_cart_position_stage",
    "w_cart_velocity_stage",
    "w_energy_terminal",
    "w_upright_terminal",
    "w_angular_velocity_terminal",
    "w_cart_position_terminal",
    "w_cart_velocity_terminal",
    "mass_matrix_regularization",
)
HISTORICAL_RESTORE_WEIGHT_DEFAULTS: dict[int, dict[str, Any]] = {
    1: {
        "input_regularization": 0.004315160177721263,
        "w_energy_stage": 1.5736192679778604,
        "w_upright_stage": 5.93238441494324,
        "w_angular_velocity_stage": 0.10667846532906441,
        "w_cart_position_stage": 0.052818738404495566,
        "w_cart_velocity_stage": 0.1240003946140839,
    },
    2: {
        "input_regularization": 0.008217274461890304,
        "w_energy_stage": 7.5238139602432526,
        "w_upright_stage": 10.453981048862742,
        "w_angular_velocity_stage": 0.1228009207378753,
        "w_cart_position_stage": 0.18961431515129978,
        "w_cart_velocity_stage": 0.07862578527737962,
    },
    4: {
        "input_regularization": 0.05027111088149839,
        "w_energy_stage": 6.15050485151157,
        "w_upright_stage": 4.0086248971497636,
        "w_angular_velocity_stage": 0.09015174740865844,
        "w_cart_position_stage": 0.7740039109425843,
        "w_cart_velocity_stage": 0.2541567212523051,
    },
}


def _profiles_json_path() -> Path:
    return PROJECT_ROOT / "configs" / "profiles.json"


def _read_profiles() -> dict[str, dict[str, Any]]:
    profiles_json_path = _profiles_json_path()
    if not profiles_json_path.exists():
        return {}
    with open(profiles_json_path, "r", encoding="utf-8") as f:
        return json.load(f)


def _write_profiles(profiles: Mapping[str, Any]) -> None:
    profiles_json_path = _profiles_json_path()
    with open(profiles_json_path, "w", encoding="utf-8") as f:
        json.dump(dict(profiles), f, indent=2)
        f.write("\n")


def _ensure_profile_entry(profiles: dict[str, dict[str, Any]], n_links: int) -> dict[str, Any]:
    link_key = str(n_links)
    if link_key not in profiles or not isinstance(profiles[link_key], dict):
        profiles[link_key] = {}
    return profiles[link_key]


def _is_finite_number(value: Any) -> bool:
    try:
        return math.isfinite(float(value))
    except (TypeError, ValueError):
        return False


def _coerce_int(value: Any) -> Optional[int]:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    if not math.isfinite(number):
        return None
    return int(number)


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
    """Update configs/profiles.json from the canonical dual-mode sweep winners."""
    best = None
    for label, csv_path in (
        ("Feasible analyzed sweep", pendulum_tuning_sweep_mode_directory(n_links, "feasible") / "control_interval_sweep_summary.csv"),
        ("Nonfeasible analyzed sweep", pendulum_tuning_sweep_mode_directory(n_links, "nonfeasible") / "control_interval_sweep_summary.csv"),
    ):
        best = _load_and_score(csv_path)
        if best is not None:
            print(f"Using winner from {label}: {csv_path.name}")
            break

    if best is None:
        print(f"Skipping defaults update for {n_links} links: no viable winner found in any dual-mode sweep CSV.")
        print(f"Keeping current profile — run `make sweep{n_links}` first.")
        return

    new_horizon = int(best["horizon"])
    new_t_step = float(best["control_interval_s"])

    profiles = _read_profiles()
    current_profile = _ensure_profile_entry(profiles, n_links)
    if current_profile.get("n_horizon") == new_horizon and current_profile.get("t_step") == new_t_step:
        print(f"No changes needed: {n_links}-link defaults already match the sweep winner.")
    else:
        current_profile["n_horizon"] = new_horizon
        current_profile["t_step"] = float(round(new_t_step, 5))

        _write_profiles(profiles)

        print(
            f"Updated {n_links}-link defaults in profiles.json: n_horizon={new_horizon}, "
            f"t_step={new_t_step:.4f} s ({new_t_step * 1000:.0f} ms)"
        )

    print(f"Regenerating runtime assets for {n_links} links...")
    prepare_runtime_assets(n_links)


def update_defaults_from_cmaes(n_links: int, result_directory: Optional[Path] = None) -> None:
    """Update configs/profiles.json from the final saved CMA-ES tuning result."""
    result_dir = result_directory if result_directory is not None else get_cmaes_output_directory(n_links)
    result_path = result_dir / "best_result.json"
    if not result_path.exists():
        raise FileNotFoundError(
            f"No CMA-ES result found at {result_path}. Run `make cmaes{n_links}` first."
        )

    with open(result_path, "r", encoding="utf-8") as f:
        payload = json.load(f)

    best_trial = payload.get("best_trial")
    final_results = payload.get("final_results", {})
    if not isinstance(best_trial, dict) or not isinstance(final_results, dict):
        raise RuntimeError(f"Malformed CMA-ES result payload at {result_path}.")

    chosen_final = None
    for key in ("feasible", "nonfeasible"):
        candidate = final_results.get(key)
        if isinstance(candidate, dict) and isinstance(candidate.get("recommended_row"), dict):
            chosen_final = candidate["recommended_row"]
            break
    if chosen_final is None:
        raise RuntimeError(f"No final feasible/nonfeasible winner found in {result_path}.")

    n_horizon = chosen_final.get("horizon")
    t_step = chosen_final.get("control_interval_s")
    weight_overrides = best_trial.get("weight_overrides")

    if not isinstance(weight_overrides, dict):
        raise RuntimeError(f"Missing weight_overrides in {result_path}.")
    coerced_horizon = _coerce_int(n_horizon)
    if coerced_horizon is None:
        raise RuntimeError(f"Missing integer final horizon in {result_path}.")
    if not _is_finite_number(t_step):
        raise RuntimeError(f"Missing finite final control_interval_s in {result_path}.")

    profiles = _read_profiles()
    current_profile = _ensure_profile_entry(profiles, n_links)

    changed = False

    if current_profile.get("n_horizon") != coerced_horizon:
        current_profile["n_horizon"] = coerced_horizon
        changed = True

    rounded_t_step = float(round(float(t_step), 5))
    if current_profile.get("t_step") != rounded_t_step:
        current_profile["t_step"] = rounded_t_step
        changed = True

    updated_weight_names = []
    for name in TUNABLE_WEIGHT_NAMES:
        value = weight_overrides.get(name)
        if not _is_finite_number(value):
            raise RuntimeError(f"Non-finite tuned weight '{name}' in {result_path}.")
        rounded_value = float(value)
        if current_profile.get(name) != rounded_value:
            current_profile[name] = rounded_value
            changed = True
        updated_weight_names.append(name)

    if changed:
        _write_profiles(profiles)
        print(
            f"Updated {n_links}-link defaults from CMA-ES in profiles.json: "
            f"n_horizon={coerced_horizon}, t_step={rounded_t_step:.4f} s, "
            f"weights={', '.join(updated_weight_names)}"
        )
    else:
        print(f"No changes needed: {n_links}-link defaults already match the CMA-ES best result.")

    print(f"Regenerating runtime assets for {n_links} links...")
    prepare_runtime_assets(n_links)


def restore_solver_defaults(n_links: int) -> None:
    """Reset solver/integrator-related profile overrides to the current code defaults."""
    solver_profile = _solver_profile(n_links, apply_overrides=False)
    parameter_profile = _get_profile_overrides(n_links, apply_overrides=False)
    num_stages, num_steps = _default_integrator_settings(n_links)

    expected: dict[str, Any] = {
        key: solver_profile[key]
        for key in SOLVER_OVERRIDE_KEYS
        if key in solver_profile
    }
    expected.update(
        {
            key: parameter_profile[key]
            for key in WEIGHT_OVERRIDE_KEYS
            if key in parameter_profile
        }
    )
    expected.update(HISTORICAL_RESTORE_WEIGHT_DEFAULTS.get(n_links, {}))
    expected["sim_method_num_stages"] = int(num_stages)
    expected["sim_method_num_steps"] = int(num_steps)

    profiles = _read_profiles()
    current_profile = _ensure_profile_entry(profiles, n_links)

    changed = False
    restored_keys: list[str] = []
    removed_keys: list[str] = []

    restore_keys = SOLVER_OVERRIDE_KEYS + WEIGHT_OVERRIDE_KEYS
    for key in restore_keys:
        if key in expected:
            value = expected[key]
            if current_profile.get(key) != value:
                current_profile[key] = value
                changed = True
            restored_keys.append(key)
        elif key in current_profile:
            del current_profile[key]
            changed = True
            removed_keys.append(key)

    if changed:
        _write_profiles(profiles)
        print(
            f"Restored {n_links}-link solver/weight defaults in profiles.json: "
            f"{', '.join(restored_keys)}"
        )
        if removed_keys:
            print(f"Removed stale solver/weight overrides: {', '.join(removed_keys)}")
    else:
        print(
            f"No changes needed: {n_links}-link solver/weight defaults already match the current code defaults."
        )

    print(f"Regenerating runtime assets for {n_links} links...")
    prepare_runtime_assets(n_links)
