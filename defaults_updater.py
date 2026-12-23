"""Defaults patching utilities for sweep winners and CMA-ES tuning results."""
from __future__ import annotations

import copy
import json
import math
from pathlib import Path
from typing import Any, Mapping, Optional

from io_csv import load_sweep_summary_csv
from scoring import compute_control_interval_score, get_top_rows
from simulation import build_runtime_parameters, execute_closed_loop, prepare_runtime_assets
from sweep import (
    SWEEP_SOLVER_CACHE_ROOT,
    _build_result_summary_row,
    _make_failed_row,
    _replace_directory_artifacts,
    get_control_interval_sweep_output_directory,
    get_full_pipeline_showdown_directory,
    get_full_pipeline_sweep_pass_directory,
    get_mode_sweep_output_directory,
    get_mode_sweep_summary_csv_path,
    run_profile_all_modes,
)
from template_model import _default_integrator_settings, _get_profile_overrides
from template_mpc import _solver_profile
from tuning_cmaes import TUNABLE_WEIGHT_NAMES, get_cmaes_output_directory
from utils import mode_internal_name, mode_results_folder_name, pendulum_tuning_sweep_mode_directory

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
    "hpipm_mode",
    "integrator_type",
    "ocp_integrator_step_s",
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
    "terminal_lqr_scale",
    "soft_state_bounds",
    "cart_position_margin",
    "compensate_solve_time",
)
FULL_SWEEP_PASS1_WINNERS_FILENAME = "full_pipeline_pass1_winners.json"
SWEEP_PROFILE_SNAPSHOT_FILENAME = "profile_snapshot.json"
FULL_SWEEP_SHOWDOWN_LIMIT = 5


def _profiles_json_path() -> Path:
    return PROJECT_ROOT / "configs" / "profiles.json"


def _read_profiles() -> dict[str, dict[str, Any]]:
    profiles_json_path = _profiles_json_path()
    if not profiles_json_path.exists():
        return {}
    with open(profiles_json_path, encoding="utf-8") as f:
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


def _get_mode_sweep_csv_path(n_links: int, mode: str, sweep_root: Optional[Path] = None) -> Path:
    if sweep_root is not None:
        return get_mode_sweep_summary_csv_path(n_links, mode, sweep_root=sweep_root)
    return pendulum_tuning_sweep_mode_directory(n_links, mode) / "control_interval_sweep_summary.csv"


def _current_sweep_winners(n_links: int, sweep_root: Optional[Path] = None) -> dict[str, Optional[dict[str, Any]]]:
    winners: dict[str, Optional[dict[str, Any]]] = {
        "feasible": None,
        "nonfeasible": None,
    }
    for mode in ("feasible", "nonfeasible"):
        winners[mode] = _load_and_score(_get_mode_sweep_csv_path(n_links, mode, sweep_root=sweep_root))
    return winners


def _full_sweep_pass1_winners_path(n_links: int) -> Path:
    return get_control_interval_sweep_output_directory(n_links) / FULL_SWEEP_PASS1_WINNERS_FILENAME


def _sweep_profile_snapshot_path(output_directory: Path) -> Path:
    return output_directory / SWEEP_PROFILE_SNAPSHOT_FILENAME


def _format_winner_brief(row: Optional[Mapping[str, Any]]) -> str:
    if not isinstance(row, Mapping):
        return "none"
    try:
        horizon = int(float(row["horizon"]))
        control_interval_ms = float(row["control_interval_s"]) * 1000.0
        convergence_time_s = float(row["convergence_time_s"])
        return f"H={horizon}, dt={control_interval_ms:.0f}ms, conv={convergence_time_s:.3f}s"
    except (KeyError, TypeError, ValueError):
        return "present"


def _apply_sweep_winner(n_links: int, best: Mapping[str, Any], source_label: str) -> None:
    new_horizon = int(best["horizon"])
    new_t_step = float(best["control_interval_s"])

    profiles = _read_profiles()
    current_profile = _ensure_profile_entry(profiles, n_links)
    if current_profile.get("n_horizon") == new_horizon and current_profile.get("t_step") == new_t_step:
        print(f"No changes needed: {n_links}-link defaults already match the {source_label}.")
    else:
        current_profile["n_horizon"] = new_horizon
        current_profile["t_step"] = float(round(new_t_step, 5))

        _write_profiles(profiles)

        print(
            f"Updated {n_links}-link defaults in profiles.json from {source_label}: "
            f"n_horizon={new_horizon}, t_step={new_t_step:.4f} s ({new_t_step * 1000:.0f} ms)"
        )

    print(f"Regenerating runtime assets for {n_links} links...")
    prepare_runtime_assets(n_links)


def snapshot_current_profile(
    n_links: int,
    output_directory: Path,
    *,
    sweep_args: Optional[Mapping[str, Any]] = None,
    pass_label: str = "",
) -> Path:
    """Persist the full link-specific profile used for a sweep/full pass."""
    output_directory.mkdir(parents=True, exist_ok=True)
    profiles = _read_profiles()
    profile_entry = copy.deepcopy(_ensure_profile_entry(profiles, n_links))
    payload = {
        "n_links": n_links,
        "pass_label": pass_label,
        "profile": profile_entry,
        "sweep_args": dict(sweep_args or {}),
    }
    snapshot_path = _sweep_profile_snapshot_path(output_directory)
    with snapshot_path.open("w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
        f.write("\n")
    print(f"Saved profile snapshot for {n_links} links to {snapshot_path}")
    return snapshot_path


def _read_profile_snapshot(snapshot_path: Path) -> dict[str, Any]:
    with snapshot_path.open("r", encoding="utf-8") as f:
        payload = json.load(f)
    if not isinstance(payload, dict) or not isinstance(payload.get("profile"), dict):
        raise RuntimeError(f"Malformed profile snapshot at {snapshot_path}.")
    return payload


def _restore_profile_snapshot(
    n_links: int,
    snapshot_path: Path,
    *,
    horizon: Optional[int] = None,
    t_step: Optional[float] = None,
    regenerate_runtime: bool = False,
    source_label: str = "snapshot",
) -> None:
    payload = _read_profile_snapshot(snapshot_path)
    profile = copy.deepcopy(payload["profile"])
    if horizon is not None:
        profile["n_horizon"] = int(horizon)
    if t_step is not None:
        profile["t_step"] = float(round(float(t_step), 5))

    profiles = _read_profiles()
    profiles[str(n_links)] = profile
    _write_profiles(profiles)
    print(f"Restored {n_links}-link profile from {source_label}: {snapshot_path.name}")

    if regenerate_runtime:
        print(f"Regenerating runtime assets for {n_links} links...")
        prepare_runtime_assets(n_links)


def _load_ranked_top_rows(csv_path: Path, limit: int = FULL_SWEEP_SHOWDOWN_LIMIT) -> list[dict[str, Any]]:
    if not csv_path.exists():
        return []
    rows = load_sweep_summary_csv(csv_path)
    if not rows:
        return []
    compute_control_interval_score(rows)
    return [copy.deepcopy(row) for row in get_top_rows(rows, limit=limit)]


def _run_showdown_candidates(
    n_links: int,
    *,
    mode: str,
    pass_label: str,
    sweep_root: Path,
    snapshot_path: Path,
    candidates: list[dict[str, Any]],
) -> dict[str, Any]:
    """Rerun a pass/mode candidate set under its saved profile snapshot."""
    showdown_root = get_full_pipeline_showdown_directory(n_links) / f"{pass_label}_{mode_results_folder_name(mode)}"
    showdown_root.mkdir(parents=True, exist_ok=True)

    _restore_profile_snapshot(
        n_links,
        snapshot_path,
        regenerate_runtime=False,
        source_label=f"{pass_label} {mode} showdown",
    )

    rerun_rows: list[dict[str, Any]] = []
    for index, candidate in enumerate(candidates, start=1):
        control_interval_s = float(candidate["control_interval_s"])
        control_interval_ms = int(round(control_interval_s * 1000.0))
        horizon = int(float(candidate["horizon"]))
        job_dir = showdown_root / f"{index:02d}_{control_interval_ms:03d}ms_h{horizon:03d}"
        job_dir.mkdir(parents=True, exist_ok=True)
        try:
            params = build_runtime_parameters(
                n_links,
                horizon_override=horizon,
                control_interval_override_s=control_interval_s,
            )
            result = execute_closed_loop(
                params=params,
                output_directory=job_dir,
                save_visuals=False,
                save_animation=False,
                print_steps=False,
                print_summary=False,
                quiet=True,
                summary_only=True,
                save_csv=False,
                collect_aux=False,
                solver_cache_root=SWEEP_SOLVER_CACHE_ROOT,
                runtime_metadata_directory=job_dir / "c_generated_code_showdown",
                force_deadline=(mode == "feasible"),
                native_output_already_suppressed=False,
            )
            rerun_row = _build_result_summary_row(
                control_interval_ms=control_interval_ms,
                horizon=horizon,
                params=params,
                result=result,
                mode=mode_internal_name(mode),
                csv_path="",
            )
        except Exception as exc:
            rerun_row = _make_failed_row(
                control_interval_ms,
                horizon,
                control_interval_s * horizon,
                f"{type(exc).__name__}: {exc}",
                mode=mode_internal_name(mode),
            )

        rerun_row["showdown_pass"] = pass_label
        rerun_row["showdown_mode"] = mode
        rerun_row["snapshot_path"] = str(snapshot_path)
        rerun_row["candidate_rank_source"] = int(candidate.get("rank", index) or index)
        rerun_rows.append(rerun_row)

    scoring = compute_control_interval_score(rerun_rows)
    recommended = scoring.get("recommended_row")
    if isinstance(recommended, dict):
        recommended = copy.deepcopy(recommended)
        recommended["showdown_pass"] = pass_label
        recommended["showdown_mode"] = mode
        recommended["snapshot_path"] = str(snapshot_path)
        scoring["recommended_row"] = recommended
        print(
            f"Showdown winner for {pass_label} {mode}: "
            f"H={int(recommended['horizon'])}, dt={float(recommended['control_interval_s']) * 1000.0:.0f}ms, "
            f"score={float(recommended['score']):.4f}"
        )
    else:
        print(f"No viable showdown winner for {pass_label} {mode}.")
    scoring["rows"] = rerun_rows
    return scoring


def _select_showdown_winner(showdown_results: list[dict[str, Any]], mode: str) -> Optional[dict[str, Any]]:
    candidates: list[dict[str, Any]] = []
    for result in showdown_results:
        recommended = result.get("recommended_row")
        if isinstance(recommended, dict):
            candidates.append(copy.deepcopy(recommended))
    if not candidates:
        return None
    comparison = compute_control_interval_score(candidates)
    recommended = comparison.get("recommended_row")
    if isinstance(recommended, dict):
        recommended = copy.deepcopy(recommended)
        recommended["showdown_mode"] = mode
        return recommended
    return None


def _render_showdown_winner(
    n_links: int,
    winner: Mapping[str, Any],
    *,
    label: str,
    print_steps: bool,
) -> Path:
    snapshot_path = Path(str(winner["snapshot_path"]))
    horizon = int(float(winner["horizon"]))
    t_step = float(winner["control_interval_s"])
    mode = str(winner.get("showdown_mode", "feasible"))
    output_directory = get_full_pipeline_showdown_directory(n_links) / label
    output_directory.mkdir(parents=True, exist_ok=True)

    _restore_profile_snapshot(
        n_links,
        snapshot_path,
        regenerate_runtime=False,
        source_label=f"{label} render",
    )
    params = build_runtime_parameters(
        n_links,
        horizon_override=horizon,
        control_interval_override_s=t_step,
    )
    execute_closed_loop(
        params=params,
        output_directory=output_directory,
        save_visuals=True,
        save_animation=True,
        print_steps=print_steps,
        print_summary=True,
        force_deadline=(mode == "feasible"),
    )
    return output_directory


def _publish_canonical_sweep_mode(
    n_links: int,
    mode: str,
    *,
    pass_label: str,
) -> None:
    source_root = get_full_pipeline_sweep_pass_directory(n_links, pass_label)
    source_dir = get_mode_sweep_output_directory(n_links, mode, sweep_root=source_root)
    destination_dir = get_mode_sweep_output_directory(n_links, mode)
    if not source_dir.exists():
        return
    copied = _replace_directory_artifacts(source_dir, destination_dir)
    print(f"Published canonical {mode} sweep from {pass_label}: {copied} artifact(s)")


def _choose_best_winner_with_feasible_priority(
    candidate_groups: Mapping[str, list[dict[str, Any]]],
) -> tuple[Optional[dict[str, Any]], Optional[str]]:
    for mode in ("feasible", "nonfeasible"):
        candidates = [copy.deepcopy(candidate) for candidate in candidate_groups.get(mode, []) if candidate is not None]
        if not candidates:
            continue
        comparison = compute_control_interval_score(candidates)
        recommended = comparison.get("recommended_row")
        if isinstance(recommended, dict):
            return recommended, mode
    return None, None


def snapshot_current_sweep_winners(n_links: int) -> None:
    """Persist the current pass-1 sweep winners so full-* can compare against pass 2."""
    winners = _current_sweep_winners(n_links)
    snapshot_path = _full_sweep_pass1_winners_path(n_links)
    snapshot_path.parent.mkdir(parents=True, exist_ok=True)
    with snapshot_path.open("w", encoding="utf-8") as f:
        json.dump(winners, f, indent=2)
        f.write("\n")

    print(
        f"Saved pass-1 sweep winners for {n_links} links to {snapshot_path.name}: "
        f"feasible={_format_winner_brief(winners['feasible'])}, "
        f"nonfeasible={_format_winner_brief(winners['nonfeasible'])}"
    )


def update_defaults_from_sweep(n_links: int, sweep_root: Optional[Path] = None) -> None:
    """Update configs/profiles.json from the canonical dual-mode sweep winners."""
    best = None
    source_label = ""
    for label, csv_path in (
        ("feasible analyzed sweep", _get_mode_sweep_csv_path(n_links, "feasible", sweep_root=sweep_root)),
        ("nonfeasible analyzed sweep", _get_mode_sweep_csv_path(n_links, "nonfeasible", sweep_root=sweep_root)),
    ):
        best = _load_and_score(csv_path)
        if best is not None:
            print(f"Using winner from {label}: {csv_path.name}")
            source_label = label
            break

    if best is None:
        print(f"Skipping defaults update for {n_links} links: no viable winner found in any dual-mode sweep CSV.")
        print(f"Keeping current profile — run `make sweep{n_links}` first.")
        return

    _apply_sweep_winner(n_links, best, source_label or "sweep winner")


def update_defaults_from_best_full_sweep(n_links: int) -> None:
    """Update defaults from the better of pass-1 vs pass-2 sweep winners.

    Comparison is feasible-first across passes:
      1. Compare pass-1 feasible vs pass-2 feasible if either exists.
      2. Only if neither pass has a feasible winner, compare nonfeasible winners.
    """
    snapshot_path = _full_sweep_pass1_winners_path(n_links)
    if not snapshot_path.exists():
        print(
            f"No saved pass-1 sweep snapshot found for {n_links} links. "
            "Falling back to the current sweep winners only."
        )
        update_defaults_from_sweep(n_links)
        return

    with snapshot_path.open("r", encoding="utf-8") as f:
        payload = json.load(f)

    pass1_winners = {
        "feasible": payload.get("feasible") if isinstance(payload, dict) else None,
        "nonfeasible": payload.get("nonfeasible") if isinstance(payload, dict) else None,
    }
    pass2_winners = _current_sweep_winners(n_links)

    candidate_groups: dict[str, list[dict[str, Any]]] = {
        "feasible": [],
        "nonfeasible": [],
    }
    for pass_label, winners in (("pass1", pass1_winners), ("pass2", pass2_winners)):
        for mode in ("feasible", "nonfeasible"):
            row = winners.get(mode)
            if isinstance(row, dict):
                candidate = copy.deepcopy(row)
                candidate["full_pipeline_pass"] = pass_label
                candidate["full_pipeline_candidate_mode"] = mode
                candidate_groups[mode].append(candidate)

    best, prioritized_mode = _choose_best_winner_with_feasible_priority(candidate_groups)
    if best is None:
        print(
            f"Skipping full-pipeline defaults update for {n_links} links: "
            "neither pass produced a viable winner."
        )
        return

    chosen_pass = str(best.get("full_pipeline_pass", "pass2"))
    chosen_mode = str(best.get("full_pipeline_candidate_mode", prioritized_mode or "feasible"))
    print(
        f"Selected best full-pipeline sweep winner using feasible-first priority: "
        f"{chosen_pass} {chosen_mode} ({_format_winner_brief(best)})"
    )
    _apply_sweep_winner(n_links, best, f"{chosen_pass} {chosen_mode} sweep winner")

    try:
        snapshot_path.unlink()
    except OSError:
        pass


def finalize_full_pipeline_showdown(n_links: int, *, print_steps: bool = True) -> None:
    """Finalize full-* by comparing pre/post sweep top candidates with pass-aware reruns."""
    pre_root = get_full_pipeline_sweep_pass_directory(n_links, "pre")
    post_root = get_full_pipeline_sweep_pass_directory(n_links, "post")
    pre_snapshot = _sweep_profile_snapshot_path(pre_root)
    post_snapshot = _sweep_profile_snapshot_path(post_root)

    missing = [path for path in (pre_snapshot, post_snapshot) if not path.exists()]
    if missing:
        raise FileNotFoundError(
            "Missing full-pipeline sweep profile snapshots: "
            + ", ".join(str(path) for path in missing)
        )

    mode_showdown_winners: dict[str, Optional[dict[str, Any]]] = {
        "feasible": None,
        "nonfeasible": None,
    }
    for mode in ("feasible", "nonfeasible"):
        showdown_results: list[dict[str, Any]] = []
        for pass_label, sweep_root, snapshot_path in (
            ("pre", pre_root, pre_snapshot),
            ("post", post_root, post_snapshot),
        ):
            csv_path = get_mode_sweep_summary_csv_path(n_links, mode, sweep_root=sweep_root)
            top_rows = _load_ranked_top_rows(csv_path, limit=FULL_SWEEP_SHOWDOWN_LIMIT)
            print(
                f"Loaded {len(top_rows)} {mode} showdown candidate(s) from "
                f"{pass_label} sweep."
            )
            if not top_rows:
                continue
            showdown_results.append(
                _run_showdown_candidates(
                    n_links,
                    mode=mode,
                    pass_label=pass_label,
                    sweep_root=sweep_root,
                    snapshot_path=snapshot_path,
                    candidates=top_rows,
                )
            )

        winner = _select_showdown_winner(showdown_results, mode)
        mode_showdown_winners[mode] = winner
        if isinstance(winner, dict):
            print(
                f"Best {mode} showdown winner: "
                f"{winner['showdown_pass']} pass, H={int(winner['horizon'])}, "
                f"dt={float(winner['control_interval_s']) * 1000.0:.0f}ms, "
                f"score={float(winner['score']):.4f}"
            )
            _publish_canonical_sweep_mode(
                n_links,
                mode,
                pass_label=str(winner["showdown_pass"]),
            )

    best_feasible = mode_showdown_winners["feasible"]
    best_nonfeasible = mode_showdown_winners["nonfeasible"]

    if isinstance(best_feasible, dict):
        _render_showdown_winner(n_links, best_feasible, label="FeasibleWinner", print_steps=print_steps)
    if isinstance(best_nonfeasible, dict):
        _render_showdown_winner(n_links, best_nonfeasible, label="NonfeasibleWinner", print_steps=print_steps)

    final_winner = best_feasible if isinstance(best_feasible, dict) else best_nonfeasible
    if not isinstance(final_winner, dict):
        raise RuntimeError(f"No viable showdown winner found for {n_links} links.")

    _restore_profile_snapshot(
        n_links,
        Path(str(final_winner["snapshot_path"])),
        horizon=int(float(final_winner["horizon"])),
        t_step=float(final_winner["control_interval_s"]),
        regenerate_runtime=True,
        source_label=f"{final_winner['showdown_pass']} {final_winner.get('showdown_mode', 'feasible')} final winner",
    )

    print(
        "Publishing canonical Results/ from final showdown winner: "
        f"{final_winner['showdown_pass']} {final_winner.get('showdown_mode', 'feasible')}"
    )
    run_profile_all_modes(n_links, print_steps=print_steps)


def update_defaults_from_cmaes(n_links: int, result_directory: Optional[Path] = None) -> None:
    """Update configs/profiles.json from the final saved CMA-ES tuning result."""
    result_dir = result_directory if result_directory is not None else get_cmaes_output_directory(n_links)
    result_path = result_dir / "best_result.json"
    if not result_path.exists():
        raise FileNotFoundError(
            f"No CMA-ES result found at {result_path}. Run `make cmaes{n_links}` first."
        )

    with open(result_path, encoding="utf-8") as f:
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
            f"No changes needed: {n_links}-link solver/weight defaults already match the restore defaults."
        )

    print(f"Regenerating runtime assets for {n_links} links...")
    prepare_runtime_assets(n_links)
