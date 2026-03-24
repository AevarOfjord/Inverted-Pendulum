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
import math
import os
import random
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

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
    get_output_directory,
)
from template_mpc import template_mpc
from constants import (
    DUAL_MODE_MIN_LINKS,
    MIN_FEASIBLE_ROWS_BEFORE_SKIP_UNBOUNDED,
    SWEEP_BALANCE_HOLD_TIME_S,
    SWEEP_EARLY_ABORT_CAP_S,
    SWEEP_EARLY_ABORT_GRACE_S,
    SWEEP_MAX_SOLVE_TIME_S,
    SWEEP_MAX_SOLVE_TIME_8LINK_S,
)
from utils import ms_to_s, pendulum_folder_name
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
SWEEP_SOLVER_CACHE_ROOT = PROJECT_ROOT / ".cache" / "acados_solver_cache"
ENABLE_DEADLINE_PASS_5PLUS_ENV = "ENABLE_DEADLINE_ENFORCED_SWEEP_5PLUS"
DEADLINE_REVALIDATION_CANDIDATE_LIMIT = 8


# ---------------------------------------------------------------------------
# Directory helpers
# ---------------------------------------------------------------------------

def get_sweep_output_directory(n_links: int) -> Path:
    """Root output directory for all sweep runs for this link count."""
    return PROJECT_ROOT / "data" / "tests" / pendulum_folder_name(n_links)


def get_control_interval_sweep_output_directory(n_links: int) -> Path:
    """Return the directory where the sweep summary CSV and reports are written."""
    return get_sweep_output_directory(n_links)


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
        "peak_cart_accel_m_s2": nan,
        "rms_cart_accel_m_s2": nan,
        "control_effort_l1": nan,
        "max_accel_utilization": nan,
        "peak_derived_force_N": nan,
        "rms_derived_force_N": nan,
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
    if force_deadline is False:
        return "unbounded"
    return "deadline_enforced" if n_links < DUAL_MODE_MIN_LINKS else "unbounded"


def _classify_failure_reason(error_message: str) -> str:
    """Collapse detailed exception text into a compact failure category."""
    message = error_message.lower().strip()
    if not message:
        return "none"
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
        return "early_abort_slow_convergence"
    if "early_abort_max_solve_time" in message:
        return "early_abort_max_solve_time"
    if "track_limit_exceeded" in message or "early_abort_cart_limit" in message:
        return "track_limit_exceeded"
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
        "peak_cart_accel_m_s2",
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
            derived_forces = np.asarray([float(_row.get("derived_force_N", float("nan"))) for _row in _rows[1:]], dtype=float)
            control = compute_control_metrics(inputs, params, derived_forces=derived_forces)
            retry_count = int(float(row.get("retry_count", 0) or 0))

            row["solve_time_std_ms"] = timing["solve_time_std_ms"]
            row["deadline_margin_min_ms"] = timing["deadline_margin_min_ms"]
            row["p95_deadline_ratio"] = timing["p95_deadline_ratio"]
            row["max_deadline_ratio"] = timing["max_deadline_ratio"]
            row["deadline_overrun_rate"] = timing["deadline_overrun_rate"]
            row["deadline_overrun_total_ms"] = timing["deadline_overrun_total_ms"]
            row["retry_rate"] = float(retry_count / max(1, inputs.size))
            row["peak_cart_accel_m_s2"] = control["peak_cart_accel_m_s2"]
            row["rms_cart_accel_m_s2"] = control["rms_cart_accel_m_s2"]
            row["control_effort_l1"] = control["control_effort_l1"]
            row["max_accel_utilization"] = control["max_accel_utilization"]
            row["peak_derived_force_N"] = control["peak_derived_force_N"]
            row["rms_derived_force_N"] = control["rms_derived_force_N"]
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
    # Suppress all acados/CasADi noise (version warnings, SQP_RTI messages).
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

        mode = _resolve_sweep_mode(n_links, force_deadline)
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
            # N1: expose the actual OCP cart constraint so scoring uses it instead of
            # the global TRACK_HALF_LENGTH_M sentinel (visualization-only).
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
            # N4: total number of solver retries across the simulation
            "retry_count": int(result.get("total_retries", 0)),
            "retry_rate": float(result.get("retry_metrics", {}).get("retry_rate", 0.0)),
            "peak_cart_accel_m_s2": result["control_metrics"]["peak_cart_accel_m_s2"],
            "rms_cart_accel_m_s2": result["control_metrics"]["rms_cart_accel_m_s2"],
            "control_effort_l1": result["control_metrics"]["control_effort_l1"],
            "max_accel_utilization": result["control_metrics"]["max_accel_utilization"],
            "peak_derived_force_N": result["control_metrics"]["peak_derived_force_N"],
            "rms_derived_force_N": result["control_metrics"]["rms_derived_force_N"],
            "rms_cart_position_m": trajectory["rms_cart_position_m"],
            "max_cart_utilization": trajectory["max_cart_utilization"],
            "balance_hold_time_s": params.balance_hold_time_s,
            "first_balance_time_s": convergence["first_balance_time_s"],
            "balance_fraction": convergence["balance_fraction"],
            "balance_entry_count": int(convergence["balance_entry_count"]),
            "balance_exit_count": int(convergence["balance_exit_count"]),
            "final_hold_duration_s": convergence["final_hold_duration_s"],
            "csv_path": str(result["csv_path"]) if result["csv_path"] is not None else "",
            "failure_category": failure_category,
            "score": float("nan"),
            "rank": float("nan"),
            "is_recommended": 0,
            "strict_feasible": 0,
            "relaxed_feasible": 0,
            "exclusion_reason": "",
            "ranking_mode": "",
        }
    finally:
        os.dup2(old_stdout, 1)
        os.dup2(old_stderr, 2)
        os.close(old_stdout)
        os.close(old_stderr)


def _result_to_summary_row(
    *,
    control_interval_ms: int,
    horizon: int,
    horizon_time_s: float,
    mode: str,
    params: SimulationParams,
    result: Dict[str, Any],
) -> Dict[str, Any]:
    """Build a success/aborted sweep-summary row from one closed-loop result."""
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
        "control_interval_s": ms_to_s(control_interval_ms),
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
        "peak_cart_accel_m_s2": result["control_metrics"]["peak_cart_accel_m_s2"],
        "rms_cart_accel_m_s2": result["control_metrics"]["rms_cart_accel_m_s2"],
        "control_effort_l1": result["control_metrics"]["control_effort_l1"],
        "max_accel_utilization": result["control_metrics"]["max_accel_utilization"],
        "peak_derived_force_N": result["control_metrics"]["peak_derived_force_N"],
        "rms_derived_force_N": result["control_metrics"]["rms_derived_force_N"],
        "rms_cart_position_m": trajectory["rms_cart_position_m"],
        "max_cart_utilization": trajectory["max_cart_utilization"],
        "balance_hold_time_s": params.balance_hold_time_s,
        "first_balance_time_s": convergence["first_balance_time_s"],
        "balance_fraction": convergence["balance_fraction"],
        "balance_entry_count": int(convergence["balance_entry_count"]),
        "balance_exit_count": int(convergence["balance_exit_count"]),
        "final_hold_duration_s": convergence["final_hold_duration_s"],
        "csv_path": str(result["csv_path"]) if result["csv_path"] is not None else "",
        "failure_category": failure_category,
        "score": float("nan"),
        "rank": float("nan"),
        "is_recommended": 0,
        "strict_feasible": 0,
        "relaxed_feasible": 0,
        "exclusion_reason": "",
        "ranking_mode": "",
    }


def _revalidate_top_candidates(
    rows: List[Dict[str, Any]],
    n_links: int,
    sweep_dir: Path,
    force_deadline: Optional[bool],
    verbose: bool = True,
) -> None:
    """Re-run the best converged candidates serially to remove parallel-load timing noise."""
    candidates = [
        row for row in rows
        if str(row.get("status")) == "success"
        and int(float(row.get("converged", 0) or 0)) == 1
    ]
    if not candidates:
        return

    candidates.sort(
        key=lambda row: (
            int(float(row.get("missed_deadlines", 0) or 0)),
            float(row.get("convergence_time_s", float("inf"))),
            float(row.get("p95_solve_ms", float("inf"))),
            int(float(row.get("control_interval_ms", 0) or 0)),
            int(float(row.get("horizon", 0) or 0)),
        )
    )
    selected = candidates[:DEADLINE_REVALIDATION_CANDIDATE_LIMIT]
    mode_label = "deadline-enforced" if force_deadline is True else "unbounded" if force_deadline is False else "single-mode"
    if verbose:
        print(f"Revalidating {len(selected)} {mode_label} candidate rows serially...")

    for index, row in enumerate(selected, 1):
        ci_ms = int(float(row["control_interval_ms"]))
        horizon = int(float(row["horizon"]))
        try:
            params = build_runtime_parameters(
                n_links,
                horizon_override=horizon,
                control_interval_override_s=ms_to_s(ci_ms),
            )
            result = execute_closed_loop(
                params=params,
                output_directory=sweep_dir / format_control_interval_directory_name(ci_ms, horizon),
                save_visuals=False,
                save_animation=False,
                print_steps=False,
                print_summary=False,
                quiet=True,
                summary_only=True,
                save_csv=False,
                collect_aux=False,
                solver_cache_root=SWEEP_SOLVER_CACHE_ROOT,
                force_deadline=force_deadline,
                native_output_already_suppressed=False,
            )
            refreshed = _result_to_summary_row(
                control_interval_ms=ci_ms,
                horizon=horizon,
                horizon_time_s=ms_to_s(ci_ms) * horizon,
                mode=_resolve_sweep_mode(n_links, force_deadline),
                params=params,
                result=result,
            )
            csv_path = str(row.get("csv_path", "")).strip()
            if csv_path:
                refreshed["csv_path"] = csv_path
            row.clear()
            row.update(refreshed)
            if verbose:
                print(
                    f"  [{index}/{len(selected)}] ci={ci_ms}ms h={horizon} "
                    f"-> misses={row['missed_deadlines']} p95={float(row['p95_solve_ms']):.2f}ms"
                )
        except Exception as exc:
            if verbose:
                print(f"  [{index}/{len(selected)}] ci={ci_ms}ms h={horizon} -> revalidation failed: {exc}")


# ---------------------------------------------------------------------------
# Multi-job sweep runner
# ---------------------------------------------------------------------------

def _format_conv(row: Dict[str, Any]) -> str:
    conv_t = float(row.get("convergence_time_s", float("nan")))
    if not math.isnan(conv_t):
        return f"conv={conv_t:.2f}s"

    status = str(row.get("status", ""))
    if status == "aborted":
        category = str(row.get("failure_category") or "")
        reason = category.replace("early_abort_", "").replace("solver_status_", "status")
        if reason == "unexpected_error":
            # Show the raw exception text so we can see what actually went wrong
            raw = str(row.get("error_message") or "").strip()
            snippet = raw.split("\n")[0][:60].strip()
            reason = f"unexpected: {snippet}" if snippet else "unexpected_error"
        return f"no conv [{reason}]"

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
    suffix = f" [{', '.join(parts)}]" if parts else ""
    return f"no conv{suffix}"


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
    return (
        f"  [{display_index:3d}/{displayed_total}] {status:4s}  "
        f"ci={ci_ms:3d}ms  h={horizon:2d}  "
        f"{_format_conv(row)}{mode_suffix}"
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
    return (
        f"  [{display_index:3d}/{displayed_total}]"
        f" ok={ok_count:3d} abrt={aborted_count:3d} fail={failed_count:3d}"
        f"  last=ci={ci_ms:3d}ms h={horizon:2d} {_format_conv(row)}{mode_suffix}"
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

    mode_suffix = f"  ({mode_label})" if mode_label else ""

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
) -> Path:
    """Run the 2D control-interval × horizon sweep and save summary CSVs.

    Produces two CSVs for all link counts: one deadline-enforced pass and one
    unbounded pass (dual-mode for all).

    Returns the path to the sweep output directory.
    """
    sweep_root = get_sweep_output_directory(n_links)
    sweep_root.mkdir(parents=True, exist_ok=True)

    control_intervals = list(range(control_interval_start_ms, control_interval_stop_ms + 1, control_interval_step_ms))
    horizons = list(range(horizon_start, horizon_stop + 1, horizon_step))
    jobs = [(n_links, ci, h, sweep_root) for ci in control_intervals for h in horizons]
    random.shuffle(jobs)
    jobs_per_pass = len(jobs)
    dual_mode = n_links >= DUAL_MODE_MIN_LINKS
    skip_deadline_pass = dual_mode and _skip_deadline_enforced_pass_for_link_count(n_links)
    pass_count = 2 if dual_mode and not skip_deadline_pass else 1
    total_jobs = jobs_per_pass * pass_count if dual_mode else jobs_per_pass
    displayed_total = int(progress_total) if progress_total is not None else total_jobs
    progress_offset = max(0, int(progress_offset))

    sweep_abort_state = sweep_root / ".best_conv_s.txt"

    if dual_mode:
        print(
            f"Sweep: {pendulum_folder_name(n_links)} — "
            f"{len(control_intervals)} intervals × {len(horizons)} horizons × {pass_count} mode"
            f"{'' if pass_count == 1 else 's'} = {total_jobs} jobs"
        )
        print(f"Workers: {workers}")

        feasible_csv = sweep_root / "control_interval_sweep_summary_feasible.csv"
        nonfeasible_csv = sweep_root / "control_interval_sweep_summary_nonfeasible.csv"
        feasible_count = 0

        if skip_deadline_pass:
            if feasible_csv.exists():
                feasible_csv.unlink()
            print(
                "\n── Deadline-enforced pass ──\n"
                "Skipped due to predicted infeasibility for 7+ pendulums.\n"
                f"To enable it again, run with `{ENABLE_DEADLINE_PASS_5PLUS_ENV}=1 make full{n_links}` "
                f"or `{ENABLE_DEADLINE_PASS_5PLUS_ENV}=1 make test{n_links}`."
            )
        else:
            # Pass 1: deadline-enforced
            print(f"\n── Deadline-enforced pass ──")
            feasible_rows = _run_sweep_pass(
                jobs, workers, sweep_abort_state, displayed_total, progress_offset,
                force_deadline=True, mode_label="deadline_enforced",
                progress_style=progress_style,
            )
            feasible_csv = save_sweep_summary_csv(
                feasible_rows, sweep_root, filename="control_interval_sweep_summary_feasible.csv",
            )
            print(f"Deadline-enforced sweep saved to {feasible_csv}")
            feasible_count = compute_control_interval_score([dict(row) for row in feasible_rows])["strict_candidate_count"]

        if False:  # unbounded pass always runs — both modes needed for comparison
            pass
        else:
            # Pass 2: unbounded
            print(f"\n── Unbounded pass ──")
            nonfeasible_rows = _run_sweep_pass(
                jobs,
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
                nonfeasible_rows, sweep_root, filename="control_interval_sweep_summary_nonfeasible.csv",
            )
            print(f"Unbounded sweep saved to {nonfeasible_csv}")

        print(f"Dual-mode sweep complete for {pendulum_folder_name(n_links)}.")
        return sweep_root
    else:
        print(
            f"Sweep: {pendulum_folder_name(n_links)} — "
            f"{len(control_intervals)} intervals × {len(horizons)} horizons = {total_jobs} jobs"
        )
        print(f"Workers: {workers}")

        rows = _run_sweep_pass(
            jobs, workers, sweep_abort_state, displayed_total, progress_offset,
            progress_style=progress_style,
        )
        summary_csv = save_sweep_summary_csv(rows, sweep_root)
        print(f"Sweep complete. Summary written to {summary_csv}")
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
    _revalidate_top_candidates(rows, n_links, summary_csv.parent, force_deadline=force_deadline, verbose=verbose)
    scoring_metadata = compute_control_interval_score(rows)
    if mode_label:
        scoring_metadata["mode_label"] = mode_label
    save_sweep_summary_csv(rows, output_dir)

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

    recommended = scoring_metadata.get("recommended_row")
    label = f" ({mode_label})" if mode_label else ""
    if recommended is not None:
        print(
            f"Winner{label}: {int(recommended['control_interval_ms'])} ms, "
            f"H={int(recommended['horizon'])}, "
            f"mode={scoring_metadata['scoring_mode']}, "
            f"score={float(recommended['score']):.4f}"
        )
    else:
        print(f"No scoreable row found{label}.")

    return scoring_metadata


def analyze_control_interval_sweep(
    n_links: int,
    output_directory: Optional[Path] = None,
    verbose: bool = True,
) -> Optional[Dict[str, Any]]:
    """Re-read the sweep CSV(s), apply scoring, and regenerate all reports and plots.

    Analyzes both dual-mode CSVs (feasible + nonfeasible) for all link counts.
    Returns the deadline-enforced scoring metadata (or the unbounded one if the
    deadline-enforced pass has no winner).
    """
    sweep_dir = output_directory if output_directory is not None else get_control_interval_sweep_output_directory(n_links)
    dual_mode = n_links >= DUAL_MODE_MIN_LINKS

    if dual_mode:
        feasible_csv = sweep_dir / "control_interval_sweep_summary_feasible.csv"
        nonfeasible_csv = sweep_dir / "control_interval_sweep_summary_nonfeasible.csv"

        if not feasible_csv.exists() and not nonfeasible_csv.exists():
            # Fall back to legacy single CSV
            legacy_csv = sweep_dir / "control_interval_sweep_summary.csv"
            if legacy_csv.exists():
                print(f"No dual-mode CSVs found, falling back to legacy single CSV.")
                return _analyze_single_csv(legacy_csv, sweep_dir, n_links, verbose=verbose)
            print(f"No sweep data found for {n_links} links. Run `make test{n_links}` first.")
            return None

        feasible_meta = None
        nonfeasible_meta = None

        if feasible_csv.exists():
            print(f"\n── Analyzing deadline-enforced sweep ──")
            feasible_dir = sweep_dir / "feasible"
            feasible_meta = _analyze_single_csv(
                feasible_csv, feasible_dir, n_links,
                mode_label="deadline_enforced", force_deadline=True, verbose=verbose,
            )

        if nonfeasible_csv.exists():
            print(f"\n── Analyzing unbounded sweep ──")
            nonfeasible_dir = sweep_dir / "nonfeasible"
            nonfeasible_meta = _analyze_single_csv(
                nonfeasible_csv, nonfeasible_dir, n_links,
                mode_label="unbounded", force_deadline=False, verbose=verbose,
            )

        # Comparison GIF — deadline-enforced winner vs unbounded winner side by side
        if feasible_meta is not None or nonfeasible_meta is not None:
            try:
                from simulation import build_runtime_parameters as _brp
                _main_dir = get_output_directory(_brp(n_links))
                _main_dir.mkdir(parents=True, exist_ok=True)
                comparison_gif = save_comparison_gif(
                    feasible_meta or {},
                    nonfeasible_meta or {},
                    _main_dir,
                    n_links,
                )
                if verbose:
                    print(f"Comparison animation saved to {comparison_gif}")
            except Exception as exc:
                print(f"Warning: failed to save comparison GIF: {exc}")

        # Return deadline-enforced metadata if it has a winner, otherwise unbounded
        if feasible_meta and feasible_meta.get("recommended_row"):
            return feasible_meta
        return nonfeasible_meta
    else:
        summary_csv = sweep_dir / "control_interval_sweep_summary.csv"
        if not summary_csv.exists():
            print(f"No sweep summary found at {summary_csv}. Run `make test{n_links}` first.")
            return None
        return _analyze_single_csv(summary_csv, sweep_dir, n_links, verbose=verbose)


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
    normalized = str(mode or "").strip().lower()
    if normalized in {"deadline_enforced", "feasible"}:
        return "feasible"
    if normalized in {"unbounded", "nonfeasible"}:
        return "nonfeasible"
    raise ValueError(
        f"Unsupported sweep mode '{mode}'. Expected deadline_enforced/unbounded."
    )


def get_best_sweep_parameters(
    n_links: int,
    mode: str = "deadline_enforced",
    strict: bool = False,
) -> Tuple[SimulationParams, Dict[str, Any]]:
    """Read the sweep CSV and return (params_for_winner, winner_row).

    For n_links >= DUAL_MODE_MIN_LINKS, ``mode`` selects which CSV to use:
    ``deadline_enforced`` or ``unbounded``. Legacy selectors
    ``feasible``/``nonfeasible`` are also accepted.

    When ``strict=True``, only the preferred CSV is consulted — no fallback to
    the other mode's CSV.  Use this when you need a winner specifically from one
    mode and do not want a cross-mode fallback.
    """
    sweep_dir = get_control_interval_sweep_output_directory(n_links)
    dual_mode = n_links >= DUAL_MODE_MIN_LINKS

    if dual_mode:
        preferred_mode = _normalize_sweep_selector(mode)
        preferred = sweep_dir / f"control_interval_sweep_summary_{preferred_mode}.csv"

        if strict:
            csv_candidates = [preferred]
        else:
            fallback_mode = "nonfeasible" if preferred_mode == "feasible" else "feasible"
            fallback = sweep_dir / f"control_interval_sweep_summary_{fallback_mode}.csv"
            legacy = sweep_dir / "control_interval_sweep_summary.csv"
            csv_candidates = [preferred, fallback, legacy]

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
            f"No sweep data with a viable winner for {n_links} links ({mode}). Run `make test{n_links}` first."
        )
    else:
        summary_csv = sweep_dir / "control_interval_sweep_summary.csv"
        if not summary_csv.exists():
            raise FileNotFoundError(f"No sweep summary at {summary_csv}. Run `make test{n_links}` first.")

        rows = load_sweep_summary_csv(summary_csv)
        _enrich_sweep_rows(rows, n_links)
        scoring_metadata = compute_control_interval_score(rows)
        best = scoring_metadata.get("recommended_row")
        if best is None:
            raise RuntimeError(f"No scoreable row found in {summary_csv}.")

        params = build_runtime_parameters(
            n_links,
            horizon_override=int(best["horizon"]),
            control_interval_override_s=float(best["control_interval_s"]),
        )
        return params, best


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

    For n_links >= DUAL_MODE_MIN_LINKS and no explicit output_directory, outputs
    are saved under a mode-named subdirectory (deadline_enforced/ or unbounded/).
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
    elif n_links >= DUAL_MODE_MIN_LINKS:
        _mode_to_dir = {"deadline_enforced": "feasible", "unbounded": "nonfeasible"}
        resolved_mode = best.get("mode", mode)
        subdir = _mode_to_dir.get(resolved_mode, resolved_mode)
        resolved_output_directory = get_output_directory(params) / subdir
        resolved_output_directory.mkdir(parents=True, exist_ok=True)
    else:
        resolved_output_directory = get_output_directory(params)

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

    Runs deadline_enforced and unbounded winners in separate feasible/ and
    nonfeasible/ subdirectories under data/<N> Pendulums/ for all link counts.
    """
    _mode_labels = {"deadline_enforced": "feasible", "unbounded": "nonfeasible"}
    for mode in ("deadline_enforced", "unbounded"):
        label = _mode_labels[mode]
        print(f"\n{'─' * 60}")
        print(f"  Best-run: {label}")
        print(f"{'─' * 60}")
        run_best_from_sweep(
            n_links,
            mode=mode,
            print_steps=print_steps,
            allow_missing_winner=True,
            strict_mode=True,
        )
