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
import os
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from io_csv import load_sweep_summary_csv, save_sweep_summary_csv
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
    plot_top10_metrics_vs_horizon,
    plot_top10_summary,
    save_top_control_interval_gif,
)

PROJECT_ROOT = Path(__file__).resolve().parent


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
        "p95_solve_ms": nan,
        "p99_solve_ms": nan,
        "max_solve_ms": nan,
        "missed_deadlines": 0,
        "real_time_safe": 0,
        "retry_count": 0,
        "csv_path": "",
        "score": nan,
        "rank": nan,
        "is_recommended": 0,
        "strict_feasible": 0,
        "relaxed_feasible": 0,
        "exclusion_reason": "failed_run",
        "ranking_mode": "",
    }


def _run_sweep_job(
    n_links: int,
    control_interval_ms: int,
    horizon: int,
    sweep_root: Path,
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
                code_export_directory_override=str(
                    job_dir / "c_generated_code"
                ),
            )
            result = execute_closed_loop(
                params=params,
                output_directory=job_dir,
                save_visuals=False,
                save_animation=False,
                print_steps=False,
                print_summary=False,
                quiet=True,
            )
        except Exception as exc:
            error_msg = f"{type(exc).__name__}: {exc}"
            return _make_failed_row(control_interval_ms, horizon, horizon_time_s, error_msg)

        timing = result["timing_metrics"]
        convergence = result["convergence_metrics"]
        trajectory = result["trajectory_metrics"]

        return {
            "control_interval_ms": control_interval_ms,
            "control_interval_s": control_interval_s,
            "horizon": horizon,
            "horizon_time_s": horizon_time_s,
            "status": "success",
            "error_message": "",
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
            "p95_solve_ms": timing["p95_ms"],
            "p99_solve_ms": timing["p99_ms"],
            "max_solve_ms": timing["max_ms"],
            "missed_deadlines": int(timing["missed_deadlines"]),
            "real_time_safe": int(timing["real_time_safe"]),
            # N4: total number of solver retries across the simulation
            "retry_count": int(result.get("total_retries", 0)),
            "csv_path": str(result["csv_path"]),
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

    if workers <= 1:
        for job_args in jobs:
            row = _run_sweep_job(*job_args)
            rows.append(row)
            completed += 1
            status = "OK" if row["status"] == "success" else "FAIL"
            display_index = progress_offset + completed
            print(
                f"  [{display_index:3d}/{displayed_total}] {status}  "
                f"ci={job_args[1]:3d}ms  h={job_args[2]:2d}  "
                f"conv={row.get('convergence_time_s', float('nan')):.2f}s",
                flush=True,
            )
    else:
        futures: Dict[concurrent.futures.Future[Any], Tuple[int, int]] = {}
        with concurrent.futures.ProcessPoolExecutor(max_workers=workers) as pool:
            for job_args in jobs:
                future = pool.submit(_run_sweep_job, *job_args)
                futures[future] = (job_args[1], job_args[2])
            for future in concurrent.futures.as_completed(futures):
                ci_ms, h = futures[future]
                try:
                    row = future.result()
                except Exception as exc:
                    row = _make_failed_row(ci_ms, h, ms_to_s(ci_ms) * h, str(exc))
                rows.append(row)
                completed += 1
                status = "OK" if row["status"] == "success" else "FAIL"
                display_index = progress_offset + completed
                print(
                    f"  [{display_index:3d}/{displayed_total}] {status}  "
                    f"ci={ci_ms:3d}ms  h={h:2d}  "
                    f"conv={row.get('convergence_time_s', float('nan')):.2f}s"
                )

    summary_csv = save_sweep_summary_csv(rows, sweep_root)
    print(f"Sweep complete. Summary written to {summary_csv}")
    return summary_csv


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

    scoring_metadata = compute_control_interval_score(rows)
    save_sweep_summary_csv(rows, sweep_dir)

    report_path = save_control_interval_sweep_summary_markdown(rows, sweep_dir, n_links, scoring_metadata)
    print(f"Report written to {report_path}")

    metrics_plot = plot_top10_metrics_vs_horizon(rows, sweep_dir, n_links, scoring_metadata)
    print(f"Metrics plot saved to {metrics_plot}")

    summary_plot = plot_top10_summary(rows, sweep_dir, n_links, scoring_metadata)
    print(f"Summary plot saved to {summary_plot}")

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
