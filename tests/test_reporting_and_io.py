"""Smoke tests for reporting, plotting, and acceleration-first CSV loading."""
from __future__ import annotations

import csv
from pathlib import Path

import numpy as np

from io_csv import load_time_series_csv
from scoring import compute_control_interval_score
from template_model import get_default_parameters
from visualization.reports import save_control_interval_sweep_summary_markdown, save_run_report_artifacts
from visualization.sweep_plots import (
    plot_control_interval_sweep_landscape,
    plot_control_interval_sweep_tradeoffs,
    plot_top3_metrics_vs_horizon,
    plot_top3_summary,
)


def test_load_time_series_csv_reads_acceleration_columns(tmp_path):
    params = get_default_parameters(1)
    csv_path = tmp_path / "time_series.csv"
    with csv_path.open("w", newline="") as csv_file:
        writer = csv.DictWriter(
            csv_file,
            fieldnames=[
                "step",
                "sim_time_s",
                "wall_elapsed_s",
                "solve_time_s",
                "solve_time_ms",
                "deadline_s",
                "deadline_missed",
                "retry_count",
                "cart_accel_m_s2",
                "derived_force_N",
                "pos_m",
                "dpos_m_s",
                "theta_1_rad",
                "theta_1_wrapped_rad",
                "dtheta_1_rad_s",
            ],
        )
        writer.writeheader()
        writer.writerow(
            {
                "step": 0,
                "sim_time_s": 0.0,
                "wall_elapsed_s": 0.0,
                "solve_time_s": "",
                "solve_time_ms": "",
                "deadline_s": params.t_step,
                "deadline_missed": 0,
                "retry_count": 0,
                "cart_accel_m_s2": "",
                "derived_force_N": "",
                "pos_m": 0.0,
                "dpos_m_s": 0.0,
                "theta_1_rad": 0.0,
                "theta_1_wrapped_rad": 0.0,
                "dtheta_1_rad_s": 0.0,
            }
        )
        writer.writerow(
            {
                "step": 1,
                "sim_time_s": params.t_step,
                "wall_elapsed_s": 0.01,
                "solve_time_s": 0.002,
                "solve_time_ms": 2.0,
                "deadline_s": params.t_step,
                "deadline_missed": 0,
                "retry_count": 0,
                "cart_accel_m_s2": 1.0,
                "derived_force_N": 2.0,
                "pos_m": 0.1,
                "dpos_m_s": 0.0,
                "theta_1_rad": 0.0,
                "theta_1_wrapped_rad": 0.0,
                "dtheta_1_rad_s": 0.0,
            }
        )

    states, inputs, time_grid, solve_times, rows, aux_history = load_time_series_csv(csv_path, params)
    assert states.shape[0] == 2
    assert inputs.shape[0] == 1
    assert solve_times.shape[0] == 1
    assert "kinetic_energy" in aux_history
    assert len(rows) == 2
    assert np.isfinite(aux_history["total_energy"]).all()


def test_sweep_reports_and_plots_smoke(tmp_path, make_row):
    rows = [
        make_row(control_interval_ms=20, control_interval_s=0.02, horizon=20, horizon_time_s=0.4, convergence_time_s=2.2, p95_deadline_ratio=0.55, score=float("nan")),
        make_row(control_interval_ms=30, control_interval_s=0.03, horizon=25, horizon_time_s=0.75, convergence_time_s=2.8, p95_deadline_ratio=0.62, score=float("nan")),
        make_row(control_interval_ms=40, control_interval_s=0.04, horizon=30, horizon_time_s=1.2, convergence_time_s=3.4, p95_deadline_ratio=0.74, score=float("nan")),
    ]
    metadata = compute_control_interval_score(rows)

    report_path = save_control_interval_sweep_summary_markdown(rows, tmp_path, 3, metadata)
    metrics_path = plot_top3_metrics_vs_horizon(rows, tmp_path, 3, metadata)
    summary_path = plot_top3_summary(rows, tmp_path, 3, metadata)
    landscape_path = plot_control_interval_sweep_landscape(rows, tmp_path, 3, metadata)
    tradeoff_path = plot_control_interval_sweep_tradeoffs(rows, tmp_path, 3, metadata)

    for path in (report_path, metrics_path, summary_path, landscape_path, tradeoff_path):
        assert path.exists()


def test_run_report_artifacts_smoke(tmp_path):
    params = get_default_parameters(1)
    save_run_report_artifacts(
        output_directory=tmp_path,
        params=params,
        final_metrics={"max_wrapped_angle_rad": 0.02, "max_angular_rate_rad_s": 0.03},
        trajectory_metrics={"max_cart_excursion_m": 0.2, "rms_cart_position_m": 0.1, "max_cart_utilization": 0.25},
        convergence_metrics={
            "converged": 1,
            "first_balance_time_s": 1.1,
            "convergence_time_s": 1.4,
            "balance_fraction": 0.6,
            "balance_entry_count": 1,
            "balance_exit_count": 0,
            "final_hold_duration_s": 3.5,
        },
        timing_metrics={
            "avg_ms": 2.0,
            "p95_ms": 3.2,
            "max_ms": 4.0,
            "solve_time_std_ms": 0.4,
            "deadline_margin_min_ms": 6.0,
            "p95_deadline_ratio": 0.32,
            "max_deadline_ratio": 0.4,
            "missed_deadlines": 0,
            "deadline_overrun_rate": 0.0,
        },
        control_metrics={
            "peak_cart_accel_m_s2": 5.0,
            "rms_cart_accel_m_s2": 2.5,
            "control_effort_l1": 40.0,
            "max_accel_utilization": 0.5,
            "peak_derived_force_N": 10.0,
            "rms_derived_force_N": 5.0,
        },
        retry_metrics={"retry_count": 0, "retry_rate": 0.0},
    )
    assert (tmp_path / "run_summary.md").exists()
    assert (tmp_path / "run_metrics.json").exists()
