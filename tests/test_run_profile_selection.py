"""Tests for selecting the final feasible artifact set in run_profile_all_modes."""
from __future__ import annotations

from pathlib import Path

import sweep
from template_model import get_default_parameters


def _install_run_profile_test_environment(monkeypatch, tmp_path: Path, *, nonfeasible_conv: float, feasible_conv: float):
    params = get_default_parameters(1).with_overrides(n_horizon=15, t_step=0.04)

    monkeypatch.setattr(sweep, "build_runtime_parameters", lambda _n_links: params)
    monkeypatch.setattr(
        sweep,
        "pendulum_results_mode_directory",
        lambda _n_links, mode: tmp_path / ("Feasible" if mode == "feasible" else "Nonfeasible"),
    )
    monkeypatch.setattr(sweep, "pendulum_results_directory", lambda _n_links: tmp_path)
    monkeypatch.setattr(sweep, "save_comparison_gif", lambda **kwargs: tmp_path / "comparison.gif")

    def fake_postprocess_saved_csv(*, output_directory, **_kwargs):
        (output_directory / "origin.txt").write_text("feasible\n", encoding="utf-8")

    monkeypatch.setattr(sweep, "postprocess_saved_csv", fake_postprocess_saved_csv)

    def fake_save_placeholder_artifact(_message, output_path):
        output_path.write_text("placeholder\n", encoding="utf-8")

    monkeypatch.setattr(sweep, "save_placeholder_artifact", fake_save_placeholder_artifact)

    def fake_execute_closed_loop(*, output_directory, force_deadline, save_visuals, **_kwargs):
        output_directory.mkdir(parents=True, exist_ok=True)
        (output_directory / "time_series.csv").write_text("t,x\n0,0\n", encoding="utf-8")

        if force_deadline:
            convergence_time_s = feasible_conv
            p95_ms = 8.0
            if save_visuals:
                (output_directory / "origin.txt").write_text("feasible\n", encoding="utf-8")
        else:
            convergence_time_s = nonfeasible_conv
            p95_ms = 6.0
            if save_visuals:
                (output_directory / "origin.txt").write_text("nonfeasible\n", encoding="utf-8")

        return {
            "convergence_metrics": {
                "converged": 1,
                "convergence_time_s": convergence_time_s,
                "first_balance_time_s": convergence_time_s - 0.2,
                "balance_fraction": 1.0,
                "balance_entry_count": 1,
                "balance_exit_count": 0,
                "final_hold_duration_s": params.balance_hold_time_s,
            },
            "trajectory_metrics": {
                "max_cart_excursion_m": 0.2,
                "rms_cart_position_m": 0.05,
                "max_cart_utilization": 0.2,
            },
            "timing_metrics": {
                "avg_ms": p95_ms / 2.0,
                "median_ms": p95_ms / 2.2,
                "solve_time_std_ms": 0.2,
                "p95_ms": p95_ms,
                "p99_ms": p95_ms + 0.3,
                "max_ms": p95_ms + 0.5,
                "deadline_ms": params.t_step * 1000.0,
                "deadline_margin_min_ms": params.t_step * 1000.0 - (p95_ms + 0.5),
                "p95_deadline_ratio": p95_ms / (params.t_step * 1000.0),
                "max_deadline_ratio": (p95_ms + 0.5) / (params.t_step * 1000.0),
                "missed_deadlines": 0,
                "deadline_overrun_rate": 0.0,
                "deadline_overrun_total_ms": 0.0,
                "real_time_safe": 1,
            },
            "final_metrics": {
                "max_wrapped_angle_rad": 0.01,
                "max_angular_rate_rad_s": 0.02,
            },
            "control_metrics": {
                "peak_force_N": 2.0,
                "rms_force_N": 0.5,
                "control_effort_l1": 8.0,
                "max_force_utilization": 0.1,
            },
            "retry_metrics": {
                "retry_rate": 0.0,
            },
            "total_retries": 0,
            "early_abort_reason": None,
        }

    monkeypatch.setattr(sweep, "execute_closed_loop", fake_execute_closed_loop)


def test_run_profile_all_modes_promotes_nonfeasible_when_it_scores_better(monkeypatch, tmp_path):
    _install_run_profile_test_environment(
        monkeypatch,
        tmp_path,
        nonfeasible_conv=1.0,
        feasible_conv=1.4,
    )

    sweep.run_profile_all_modes(1, print_steps=False)

    feasible_origin = (tmp_path / "Feasible" / "origin.txt").read_text(encoding="utf-8").strip()
    nonfeasible_origin = (tmp_path / "Nonfeasible" / "origin.txt").read_text(encoding="utf-8").strip()

    assert nonfeasible_origin == "nonfeasible"
    assert feasible_origin == "nonfeasible"


def test_run_profile_all_modes_keeps_feasible_when_it_scores_better(monkeypatch, tmp_path):
    _install_run_profile_test_environment(
        monkeypatch,
        tmp_path,
        nonfeasible_conv=1.5,
        feasible_conv=1.1,
    )

    sweep.run_profile_all_modes(1, print_steps=False)

    feasible_origin = (tmp_path / "Feasible" / "origin.txt").read_text(encoding="utf-8").strip()
    nonfeasible_origin = (tmp_path / "Nonfeasible" / "origin.txt").read_text(encoding="utf-8").strip()

    assert nonfeasible_origin == "nonfeasible"
    assert feasible_origin == "feasible"


def test_run_profile_all_modes_promotes_nonfeasible_when_feasible_is_not_scoreable(monkeypatch, tmp_path):
    _install_run_profile_test_environment(
        monkeypatch,
        tmp_path,
        nonfeasible_conv=1.0,
        feasible_conv=1.4,
    )

    original_compute = sweep.compute_control_interval_score

    def fake_compute_control_interval_score(rows):
        metadata = original_compute(rows)
        if len(rows) == 2:
            metadata["recommended_row"] = None
        return metadata

    def fake_execute_closed_loop(*, output_directory, force_deadline, save_visuals, **_kwargs):
        output_directory.mkdir(parents=True, exist_ok=True)
        (output_directory / "time_series.csv").write_text("t,x\n0,0\n", encoding="utf-8")
        if force_deadline:
            if save_visuals:
                (output_directory / "origin.txt").write_text("feasible\n", encoding="utf-8")
            return {
                "convergence_metrics": {
                    "converged": 1,
                    "convergence_time_s": 1.4,
                    "first_balance_time_s": 1.2,
                    "balance_fraction": 1.0,
                    "balance_entry_count": 1,
                    "balance_exit_count": 0,
                    "final_hold_duration_s": 10.0,
                },
                "trajectory_metrics": {
                    "max_cart_excursion_m": 0.2,
                    "rms_cart_position_m": 0.05,
                    "max_cart_utilization": 0.2,
                },
                "timing_metrics": {
                    "avg_ms": 30.0,
                    "median_ms": 28.0,
                    "solve_time_std_ms": 0.2,
                    "p95_ms": 45.0,
                    "p99_ms": 46.0,
                    "max_ms": 47.0,
                    "deadline_ms": 40.0,
                    "deadline_margin_min_ms": -7.0,
                    "p95_deadline_ratio": 1.125,
                    "max_deadline_ratio": 1.175,
                    "missed_deadlines": 4,
                    "deadline_overrun_rate": 0.1,
                    "deadline_overrun_total_ms": 20.0,
                    "real_time_safe": 0,
                },
                "final_metrics": {
                    "max_wrapped_angle_rad": 0.01,
                    "max_angular_rate_rad_s": 0.02,
                },
                "control_metrics": {
                    "peak_force_N": 2.0,
                    "rms_force_N": 0.5,
                    "control_effort_l1": 8.0,
                    "max_force_utilization": 0.1,
                },
                "retry_metrics": {"retry_rate": 0.0},
                "total_retries": 0,
                "early_abort_reason": None,
            }

        if save_visuals:
            (output_directory / "origin.txt").write_text("nonfeasible\n", encoding="utf-8")
        return {
            "convergence_metrics": {
                "converged": 1,
                "convergence_time_s": 1.0,
                "first_balance_time_s": 0.8,
                "balance_fraction": 1.0,
                "balance_entry_count": 1,
                "balance_exit_count": 0,
                "final_hold_duration_s": 10.0,
            },
            "trajectory_metrics": {
                "max_cart_excursion_m": 0.2,
                "rms_cart_position_m": 0.05,
                "max_cart_utilization": 0.2,
            },
            "timing_metrics": {
                "avg_ms": 6.0,
                "median_ms": 5.8,
                "solve_time_std_ms": 0.2,
                "p95_ms": 8.0,
                "p99_ms": 8.3,
                "max_ms": 8.5,
                "deadline_ms": 40.0,
                "deadline_margin_min_ms": 31.5,
                "p95_deadline_ratio": 0.2,
                "max_deadline_ratio": 0.2125,
                "missed_deadlines": 0,
                "deadline_overrun_rate": 0.0,
                "deadline_overrun_total_ms": 0.0,
                "real_time_safe": 1,
            },
            "final_metrics": {
                "max_wrapped_angle_rad": 0.01,
                "max_angular_rate_rad_s": 0.02,
            },
            "control_metrics": {
                "peak_force_N": 2.0,
                "rms_force_N": 0.5,
                "control_effort_l1": 8.0,
                "max_force_utilization": 0.1,
            },
            "retry_metrics": {"retry_rate": 0.0},
            "total_retries": 0,
            "early_abort_reason": None,
        }

    monkeypatch.setattr(sweep, "compute_control_interval_score", fake_compute_control_interval_score)
    monkeypatch.setattr(sweep, "execute_closed_loop", fake_execute_closed_loop)

    sweep.run_profile_all_modes(1, print_steps=False)

    feasible_origin = (tmp_path / "Feasible" / "origin.txt").read_text(encoding="utf-8").strip()
    nonfeasible_origin = (tmp_path / "Nonfeasible" / "origin.txt").read_text(encoding="utf-8").strip()

    assert nonfeasible_origin == "nonfeasible"
    assert feasible_origin == "nonfeasible"


def test_run_profile_all_modes_ranks_both_scoreable_rows_even_without_recommended_row(monkeypatch, tmp_path):
    _install_run_profile_test_environment(
        monkeypatch,
        tmp_path,
        nonfeasible_conv=1.0,
        feasible_conv=1.4,
    )

    original_compute = sweep.compute_control_interval_score

    def fake_compute_control_interval_score(rows):
        metadata = original_compute(rows)
        if len(rows) == 2:
            metadata["recommended_row"] = None
        return metadata

    monkeypatch.setattr(sweep, "compute_control_interval_score", fake_compute_control_interval_score)

    sweep.run_profile_all_modes(1, print_steps=False)

    feasible_origin = (tmp_path / "Feasible" / "origin.txt").read_text(encoding="utf-8").strip()
    nonfeasible_origin = (tmp_path / "Nonfeasible" / "origin.txt").read_text(encoding="utf-8").strip()

    assert nonfeasible_origin == "nonfeasible"
    assert feasible_origin == "nonfeasible"
