"""Tests for conditional dual-mode sweep execution."""
from __future__ import annotations

from pathlib import Path

import sweep


def _feasible_row(make_row, control_interval_ms: int, horizon: int):
    return make_row(
        control_interval_ms=control_interval_ms,
        control_interval_s=control_interval_ms / 1000.0,
        horizon=horizon,
        horizon_time_s=(control_interval_ms / 1000.0) * horizon,
        cart_position_limit=1.0,
        final_hold_duration_s=2.5,
        real_time_safe=1,
        missed_deadlines=0,
    )


def test_dual_mode_skips_unbounded_when_deadline_enforced_has_three_feasible(
    tmp_path,
    monkeypatch,
    make_row,
):
    monkeypatch.setattr(sweep, "get_sweep_output_directory", lambda _n_links: tmp_path)

    calls = []
    feasible_rows = [
        _feasible_row(make_row, 20, 20),
        _feasible_row(make_row, 30, 25),
        _feasible_row(make_row, 40, 30),
    ]

    stale_nonfeasible_csv = tmp_path / "control_interval_sweep_summary_nonfeasible.csv"
    stale_nonfeasible_csv.write_text("stale\n", encoding="utf-8")

    def fake_run_sweep_pass(*args, **kwargs):
        calls.append(kwargs.get("force_deadline"))
        if kwargs.get("force_deadline") is True:
            return feasible_rows
        raise AssertionError("unbounded pass should have been skipped")

    monkeypatch.setattr(sweep, "_run_sweep_pass", fake_run_sweep_pass)

    root = sweep.sweep_control_intervals(
        n_links=4,
        control_interval_start_ms=20,
        control_interval_stop_ms=20,
        control_interval_step_ms=10,
        horizon_start=20,
        horizon_stop=20,
        horizon_step=5,
        workers=1,
        progress_style="compact",
    )

    assert root == tmp_path
    assert calls == [True]
    assert (tmp_path / "control_interval_sweep_summary_feasible.csv").exists()
    assert not stale_nonfeasible_csv.exists()


def test_dual_mode_runs_unbounded_when_fewer_than_three_feasible(
    tmp_path,
    monkeypatch,
    make_row,
):
    monkeypatch.setattr(sweep, "get_sweep_output_directory", lambda _n_links: tmp_path)

    calls = []
    feasible_rows = [
        _feasible_row(make_row, 20, 20),
        _feasible_row(make_row, 30, 25),
    ]
    unbounded_rows = [
        _feasible_row(make_row, 40, 30),
    ]

    def fake_run_sweep_pass(*args, **kwargs):
        calls.append(kwargs.get("force_deadline"))
        if kwargs.get("force_deadline") is True:
            return feasible_rows
        return unbounded_rows

    monkeypatch.setattr(sweep, "_run_sweep_pass", fake_run_sweep_pass)

    root = sweep.sweep_control_intervals(
        n_links=4,
        control_interval_start_ms=20,
        control_interval_stop_ms=20,
        control_interval_step_ms=10,
        horizon_start=20,
        horizon_stop=20,
        horizon_step=5,
        workers=1,
        progress_style="compact",
    )

    assert root == tmp_path
    assert calls == [True, False]
    assert (tmp_path / "control_interval_sweep_summary_feasible.csv").exists()
    assert (tmp_path / "control_interval_sweep_summary_nonfeasible.csv").exists()


def test_five_plus_skips_deadline_enforced_by_default(
    tmp_path,
    monkeypatch,
    make_row,
):
    monkeypatch.setattr(sweep, "get_sweep_output_directory", lambda _n_links: tmp_path)
    monkeypatch.delenv(sweep.ENABLE_DEADLINE_PASS_5PLUS_ENV, raising=False)

    calls = []
    stale_feasible_csv = tmp_path / "control_interval_sweep_summary_feasible.csv"
    stale_feasible_csv.write_text("stale\n", encoding="utf-8")
    unbounded_rows = [_feasible_row(make_row, 40, 30)]

    def fake_run_sweep_pass(*args, **kwargs):
        calls.append(kwargs.get("force_deadline"))
        if kwargs.get("force_deadline") is True:
            raise AssertionError("deadline-enforced pass should have been skipped")
        return unbounded_rows

    monkeypatch.setattr(sweep, "_run_sweep_pass", fake_run_sweep_pass)

    root = sweep.sweep_control_intervals(
        n_links=5,
        control_interval_start_ms=20,
        control_interval_stop_ms=20,
        control_interval_step_ms=10,
        horizon_start=20,
        horizon_stop=20,
        horizon_step=5,
        workers=1,
        progress_style="compact",
    )

    assert root == tmp_path
    assert calls == [False]
    assert not stale_feasible_csv.exists()
    assert (tmp_path / "control_interval_sweep_summary_nonfeasible.csv").exists()


def test_five_plus_can_reenable_deadline_enforced_with_env_override(
    tmp_path,
    monkeypatch,
    make_row,
):
    monkeypatch.setattr(sweep, "get_sweep_output_directory", lambda _n_links: tmp_path)
    monkeypatch.setenv(sweep.ENABLE_DEADLINE_PASS_5PLUS_ENV, "1")

    calls = []
    feasible_rows = [
        _feasible_row(make_row, 20, 20),
        _feasible_row(make_row, 30, 25),
    ]
    unbounded_rows = [_feasible_row(make_row, 40, 30)]

    def fake_run_sweep_pass(*args, **kwargs):
        calls.append(kwargs.get("force_deadline"))
        if kwargs.get("force_deadline") is True:
            return feasible_rows
        return unbounded_rows

    monkeypatch.setattr(sweep, "_run_sweep_pass", fake_run_sweep_pass)

    root = sweep.sweep_control_intervals(
        n_links=5,
        control_interval_start_ms=20,
        control_interval_stop_ms=20,
        control_interval_step_ms=10,
        horizon_start=20,
        horizon_stop=20,
        horizon_step=5,
        workers=1,
        progress_style="compact",
    )

    assert root == tmp_path
    assert calls == [True, False]
    assert (tmp_path / "control_interval_sweep_summary_feasible.csv").exists()
    assert (tmp_path / "control_interval_sweep_summary_nonfeasible.csv").exists()
