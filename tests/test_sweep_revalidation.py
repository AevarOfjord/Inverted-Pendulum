"""Tests for serial sweep-candidate revalidation."""
from __future__ import annotations

import math
from pathlib import Path

import sweep
from io_csv import save_sweep_summary_csv


def test_select_serial_revalidation_candidates_caps_at_ten(make_row):
    rows = [
        make_row(
            control_interval_ms=10 + idx,
            control_interval_s=(10 + idx) / 1000.0,
            horizon=5 + idx,
            convergence_time_s=1.0 + idx,
            final_hold_duration_s=2.5,
            mode="deadline_enforced",
            real_time_safe=1,
            missed_deadlines=0,
        )
        for idx in range(12)
    ]

    selected = sweep._select_serial_revalidation_candidates(rows, force_deadline=True, limit=10)

    assert len(selected) == 10
    keys = {(row["control_interval_ms"], row["horizon"]) for row in selected}
    assert len(keys) == 10


def test_select_serial_revalidation_candidates_keeps_near_feasible_deadline_row(make_row):
    feasible = make_row(
        control_interval_ms=40,
        control_interval_s=0.04,
        horizon=20,
        convergence_time_s=2.0,
        final_hold_duration_s=2.5,
        mode="deadline_enforced",
        real_time_safe=1,
        missed_deadlines=0,
    )
    deadline_missed = make_row(
        control_interval_ms=50,
        control_interval_s=0.05,
        horizon=25,
        convergence_time_s=2.1,
        final_hold_duration_s=2.5,
        mode="deadline_enforced",
        real_time_safe=0,
        missed_deadlines=1,
    )
    incomplete_hold = make_row(
        control_interval_ms=60,
        control_interval_s=0.06,
        horizon=30,
        convergence_time_s=2.2,
        final_hold_duration_s=1.0,
        mode="deadline_enforced",
        real_time_safe=1,
        missed_deadlines=0,
    )
    rows = [feasible, deadline_missed, incomplete_hold]

    selected = sweep._select_serial_revalidation_candidates(rows, force_deadline=True, limit=10)

    selected_keys = {(row["control_interval_ms"], row["horizon"]) for row in selected}
    assert (40, 20) in selected_keys
    assert (50, 25) in selected_keys


def test_select_serial_revalidation_candidates_uses_explicit_tier_order(make_row):
    feasible_a = make_row(
        control_interval_ms=40,
        control_interval_s=0.04,
        horizon=20,
        convergence_time_s=2.0,
        final_hold_duration_s=2.5,
        mode="deadline_enforced",
        real_time_safe=1,
        missed_deadlines=0,
    )
    feasible_b = make_row(
        control_interval_ms=41,
        control_interval_s=0.041,
        horizon=21,
        convergence_time_s=2.2,
        final_hold_duration_s=2.5,
        mode="deadline_enforced",
        real_time_safe=1,
        missed_deadlines=0,
    )
    missed_one = make_row(
        control_interval_ms=50,
        control_interval_s=0.05,
        horizon=25,
        convergence_time_s=2.1,
        final_hold_duration_s=2.5,
        mode="deadline_enforced",
        real_time_safe=0,
        missed_deadlines=1,
    )
    missed_two = make_row(
        control_interval_ms=51,
        control_interval_s=0.051,
        horizon=26,
        convergence_time_s=2.1,
        final_hold_duration_s=2.5,
        mode="deadline_enforced",
        real_time_safe=0,
        missed_deadlines=2,
    )
    short_hold = make_row(
        control_interval_ms=60,
        control_interval_s=0.06,
        horizon=30,
        convergence_time_s=2.0,
        final_hold_duration_s=1.0,
        mode="deadline_enforced",
        real_time_safe=1,
        missed_deadlines=0,
    )
    rows = [missed_two, short_hold, feasible_b, missed_one, feasible_a]

    selected = sweep._select_serial_revalidation_candidates(rows, force_deadline=True, limit=5)
    ordered_keys = [(row["control_interval_ms"], row["horizon"]) for row in selected]

    assert ordered_keys == [
        (40, 20),
        (41, 21),
        (50, 25),
        (51, 26),
        (60, 30),
    ]


def test_select_serial_revalidation_candidates_backfills_from_nonfeasible_by_average_overrun(make_row):
    feasible_rows = [
        make_row(
            control_interval_ms=40 + idx,
            control_interval_s=(40 + idx) / 1000.0,
            horizon=20 + idx,
            convergence_time_s=2.0 + idx,
            final_hold_duration_s=2.5,
            mode="deadline_enforced",
            real_time_safe=1,
            missed_deadlines=0,
        )
        for idx in range(3)
    ]
    fallback_rows = [
        make_row(
            control_interval_ms=60,
            control_interval_s=0.06,
            horizon=30,
            convergence_time_s=2.0,
            final_hold_duration_s=2.5,
            mode="unbounded",
            real_time_safe=0,
            missed_deadlines=2,
            deadline_overrun_total_ms=8.0,
        ),
        make_row(
            control_interval_ms=61,
            control_interval_s=0.061,
            horizon=31,
            convergence_time_s=1.9,
            final_hold_duration_s=2.5,
            mode="unbounded",
            real_time_safe=0,
            missed_deadlines=1,
            deadline_overrun_total_ms=6.0,
        ),
        make_row(
            control_interval_ms=62,
            control_interval_s=0.062,
            horizon=32,
            convergence_time_s=1.8,
            final_hold_duration_s=2.5,
            mode="unbounded",
            real_time_safe=0,
            missed_deadlines=4,
            deadline_overrun_total_ms=12.0,
        ),
    ]

    selected = sweep._select_serial_revalidation_candidates(
        feasible_rows,
        force_deadline=True,
        limit=5,
        fallback_rows=fallback_rows,
    )

    ordered_keys = [(row["control_interval_ms"], row["horizon"]) for row in selected]
    assert ordered_keys == [
        (40, 20),
        (41, 21),
        (42, 22),
        (62, 32),
        (60, 30),
    ]
    assert selected[3]["revalidation_source"] == "nonfeasible_backfill"
    assert selected[4]["revalidation_source"] == "nonfeasible_backfill"


def test_select_serial_revalidation_candidates_dedupes_fallback_rows(make_row):
    feasible_rows = [
        make_row(
            control_interval_ms=40,
            control_interval_s=0.04,
            horizon=20,
            convergence_time_s=2.0,
            final_hold_duration_s=2.5,
            mode="deadline_enforced",
            real_time_safe=1,
            missed_deadlines=0,
        )
    ]
    fallback_rows = [
        make_row(
            control_interval_ms=40,
            control_interval_s=0.04,
            horizon=20,
            convergence_time_s=1.5,
            final_hold_duration_s=2.5,
            mode="unbounded",
            real_time_safe=0,
            missed_deadlines=1,
            deadline_overrun_total_ms=2.0,
        ),
        make_row(
            control_interval_ms=50,
            control_interval_s=0.05,
            horizon=25,
            convergence_time_s=1.6,
            final_hold_duration_s=2.5,
            mode="unbounded",
            real_time_safe=0,
            missed_deadlines=1,
            deadline_overrun_total_ms=3.0,
        ),
    ]

    selected = sweep._select_serial_revalidation_candidates(
        feasible_rows,
        force_deadline=True,
        limit=2,
        fallback_rows=fallback_rows,
    )

    ordered_keys = [(row["control_interval_ms"], row["horizon"]) for row in selected]
    assert ordered_keys == [(40, 20), (50, 25)]


def test_revalidate_top_candidates_inserts_borrowed_nonfeasible_rows(tmp_path, monkeypatch, make_row):
    feasible_rows = [
        make_row(
            control_interval_ms=40,
            control_interval_s=0.04,
            horizon=20,
            convergence_time_s=2.0,
            final_hold_duration_s=2.5,
            mode="deadline_enforced",
            real_time_safe=1,
            missed_deadlines=0,
        )
    ]
    fallback_rows = [
        make_row(
            control_interval_ms=50,
            control_interval_s=0.05,
            horizon=25,
            convergence_time_s=2.1,
            final_hold_duration_s=2.5,
            mode="unbounded",
            real_time_safe=0,
            missed_deadlines=2,
            deadline_overrun_total_ms=8.0,
        )
    ]

    def fake_build_runtime_parameters(n_links, horizon_override, control_interval_override_s):
        return type("Params", (), {"cart_position_limit": 1.0, "balance_hold_time_s": 10.0})()

    def fake_execute_closed_loop(**kwargs):
        ci_s = kwargs["params"]  # unused, but keeps signature consistent
        _ = ci_s
        return {
            "timing_metrics": {
                "avg_ms": 5.0,
                "median_ms": 5.0,
                "solve_time_std_ms": 0.5,
                "p95_ms": 6.0,
                "p99_ms": 7.0,
                "max_ms": 8.0,
                "deadline_margin_min_ms": 2.0,
                "p95_deadline_ratio": 0.5,
                "max_deadline_ratio": 0.8,
                "missed_deadlines": 0,
                "deadline_overrun_rate": 0.0,
                "deadline_overrun_total_ms": 0.0,
                "real_time_safe": True,
            },
            "convergence_metrics": {
                "converged": True,
                "convergence_time_s": 1.8,
                "first_balance_time_s": 1.3,
                "balance_fraction": 1.0,
                "balance_entry_count": 1,
                "balance_exit_count": 0,
                "final_hold_duration_s": 12.0,
            },
            "trajectory_metrics": {
                "max_cart_excursion_m": 0.2,
                "rms_cart_position_m": 0.1,
                "max_cart_utilization": 0.2,
            },
            "final_metrics": {
                "max_wrapped_angle_rad": 0.01,
                "max_angular_rate_rad_s": 0.02,
            },
            "control_metrics": {
                "peak_force_N": 1.0,
                "rms_force_N": 0.5,
                "control_effort_l1": 5.0,
                "max_force_utilization": 0.1,
            },
            "early_abort_reason": "",
            "total_retries": 0,
            "retry_metrics": {"retry_rate": 0.0},
        }

    monkeypatch.setattr(sweep, "build_runtime_parameters", fake_build_runtime_parameters)
    monkeypatch.setattr(sweep, "execute_closed_loop", fake_execute_closed_loop)

    sweep._revalidate_top_candidates(
        feasible_rows,
        n_links=1,
        output_dir=Path(tmp_path),
        force_deadline=True,
        verbose=False,
        fallback_rows=fallback_rows,
    )

    ordered_keys = {(row["control_interval_ms"], row["horizon"]) for row in feasible_rows}
    assert ordered_keys == {(40, 20), (50, 25)}
    borrowed = next(
        row for row in feasible_rows if (row["control_interval_ms"], row["horizon"]) == (50, 25)
    )
    assert borrowed["revalidation_source"] == "nonfeasible_backfill"
    assert borrowed["mode"] == "deadline_enforced"
    assert borrowed["missed_deadlines"] == 0


def test_analyze_single_csv_loads_nonfeasible_backfill_rows(tmp_path, monkeypatch, make_row):
    feasible_csv = tmp_path / "Feasible" / "control_interval_sweep_summary.csv"
    fallback_csv = tmp_path / "Nonfeasible" / "control_interval_sweep_summary.csv"
    feasible_csv.parent.mkdir(parents=True, exist_ok=True)
    fallback_csv.parent.mkdir(parents=True, exist_ok=True)

    save_sweep_summary_csv([make_row(mode="deadline_enforced")], feasible_csv.parent)
    save_sweep_summary_csv(
        [
            make_row(
                mode="unbounded",
                real_time_safe=0,
                missed_deadlines=2,
                deadline_overrun_total_ms=8.0,
            )
        ],
        fallback_csv.parent,
    )

    captured = {}

    def fake_revalidate(rows, n_links, output_dir, *, force_deadline, verbose, fallback_rows=None):
        captured["force_deadline"] = force_deadline
        captured["fallback_rows"] = fallback_rows
        rows[0]["score"] = 0.0
        rows[0]["rank"] = 1
        rows[0]["is_recommended"] = 1

    monkeypatch.setattr(sweep, "_revalidate_top_candidates", fake_revalidate)

    metadata = sweep._analyze_single_csv(
        feasible_csv,
        tmp_path / "AnalyzedFeasible",
        n_links=1,
        mode_label="deadline_enforced",
        force_deadline=True,
        verbose=False,
        render_artifacts=False,
        fallback_summary_csv=fallback_csv,
    )

    assert metadata is not None
    assert captured["force_deadline"] is True
    assert isinstance(captured["fallback_rows"], list)
    assert len(captured["fallback_rows"]) == 1
    fallback_row = captured["fallback_rows"][0]
    assert fallback_row["mode"] == "unbounded"
    assert "score" not in fallback_row or math.isnan(float(fallback_row["score"]))
