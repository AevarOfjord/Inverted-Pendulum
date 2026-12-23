"""Sweep orchestration and analysis for the control-interval × horizon matrix.

This module owns:
- Directory layout for sweep output
- Per-job simulation runner (_run_sweep_job must stay top-level for pickling)
- Multi-process sweep execution
- Sweep result analysis and report generation
- Running the best-scored configuration
"""
from __future__ import annotations

import concurrent.futures
import gc
import json
import math
import os
import random
import shutil
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from constants import (
    SWEEP_BALANCE_HOLD_TIME_S,
    SWEEP_EARLY_ABORT_CAP_S,
    SWEEP_EARLY_ABORT_GRACE_S,
    SWEEP_MAX_SOLVE_TIME_8LINK_S,
    SWEEP_MAX_SOLVE_TIME_S,
)
from io_csv import load_sweep_summary_csv, load_time_series_csv, save_sweep_summary_csv
from metrics import (
    compute_control_metrics,
    compute_convergence_metrics,
    compute_timing_metrics,
    compute_trajectory_metrics,
)
from params_schema import SimulationParams
from scoring import compute_control_interval_score
from simulation import (
    build_runtime_parameters,
    execute_closed_loop,
    postprocess_saved_csv,
)
from utils import (
    mode_csv_suffix,
    mode_display_name,
    mode_internal_name,
    mode_results_folder_name,
    ms_to_s,
    pendulum_folder_name,
    pendulum_results_directory,
    pendulum_results_mode_directory,
    pendulum_tuning_sweep_directory,
)
from visualization.reports import save_control_interval_sweep_summary_markdown
from visualization.sweep_plots import (
    plot_control_interval_sweep_landscape,
    plot_control_interval_sweep_tradeoffs,
    plot_top3_metrics_vs_horizon,
    plot_top3_summary,
    save_comparison_gif,
    save_placeholder_artifact,
    save_top_control_interval_gif,
)

PROJECT_ROOT = Path(__file__).resolve().parent
SWEEP_SOLVER_CACHE_ROOT = PROJECT_ROOT / ".cache" / "acados_solver_cache"
ENABLE_DEADLINE_PASS_5PLUS_ENV = "ENABLE_DEADLINE_ENFORCED_SWEEP_5PLUS"
SERIAL_REVALIDATION_CANDIDATE_LIMIT = 10
FULL_PIPELINE_PRE_SWEEP_DIRNAME = "PreSweep"
FULL_PIPELINE_POST_SWEEP_DIRNAME = "PostSweep"
FULL_PIPELINE_SHOWDOWN_DIRNAME = "Showdown"


# ---------------------------------------------------------------------------
# Directory helpers
# ---------------------------------------------------------------------------

def get_sweep_output_directory(n_links: int) -> Path:
    """Root output directory for all sweep runs for this link count."""
    return pendulum_tuning_sweep_directory(n_links)


def _resolve_sweep_root(n_links: int, sweep_root: Optional[Path] = None) -> Path:
    return sweep_root if sweep_root is not None else get_sweep_output_directory(n_links)


def get_control_interval_sweep_output_directory(n_links: int) -> Path:
    """Return the directory where the sweep summary CSV and reports are written."""
    return get_sweep_output_directory(n_links)


def get_mode_sweep_output_directory(n_links: int, mode: str, sweep_root: Optional[Path] = None) -> Path:
    """Return the canonical per-mode sweep directory."""
    return _resolve_sweep_root(n_links, sweep_root) / mode_results_folder_name(mode)


def get_mode_sweep_summary_csv_path(n_links: int, mode: str, sweep_root: Optional[Path] = None) -> Path:
    """Return the canonical per-mode sweep summary CSV path."""
    return get_mode_sweep_output_directory(n_links, mode, sweep_root=sweep_root) / "control_interval_sweep_summary.csv"


def get_full_pipeline_sweep_pass_directory(n_links: int, pass_name: str) -> Path:
    """Return the sweep directory used by full-* for a named pass."""
    normalized = str(pass_name).strip().lower()
    if normalized == "pre":
        subdir = FULL_PIPELINE_PRE_SWEEP_DIRNAME
    elif normalized == "post":
        subdir = FULL_PIPELINE_POST_SWEEP_DIRNAME
    else:
        raise ValueError(f"Unsupported full sweep pass '{pass_name}'. Expected 'pre' or 'post'.")
    return get_sweep_output_directory(n_links) / subdir


def get_full_pipeline_showdown_directory(n_links: int) -> Path:
    """Return the directory where full-* showdown reruns are rendered."""
    return get_sweep_output_directory(n_links) / FULL_PIPELINE_SHOWDOWN_DIRNAME


def _build_comparison_gif_meta(
    mode_dir: Path,
    csv_path: Path,
    params: SimulationParams,
) -> Optional[Dict[str, Any]]:
    """Build the comparison-GIF metadata block from canonical result artifacts."""
    if not csv_path.is_file():
        return None

    recommended_row: Dict[str, Any] = {
        "horizon": params.n_horizon,
        "control_interval_s": params.t_step,
        "csv_path": str(csv_path),
    }

    run_metrics_path = mode_dir / "run_metrics.json"
    if run_metrics_path.is_file():
        try:
            with run_metrics_path.open("r", encoding="utf-8") as handle:
                payload = json.load(handle)
        except (OSError, json.JSONDecodeError):
            payload = {}

        timing_metrics = payload.get("timing_metrics") or {}
        convergence_metrics = payload.get("convergence_metrics") or {}
        trajectory_metrics = payload.get("trajectory_metrics") or {}
        control_metrics = payload.get("control_metrics") or {}

        recommended_row.update(
            {
                "avg_ms": timing_metrics.get("avg_ms"),
                "p95_ms": timing_metrics.get("p95_ms"),
                "max_ms": timing_metrics.get("max_ms"),
                "missed_deadlines": timing_metrics.get("missed_deadlines"),
                "convergence_time_s": convergence_metrics.get("convergence_time_s"),
                "max_cart_excursion_m": trajectory_metrics.get("max_cart_excursion_m"),
                "peak_force_N": control_metrics.get("peak_force_N"),
            }
        )

    return {"recommended_row": recommended_row}


def format_control_interval_directory_name(control_interval_ms: int, horizon: int) -> str:
    """Return a sub-directory name like '050ms/horizon_030'."""
    return f"{control_interval_ms:03d}ms/horizon_{horizon:03d}"


def _skip_deadline_enforced_pass_for_link_count(n_links: int) -> bool:
    """Return True when the deadline-enforced pass should be skipped.

    Links 4-6: deadline-enforced pass runs by default (feasibility is achievable).
    Links 7-8: too computationally demanding for real-time deadlines — skip unless
               explicitly enabled via the ENABLE_DEADLINE_PASS_5PLUS_ENV env var.
    """
    if n_links <= 6:
        return False
    raw = os.environ.get(ENABLE_DEADLINE_PASS_5PLUS_ENV, "").strip().lower()
    return raw not in {"1", "true", "yes", "on"}


# ---------------------------------------------------------------------------
# Per-job runner (must be a module-level function for ProcessPoolExecutor pickling)
# ---------------------------------------------------------------------------

def _make_failed_row(
    control_interval_ms: int,
    horizon: int,
    horizon_time_s: float,
    error_message: str,
    mode: str = "unbounded",
) -> Dict[str, Any]:
    """Return a minimal failure-row with all metrics set to their null defaults."""
    nan = float("nan")
    failure_category = _classify_failure_reason(error_message)
    return {
        "control_interval_ms": control_interval_ms,
        "control_interval_s": ms_to_s(control_interval_ms),
        "horizon": horizon,
        "horizon_time_s": horizon_time_s,
        "mode": mode,
        "status": "failed",
        "error_message": error_message,
        "converged": 0,
        "convergence_time_s": nan,
        "max_wrapped_angle_rad": nan,
        "max_angular_rate_rad_s": nan,
        "max_cart_excursion_m": nan,
        "cart_position_limit": nan,
        "avg_solve_ms": nan,
        "median_solve_ms": nan,
        "solve_time_std_ms": nan,
        "p95_solve_ms": nan,
        "p99_solve_ms": nan,
        "max_solve_ms": nan,
        "deadline_margin_min_ms": nan,
        "p95_deadline_ratio": nan,
        "max_deadline_ratio": nan,
        "missed_deadlines": 0,
        "deadline_overrun_rate": 0.0,
        "deadline_overrun_total_ms": 0.0,
        "real_time_safe": 0,
        "retry_count": 0,
        "retry_rate": 0.0,
        "peak_force_N": nan,
        "rms_force_N": nan,
        "control_effort_l1": nan,
        "max_force_utilization": nan,
        "rms_cart_position_m": nan,
        "max_cart_utilization": nan,
        "balance_hold_time_s": nan,
        "first_balance_time_s": nan,
        "balance_fraction": nan,
        "balance_entry_count": 0,
        "balance_exit_count": 0,
        "final_hold_duration_s": nan,
        "csv_path": "",
        "failure_category": failure_category,
        "score": nan,
        "rank": nan,
        "is_recommended": 0,
        "strict_feasible": 0,
        "relaxed_feasible": 0,
        "exclusion_reason": "failed_run",
        "ranking_mode": "",
    }


def _resolve_sweep_mode(n_links: int, force_deadline: Optional[bool]) -> str:
    """Return the logical mode label for a sweep row."""
    if force_deadline is True:
        return "deadline_enforced"
    return "unbounded"


def _classify_failure_reason(error_message: str) -> str:
    """Collapse detailed exception text into a compact failure category."""
    message = error_message.lower().strip()
    if not message:
        return "none"
    if "early_abort_cart_limit" in message or "cart_pos=" in message and "exceeded limit" in message:
        return "track_limit_exceeded"
    if "deadline" in message and "exceed" in message:
        return "deadline_exceeded"
    if "non-finite control" in message or "nonfinite" in message:
        return "nonfinite_control"
    if "status 4" in message:
        return "solver_status_4"
    if "status 3" in message:
        return "solver_status_3"
    if "status 2" in message:
        return "solver_status_2"
    if "status" in message and "solver failed" in message:
        return "solver_failure"
    if "filenotfounderror" in message:
        return "missing_artifact"
    if "timeout" in message:
        return "timeout"
    if "memory" in message:
        return "memory_error"
    if "early_abort_slow_convergence" in message:
        return "slow_convergence"
    if "early_abort_max_solve_time" in message:
        return "deadline_exceeded"
    return "unexpected_error"


def _update_best_convergence_time(
    sweep_abort_state: Optional[Any],
    row: Dict[str, Any],
) -> None:
    """Update the shared best convergence time from a finished sweep row."""
    if sweep_abort_state is None:
        return
    if str(row.get("status")) != "success":
        return
    if int(row.get("converged", 0) or 0) != 1:
        return
    try:
        max_cart_excursion = float(row["max_cart_excursion_m"])
        cart_position_limit = float(row["cart_position_limit"])
        convergence_time_s = float(row["convergence_time_s"])
    except (KeyError, TypeError, ValueError):
        return
    if not math.isfinite(max_cart_excursion) or not math.isfinite(cart_position_limit) or not math.isfinite(convergence_time_s):
        return
    if max_cart_excursion > cart_position_limit:
        return

    if isinstance(sweep_abort_state, Path):
        try:
            current_best = float(sweep_abort_state.read_text(encoding="utf-8").strip())
        except (OSError, ValueError):
            current_best = float("nan")
        if not math.isfinite(current_best) or convergence_time_s < current_best:
            temp_path = sweep_abort_state.with_suffix(".tmp")
            temp_path.write_text(f"{convergence_time_s:.12f}\n", encoding="utf-8")
            temp_path.replace(sweep_abort_state)
        return

    current_best = float(sweep_abort_state.get("best_conv_s", float("nan")))
    if not math.isfinite(current_best) or convergence_time_s < current_best:
        sweep_abort_state["best_conv_s"] = convergence_time_s


def _row_missing_metrics(row: Dict[str, Any]) -> bool:
    """Return True when a sweep row predates the richer additive metrics."""
    required = (
        "solve_time_std_ms",
        "p95_deadline_ratio",
        "peak_force_N",
        "max_cart_utilization",
        "balance_hold_time_s",
        "first_balance_time_s",
        "failure_category",
    )
    return any(key not in row or row.get(key, "") in ("", None, "nan") for key in required)


def _enrich_sweep_rows(rows: List[Dict[str, Any]], n_links: int) -> None:
    """Backfill additive metrics for legacy sweep rows using saved time-series CSVs."""
    for row in rows:
        row.setdefault("failure_category", _classify_failure_reason(str(row.get("error_message", ""))))
        if str(row.get("status")) != "success":
            continue
        if not _row_missing_metrics(row):
            continue
        csv_path = str(row.get("csv_path", "")).strip()
        if not csv_path:
            continue
        try:
            params = build_runtime_parameters(
                n_links,
                horizon_override=int(row["horizon"]),
                control_interval_override_s=float(row["control_interval_s"]),
            )
            states, inputs, _time_grid, solve_times, _rows, _aux = load_time_series_csv(Path(csv_path), params)
            timing = compute_timing_metrics(solve_times, params.t_step)
            convergence = compute_convergence_metrics(states, params)
            trajectory = compute_trajectory_metrics(states)
            trajectory["max_cart_utilization"] = (
                float(trajectory["max_cart_excursion_m"] / params.cart_position_limit)
                if params.cart_position_limit > 0.0 else float("nan")
            )
            control = compute_control_metrics(inputs, params)
            retry_count = int(float(row.get("retry_count", 0) or 0))

            row["solve_time_std_ms"] = timing["solve_time_std_ms"]
            row["deadline_margin_min_ms"] = timing["deadline_margin_min_ms"]
            row["p95_deadline_ratio"] = timing["p95_deadline_ratio"]
            row["max_deadline_ratio"] = timing["max_deadline_ratio"]
            row["deadline_overrun_rate"] = timing["deadline_overrun_rate"]
            row["deadline_overrun_total_ms"] = timing["deadline_overrun_total_ms"]
            row["retry_rate"] = float(retry_count / max(1, inputs.size))
            row["peak_force_N"] = control["peak_force_N"]
            row["rms_force_N"] = control["rms_force_N"]
            row["control_effort_l1"] = control["control_effort_l1"]
            row["max_force_utilization"] = control["max_force_utilization"]
            row["rms_cart_position_m"] = trajectory["rms_cart_position_m"]
            row["max_cart_utilization"] = trajectory["max_cart_utilization"]
            row["balance_hold_time_s"] = params.balance_hold_time_s
            row["first_balance_time_s"] = convergence["first_balance_time_s"]
            row["balance_fraction"] = convergence["balance_fraction"]
            row["balance_entry_count"] = convergence["balance_entry_count"]
            row["balance_exit_count"] = convergence["balance_exit_count"]
            row["final_hold_duration_s"] = convergence["final_hold_duration_s"]
            row["failure_category"] = "none"
        except Exception:
            row.setdefault("failure_category", "metrics_backfill_failed")


def _run_sweep_job(
    n_links: int,
    control_interval_ms: int,
    horizon: int,
    sweep_root: Path,
    sweep_abort_state: Optional[Any] = None,
    sweep_early_abort_grace_s: Optional[float] = None,
    sweep_early_abort_cap_s: Optional[float] = None,
    sweep_max_solve_time_s: Optional[float] = None,
    sweep_balance_hold_time_s: Optional[float] = None,
    force_deadline: Optional[bool] = None,
) -> Dict[str, Any]:
    """Execute one (control_interval, horizon) cell and return a summary row.

    Top-level so ProcessPoolExecutor can serialize it with its built-in mechanism.
    """
    # Suppress all acados/CasADi noise (version warnings, solver messages).
    # These land on the C-level file descriptors, so we redirect at the OS level.
    devnull_fd = os.open(os.devnull, os.O_WRONLY)
    old_stdout = os.dup(1)
    old_stderr = os.dup(2)
    os.dup2(devnull_fd, 1)
    os.dup2(devnull_fd, 2)
    os.close(devnull_fd)
    try:
        control_interval_s = ms_to_s(control_interval_ms)
        horizon_time_s = control_interval_s * horizon
        job_dir = sweep_root / format_control_interval_directory_name(control_interval_ms, horizon)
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
                runtime_metadata_directory=job_dir / "c_generated_code",
                sweep_abort_state=sweep_abort_state,
                sweep_early_abort_grace_s=sweep_early_abort_grace_s,
                sweep_early_abort_cap_s=sweep_early_abort_cap_s,
                sweep_max_solve_time_s=sweep_max_solve_time_s,
                sweep_balance_hold_time_s=sweep_balance_hold_time_s,
                force_deadline=force_deadline,
                native_output_already_suppressed=False,
            )
        except Exception as exc:
            error_msg = f"{type(exc).__name__}: {exc}"
            mode = _resolve_sweep_mode(n_links, force_deadline)
            return _make_failed_row(control_interval_ms, horizon, horizon_time_s, error_msg, mode=mode)

        mode = _resolve_sweep_mode(n_links, force_deadline)
        return _build_result_summary_row(
            control_interval_ms=control_interval_ms,
            horizon=horizon,
            params=params,
            result=result,
            mode=mode,
            csv_path=str(result["csv_path"]) if result["csv_path"] is not None else "",
        )
    finally:
        os.dup2(old_stdout, 1)
        os.dup2(old_stderr, 2)
        os.close(old_stdout)
        os.close(old_stderr)


def _build_result_summary_row(
    *,
    control_interval_ms: int,
    horizon: int,
    params: SimulationParams,
    result: Dict[str, Any],
    mode: str,
    csv_path: str = "",
) -> Dict[str, Any]:
    """Build one sweep-summary row from a completed simulation result."""
    control_interval_s = ms_to_s(control_interval_ms)
    horizon_time_s = control_interval_s * horizon
    timing = result["timing_metrics"]
    convergence = result["convergence_metrics"]
    trajectory = result["trajectory_metrics"]

    early_abort_reason = str(result.get("early_abort_reason") or "")
    if early_abort_reason:
        status = "aborted"
        error_message = early_abort_reason
        failure_category = _classify_failure_reason(early_abort_reason)
    else:
        status = "success"
        error_message = ""
        failure_category = "none"

    return {
        "control_interval_ms": control_interval_ms,
        "control_interval_s": control_interval_s,
        "horizon": horizon,
        "horizon_time_s": horizon_time_s,
        "mode": mode,
        "status": status,
        "error_message": error_message,
        "converged": int(convergence["converged"]),
        "convergence_time_s": convergence["convergence_time_s"],
        "max_wrapped_angle_rad": result["final_metrics"]["max_wrapped_angle_rad"],
        "max_angular_rate_rad_s": result["final_metrics"]["max_angular_rate_rad_s"],
        "max_cart_excursion_m": trajectory["max_cart_excursion_m"],
        "cart_position_limit": params.cart_position_limit,
        "avg_solve_ms": timing["avg_ms"],
        "median_solve_ms": timing["median_ms"],
        "solve_time_std_ms": timing["solve_time_std_ms"],
        "p95_solve_ms": timing["p95_ms"],
        "p99_solve_ms": timing["p99_ms"],
        "max_solve_ms": timing["max_ms"],
        "deadline_margin_min_ms": timing["deadline_margin_min_ms"],
        "p95_deadline_ratio": timing["p95_deadline_ratio"],
        "max_deadline_ratio": timing["max_deadline_ratio"],
        "missed_deadlines": int(timing["missed_deadlines"]),
        "deadline_overrun_rate": timing["deadline_overrun_rate"],
        "deadline_overrun_total_ms": timing["deadline_overrun_total_ms"],
        "real_time_safe": int(timing["real_time_safe"]),
        "retry_count": int(result.get("total_retries", 0)),
        "retry_rate": float(result.get("retry_metrics", {}).get("retry_rate", 0.0)),
        "peak_force_N": result["control_metrics"]["peak_force_N"],
        "rms_force_N": result["control_metrics"]["rms_force_N"],
        "control_effort_l1": result["control_metrics"]["control_effort_l1"],
        "max_force_utilization": result["control_metrics"]["max_force_utilization"],
        "rms_cart_position_m": trajectory["rms_cart_position_m"],
        "max_cart_utilization": trajectory["max_cart_utilization"],
        "balance_hold_time_s": params.balance_hold_time_s,
        "first_balance_time_s": convergence["first_balance_time_s"],
        "balance_fraction": convergence["balance_fraction"],
        "balance_entry_count": int(convergence["balance_entry_count"]),
        "balance_exit_count": int(convergence["balance_exit_count"]),
        "final_hold_duration_s": convergence["final_hold_duration_s"],
        "csv_path": csv_path,
        "failure_category": failure_category,
        "score": float("nan"),
        "rank": float("nan"),
        "is_recommended": 0,
        "strict_feasible": 0,
        "relaxed_feasible": 0,
        "exclusion_reason": "",
        "ranking_mode": "",
    }


def _replace_directory_artifacts(source_dir: Path, destination_dir: Path) -> int:
    """Replace destination contents with a copy of the source directory artifacts."""
    destination_dir.mkdir(parents=True, exist_ok=True)
    for existing in destination_dir.iterdir():
        if existing.is_dir():
            shutil.rmtree(existing)
        else:
            existing.unlink()

    copied = 0
    for src in source_dir.iterdir():
        dest = destination_dir / src.name
        if src.is_dir():
            shutil.copytree(src, dest)
        else:
            shutil.copy2(src, dest)
        copied += 1
    return copied


def _format_run_outcome_label(row: Dict[str, Any]) -> str:
    """Return a compact terminal label for a completed mode run."""
    status = str(row.get("status", ""))
    if status != "success":
        category = str(row.get("failure_category") or "aborted").replace("_", " ")
        return category
    if int(row.get("strict_feasible", 0) or 0) == 1:
        return "scoreable"
    if int(row.get("converged", 0) or 0) != 1:
        return "no convergence"
    if int(row.get("missed_deadlines", 0) or 0) > 0:
        return "deadline missed"
    return str(row.get("exclusion_reason") or "completed").replace("_", " ")


def _print_run_mode_summary(mode: str, row: Dict[str, Any]) -> None:
    """Print one compact summary block for a completed Real Time / Non Real Time run."""
    rt_safe = "yes" if int(row.get("real_time_safe", 0) or 0) == 1 else "no"
    converged = "yes" if int(row.get("converged", 0) or 0) == 1 else "no"
    conv_s = row.get("convergence_time_s", float("nan"))
    conv_text = f"{float(conv_s):.3f}s" if math.isfinite(float(conv_s)) else "n/a"
    score = row.get("score", float("nan"))
    score_text = f"{float(score):.3f}" if math.isfinite(float(score)) else "n/a"
    print(f"\n  {mode_display_name(mode)} summary")
    print(
        f"    converged={converged} | rt_safe={rt_safe} | missed={int(row.get('missed_deadlines', 0) or 0)}"
    )
    print(
        f"    conv={conv_text} | p95={float(row.get('p95_solve_ms', float('nan'))):.2f}ms | "
        f"max={float(row.get('max_solve_ms', float('nan'))):.2f}ms | score={score_text}"
    )
    print(
        f"    outcome={_format_run_outcome_label(row)} | cart_max={float(row.get('max_cart_excursion_m', float('nan'))):.3f}m"
    )


def _print_feasible_candidate_ranking(
    feasible_row: Dict[str, Any],
    promoted_row: Dict[str, Any],
    winner_source: str,
) -> None:
    """Print a compact two-row ranking table for feasible winner selection."""
    print("\n  Feasible winner ranking (sweep scoring)")
    print("    candidate                  score   rt_safe  missed   conv_s   p95_ms   max_ms")
    for label, row in (
        ("Real Time Feasible", feasible_row),
        ("Non Real Time Feasible", promoted_row),
    ):
        score = row.get("score", float("nan"))
        score_text = f"{float(score):.3f}" if math.isfinite(float(score)) else "n/a"
        conv_s = row.get("convergence_time_s", float("nan"))
        conv_text = f"{float(conv_s):.3f}" if math.isfinite(float(conv_s)) else "n/a"
        print(
            f"    {label:<26} "
            f"{score_text:>6}   "
            f"{('yes' if int(row.get('real_time_safe', 0) or 0) == 1 else 'no'):>7}   "
            f"{int(row.get('missed_deadlines', 0) or 0):>6}   "
            f"{conv_text:>6}   "
            f"{float(row.get('p95_solve_ms', float('nan'))):>6.2f}   "
            f"{float(row.get('max_solve_ms', float('nan'))):>6.2f}"
        )
    print(f"  Feasible winner: {mode_display_name(winner_source)}")


def _print_sweep_setup_summary(
    *,
    n_links: int,
    control_intervals: List[int],
    horizons: List[int],
    workers: int,
    pass_count: int,
    total_jobs: int,
    progress_style: str,
    skip_deadline_pass: bool,
) -> None:
    """Print a compact setup summary before launching the sweep."""
    ci_start = control_intervals[0] if control_intervals else 0
    ci_stop = control_intervals[-1] if control_intervals else 0
    horizon_start = horizons[0] if horizons else 0
    horizon_stop = horizons[-1] if horizons else 0
    print(f"Sweep setup: {pendulum_folder_name(n_links)}")
    print(
        f"  control intervals : {ci_start}..{ci_stop} ms "
        f"({len(control_intervals)} values)"
    )
    print(
        f"  horizons          : {horizon_start}..{horizon_stop} "
        f"({len(horizons)} values)"
    )
    print(
        f"  modes             : {pass_count} "
        f"({'Real Time Feasible + Non Real Time Feasible' if pass_count == 2 else 'Non Real Time Feasible only'})"
    )
    if skip_deadline_pass:
        print("  deadline pass     : skipped")
    print(f"  total jobs        : {total_jobs}")
    print(f"  parallel workers  : {workers}")
    print(f"  progress style    : {progress_style}")


def _print_sweep_analysis_summary(
    *,
    mode_label: str,
    rows: List[Dict[str, Any]],
    scoring_metadata: Dict[str, Any],
    revalidation_stats: Dict[str, int],
) -> None:
    """Print one compact post-analysis summary for a sweep mode."""
    recommended = scoring_metadata.get("recommended_row")
    mode_title = "Real Time Feasible" if mode_label == "deadline_enforced" else "Non Real Time Feasible"
    strict_count = int(scoring_metadata.get("strict_candidate_count", 0) or 0)
    borrowed_count = int(revalidation_stats.get("borrowed_count", 0) or 0)
    revalidated_count = int(revalidation_stats.get("selected_count", 0) or 0)
    print(f"\n  {mode_title} analysis summary")
    print(
        f"    rows={len(rows)} | scoreable={strict_count} | "
        f"revalidated={revalidated_count} | borrowed={borrowed_count}"
    )
    if recommended is not None:
        print(
            f"    winner=ci {int(recommended['control_interval_ms'])}ms, H={int(recommended['horizon'])} | "
            f"score={float(recommended['score']):.4f} | conv={float(recommended['convergence_time_s']):.3f}s"
        )
    else:
        print("    winner=none")


# ---------------------------------------------------------------------------
# Multi-job sweep runner
# ---------------------------------------------------------------------------

def _format_conv_parts(row: Dict[str, Any]) -> Tuple[str, str]:
    conv_t = float(row.get("convergence_time_s", float("nan")))
    if not math.isnan(conv_t):
        return f"conv={conv_t:.2f}s", ""

    status = str(row.get("status", ""))
    if status == "aborted":
        category = str(row.get("failure_category") or "")
        reason_lookup = {
            "track_limit_exceeded": "track limit exceeded",
            "deadline_exceeded": "deadline exceeded",
            "slow_convergence": "slow convergence",
            "solver_status_2": "solver failed",
            "solver_status_3": "solver failed",
            "solver_status_4": "solver failed",
            "solver_failure": "solver failed",
            "nonfinite_control": "non-finite control",
            "missing_artifact": "missing artifact",
            "timeout": "timeout",
            "memory_error": "memory error",
            "unexpected_error": "unexpected error",
        }
        reason = reason_lookup.get(category, category.replace("_", " ") if category else "aborted")
        return "no conv", f"[{reason}]"

    # Completed run (success) that never balanced — show what the trajectory looked like
    angle_rad = row.get("max_wrapped_angle_rad", float("nan"))
    avg_ms = row.get("avg_solve_ms", float("nan"))
    ci_s = row.get("control_interval_s", float("nan"))
    cart_util = row.get("max_cart_utilization", float("nan"))
    parts = []
    try:
        if math.isfinite(float(angle_rad)):
            parts.append(f"θ={math.degrees(float(angle_rad)):.0f}°")
    except (TypeError, ValueError):
        pass
    try:
        avg_f = float(avg_ms)
        ci_ms_f = float(ci_s) * 1000.0
        if math.isfinite(avg_f):
            if math.isfinite(ci_ms_f) and ci_ms_f > 0:
                pct = avg_f / ci_ms_f * 100
                parts.append(f"avg={avg_f:.1f}ms({pct:.0f}%)")
            else:
                parts.append(f"avg={avg_f:.1f}ms")
    except (TypeError, ValueError):
        pass
    try:
        cu = float(cart_util)
        if math.isfinite(cu):
            parts.append(f"cart={cu*100:.0f}%")
    except (TypeError, ValueError):
        pass
    suffix = f"[{', '.join(parts)}]" if parts else ""
    return "no conv", suffix


def _format_conv(row: Dict[str, Any]) -> str:
    primary, detail = _format_conv_parts(row)
    return f"{primary} {detail}".rstrip()


def _select_serial_revalidation_candidates(
    rows: List[Dict[str, Any]],
    force_deadline: Optional[bool],
    limit: int = SERIAL_REVALIDATION_CANDIDATE_LIMIT,
    fallback_rows: Optional[List[Dict[str, Any]]] = None,
) -> List[Dict[str, Any]]:
    """Pick the top rows to rerun serially after the parallel sweep.

    Selection order is explicit:
    1. rows already fully feasible
    2. converged deadline-missed rows, ordered by fewest misses
    3. converged incomplete-hold rows
    4. any remaining converged rows
    5. all remaining rows as a last resort
    """

    compute_control_interval_score(rows)

    selected: List[Dict[str, Any]] = []
    seen: set[Tuple[int, int]] = set()

    def _add(row: Dict[str, Any]) -> None:
        key = (int(row.get("control_interval_ms", 0) or 0), int(row.get("horizon", 0) or 0))
        if key in seen or len(selected) >= limit:
            return
        seen.add(key)
        selected.append(row)

    def _status_ok(row: Dict[str, Any]) -> bool:
        return str(row.get("status")) == "success"

    def _converged(row: Dict[str, Any]) -> bool:
        return int(float(row.get("converged", 0) or 0)) == 1

    def _exclusion(row: Dict[str, Any]) -> str:
        return str(row.get("exclusion_reason", "") or "")

    def _conv_time(row: Dict[str, Any]) -> float:
        value = float(row.get("convergence_time_s", float("inf")) or float("inf"))
        return value if math.isfinite(value) else float("inf")

    def _hold_duration(row: Dict[str, Any]) -> float:
        value = float(row.get("final_hold_duration_s", 0.0) or 0.0)
        return value if math.isfinite(value) else 0.0

    def _missed_deadlines(row: Dict[str, Any]) -> int:
        return int(float(row.get("missed_deadlines", 0) or 0))

    def _track_overflow(row: Dict[str, Any]) -> float:
        cart_excursion = float(row.get("max_cart_excursion_m", float("inf")) or float("inf"))
        cart_limit = float(row.get("cart_position_limit", float("inf")) or float("inf"))
        if not math.isfinite(cart_excursion) or not math.isfinite(cart_limit):
            return float("inf")
        return max(0.0, cart_excursion - cart_limit)

    fully_feasible = sorted(
        (
            row for row in rows
            if _status_ok(row) and _converged(row) and _exclusion(row) == "feasible"
        ),
        key=lambda row: (
            _conv_time(row),
            -_hold_duration(row),
            int(row.get("control_interval_ms", 0) or 0),
            int(row.get("horizon", 0) or 0),
        ),
    )
    for row in fully_feasible:
        _add(row)

    if force_deadline:
        deadline_missed = sorted(
            (
                row for row in rows
                if _status_ok(row) and _converged(row) and _exclusion(row) == "deadline_missed"
            ),
            key=lambda row: (
                _missed_deadlines(row),
                -_hold_duration(row),
                _track_overflow(row),
                _conv_time(row),
                int(row.get("control_interval_ms", 0) or 0),
                int(row.get("horizon", 0) or 0),
            ),
        )
        for row in deadline_missed:
            _add(row)

    incomplete_hold = sorted(
        (
            row for row in rows
            if _status_ok(row) and _converged(row) and _exclusion(row) == "incomplete_hold"
        ),
        key=lambda row: (
            -_hold_duration(row),
            _missed_deadlines(row) if force_deadline else 0,
            _track_overflow(row),
            _conv_time(row),
            int(row.get("control_interval_ms", 0) or 0),
            int(row.get("horizon", 0) or 0),
        ),
    )
    for row in incomplete_hold:
        _add(row)

    remaining_converged = sorted(
        (
            row for row in rows
            if _status_ok(row) and _converged(row) and _exclusion(row) not in {"feasible", "deadline_missed", "incomplete_hold"}
        ),
        key=lambda row: (
            _track_overflow(row),
            _missed_deadlines(row) if force_deadline else 0,
            -_hold_duration(row),
            _conv_time(row),
            int(row.get("control_interval_ms", 0) or 0),
            int(row.get("horizon", 0) or 0),
        ),
    )
    for row in remaining_converged:
        _add(row)

    for row in sorted(
        rows,
        key=lambda row: (
            not _status_ok(row),
            not _converged(row),
            _track_overflow(row),
            _missed_deadlines(row) if force_deadline else 0,
            -_hold_duration(row),
            _conv_time(row),
            int(row.get("control_interval_ms", 0) or 0),
            int(row.get("horizon", 0) or 0),
        ),
    ):
        _add(row)
        if len(selected) >= limit:
            break

    if force_deadline and fallback_rows and len(selected) < limit:
        borrowed_rows = _select_nonfeasible_backfill_candidates(
            fallback_rows,
            seen=seen,
            limit=limit - len(selected),
        )
        for row in borrowed_rows:
            _add(row)

    return selected


def _select_nonfeasible_backfill_candidates(
    rows: List[Dict[str, Any]],
    *,
    seen: set[Tuple[int, int]],
    limit: int,
) -> List[Dict[str, Any]]:
    """Choose near-miss unbounded rows to borrow for feasible serial revalidation."""
    compute_control_interval_score(rows)

    candidates: List[Dict[str, Any]] = []

    def _avg_overrun_ms(row: Dict[str, Any]) -> float:
        missed = int(float(row.get("missed_deadlines", 0) or 0))
        if missed <= 0:
            return float("inf")
        total = float(row.get("deadline_overrun_total_ms", float("inf")) or float("inf"))
        if not math.isfinite(total) or total <= 0.0:
            return float("inf")
        return total / float(missed)

    for row in rows:
        key = (int(row.get("control_interval_ms", 0) or 0), int(row.get("horizon", 0) or 0))
        if key in seen:
            continue
        raw_score = row.get("score", float("nan"))
        score = float(raw_score) if raw_score is not None else float("nan")
        missed = int(float(row.get("missed_deadlines", 0) or 0))
        raw_total = row.get("deadline_overrun_total_ms", float("nan"))
        total = float(raw_total) if raw_total is not None else float("nan")
        if not math.isfinite(score):
            continue
        if missed <= 0:
            continue
        if not math.isfinite(total) or total <= 0.0:
            continue
        borrowed = dict(row)
        borrowed["revalidation_source"] = "nonfeasible_backfill"
        borrowed["avg_overrun_ms"] = _avg_overrun_ms(row)
        candidates.append(borrowed)

    candidates.sort(
        key=lambda row: (
            float(row.get("avg_overrun_ms", float("inf")) or float("inf")),
            int(float(row.get("missed_deadlines", 0) or 0)),
            float(row.get("convergence_time_s", float("inf")) or float("inf")),
            int(row.get("control_interval_ms", 0) or 0),
            int(row.get("horizon", 0) or 0),
        )
    )
    return candidates[:limit]


def _upsert_row_by_timing(rows: List[Dict[str, Any]], updated_row: Dict[str, Any]) -> None:
    """Replace or append a sweep row matched by control interval and horizon."""
    updated_key = (
        int(updated_row.get("control_interval_ms", 0) or 0),
        int(updated_row.get("horizon", 0) or 0),
    )
    for index, existing in enumerate(rows):
        existing_key = (
            int(existing.get("control_interval_ms", 0) or 0),
            int(existing.get("horizon", 0) or 0),
        )
        if existing_key == updated_key:
            rows[index] = updated_row
            return
    rows.append(updated_row)


def _revalidate_top_candidates(
    rows: List[Dict[str, Any]],
    n_links: int,
    output_dir: Path,
    *,
    force_deadline: Optional[bool],
    verbose: bool,
    fallback_rows: Optional[List[Dict[str, Any]]] = None,
) -> Dict[str, int]:
    """Rerun the top candidate rows serially to reduce parallel timing noise."""
    candidates = _select_serial_revalidation_candidates(
        rows,
        force_deadline,
        fallback_rows=fallback_rows,
    )
    if not candidates:
        return {"selected_count": 0, "borrowed_count": 0}

    borrowed_count = sum(
        1
        for row in candidates
        if str(row.get("revalidation_source") or "") == "nonfeasible_backfill"
    )
    if borrowed_count > 0:
        print(
            f"Feasible revalidation shortfall: borrowing {borrowed_count} "
            f"near-miss candidate(s) from nonfeasible sweep"
        )

    if verbose:
        print(f"Serially revalidating top {len(candidates)} candidates...")
    else:
        print(f"Revalidating {len(candidates)} candidates serially...")

    for index, row in enumerate(candidates, start=1):
        ci_ms = int(row["control_interval_ms"])
        horizon = int(row["horizon"])
        job_dir = output_dir / format_control_interval_directory_name(ci_ms, horizon)
        job_dir.mkdir(parents=True, exist_ok=True)
        try:
            params = build_runtime_parameters(
                n_links,
                horizon_override=horizon,
                control_interval_override_s=ms_to_s(ci_ms),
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
                runtime_metadata_directory=job_dir / "c_generated_code_revalidated",
                force_deadline=force_deadline,
                native_output_already_suppressed=False,
            )
            revalidated_row = _build_result_summary_row(
                control_interval_ms=ci_ms,
                horizon=horizon,
                params=params,
                result=result,
                mode=_resolve_sweep_mode(n_links, force_deadline),
                csv_path=str(row.get("csv_path", "") or ""),
            )
            source = str(row.get("revalidation_source") or "")
            if source:
                revalidated_row["revalidation_source"] = source
            avg_overrun_ms = row.get("avg_overrun_ms")
            if avg_overrun_ms is not None and math.isfinite(float(avg_overrun_ms)):
                revalidated_row["avg_overrun_ms"] = float(avg_overrun_ms)
            _upsert_row_by_timing(rows, revalidated_row)
            print(f"  [{index}/{len(candidates)}] ci={ci_ms}ms h={horizon} — revalidated")
        except Exception as exc:
            print(f"  [{index}/{len(candidates)}] ci={ci_ms}ms h={horizon} — failed: {exc}")
    return {"selected_count": len(candidates), "borrowed_count": borrowed_count}


def _progress_line(
    display_index: int,
    displayed_total: int,
    status: str,
    ci_ms: int,
    horizon: int,
    row: Dict[str, Any],
    mode_suffix: str,
) -> str:
    """Format one per-job progress line."""
    result_primary, result_detail = _format_conv_parts(row)
    return (
        f"  [{display_index:3d}/{displayed_total}] {status:4s}  "
        f"ci={ci_ms:3d}ms  h={horizon:2d}  "
        f"{result_primary:<12}{result_detail}"
    )


def _compact_progress_line(
    display_index: int,
    displayed_total: int,
    ok_count: int,
    aborted_count: int,
    failed_count: int,
    ci_ms: int,
    horizon: int,
    row: Dict[str, Any],
    mode_suffix: str,
) -> str:
    """Format one compact sweep progress summary line."""
    result_primary, result_detail = _format_conv_parts(row)
    return (
        f"  [{display_index:3d}/{displayed_total}]"
        f" ok={ok_count:3d} abrt={aborted_count:3d} fail={failed_count:3d}"
        f"  last=ci={ci_ms:3d}ms h={horizon:2d} {result_primary:<12}{result_detail}"
    )


def _run_sweep_pass(
    jobs: List[Tuple[int, int, int, Path]],
    workers: int,
    sweep_abort_state: Path,
    displayed_total: int,
    progress_offset: int,
    force_deadline: Optional[bool] = None,
    mode_label: str = "",
    progress_style: str = "full",
    clear_abort_state: bool = True,
) -> List[Dict[str, Any]]:
    """Execute one pass of sweep jobs (all configs with a fixed force_deadline setting).

    Returns the list of result rows.
    """
    rows: List[Dict[str, Any]] = []
    completed = 0
    ok_count = 0
    aborted_count = 0
    failed_count = 0
    _n_links = jobs[0][0] if jobs else 0
    _max_solve_time = SWEEP_MAX_SOLVE_TIME_8LINK_S if _n_links >= 8 else SWEEP_MAX_SOLVE_TIME_S
    if clear_abort_state:
        try:
            sweep_abort_state.unlink()
        except FileNotFoundError:
            pass

    mode_suffix = ""

    if workers <= 1:
        for job_args in jobs:
            row = _run_sweep_job(
                *job_args,
                sweep_abort_state=sweep_abort_state,
                sweep_early_abort_grace_s=SWEEP_EARLY_ABORT_GRACE_S,
                sweep_early_abort_cap_s=SWEEP_EARLY_ABORT_CAP_S,
                sweep_max_solve_time_s=_max_solve_time,
                sweep_balance_hold_time_s=SWEEP_BALANCE_HOLD_TIME_S,
                force_deadline=force_deadline,
            )
            rows.append(row)
            _update_best_convergence_time(sweep_abort_state, row)
            completed += 1
            status = "OK" if row["status"] == "success" else "ABRT" if row["status"] == "aborted" else "FAIL"
            ok_count += int(status == "OK")
            aborted_count += int(status == "ABRT")
            failed_count += int(status == "FAIL")
            display_index = progress_offset + completed
            if progress_style == "full":
                print(
                    _progress_line(display_index, displayed_total, status, job_args[1], job_args[2], row, mode_suffix),
                    flush=True,
                )
            elif completed % 10 == 0 or completed == len(jobs):
                print(
                    _compact_progress_line(
                        display_index,
                        displayed_total,
                        ok_count,
                        aborted_count,
                        failed_count,
                        job_args[1],
                        job_args[2],
                        row,
                        mode_suffix,
                    ),
                    flush=True,
                )
    else:
        mode = _resolve_sweep_mode(jobs[0][0], force_deadline) if jobs else "unbounded"
        futures: Dict[concurrent.futures.Future[Any], Tuple[int, int]] = {}
        with concurrent.futures.ProcessPoolExecutor(max_workers=workers) as pool:
            for job_args in jobs:
                future = pool.submit(
                    _run_sweep_job,
                    *job_args,
                    sweep_abort_state,
                    SWEEP_EARLY_ABORT_GRACE_S,
                    SWEEP_EARLY_ABORT_CAP_S,
                    _max_solve_time,
                    SWEEP_BALANCE_HOLD_TIME_S,
                    force_deadline,
                )
                futures[future] = (job_args[1], job_args[2])
            for future in concurrent.futures.as_completed(futures):
                ci_ms, h = futures[future]
                try:
                    row = future.result()
                except Exception as exc:
                    row = _make_failed_row(ci_ms, h, ms_to_s(ci_ms) * h, str(exc), mode=mode)
                rows.append(row)
                _update_best_convergence_time(sweep_abort_state, row)
                completed += 1
                status = "OK" if row["status"] == "success" else "ABRT" if row["status"] == "aborted" else "FAIL"
                ok_count += int(status == "OK")
                aborted_count += int(status == "ABRT")
                failed_count += int(status == "FAIL")
                display_index = progress_offset + completed
                if progress_style == "full":
                    print(_progress_line(display_index, displayed_total, status, ci_ms, h, row, mode_suffix))
                elif completed % 10 == 0 or completed == len(jobs):
                    print(
                        _compact_progress_line(
                            display_index,
                            displayed_total,
                            ok_count,
                            aborted_count,
                            failed_count,
                            ci_ms,
                            h,
                            row,
                            mode_suffix,
                        )
                    )

    try:
        sweep_abort_state.unlink()
    except FileNotFoundError:
        pass
    return rows

def sweep_control_intervals(
    n_links: int,
    control_interval_start_ms: int,
    control_interval_stop_ms: int,
    control_interval_step_ms: int,
    horizon_start: int,
    horizon_stop: int,
    horizon_step: int,
    workers: int = 1,
    progress_total: int | None = None,
    progress_offset: int = 0,
    progress_style: str = "full",
    output_directory: Optional[Path] = None,
) -> Path:
    """Run the 2D control-interval × horizon sweep and save dual-mode summary CSVs."""
    sweep_root = _resolve_sweep_root(n_links, output_directory)
    sweep_root.mkdir(parents=True, exist_ok=True)

    control_intervals = list(range(control_interval_start_ms, control_interval_stop_ms + 1, control_interval_step_ms))
    horizons = list(range(horizon_start, horizon_stop + 1, horizon_step))
    jobs = [(n_links, ci, h, sweep_root) for ci in control_intervals for h in horizons]
    random.shuffle(jobs)
    jobs_per_pass = len(jobs)
    dual_mode = True
    skip_deadline_pass = _skip_deadline_enforced_pass_for_link_count(n_links)
    pass_count = 2 if not skip_deadline_pass else 1
    total_jobs = jobs_per_pass * pass_count if dual_mode else jobs_per_pass
    displayed_total = int(progress_total) if progress_total is not None else total_jobs
    progress_offset = max(0, int(progress_offset))

    sweep_abort_state = sweep_root / ".best_conv_s.txt"

    _print_sweep_setup_summary(
        n_links=n_links,
        control_intervals=control_intervals,
        horizons=horizons,
        workers=workers,
        pass_count=pass_count,
        total_jobs=total_jobs,
        progress_style=progress_style,
        skip_deadline_pass=skip_deadline_pass,
    )

    feasible_root = get_mode_sweep_output_directory(n_links, "feasible", sweep_root=sweep_root)
    nonfeasible_root = get_mode_sweep_output_directory(n_links, "nonfeasible", sweep_root=sweep_root)
    feasible_root.mkdir(parents=True, exist_ok=True)
    nonfeasible_root.mkdir(parents=True, exist_ok=True)

    feasible_csv = get_mode_sweep_summary_csv_path(n_links, "feasible", sweep_root=sweep_root)
    nonfeasible_csv = get_mode_sweep_summary_csv_path(n_links, "nonfeasible", sweep_root=sweep_root)

    if skip_deadline_pass:
        if feasible_csv.exists():
            feasible_csv.unlink()
        print(
            "\n── Real Time Feasible pass ──\n"
            "Skipped due to predicted infeasibility for 7+ pendulums.\n"
            f"To enable it again, run with `{ENABLE_DEADLINE_PASS_5PLUS_ENV}=1 make full{n_links}` "
            f"or `{ENABLE_DEADLINE_PASS_5PLUS_ENV}=1 make test{n_links}`."
        )
    else:
        print("\n── Real Time Feasible pass ──")
        feasible_rows = _run_sweep_pass(
            [(n_links, ci, h, feasible_root) for _n, ci, h, _root in jobs],
            workers, sweep_abort_state, displayed_total, progress_offset,
            force_deadline=True, mode_label="deadline_enforced",
            progress_style=progress_style,
        )
        feasible_csv = save_sweep_summary_csv(
            feasible_rows, feasible_root, filename="control_interval_sweep_summary.csv",
        )
        print(f"Real Time Feasible sweep saved to {feasible_csv}")

    print("\n── Non Real Time Feasible pass ──")
    nonfeasible_rows = _run_sweep_pass(
        [(n_links, ci, h, nonfeasible_root) for _n, ci, h, _root in jobs],
        workers,
        sweep_abort_state,
        displayed_total,
        progress_offset + (0 if skip_deadline_pass else jobs_per_pass),
        force_deadline=False,
        mode_label="unbounded",
        progress_style=progress_style,
        clear_abort_state=False,
    )
    nonfeasible_csv = save_sweep_summary_csv(
        nonfeasible_rows, nonfeasible_root, filename="control_interval_sweep_summary.csv",
    )
    print(f"Non Real Time Feasible sweep saved to {nonfeasible_csv}")

    print(f"Dual-mode sweep complete for {pendulum_folder_name(n_links)}.")
    return sweep_root


# ---------------------------------------------------------------------------
# Re-run top rows to generate CSVs for GIF rendering
# ---------------------------------------------------------------------------

def _ensure_top_row_csvs(
    rows: List[Dict[str, Any]],
    n_links: int,
    sweep_dir: Path,
    force_deadline: Optional[bool] = None,
    verbose: bool = True,
) -> None:
    """Re-simulate the top scored rows that lack a saved time-series CSV.

    Sweep jobs run with save_csv=False for speed.  The GIF generator needs
    time-series data, so we re-run only the handful of winners here.
    """
    from scoring import get_top_rows

    top = get_top_rows(rows, limit=3)
    missing = [r for r in top if not str(r.get("csv_path", "")).strip() or not Path(str(r["csv_path"])).is_file()]
    if not missing:
        return

    # Before re-simulating, check if the time-series CSV already exists on disk at
    # the expected location (e.g. from a previous make resultsN run where the
    # source CSV was not updated).  Adopt the path without re-running.
    still_missing = []
    for row in missing:
        ci_ms = int(row["control_interval_ms"])
        horizon = int(row["horizon"])
        expected = sweep_dir / format_control_interval_directory_name(ci_ms, horizon) / "time_series.csv"
        if expected.is_file():
            row["csv_path"] = str(expected)
        else:
            still_missing.append(row)
    missing = still_missing

    if not missing:
        return

    if verbose:
        print(f"Re-running {len(missing)} top rows to generate time-series CSVs for animation...")
    else:
        print(f"Generating time-series CSVs for {len(missing)} top rows...")
    for index, row in enumerate(missing, 1):
        ci_ms = int(row["control_interval_ms"])
        horizon = int(row["horizon"])
        job_dir = sweep_dir / format_control_interval_directory_name(ci_ms, horizon)
        job_dir.mkdir(parents=True, exist_ok=True)
        try:
            params = build_runtime_parameters(
                n_links,
                horizon_override=horizon,
                control_interval_override_s=ms_to_s(ci_ms),
            )
            result = execute_closed_loop(
                params=params,
                output_directory=job_dir,
                save_visuals=False,
                save_animation=False,
                print_steps=False,
                print_summary=False,
                quiet=True,
                summary_only=False,
                save_csv=True,
                collect_aux=False,
                solver_cache_root=SWEEP_SOLVER_CACHE_ROOT,
                force_deadline=force_deadline,
                native_output_already_suppressed=False,
            )
            if result["csv_path"] is not None:
                row["csv_path"] = str(result["csv_path"])
                print(f"  [{index}/{len(missing)}] ci={ci_ms}ms h={horizon} — CSV saved")
            else:
                print(f"  [{index}/{len(missing)}] ci={ci_ms}ms h={horizon} — no CSV produced")
        except Exception as exc:
            print(f"  [{index}/{len(missing)}] ci={ci_ms}ms h={horizon} — failed: {exc}")


# ---------------------------------------------------------------------------
# Analysis (re-score + report from existing CSV)
# ---------------------------------------------------------------------------

def _analyze_single_csv(
    summary_csv: Path,
    output_dir: Path,
    n_links: int,
    mode_label: str = "",
    force_deadline: Optional[bool] = None,
    verbose: bool = True,
    render_artifacts: bool = True,
    revalidate: bool = True,
    fallback_summary_csv: Optional[Path] = None,
) -> Optional[Dict[str, Any]]:
    """Score one sweep CSV and generate its reports, plots, and GIF.

    Returns the scoring metadata dict, or None if the CSV is missing/empty.
    """
    if not summary_csv.exists():
        print(f"No sweep summary found at {summary_csv}.")
        return None

    rows = load_sweep_summary_csv(summary_csv)
    if not rows:
        print(f"Sweep summary at {summary_csv} is empty.")
        return None

    output_dir.mkdir(parents=True, exist_ok=True)

    _enrich_sweep_rows(rows, n_links)
    fallback_rows: Optional[List[Dict[str, Any]]] = None
    if fallback_summary_csv is not None and fallback_summary_csv.exists():
        fallback_rows = load_sweep_summary_csv(fallback_summary_csv)
        if fallback_rows:
            _enrich_sweep_rows(fallback_rows, n_links)
    if revalidate:
        revalidation_stats = _revalidate_top_candidates(
            rows,
            n_links,
            output_dir,
            force_deadline=force_deadline,
            verbose=verbose,
            fallback_rows=fallback_rows,
        )
        if revalidation_stats is None:
            revalidation_stats = {"selected_count": 0, "borrowed_count": 0}
    else:
        revalidation_stats = {"selected_count": 0, "borrowed_count": 0}
        if verbose:
            print("Skipping serial revalidation; using current analyzed sweep rows.")
    scoring_metadata = compute_control_interval_score(rows)
    if mode_label:
        scoring_metadata["mode_label"] = mode_label
    save_sweep_summary_csv(rows, output_dir)

    if render_artifacts:
        report_path = save_control_interval_sweep_summary_markdown(rows, output_dir, n_links, scoring_metadata)
        if verbose:
            print(f"Report written to {report_path}")

        metrics_plot = plot_top3_metrics_vs_horizon(rows, output_dir, n_links, scoring_metadata)
        if verbose:
            print(f"Metrics plot saved to {metrics_plot}")

        summary_plot = plot_top3_summary(rows, output_dir, n_links, scoring_metadata)
        if verbose:
            print(f"Summary plot saved to {summary_plot}")

        landscape_plot = plot_control_interval_sweep_landscape(rows, output_dir, n_links, scoring_metadata)
        if verbose:
            print(f"Landscape plot saved to {landscape_plot}")

        tradeoff_plot = plot_control_interval_sweep_tradeoffs(rows, output_dir, n_links, scoring_metadata)
        if verbose:
            print(f"Tradeoff plot saved to {tradeoff_plot}")

        _ensure_top_row_csvs(rows, n_links, output_dir, force_deadline=force_deadline, verbose=verbose)
        save_sweep_summary_csv(rows, output_dir)  # persist updated csv_path values in subdirectory copy
        # Also write csv_path values back to the source CSV so subsequent make resultsN
        # runs see the paths and skip re-running the top-row simulations.
        save_sweep_summary_csv(rows, summary_csv.parent, filename=summary_csv.name)
        gif_path = save_top_control_interval_gif(rows, output_dir, n_links, scoring_metadata)
        if verbose:
            print(f"Animation saved to {gif_path}")
        else:
            print(f"Saved sweep artifacts under {output_dir}")
    else:
        print(f"Saved analyzed sweep summary under {output_dir}")

    recommended = scoring_metadata.get("recommended_row")
    label = f" ({mode_label})" if mode_label else ""
    strict_count = int(scoring_metadata.get("strict_candidate_count", 0) or 0)
    print(f"Strict feasible rows{label}: {strict_count}/{len(rows)}")
    if recommended is not None:
        print(
            f"Winner{label}: {int(recommended['control_interval_ms'])} ms, "
            f"H={int(recommended['horizon'])}, "
            f"mode={scoring_metadata['scoring_mode']}, "
            f"score={float(recommended['score']):.4f}"
        )
    else:
        print(f"No scoreable row found{label}.")

    if mode_label:
        _print_sweep_analysis_summary(
            mode_label=mode_label,
            rows=rows,
            scoring_metadata=scoring_metadata,
            revalidation_stats=revalidation_stats,
        )

    return scoring_metadata


def analyze_control_interval_sweep(
    n_links: int,
    output_directory: Optional[Path] = None,
    verbose: bool = True,
    render_artifacts: bool = True,
    revalidate: bool = True,
) -> Optional[Dict[str, Any]]:
    """Re-read the sweep CSV(s), apply scoring, and regenerate all reports and plots.

    Analyze both mode CSVs and regenerate reports under Tuning/Sweep plus Results.
    """
    sweep_dir = _resolve_sweep_root(n_links, output_directory)
    feasible_csv = get_mode_sweep_summary_csv_path(n_links, "feasible", sweep_root=sweep_dir)
    nonfeasible_csv = get_mode_sweep_summary_csv_path(n_links, "nonfeasible", sweep_root=sweep_dir)

    if not feasible_csv.exists() and not nonfeasible_csv.exists():
        print(f"No sweep data found for {n_links} links. Run `make sweep{n_links}` first.")
        return None

    feasible_meta = None
    nonfeasible_meta = None

    if feasible_csv.exists():
        print("\n── Analyzing deadline-enforced sweep ──")
        feasible_dir = get_mode_sweep_output_directory(n_links, "feasible", sweep_root=sweep_dir)
        feasible_meta = _analyze_single_csv(
            feasible_csv,
            feasible_dir,
            n_links,
            mode_label="deadline_enforced",
            force_deadline=True,
            verbose=verbose,
            render_artifacts=render_artifacts,
            revalidate=revalidate,
            fallback_summary_csv=nonfeasible_csv if nonfeasible_csv.exists() else None,
        )

    if nonfeasible_csv.exists():
        print("\n── Analyzing unbounded sweep ──")
        nonfeasible_dir = get_mode_sweep_output_directory(n_links, "nonfeasible", sweep_root=sweep_dir)
        nonfeasible_meta = _analyze_single_csv(
            nonfeasible_csv,
            nonfeasible_dir,
            n_links,
            mode_label="unbounded",
            force_deadline=False,
            verbose=verbose,
            render_artifacts=render_artifacts,
            revalidate=revalidate,
        )

    if render_artifacts and (feasible_meta is not None or nonfeasible_meta is not None):
        try:
            results_dir = pendulum_results_directory(n_links) if output_directory is None else sweep_dir
            results_dir.mkdir(parents=True, exist_ok=True)
            comparison_gif = save_comparison_gif(
                feasible_meta or {},
                nonfeasible_meta or {},
                results_dir,
                n_links,
            )
            if verbose:
                print(f"Comparison animation saved to {comparison_gif}")
        except Exception as exc:
            print(f"Warning: failed to save comparison GIF: {exc}")

    if feasible_meta and feasible_meta.get("recommended_row"):
        return feasible_meta
    return nonfeasible_meta


# ---------------------------------------------------------------------------
# Run-from-winner helpers
# ---------------------------------------------------------------------------

def _load_and_score_csv(csv_path: Path, n_links: int) -> Optional[Dict[str, Any]]:
    """Load a sweep CSV, enrich, score, and return metadata (or None)."""
    if not csv_path.exists():
        return None
    rows = load_sweep_summary_csv(csv_path)
    if not rows:
        return None
    _enrich_sweep_rows(rows, n_links)
    return compute_control_interval_score(rows)


def _normalize_sweep_selector(mode: str) -> str:
    """Map public mode selectors onto the persisted CSV suffixes."""
    return mode_csv_suffix(mode)


def get_best_sweep_parameters(
    n_links: int,
    mode: str = "deadline_enforced",
    strict: bool = False,
) -> Tuple[SimulationParams, Dict[str, Any]]:
    """Read the sweep CSV and return (params_for_winner, winner_row).

    Always uses the dual-mode sweep CSVs. When ``strict=False``, a feasible
    lookup falls back to nonfeasible and vice versa.
    """
    preferred_mode = _normalize_sweep_selector(mode)
    preferred = get_mode_sweep_summary_csv_path(n_links, preferred_mode)

    if strict:
        csv_candidates = [preferred]
    else:
        fallback_mode = "nonfeasible" if preferred_mode == "feasible" else "feasible"
        fallback = get_mode_sweep_summary_csv_path(n_links, fallback_mode)
        csv_candidates = [preferred, fallback]

    for csv_path in csv_candidates:
        meta = _load_and_score_csv(csv_path, n_links)
        if meta and meta.get("recommended_row"):
            best = meta["recommended_row"]
            params = build_runtime_parameters(
                n_links,
                horizon_override=int(best["horizon"]),
                control_interval_override_s=float(best["control_interval_s"]),
            )
            return params, best

    raise FileNotFoundError(
        f"No sweep data with a viable winner for {n_links} links ({mode}). Run `make sweep{n_links}` first."
    )


def run_best_from_sweep(
    n_links: int,
    output_directory: Optional[Path] = None,
    mode: str = "deadline_enforced",
    print_steps: bool = True,
    allow_missing_winner: bool = False,
    strict_mode: bool = False,
) -> None:
    """Run the sweep winner and save outputs to the given directory (or default).

    When ``strict_mode=True``, only the requested mode's CSV is consulted — no
    cross-mode fallback.  Set this when running each mode independently.

    Without an explicit output_directory, outputs are saved under Results/Feasible
    or Results/Nonfeasible.
    """
    try:
        params, best = get_best_sweep_parameters(n_links, mode=mode, strict=strict_mode)
    except (FileNotFoundError, RuntimeError) as exc:
        if not allow_missing_winner:
            raise
        print(f"Skipping sweep winner run for {n_links} links: {exc}")
        return

    if output_directory is not None:
        resolved_output_directory = output_directory
    else:
        resolved_output_directory = pendulum_results_mode_directory(
            n_links,
            best.get("mode", mode),
        )
        resolved_output_directory.mkdir(parents=True, exist_ok=True)

    mode_str = best.get("mode", "")
    mode_display = f" ({mode_str})" if mode_str else ""
    print(
        f"Running sweep winner{mode_display}: {int(best['control_interval_ms'])} ms, "
        f"H={int(best['horizon'])}, score={float(best['score']):.4f}"
    )

    # Use the same deadline setting as the sweep that produced this winner
    force_deadline = True if best.get("mode") == "deadline_enforced" else (
        False if best.get("mode") == "unbounded" else None
    )
    execute_closed_loop(
        params=params,
        output_directory=resolved_output_directory,
        save_visuals=True,
        save_animation=True,
        print_steps=print_steps,
        print_summary=True,
        force_deadline=force_deadline,
    )


def run_best_from_sweep_all_modes(
    n_links: int,
    print_steps: bool = True,
    allow_missing_winner: bool = False,
) -> None:
    """Run sweep winners for all applicable modes and save to mode subdirectories.

    Runs real_time and unconstrained winners in separate Results/ subdirectories.
    """
    for mode in ("feasible", "nonfeasible"):
        print(f"\n{'─' * 60}")
        print(f"  Best-run: {mode_display_name(mode)}")
        print(f"{'─' * 60}")
        run_best_from_sweep(
            n_links,
            mode=mode,
            print_steps=print_steps,
            allow_missing_winner=True,
            strict_mode=True,
        )


def run_profile_all_modes(
    n_links: int,
    print_steps: bool = True,
) -> None:
    """Run the current profiles.json configuration and save to mode subdirectories.

    Runs both unconstrained and deadline-enforced variants. When the unconstrained
    run also satisfies the deadline, both runs are ranked with the sweep scoring
    formula and the better run is mirrored into the Real Time Feasible directory.
    """
    params = build_runtime_parameters(n_links)
    ci_ms = params.t_step * 1000.0

    # --- Non Real Time Feasible run (unconstrained) ---
    nonfeasible_dir = pendulum_results_mode_directory(n_links, "nonfeasible")
    nonfeasible_dir.mkdir(parents=True, exist_ok=True)
    print(f"\n{'─' * 60}")
    print(f"  Run: {mode_display_name('nonfeasible')}")
    print(f"{'─' * 60}")
    print(
        f"Running with current profile: dt={params.t_step:.3f}s, H={params.n_horizon}, "
        "deadline=unconstrained"
    )
    unconstrained_result = execute_closed_loop(
        params=params,
        output_directory=nonfeasible_dir,
        save_visuals=True,
        save_animation=True,
        print_steps=print_steps,
        print_summary=True,
        force_deadline=False,
    )
    nonfeasible_csv = nonfeasible_dir / "time_series.csv"
    nonfeasible_row = _build_result_summary_row(
        control_interval_ms=int(round(ci_ms)),
        horizon=params.n_horizon,
        params=params,
        result=unconstrained_result,
        mode=mode_internal_name("nonfeasible"),
        csv_path=str(nonfeasible_csv) if nonfeasible_csv.is_file() else "",
    )
    _print_run_mode_summary("nonfeasible", nonfeasible_row)

    # --- Real Time Feasible run ---
    timing = unconstrained_result.get("timing_metrics", {})
    missed = int(timing.get("missed_deadlines", 1))
    max_ms = float(timing.get("max_ms", float("inf")))
    is_real_time_safe = (missed == 0 and max_ms < ci_ms)

    feasible_dir = pendulum_results_mode_directory(n_links, "feasible")
    feasible_dir.mkdir(parents=True, exist_ok=True)
    print(f"\n{'─' * 60}")
    print(f"  Run: {mode_display_name('feasible')}")
    print(f"{'─' * 60}")
    print(
        f"Running with current profile: dt={params.t_step:.3f}s, H={params.n_horizon}, "
        "deadline=enforced"
    )
    # Rendering the first run leaves many plot objects behind. Without this, a garbage
    # collection that scans them can pause the loop for longer than a control interval.
    gc.collect()
    gc.freeze()
    feasible_result = execute_closed_loop(
        params=params,
        output_directory=feasible_dir,
        save_visuals=False,
        save_animation=False,
        print_steps=print_steps,
        print_summary=True,
        force_deadline=True,
    )
    gc.unfreeze()
    feasible_timing = feasible_result.get("timing_metrics", {})
    feasible_missed = int(feasible_timing.get("missed_deadlines", 1))
    placeholder_path = feasible_dir / "no_real_time_feasible_solution.png"
    if feasible_missed > 0:
        print(f"\n  Real Time Feasible run missed {feasible_missed} deadline(s).")
        save_placeholder_artifact("No real time feasible solution found.", placeholder_path)
    else:
        placeholder_path.unlink(missing_ok=True)
    # Always render this run, so results from an earlier controller are never left in place.
    postprocess_saved_csv(
        n_links=n_links,
        output_directory=feasible_dir,
        save_animation=True,
    )

    feasible_csv = feasible_dir / "time_series.csv"
    feasible_row = _build_result_summary_row(
        control_interval_ms=int(round(ci_ms)),
        horizon=params.n_horizon,
        params=params,
        result=feasible_result,
        mode=mode_internal_name("feasible"),
        csv_path=str(feasible_csv) if feasible_csv.is_file() else "",
    )
    _print_run_mode_summary("feasible", feasible_row)

    if is_real_time_safe:
        promoted_row = dict(nonfeasible_row)
        promoted_row["mode"] = mode_internal_name("feasible")
        promoted_row["candidate_source"] = "nonfeasible"

        scored_rows = [dict(feasible_row), promoted_row]
        scored_rows[0]["candidate_source"] = "feasible"
        comparison = compute_control_interval_score(scored_rows)
        recommended_row = comparison.get("recommended_row")
        feasible_candidate = scored_rows[0]
        promoted_candidate = scored_rows[1]
        feasible_is_scoreable = int(float(feasible_candidate.get("strict_feasible", 0) or 0)) == 1
        promoted_is_scoreable = int(float(promoted_candidate.get("strict_feasible", 0) or 0)) == 1

        scoreable_rows = [
            row
            for row in scored_rows
            if int(float(row.get("strict_feasible", 0) or 0)) == 1
            and math.isfinite(float(row.get("score", float("nan"))))
        ]
        if scoreable_rows:
            recommended_row = min(
                scoreable_rows,
                key=lambda row: (
                    float(row["score"]),
                    float(row["convergence_time_s"]),
                    -float(row.get("balance_fraction", 0.0) or 0.0),
                    int(row["control_interval_ms"]),
                    int(row["horizon"]),
                ),
            )

        if len(scoreable_rows) == 1:
            recommended_source = str(scoreable_rows[0].get("candidate_source", "feasible"))
        elif promoted_is_scoreable and not feasible_is_scoreable:
            recommended_row = promoted_candidate
            recommended_source = "nonfeasible"
        elif feasible_is_scoreable and not promoted_is_scoreable:
            recommended_row = feasible_candidate
            recommended_source = "feasible"
        else:
            recommended_source = (
                str(recommended_row.get("candidate_source", "feasible"))
                if isinstance(recommended_row, dict)
                else "feasible"
            )

        print(
            f"\n  Non Real Time Feasible run is also real-time safe "
            f"(max={max_ms:.2f}ms < CI={ci_ms:.2f}ms, 0 missed deadlines)."
        )
        _print_feasible_candidate_ranking(feasible_candidate, promoted_candidate, recommended_source)

        if recommended_source == "nonfeasible":
            copied = _replace_directory_artifacts(nonfeasible_dir, feasible_dir)
            print(
                f"  Using {mode_display_name('nonfeasible')} artifacts as "
                f"{mode_display_name('feasible')}."
            )
            print(f"  Copied {copied} artifact(s) to {feasible_dir}")

    # --- Comparison GIF ---
    results_dir = pendulum_results_directory(n_links)
    results_dir.mkdir(parents=True, exist_ok=True)
    feasible_csv = feasible_dir / "time_series.csv"
    nonfeasible_csv = nonfeasible_dir / "time_series.csv"
    _feasible_meta = _build_comparison_gif_meta(feasible_dir, feasible_csv, params)
    _nonfeasible_meta = _build_comparison_gif_meta(nonfeasible_dir, nonfeasible_csv, params)
    if _feasible_meta is not None or _nonfeasible_meta is not None:
        print(f"\n  Saving comparison GIF → {results_dir / 'control_interval_comparison.gif'}")
        save_comparison_gif(
            feasible_meta=_feasible_meta,
            nonfeasible_meta=_nonfeasible_meta,
            output_dir=results_dir,
            n_links=n_links,
        )
