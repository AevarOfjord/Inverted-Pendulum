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
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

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
from utils import ms_to_s, pendulum_folder_name
from visualization.reports import save_control_interval_sweep_summary_markdown
from visualization.sweep_plots import (
    plot_control_interval_sweep_landscape,
    plot_control_interval_sweep_tradeoffs,
    plot_top10_metrics_vs_horizon,
    plot_top10_summary,
    save_top_control_interval_gif,
)

PROJECT_ROOT = Path(__file__).resolve().parent
SWEEP_SOLVER_CACHE_ROOT = PROJECT_ROOT / ".cache" / "acados_solver_cache"
SWEEP_EARLY_ABORT_GRACE_S = 3.0
SWEEP_EARLY_ABORT_CAP_S = 10.0
SWEEP_MAX_SOLVE_TIME_S = 5.0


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


# ---------------------------------------------------------------------------
# Per-job runner (must be a module-level function for ProcessPoolExecutor pickling)
# ---------------------------------------------------------------------------

def _make_failed_row(
    control_interval_ms: int,
    horizon: int,
    horizon_time_s: float,
    error_message: str,
) -> Dict[str, Any]:
    """Return a minimal failure-row with all metrics set to their null defaults."""
    nan = float("nan")
    failure_category = _classify_failure_reason(error_message)
    return {
        "control_interval_ms": control_interval_ms,
        "control_interval_s": ms_to_s(control_interval_ms),
        "horizon": horizon,
        "horizon_time_s": horizon_time_s,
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
) -> Dict[str, Any]:
    """Execute one (control_interval, horizon) cell and return a summary row.

    This function is intentionally top-level so ProcessPoolExecutor can pickle it.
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
            )
        except Exception as exc:
            error_msg = f"{type(exc).__name__}: {exc}"
            return _make_failed_row(control_interval_ms, horizon, horizon_time_s, error_msg)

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
            "peak_force_N": result["control_metrics"]["peak_force_N"],
            "rms_force_N": result["control_metrics"]["rms_force_N"],
            "control_effort_l1": result["control_metrics"]["control_effort_l1"],
            "max_force_utilization": result["control_metrics"]["max_force_utilization"],
            "rms_cart_position_m": trajectory["rms_cart_position_m"],
            "max_cart_utilization": trajectory["max_cart_utilization"],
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


# ---------------------------------------------------------------------------
# Multi-job sweep runner
# ---------------------------------------------------------------------------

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
) -> Path:
    """Run the 2D control-interval × horizon sweep and save a summary CSV.

    Returns the path to the written sweep summary CSV.
    """
    sweep_root = get_sweep_output_directory(n_links)
    sweep_root.mkdir(parents=True, exist_ok=True)

    control_intervals = list(range(control_interval_start_ms, control_interval_stop_ms + 1, control_interval_step_ms))
    horizons = list(range(horizon_start, horizon_stop + 1, horizon_step))
    jobs = [(n_links, ci, h, sweep_root) for ci in control_intervals for h in horizons]
    total = len(jobs)
    displayed_total = int(progress_total) if progress_total is not None else total
    progress_offset = max(0, int(progress_offset))

    print(f"Sweep: {pendulum_folder_name(n_links)} — {len(control_intervals)} intervals × {len(horizons)} horizons = {total} jobs")
    print(f"Workers: {workers}")

    rows: List[Dict[str, Any]] = []
    completed = 0
    sweep_abort_state = sweep_root / ".best_conv_s.txt"
    try:
        sweep_abort_state.unlink()
    except FileNotFoundError:
        pass

    def _format_conv(row: Dict[str, Any]) -> str:
        conv_t = float(row.get("convergence_time_s", float("nan")))
        if math.isnan(conv_t):
            return "no conv"
        return f"conv={conv_t:.2f}s"

    if workers <= 1:
        for job_args in jobs:
            row = _run_sweep_job(
                *job_args,
                sweep_abort_state=sweep_abort_state,
                sweep_early_abort_grace_s=SWEEP_EARLY_ABORT_GRACE_S,
                sweep_early_abort_cap_s=SWEEP_EARLY_ABORT_CAP_S,
                sweep_max_solve_time_s=SWEEP_MAX_SOLVE_TIME_S,
            )
            rows.append(row)
            _update_best_convergence_time(sweep_abort_state, row)
            completed += 1
            status = "OK" if row["status"] == "success" else "ABRT" if row["status"] == "aborted" else "FAIL"
            display_index = progress_offset + completed
            print(
                f"  [{display_index:3d}/{displayed_total}] {status:4s}  "
                f"ci={job_args[1]:3d}ms  h={job_args[2]:2d}  "
                f"{_format_conv(row)}",
                flush=True,
            )
    else:
        futures: Dict[concurrent.futures.Future[Any], Tuple[int, int]] = {}
        with concurrent.futures.ProcessPoolExecutor(max_workers=workers) as pool:
            for job_args in jobs:
                future = pool.submit(
                    _run_sweep_job,
                    *job_args,
                    sweep_abort_state,
                    SWEEP_EARLY_ABORT_GRACE_S,
                    SWEEP_EARLY_ABORT_CAP_S,
                    SWEEP_MAX_SOLVE_TIME_S,
                )
                futures[future] = (job_args[1], job_args[2])
            for future in concurrent.futures.as_completed(futures):
                ci_ms, h = futures[future]
                try:
                    row = future.result()
                except Exception as exc:
                    row = _make_failed_row(ci_ms, h, ms_to_s(ci_ms) * h, str(exc))
                rows.append(row)
                _update_best_convergence_time(sweep_abort_state, row)
                completed += 1
                status = "OK" if row["status"] == "success" else "ABRT" if row["status"] == "aborted" else "FAIL"
                display_index = progress_offset + completed
                print(
                    f"  [{display_index:3d}/{displayed_total}] {status:4s}  "
                    f"ci={ci_ms:3d}ms  h={h:2d}  "
                    f"{_format_conv(row)}"
                )

    summary_csv = save_sweep_summary_csv(rows, sweep_root)
    try:
        sweep_abort_state.unlink()
    except FileNotFoundError:
        pass
    print(f"Sweep complete. Summary written to {summary_csv}")
    return summary_csv


# ---------------------------------------------------------------------------
# Re-run top rows to generate CSVs for GIF rendering
# ---------------------------------------------------------------------------

def _ensure_top_row_csvs(
    rows: List[Dict[str, Any]],
    n_links: int,
    sweep_dir: Path,
) -> None:
    """Re-simulate the top scored rows that lack a saved time-series CSV.

    Sweep jobs run with save_csv=False for speed.  The GIF generator needs
    time-series data, so we re-run only the handful of winners here.
    """
    from scoring import get_top_rows

    top = get_top_rows(rows, limit=10)
    missing = [r for r in top if not str(r.get("csv_path", "")).strip() or not Path(str(r["csv_path"])).is_file()]
    if not missing:
        return

    print(f"Re-running {len(missing)} top rows to generate time-series CSVs for animation...")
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

def analyze_control_interval_sweep(
    n_links: int,
    output_directory: Optional[Path] = None,
) -> Optional[Dict[str, Any]]:
    """Re-read the sweep CSV, apply scoring, and regenerate all reports and plots.

    Returns the scoring metadata dict, or None if no CSV exists.
    """
    sweep_dir = output_directory if output_directory is not None else get_control_interval_sweep_output_directory(n_links)
    summary_csv = sweep_dir / "control_interval_sweep_summary.csv"

    if not summary_csv.exists():
        print(f"No sweep summary found at {summary_csv}. Run `make test{n_links}` first.")
        return None

    rows = load_sweep_summary_csv(summary_csv)
    if not rows:
        print(f"Sweep summary at {summary_csv} is empty.")
        return None

    _enrich_sweep_rows(rows, n_links)
    scoring_metadata = compute_control_interval_score(rows)
    save_sweep_summary_csv(rows, sweep_dir)

    report_path = save_control_interval_sweep_summary_markdown(rows, sweep_dir, n_links, scoring_metadata)
    print(f"Report written to {report_path}")

    metrics_plot = plot_top10_metrics_vs_horizon(rows, sweep_dir, n_links, scoring_metadata)
    print(f"Metrics plot saved to {metrics_plot}")

    summary_plot = plot_top10_summary(rows, sweep_dir, n_links, scoring_metadata)
    print(f"Summary plot saved to {summary_plot}")

    landscape_plot = plot_control_interval_sweep_landscape(rows, sweep_dir, n_links, scoring_metadata)
    print(f"Landscape plot saved to {landscape_plot}")

    tradeoff_plot = plot_control_interval_sweep_tradeoffs(rows, sweep_dir, n_links, scoring_metadata)
    print(f"Tradeoff plot saved to {tradeoff_plot}")

    _ensure_top_row_csvs(rows, n_links, sweep_dir)
    save_sweep_summary_csv(rows, sweep_dir)  # persist updated csv_path values
    gif_path = save_top_control_interval_gif(rows, sweep_dir, n_links, scoring_metadata)
    print(f"Animation saved to {gif_path}")

    recommended = scoring_metadata.get("recommended_row")
    if recommended is not None:
        print(
            f"Winner: {int(recommended['control_interval_ms'])} ms, "
            f"H={int(recommended['horizon'])}, "
            f"mode={scoring_metadata['scoring_mode']}, "
            f"score={float(recommended['score']):.4f}"
        )
    else:
        print("No scoreable row found.")

    return scoring_metadata


# ---------------------------------------------------------------------------
# Run-from-winner helpers
# ---------------------------------------------------------------------------

def get_best_sweep_parameters(n_links: int) -> Tuple[SimulationParams, Dict[str, Any]]:
    """Read the sweep CSV and return (params_for_winner, winner_row)."""
    sweep_dir = get_control_interval_sweep_output_directory(n_links)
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


def run_best_from_sweep(n_links: int, output_directory: Optional[Path] = None) -> None:
    """Run the sweep winner and save outputs to the given directory (or default)."""
    params, best = get_best_sweep_parameters(n_links)
    resolved_output_directory = output_directory if output_directory is not None else get_output_directory(params)

    print(
        f"Running sweep winner: {int(best['control_interval_ms'])} ms, "
        f"H={int(best['horizon'])}, score={float(best['score']):.4f}"
    )
    execute_closed_loop(
        params=params,
        output_directory=resolved_output_directory,
        save_visuals=True,
        save_animation=True,
        print_steps=True,
        print_summary=True,
    )
