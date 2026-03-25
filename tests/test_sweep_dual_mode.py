"""Tests for explicit dual-mode sweep execution across all link counts."""
from __future__ import annotations

import sweep


def _successful_row(make_row, control_interval_ms: int, horizon: int, *, mode: str):
    return make_row(
        control_interval_ms=control_interval_ms,
        control_interval_s=control_interval_ms / 1000.0,
        horizon=horizon,
        horizon_time_s=(control_interval_ms / 1000.0) * horizon,
        cart_position_limit=1.0,
        final_hold_duration_s=2.5,
        real_time_safe=1,
        missed_deadlines=0,
        mode=mode,
    )


def test_one_link_runs_both_deadline_enforced_and_unbounded_passes(
    tmp_path,
    monkeypatch,
    make_row,
):
    monkeypatch.setattr(sweep, "get_sweep_output_directory", lambda _n_links: tmp_path)

    calls = []

    def fake_run_sweep_pass(*args, **kwargs):
        calls.append(kwargs.get("force_deadline"))
        if kwargs.get("force_deadline") is True:
            return [_successful_row(make_row, 20, 20, mode="deadline_enforced")]
        return [_successful_row(make_row, 20, 20, mode="unbounded")]

    monkeypatch.setattr(sweep, "_run_sweep_pass", fake_run_sweep_pass)

    root = sweep.sweep_control_intervals(
        n_links=1,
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
    assert (tmp_path / "Feasible" / "control_interval_sweep_summary.csv").exists()
    assert (tmp_path / "Nonfeasible" / "control_interval_sweep_summary.csv").exists()


def test_sweep_can_write_to_an_explicit_output_directory(
    tmp_path,
    monkeypatch,
    make_row,
):
    explicit_root = tmp_path / "PreSweep"

    calls = []

    def fake_run_sweep_pass(*args, **kwargs):
        calls.append(kwargs.get("force_deadline"))
        if kwargs.get("force_deadline") is True:
            return [_successful_row(make_row, 20, 20, mode="deadline_enforced")]
        return [_successful_row(make_row, 20, 20, mode="unbounded")]

    monkeypatch.setattr(sweep, "_run_sweep_pass", fake_run_sweep_pass)

    root = sweep.sweep_control_intervals(
        n_links=1,
        control_interval_start_ms=20,
        control_interval_stop_ms=20,
        control_interval_step_ms=10,
        horizon_start=20,
        horizon_stop=20,
        horizon_step=5,
        workers=1,
        progress_style="compact",
        output_directory=explicit_root,
    )

    assert root == explicit_root
    assert calls == [True, False]
    assert (explicit_root / "Feasible" / "control_interval_sweep_summary.csv").exists()
    assert (explicit_root / "Nonfeasible" / "control_interval_sweep_summary.csv").exists()


def test_seven_plus_skips_deadline_enforced_by_default(
    tmp_path,
    monkeypatch,
    make_row,
):
    monkeypatch.setattr(sweep, "get_sweep_output_directory", lambda _n_links: tmp_path)
    monkeypatch.delenv(sweep.ENABLE_DEADLINE_PASS_5PLUS_ENV, raising=False)

    calls = []
    stale_feasible_csv = tmp_path / "Feasible" / "control_interval_sweep_summary.csv"
    stale_feasible_csv.parent.mkdir(parents=True, exist_ok=True)
    stale_feasible_csv.write_text("stale\n", encoding="utf-8")

    def fake_run_sweep_pass(*args, **kwargs):
        calls.append(kwargs.get("force_deadline"))
        if kwargs.get("force_deadline") is True:
            raise AssertionError("deadline-enforced pass should have been skipped")
        return [_successful_row(make_row, 40, 30, mode="unbounded")]

    monkeypatch.setattr(sweep, "_run_sweep_pass", fake_run_sweep_pass)

    root = sweep.sweep_control_intervals(
        n_links=7,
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
    assert (tmp_path / "Nonfeasible" / "control_interval_sweep_summary.csv").exists()


def test_seven_plus_can_reenable_deadline_enforced_with_env_override(
    tmp_path,
    monkeypatch,
    make_row,
):
    monkeypatch.setattr(sweep, "get_sweep_output_directory", lambda _n_links: tmp_path)
    monkeypatch.setenv(sweep.ENABLE_DEADLINE_PASS_5PLUS_ENV, "1")

    calls = []

    def fake_run_sweep_pass(*args, **kwargs):
        calls.append(kwargs.get("force_deadline"))
        if kwargs.get("force_deadline") is True:
            return [_successful_row(make_row, 20, 20, mode="deadline_enforced")]
        return [_successful_row(make_row, 40, 30, mode="unbounded")]

    monkeypatch.setattr(sweep, "_run_sweep_pass", fake_run_sweep_pass)

    root = sweep.sweep_control_intervals(
        n_links=7,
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
    assert (tmp_path / "Feasible" / "control_interval_sweep_summary.csv").exists()
    assert (tmp_path / "Nonfeasible" / "control_interval_sweep_summary.csv").exists()
