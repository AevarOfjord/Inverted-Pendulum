"""Tests for serial sweep-candidate revalidation."""
from __future__ import annotations

import sweep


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
