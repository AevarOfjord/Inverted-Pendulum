"""CMA-ES-based MPC weight tuning on top of a frozen sweep timing winner."""
from __future__ import annotations

import concurrent.futures
import csv
import json
import math
import os
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from params_schema import SimulationParams
from simulation import build_runtime_parameters
from simulation import execute_closed_loop
from sweep import (
    _build_result_summary_row,
    _format_conv,
    _select_serial_revalidation_candidates,
    format_control_interval_directory_name,
    get_best_sweep_parameters,
    get_mode_sweep_summary_csv_path,
)
from io_csv import load_sweep_summary_csv, save_sweep_summary_csv
from scoring import compute_control_interval_score
from utils import (
    mode_internal_name,
    mode_results_folder_name,
    mode_csv_suffix,
    pendulum_results_directory,
    pendulum_results_mode_directory,
    pendulum_tuning_cmaes_directory,
    pendulum_tuning_cmaes_mode_directory,
)
from visualization.reports import save_control_interval_sweep_summary_markdown
from visualization.sweep_plots import (
    plot_control_interval_sweep_landscape,
    plot_control_interval_sweep_tradeoffs,
    plot_top3_metrics_vs_horizon,
    plot_top3_summary,
    save_comparison_gif,
    save_top_control_interval_gif,
)

PROJECT_ROOT = Path(__file__).resolve().parent

OBJECTIVE_VERSION = "cmaes_fast_feasible_balance_v2"
DEFAULT_CMAES_SEED = 7
DEFAULT_CMAES_GENERATIONS = 12
DEFAULT_CMAES_POPSIZE = 12
DEFAULT_CMAES_SIGMA = 0.35

TUNABLE_WEIGHT_SPECS: Dict[str, Tuple[float, float]] = {
    # Stage weights
    "input_regularization":        (1.0e-5, 1.0),
    "w_energy_stage":              (1.0, 100.0),
    "w_upright_stage":             (0.1, 20.0),
    "w_angular_velocity_stage":    (1.0e-3, 5.0),
    "w_cart_position_stage":       (1.0e-3, 10.0),
    "w_cart_velocity_stage":       (1.0e-3, 5.0),
    # Terminal weights
    "w_energy_terminal":           (1.0, 200.0),
    "w_upright_terminal":          (5.0, 500.0),
    "w_angular_velocity_terminal": (0.1, 30.0),
    "w_cart_position_terminal":    (0.5, 100.0),
    "w_cart_velocity_terminal":    (0.1, 30.0),
}
TUNABLE_WEIGHT_NAMES: Tuple[str, ...] = tuple(TUNABLE_WEIGHT_SPECS.keys())

_VARIANT_PRIMARY_MAG = 0.02
_VARIANT_SECONDARY_MAG = 0.035
_FAILURE_PENALTY = 500.0
_NONFINITE_PENALTY = 500.0
_TRACK_LIMIT_PENALTY = 250.0
_INCOMPLETE_HOLD_PENALTY = 250.0
_DEADLINE_MISS_PENALTY = 150.0
_DEADLINE_RATIO_PENALTY = 100.0


@contextmanager
def _suppress_repeated_casadi_version_warning():
    """Temporarily silence the repeated acados CasADi support warning during batch tuning."""
    def _noop():
        return None

    patched: List[Tuple[Any, str, Any]] = []
    module_names = (
        "acados_template.utils",
        "acados_template.acados_ocp",
        "acados_template.acados_sim_solver",
        "acados.interfaces.acados_template.acados_template.utils",
        "acados.interfaces.acados_template.acados_template.acados_ocp",
        "acados.interfaces.acados_template.acados_template.acados_sim_solver",
    )
    for module_name in module_names:
        try:
            module = __import__(module_name, fromlist=["check_casadi_version"])
        except Exception:
            continue
        if hasattr(module, "check_casadi_version"):
            patched.append((module, "check_casadi_version", getattr(module, "check_casadi_version")))
            setattr(module, "check_casadi_version", _noop)

    try:
        yield
    finally:
        for module, attr_name, original in patched:
            setattr(module, attr_name, original)


def _get_cma_module():
    try:
        import cma  # type: ignore[import-not-found]
    except ImportError as exc:  # pragma: no cover - exercised in runtime only
        raise RuntimeError(
            "The 'cma' package is required for --tune-cmaes. Install dependencies "
            "from requirements.txt before running the tuner."
        ) from exc
    return cma


def get_cmaes_output_directory(n_links: int) -> Path:
    """Return the report directory for a CMA-ES study."""
    return pendulum_tuning_cmaes_directory(n_links)


def _default_requested_mode(n_links: int) -> str:
    return "deadline_enforced"


def _resolve_requested_mode(n_links: int, mode: str) -> str:
    normalized = str(mode or "auto").strip().lower()
    if normalized == "auto":
        return _default_requested_mode(n_links)
    if normalized not in {"deadline_enforced", "unbounded"}:
        raise ValueError(
            f"Unsupported CMA-ES sweep mode '{mode}'. Expected auto/deadline_enforced/unbounded."
        )
    return normalized


def _load_sweep_winner_for_cmaes(n_links: int, mode: str) -> Tuple[SimulationParams, Dict[str, Any], str]:
    """Resolve the sweep winner used by CMA-ES.

    For 4+ links in ``auto`` mode, prefer the deadline-enforced winner and
    fall back to the unbounded winner only when no feasible winner exists.
    Explicit mode requests remain strict and do not cross over.
    """
    normalized = str(mode or "auto").strip().lower()
    requested_mode = _resolve_requested_mode(n_links, mode)

    if normalized == "auto":
        try:
            params, winner_row = get_best_sweep_parameters(
                n_links,
                mode="deadline_enforced",
                strict=True,
            )
            return params, winner_row, requested_mode
        except (FileNotFoundError, RuntimeError):
            params, winner_row = get_best_sweep_parameters(
                n_links,
                mode="unbounded",
                strict=True,
            )
            return params, winner_row, "unbounded"

    params, winner_row = get_best_sweep_parameters(
        n_links,
        mode=requested_mode,
        strict=True,
    )
    return params, winner_row, requested_mode


def _json_ready(value: Any) -> Any:
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, (np.floating,)):
        return float(value)
    if isinstance(value, (np.integer,)):
        return int(value)
    if isinstance(value, Path):
        return str(value)
    if isinstance(value, dict):
        return {str(key): _json_ready(val) for key, val in value.items()}
    if isinstance(value, (list, tuple)):
        return [_json_ready(item) for item in value]
    return value


def _write_json(path: Path, payload: Mapping[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(_json_ready(dict(payload)), indent=2, sort_keys=True), encoding="utf-8")


def _write_trial_history_csv(path: Path, rows: Sequence[Mapping[str, Any]]) -> None:
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    fieldnames: List[str] = []
    seen = set()
    for row in rows:
        for key in row.keys():
            if key not in seen:
                seen.add(key)
                fieldnames.append(key)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({key: _json_ready(row.get(key, "")) for key in fieldnames})


def _clip_weight(name: str, value: float) -> float:
    lower, upper = TUNABLE_WEIGHT_SPECS[name]
    return float(np.clip(value, lower, upper))


def encode_weight_vector(params: SimulationParams) -> np.ndarray:
    """Encode the tunable weights into CMA-ES log space."""
    return np.asarray(
        [math.log10(_clip_weight(name, float(getattr(params, name)))) for name in TUNABLE_WEIGHT_NAMES],
        dtype=float,
    )


def decode_weight_vector(vector: Sequence[float]) -> Dict[str, float]:
    """Decode a CMA-ES log-space vector back into bounded weight overrides."""
    return {
        name: _clip_weight(name, float(10.0 ** encoded))
        for name, encoded in zip(TUNABLE_WEIGHT_NAMES, vector)
    }


def generate_initial_theta_variants(params: SimulationParams) -> List[np.ndarray]:
    """Return five deterministic initial-angle variants around the default initial condition."""
    base = np.asarray(params.initial_theta, dtype=float)
    n_links = base.size
    if n_links == 0:
        return [base.copy()]

    descending = np.linspace(1.0, 0.6, n_links, dtype=float)
    alternating = np.where(np.arange(n_links) % 2 == 0, 1.0, -1.0)
    secondary = np.linspace(0.6, 1.0, n_links, dtype=float) * alternating[::-1]

    offsets = (
        np.zeros(n_links, dtype=float),
        _VARIANT_PRIMARY_MAG * descending,
        -_VARIANT_PRIMARY_MAG * descending,
        _VARIANT_SECONDARY_MAG * secondary,
        -_VARIANT_SECONDARY_MAG * secondary,
    )
    return [base + offset for offset in offsets]


def _variant_label(index: int) -> str:
    return f"variant_{index + 1}"


def load_frozen_timing_configuration(
    n_links: int,
    mode: str = "auto",
    timing_source: str = "sweep_winner",
) -> Dict[str, Any]:
    """Resolve the sweep winner used to freeze t_step and n_horizon for a tuning run."""
    normalized_source = str(timing_source or "sweep_winner").strip().lower()
    if normalized_source not in {"sweep_winner", "current_defaults"}:
        raise ValueError(
            f"Unsupported CMA-ES timing source '{timing_source}'. Expected sweep_winner/current_defaults."
        )
    if normalized_source == "current_defaults":
        params = build_runtime_parameters(n_links)
        return {
            "requested_mode": "current_defaults",
            "winner_mode": "current_defaults",
            "force_deadline": False,
            "params": params,
            "winner_row": {
                "control_interval_ms": int(round(params.t_step * 1000.0)),
                "control_interval_s": float(params.t_step),
                "horizon": int(params.n_horizon),
                "mode": "current_defaults",
            },
            "timing_source": normalized_source,
        }

    params, winner_row, requested_mode = _load_sweep_winner_for_cmaes(n_links, mode)
    winner_mode = str(winner_row.get("mode") or requested_mode)
    return {
        "requested_mode": requested_mode,
        "winner_mode": winner_mode,
        "force_deadline": winner_mode == "deadline_enforced",
        "params": params,
        "winner_row": winner_row,
        "timing_source": normalized_source,
    }


def _load_mode_sweep_rows(n_links: int, mode: str) -> List[Dict[str, Any]]:
    csv_path = get_mode_sweep_summary_csv_path(n_links, mode)
    if not csv_path.exists():
        return []
    return load_sweep_summary_csv(csv_path)


def _force_deadline_for_mode(mode: str) -> bool:
    return mode_csv_suffix(mode) == "feasible"


def _rerun_original_top_ten_with_tuned_weights(
    n_links: int,
    mode: str,
    weight_overrides: Mapping[str, float],
    *,
    verbose: bool = True,
    render_artifacts: bool = True,
) -> Dict[str, Any]:
    """Rerun the original sweep top-10 candidates for a mode using tuned weights."""
    mode_suffix = mode_csv_suffix(mode)
    mode_label = mode_internal_name(mode)
    force_deadline = _force_deadline_for_mode(mode)
    source_rows = _load_mode_sweep_rows(n_links, mode)
    if not source_rows:
        return {
            "rows": [],
            "recommended_row": None,
            "scoring_mode": "no_data",
            "mode_label": mode_label,
            "source_candidate_count": 0,
            "artifact_dir": str(pendulum_tuning_cmaes_mode_directory(n_links, mode)),
        }

    selected = _select_serial_revalidation_candidates(source_rows, force_deadline, limit=10)
    mode_output_dir = pendulum_tuning_cmaes_mode_directory(n_links, mode)
    mode_output_dir.mkdir(parents=True, exist_ok=True)
    rerun_rows: List[Dict[str, Any]] = []

    if verbose:
        print(f"\nPost-CMA-ES rerun: {mode_results_folder_name(mode)} top {len(selected)}")

    with _suppress_repeated_casadi_version_warning():
        for index, row in enumerate(selected, start=1):
            ci_ms = int(row["control_interval_ms"])
            horizon = int(row["horizon"])
            job_dir = mode_output_dir / format_control_interval_directory_name(ci_ms, horizon)
            job_dir.mkdir(parents=True, exist_ok=True)
            params = build_runtime_parameters(
                n_links,
                horizon_override=horizon,
                control_interval_override_s=float(row["control_interval_s"]),
                parameter_overrides={name: float(weight_overrides[name]) for name in TUNABLE_WEIGHT_NAMES},
            )
            try:
                result = execute_closed_loop(
                    params=params,
                    output_directory=job_dir,
                    save_visuals=False,
                    save_animation=False,
                    print_steps=False,
                    print_summary=False,
                    quiet=True,
                    summary_only=True,
                    save_csv=True,
                    collect_aux=False,
                    force_deadline=force_deadline,
                )
                rerun_row = _build_result_summary_row(
                    control_interval_ms=ci_ms,
                    horizon=horizon,
                    params=params,
                    result=result,
                    mode=mode_label,
                    csv_path=str(result["csv_path"]) if result["csv_path"] is not None else "",
                )
                rerun_rows.append(rerun_row)
                if verbose:
                    status = "OK" if rerun_row["status"] == "success" else "ABRT" if rerun_row["status"] == "aborted" else "FAIL"
                    result_primary = _format_conv(rerun_row)
                    print(
                        f"  [{index:2d}/{len(selected)}] {status:4s}  ci={ci_ms:3d}ms  h={horizon:2d}  {result_primary}"
                    )
            except Exception as exc:
                if verbose:
                    print(f"  [{index:2d}/{len(selected)}] FAIL  ci={ci_ms:3d}ms  h={horizon:2d}  {exc}")

    if not rerun_rows:
        return {
            "rows": [],
            "recommended_row": None,
            "scoring_mode": "no_scoreable_rows",
            "mode_label": mode_label,
            "source_candidate_count": len(selected),
            "artifact_dir": str(mode_output_dir),
        }

    scoring_metadata = compute_control_interval_score(rerun_rows)
    scoring_metadata["mode_label"] = mode_label
    scoring_metadata["source_candidate_count"] = len(selected)
    scoring_metadata["weight_overrides"] = {name: float(weight_overrides[name]) for name in TUNABLE_WEIGHT_NAMES}

    save_sweep_summary_csv(rerun_rows, mode_output_dir)
    if render_artifacts:
        save_control_interval_sweep_summary_markdown(rerun_rows, mode_output_dir, n_links, scoring_metadata)
        plot_top3_metrics_vs_horizon(rerun_rows, mode_output_dir, n_links, scoring_metadata)
        plot_top3_summary(rerun_rows, mode_output_dir, n_links, scoring_metadata)
        plot_control_interval_sweep_landscape(rerun_rows, mode_output_dir, n_links, scoring_metadata)
        plot_control_interval_sweep_tradeoffs(rerun_rows, mode_output_dir, n_links, scoring_metadata)
        save_top_control_interval_gif(rerun_rows, mode_output_dir, n_links, scoring_metadata)

    return {
        **scoring_metadata,
        "rows": rerun_rows,
        "artifact_dir": str(mode_output_dir),
    }


def _single_variant_objective(
    run_result: Mapping[str, Any],
    params: SimulationParams,
    *,
    force_deadline: bool,
) -> Tuple[float, Dict[str, Any]]:
    convergence = dict(run_result["convergence_metrics"])
    trajectory = dict(run_result["trajectory_metrics"])
    timing = dict(run_result["timing_metrics"])

    convergence_time_s = float(convergence["convergence_time_s"])
    max_cart_excursion_m = float(trajectory["max_cart_excursion_m"])
    final_hold_duration_s = float(convergence["final_hold_duration_s"])
    missed_deadlines = int(timing["missed_deadlines"])
    max_deadline_ratio = float(timing["max_deadline_ratio"])
    early_abort_reason = run_result.get("early_abort_reason")

    penalty = 0.0
    failure_reasons: List[str] = []

    finite_metrics = (
        np.isfinite(convergence_time_s)
        and np.isfinite(max_cart_excursion_m)
        and np.isfinite(final_hold_duration_s)
    )
    if not finite_metrics:
        penalty += _NONFINITE_PENALTY
        failure_reasons.append("nonfinite_metrics")

    converged = int(convergence["converged"]) == 1
    if not converged:
        penalty += _FAILURE_PENALTY
        failure_reasons.append("failed_run")

    track_limit_exceeded = max_cart_excursion_m > (params.cart_position_limit + 1.0e-9)
    if track_limit_exceeded:
        penalty += _TRACK_LIMIT_PENALTY
        failure_reasons.append("track_limit_exceeded")

    incomplete_hold = final_hold_duration_s + 1.0e-9 < params.balance_hold_time_s
    if incomplete_hold:
        penalty += _INCOMPLETE_HOLD_PENALTY
        failure_reasons.append("incomplete_hold")

    deadline_penalty = 0.0
    if force_deadline:
        if missed_deadlines > 0 or not bool(timing["real_time_safe"]):
            failure_reasons.append("deadline_missed")
        deadline_penalty += _DEADLINE_MISS_PENALTY * missed_deadlines
        if np.isfinite(max_deadline_ratio) and max_deadline_ratio > 1.0:
            deadline_penalty += _DEADLINE_RATIO_PENALTY * (max_deadline_ratio - 1.0)

    baseline_time = convergence_time_s if np.isfinite(convergence_time_s) else (params.max_swingup_time_s + params.balance_hold_time_s)
    normalized_time = baseline_time / max(params.max_swingup_time_s, 1.0)
    objective_score = float(normalized_time + penalty + deadline_penalty)
    feasible = (not failure_reasons) and np.isfinite(objective_score)

    return objective_score, {
        "objective_score": objective_score,
        "converged": int(converged),
        "convergence_time_s": convergence_time_s,
        "final_hold_duration_s": final_hold_duration_s,
        "max_cart_excursion_m": max_cart_excursion_m,
        "missed_deadlines": missed_deadlines,
        "max_deadline_ratio": max_deadline_ratio,
        "real_time_safe": int(bool(timing["real_time_safe"])),
        "track_limit_exceeded": int(track_limit_exceeded),
        "incomplete_hold": int(incomplete_hold),
        "finite_metrics": int(finite_metrics),
        "feasible": int(feasible),
        "early_abort_reason": early_abort_reason,
        "failure_reasons": ",".join(failure_reasons) if failure_reasons else "none",
    }


def evaluate_weight_candidate(
    base_params: SimulationParams,
    weight_overrides: Mapping[str, float],
    *,
    output_directory: Path,
    solver_cache_root: Optional[Path] = None,
    force_deadline: bool,
    initial_theta_variants: Optional[Sequence[np.ndarray]] = None,
) -> Dict[str, Any]:
    """Evaluate one candidate weight vector across five fixed initial-condition variants."""
    variants = list(initial_theta_variants or generate_initial_theta_variants(base_params))
    variant_results: List[Dict[str, Any]] = []
    aggregate_score = 0.0

    for index, theta_variant in enumerate(variants):
        variant_params = base_params.with_overrides(
            initial_theta=np.asarray(theta_variant, dtype=float),
            **{name: float(weight_overrides[name]) for name in TUNABLE_WEIGHT_NAMES},
        )
        run_result = execute_closed_loop(
            params=variant_params,
            output_directory=output_directory,
            summary_only=True,
            print_steps=False,
            print_summary=False,
            quiet=True,
            solver_cache_root=solver_cache_root,
            runtime_metadata_directory=output_directory / _variant_label(index),
            force_deadline=force_deadline,
        )
        objective_score, details = _single_variant_objective(
            run_result,
            variant_params,
            force_deadline=force_deadline,
        )
        aggregate_score += objective_score
        variant_results.append(
            {
                "label": _variant_label(index),
                "initial_theta": np.asarray(theta_variant, dtype=float).tolist(),
                **details,
            }
        )

    feasible_count = int(sum(int(item["feasible"]) for item in variant_results))
    convergence_times = [item["convergence_time_s"] for item in variant_results if np.isfinite(item["convergence_time_s"])]
    return {
        "objective_score": float(aggregate_score / len(variant_results)),
        "feasible_count": feasible_count,
        "variant_count": len(variant_results),
        "mean_convergence_time_s": float(np.mean(convergence_times)) if convergence_times else float("nan"),
        "max_convergence_time_s": float(np.max(convergence_times)) if convergence_times else float("nan"),
        "weight_overrides": {name: float(weight_overrides[name]) for name in TUNABLE_WEIGHT_NAMES},
        "variants": variant_results,
    }


def _evaluate_weight_candidate_task(
    *,
    base_params: SimulationParams,
    encoded_vector: Sequence[float],
    output_directory: Path,
    solver_cache_root: Optional[Path],
    force_deadline: bool,
    initial_theta_variants: Sequence[np.ndarray],
) -> Tuple[np.ndarray, Dict[str, Any]]:
    """Top-level task wrapper so candidate evaluations can run in worker processes."""
    encoded = np.asarray(encoded_vector, dtype=float)
    with _suppress_repeated_casadi_version_warning():
        evaluation = evaluate_weight_candidate(
            base_params,
            decode_weight_vector(encoded),
            output_directory=output_directory,
            solver_cache_root=solver_cache_root,
            force_deadline=force_deadline,
            initial_theta_variants=initial_theta_variants,
        )
    return encoded, evaluation


def _format_progress_metric(value: float, *, digits: int = 3) -> str:
    if np.isfinite(value):
        return f"{value:.{digits}f}"
    return "nan"


def _trial_history_row(
    *,
    generation: int,
    trial_index: int,
    encoded_vector: Sequence[float],
    evaluation: Mapping[str, Any],
) -> Dict[str, Any]:
    row: Dict[str, Any] = {
        "generation": generation,
        "trial_index": trial_index,
        "objective_score": float(evaluation["objective_score"]),
        "feasible_count": int(evaluation["feasible_count"]),
        "variant_count": int(evaluation["variant_count"]),
        "mean_convergence_time_s": float(evaluation["mean_convergence_time_s"]),
        "max_convergence_time_s": float(evaluation["max_convergence_time_s"]),
    }
    for name, encoded in zip(TUNABLE_WEIGHT_NAMES, encoded_vector):
        row[f"{name}_log10"] = float(encoded)
    for name, value in evaluation["weight_overrides"].items():
        row[name] = float(value)
    return row


def _write_best_result_markdown(path: Path, payload: Mapping[str, Any]) -> None:
    best = payload["best_trial"]
    winner = payload["frozen_timing"]["winner_row"]
    lines = [
        "# CMA-ES Weight Tuning Result",
        "",
        f"- Link count: `{payload['n_links']}`",
        f"- Objective version: `{payload['objective_version']}`",
        f"- Seed: `{payload['seed']}`",
        f"- Requested sweep mode: `{payload['requested_mode']}`",
        f"- Winner mode used for timing: `{payload['winner_mode']}`",
        f"- Frozen control interval: `{winner['control_interval_ms']} ms`",
        f"- Frozen horizon: `{winner['horizon']}`",
        f"- Best objective score: `{best['objective_score']:.6f}`",
        f"- Feasible variants: `{best['feasible_count']}/{best['variant_count']}`",
        "",
        "## Tuned Weights",
        "",
    ]
    for name in TUNABLE_WEIGHT_NAMES:
        lines.append(f"- `{name} = {best['weight_overrides'][name]:.8g}`")
    lines.extend(
        [
            "",
            "## Variant Outcomes",
            "",
        ]
    )
    for variant in best["variants"]:
        lines.append(
            f"- `{variant['label']}`: score={variant['objective_score']:.6f}, "
            f"converged={variant['converged']}, hold={variant['final_hold_duration_s']:.3f}s, "
            f"track={variant['max_cart_excursion_m']:.3f}m, failures={variant['failure_reasons']}"
        )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _plot_trial_history(output_directory: Path, trial_rows: Sequence[Mapping[str, Any]]) -> None:
    if not trial_rows:
        return
    trials = np.arange(1, len(trial_rows) + 1, dtype=float)
    scores = np.asarray([float(row["objective_score"]) for row in trial_rows], dtype=float)
    best_so_far = np.minimum.accumulate(scores)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(trials, scores, marker="o", linewidth=1.2, label="trial score")
    ax.plot(trials, best_so_far, linewidth=2.0, label="best so far")
    ax.set_xlabel("Trial")
    ax.set_ylabel("Objective score")
    ax.set_title("CMA-ES Objective History")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(output_directory / "objective_history.png", dpi=160)
    plt.close(fig)

    fig, axes = plt.subplots(len(TUNABLE_WEIGHT_NAMES), 1, figsize=(8, 2.0 * len(TUNABLE_WEIGHT_NAMES)), sharex=True)
    if not isinstance(axes, np.ndarray):
        axes = np.asarray([axes], dtype=object)
    for axis, name in zip(axes, TUNABLE_WEIGHT_NAMES):
        values = np.asarray([float(row[name]) for row in trial_rows], dtype=float)
        axis.plot(trials, values, marker="o", linewidth=1.0)
        axis.set_ylabel(name)
        axis.grid(True, alpha=0.3)
    axes[-1].set_xlabel("Trial")
    fig.suptitle("CMA-ES Parameter Trace", y=0.995)
    fig.tight_layout()
    fig.savefig(output_directory / "parameter_trace.png", dpi=160)
    plt.close(fig)


def _run_final_mode_winner(
    n_links: int,
    mode: str,
    weight_overrides: Mapping[str, float],
    scoring_metadata: Mapping[str, Any],
    *,
    verbose: bool = True,
    render_artifacts: bool = True,
) -> Optional[Dict[str, Any]]:
    recommended_row = scoring_metadata.get("recommended_row")
    if not isinstance(recommended_row, dict):
        return None

    params = build_runtime_parameters(
        n_links,
        horizon_override=int(recommended_row["horizon"]),
        control_interval_override_s=float(recommended_row["control_interval_s"]),
        parameter_overrides={name: float(weight_overrides[name]) for name in TUNABLE_WEIGHT_NAMES},
    )
    output_directory = pendulum_results_mode_directory(n_links, mode)
    output_directory.mkdir(parents=True, exist_ok=True)
    result = execute_closed_loop(
        params=params,
        output_directory=output_directory,
        save_visuals=render_artifacts,
        save_animation=render_artifacts,
        print_steps=False,
        print_summary=True,
        quiet=False,
        save_csv=render_artifacts,
        force_deadline=_force_deadline_for_mode(mode),
    )
    final_row = _build_result_summary_row(
        control_interval_ms=int(recommended_row["control_interval_ms"]),
        horizon=int(recommended_row["horizon"]),
        params=params,
        result=result,
        mode=mode_internal_name(mode),
        csv_path=str(result["csv_path"]) if result["csv_path"] is not None else "",
    )
    return {
        "recommended_row": final_row,
        "mode_label": mode_internal_name(mode),
    }


def _run_single_cmaes(
    n_links: int,
    *,
    mode: str = "auto",
    timing_source: str = "sweep_winner",
    seed: int = DEFAULT_CMAES_SEED,
    generations: int = DEFAULT_CMAES_GENERATIONS,
    max_evals: Optional[int] = None,
    popsize: int = DEFAULT_CMAES_POPSIZE,
    workers: int = 1,
    output_directory: Path,
    solver_cache_root: Path,
    progress: bool = True,
    render_artifacts: bool = True,
) -> Dict[str, Any]:
    """Single CMA-ES run. Called by run_cmaes_weight_tuning (possibly multiple times for restarts)."""
    frozen = load_frozen_timing_configuration(n_links, mode=mode, timing_source=timing_source)
    base_params = frozen["params"]
    force_deadline = bool(frozen["force_deadline"])
    study_output_directory = output_directory
    study_output_directory.mkdir(parents=True, exist_ok=True)

    variants = generate_initial_theta_variants(base_params)
    encoded_mean = encode_weight_vector(base_params)
    lower_bounds = np.asarray([math.log10(TUNABLE_WEIGHT_SPECS[name][0]) for name in TUNABLE_WEIGHT_NAMES], dtype=float)
    upper_bounds = np.asarray([math.log10(TUNABLE_WEIGHT_SPECS[name][1]) for name in TUNABLE_WEIGHT_NAMES], dtype=float)
    cma = _get_cma_module()

    es = cma.CMAEvolutionStrategy(
        encoded_mean,
        DEFAULT_CMAES_SIGMA,
        {
            "seed": int(seed),
            "popsize": int(popsize),
            "bounds": [lower_bounds.tolist(), upper_bounds.tolist()],
            "verbose": -9,
        },
    )

    study_config = {
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "n_links": n_links,
        "seed": int(seed),
        "requested_mode": frozen["requested_mode"],
        "winner_mode": frozen["winner_mode"],
        "timing_source": frozen["timing_source"],
        "objective_version": OBJECTIVE_VERSION,
        "generations": int(generations),
        "max_evals": None if max_evals is None else int(max_evals),
        "popsize": int(popsize),
        "tunable_weight_names": list(TUNABLE_WEIGHT_NAMES),
        "weight_bounds": {
            name: {"lower": bounds[0], "upper": bounds[1]}
            for name, bounds in TUNABLE_WEIGHT_SPECS.items()
        },
        "frozen_timing": {
            "n_horizon": int(base_params.n_horizon),
            "t_step_s": float(base_params.t_step),
            "winner_row": frozen["winner_row"],
        },
        "initial_theta_variants": [variant.tolist() for variant in variants],
    }
    _write_json(study_output_directory / "study_config.json", study_config)

    trial_rows: List[Dict[str, Any]] = []
    best_trial: Optional[Dict[str, Any]] = None
    best_vector: Optional[np.ndarray] = None
    evaluations_used = 0
    total_budget = int(max_evals) if max_evals is not None else int(generations * popsize)
    resolved_workers = max(1, min(int(workers), int(popsize), int(os.cpu_count() or 1)))

    if progress:
        print(
            f"CMA-ES: {n_links} link(s) | timing_source={frozen['timing_source']} | "
            f"mode={frozen['winner_mode']} | dt={base_params.t_step:.3f}s | H={base_params.n_horizon}"
        )
        print(
            f"Budget: generations={generations}, popsize={popsize}, workers={resolved_workers}, "
            f"max_evals={'none' if max_evals is None else max_evals}"
        )

    with _suppress_repeated_casadi_version_warning():
        for generation in range(1, generations + 1):
            if max_evals is not None and evaluations_used >= max_evals:
                break
            candidate_vectors = es.ask()
            generation_vectors: List[np.ndarray] = []
            generation_scores: List[float] = []
            if progress:
                print(f"\nGeneration {generation}/{generations}")
            remaining_budget = len(candidate_vectors)
            if max_evals is not None:
                remaining_budget = min(remaining_budget, int(max_evals) - evaluations_used)
            active_candidates = list(candidate_vectors[:remaining_budget])
            if not active_candidates:
                break

            generation_results: List[Optional[Tuple[np.ndarray, Dict[str, Any]]]] = [None] * len(active_candidates)

            if resolved_workers == 1:
                for generation_index, vector in enumerate(active_candidates, start=1):
                    encoded_vector, evaluation = _evaluate_weight_candidate_task(
                        base_params=base_params,
                        encoded_vector=vector,
                        output_directory=study_output_directory / "Generation" / f"generation_{generation:03d}" / f"candidate_{generation_index:03d}",
                        solver_cache_root=solver_cache_root,
                        force_deadline=force_deadline,
                        initial_theta_variants=variants,
                    )
                    generation_results[generation_index - 1] = (encoded_vector, evaluation)
            else:
                with concurrent.futures.ProcessPoolExecutor(max_workers=resolved_workers) as pool:
                    futures: Dict[concurrent.futures.Future[Any], int] = {}
                    for generation_index, vector in enumerate(active_candidates, start=1):
                        future = pool.submit(
                            _evaluate_weight_candidate_task,
                            base_params=base_params,
                            encoded_vector=np.asarray(vector, dtype=float).tolist(),
                            output_directory=study_output_directory / "Generation" / f"generation_{generation:03d}" / f"candidate_{generation_index:03d}",
                            solver_cache_root=solver_cache_root,
                            force_deadline=force_deadline,
                            initial_theta_variants=[np.asarray(v, dtype=float) for v in variants],
                        )
                        futures[future] = generation_index - 1
                    for future in concurrent.futures.as_completed(futures):
                        generation_results[futures[future]] = future.result()

            for generation_index, result in enumerate(generation_results, start=1):
                if result is None:
                    continue
                encoded_vector, evaluation = result
                evaluations_used += 1
                trial_row = _trial_history_row(
                    generation=generation,
                    trial_index=evaluations_used,
                    encoded_vector=encoded_vector,
                    evaluation=evaluation,
                )
                trial_rows.append(trial_row)
                generation_vectors.append(encoded_vector)
                generation_scores.append(float(evaluation["objective_score"]))

                trial_payload = {
                    "generation": generation,
                    "trial_index": evaluations_used,
                    **evaluation,
                }
                improved = best_trial is None or float(evaluation["objective_score"]) < float(best_trial["objective_score"])
                if improved:
                    best_trial = trial_payload
                    best_vector = encoded_vector.copy()

                if progress:
                    marker = " best" if improved else ""
                    print(
                        f"  [{evaluations_used:3d}/{total_budget}] "
                        f"cand={generation_index:2d}/{len(active_candidates)} "
                        f"score={_format_progress_metric(float(evaluation['objective_score']))} "
                        f"passed={int(evaluation['feasible_count'])}/{int(evaluation['variant_count'])} "
                        f"mean_conv={_format_progress_metric(float(evaluation['mean_convergence_time_s']))}s{marker}"
                    )

            if generation_vectors:
                es.tell([vector.tolist() for vector in generation_vectors], generation_scores)
            else:
                break

    if best_trial is None or best_vector is None:
        raise RuntimeError("CMA-ES completed without evaluating any candidates.")

    _write_trial_history_csv(study_output_directory / "trial_history.csv", trial_rows)
    if render_artifacts:
        _plot_trial_history(study_output_directory, trial_rows)

    tuned_mode_results: Dict[str, Any] = {}
    for mode in ("feasible", "nonfeasible"):
        tuned_mode_results[mode] = _rerun_original_top_ten_with_tuned_weights(
            n_links,
            mode,
            best_trial["weight_overrides"],
            verbose=progress,
            render_artifacts=render_artifacts,
        )

    final_result_runs: Dict[str, Any] = {}
    for mode in ("feasible", "nonfeasible"):
        final_meta = _run_final_mode_winner(
            n_links,
            mode,
            best_trial["weight_overrides"],
            tuned_mode_results[mode],
            verbose=progress,
            render_artifacts=render_artifacts,
        )
        if final_meta is not None:
            final_result_runs[mode] = final_meta

    comparison_path = None
    if render_artifacts and final_result_runs:
        comparison_path = save_comparison_gif(
            final_result_runs.get("feasible", {}),
            final_result_runs.get("nonfeasible", {}),
            pendulum_results_directory(n_links),
            n_links,
        )

    result_payload = {
        "n_links": n_links,
        "seed": int(seed),
        "requested_mode": frozen["requested_mode"],
        "winner_mode": frozen["winner_mode"],
        "timing_source": frozen["timing_source"],
        "objective_version": OBJECTIVE_VERSION,
        "frozen_timing": study_config["frozen_timing"],
        "best_trial": {
            **best_trial,
            "encoded_vector_log10": best_vector.tolist(),
        },
        "trial_count": len(trial_rows),
        "post_cmaes_rerun": {
            mode: {
                "recommended_row": data.get("recommended_row"),
                "scoring_mode": data.get("scoring_mode"),
                "mode_label": data.get("mode_label"),
                "source_candidate_count": data.get("source_candidate_count"),
                "artifact_dir": data.get("artifact_dir"),
            }
            for mode, data in tuned_mode_results.items()
        },
        "final_results": {
            mode: {
                "recommended_row": data.get("recommended_row"),
                "mode_label": data.get("mode_label"),
                "output_dir": str(pendulum_results_mode_directory(n_links, mode)),
            }
            for mode, data in final_result_runs.items()
        },
        "comparison_gif": str(comparison_path) if comparison_path is not None else None,
    }
    _write_json(study_output_directory / "best_result.json", result_payload)
    _write_best_result_markdown(study_output_directory / "best_result.md", result_payload)
    if progress:
        print(
            f"\nBest CMA-ES result: score={float(best_trial['objective_score']):.6f}, "
            f"feasible={int(best_trial['feasible_count'])}/{int(best_trial['variant_count'])}"
        )
        print(f"Saved artifacts to {study_output_directory}")
    return result_payload


def run_cmaes_weight_tuning(
    n_links: int,
    *,
    mode: str = "auto",
    timing_source: str = "sweep_winner",
    seed: int = DEFAULT_CMAES_SEED,
    generations: int = DEFAULT_CMAES_GENERATIONS,
    max_evals: Optional[int] = None,
    popsize: int = DEFAULT_CMAES_POPSIZE,
    workers: int = 1,
    output_directory: Optional[Path] = None,
    progress: bool = True,
    n_restarts: int = 1,
    render_artifacts: bool = True,
) -> Dict[str, Any]:
    """Tune the selected weight subset with CMA-ES using a frozen sweep timing pair.

    When n_restarts > 1, runs independent CMA-ES runs from seeds seed, seed+1, …
    and returns the result with the lowest best_trial objective_score.
    """
    if generations <= 0:
        raise ValueError("CMA-ES generations must be positive.")
    if popsize <= 0:
        raise ValueError("CMA-ES popsize must be positive.")
    if workers <= 0:
        raise ValueError("CMA-ES workers must be positive.")
    if n_restarts <= 0:
        raise ValueError("CMA-ES n_restarts must be positive.")

    study_output_directory = output_directory if output_directory is not None else get_cmaes_output_directory(n_links)
    study_output_directory.mkdir(parents=True, exist_ok=True)
    solver_cache_root = study_output_directory / "_solver_cache"
    solver_cache_root.mkdir(parents=True, exist_ok=True)

    global_best: Optional[Dict[str, Any]] = None
    for restart in range(n_restarts):
        restart_seed = seed + restart
        if n_restarts > 1:
            restart_dir = study_output_directory / f"restart_{restart + 1:02d}"
            if progress:
                print(f"\n{'=' * 60}")
                print(f"Restart {restart + 1}/{n_restarts}  (seed={restart_seed})")
                print(f"{'=' * 60}")
        else:
            restart_dir = study_output_directory
        result = _run_single_cmaes(
            n_links,
            mode=mode,
            timing_source=timing_source,
            seed=restart_seed,
            generations=generations,
            max_evals=max_evals,
            popsize=popsize,
            workers=workers,
            output_directory=restart_dir,
            solver_cache_root=solver_cache_root,
            progress=progress,
            render_artifacts=render_artifacts,
        )
        if progress and n_restarts > 1:
            score = float(result["best_trial"]["objective_score"])
            feas = int(result["best_trial"]["feasible_count"])
            total = int(result["best_trial"]["variant_count"])
            print(f"Restart {restart + 1}/{n_restarts}: best score={score:.4f}, feasible={feas}/{total}")
        if global_best is None or float(result["best_trial"]["objective_score"]) < float(global_best["best_trial"]["objective_score"]):
            global_best = result
    return global_best  # type: ignore[return-value]  # guaranteed non-None since n_restarts >= 1
