"""Unit tests for deadline fallback behavior in simulation.py."""
from __future__ import annotations

import numpy as np

from pendulum.simulation import _resolve_applied_control


def test_on_time_solution_is_applied():
    solved = np.array([[1.25]])
    previous = np.array([[0.5]])

    applied, fallback_used = _resolve_applied_control(
        solved_u=solved,
        solve_time=0.039,
        deadline_s=0.04,
        previous_applied_u=previous,
        enforce_deadline=True,
    )

    assert fallback_used is False
    assert applied.shape == (1, 1)
    assert applied[0, 0] == 1.25


def test_late_solution_falls_back_to_previous_control_when_deadline_enforced():
    solved = np.array([[1.25]])
    previous = np.array([[-0.75]])

    applied, fallback_used = _resolve_applied_control(
        solved_u=solved,
        solve_time=0.041,
        deadline_s=0.04,
        previous_applied_u=previous,
        enforce_deadline=True,
    )

    assert fallback_used is True
    assert applied.shape == (1, 1)
    assert applied[0, 0] == -0.75


def test_late_solution_on_first_step_holds_zero_control():
    solved = np.array([[2.0]])
    previous = np.zeros((1, 1), dtype=float)

    applied, fallback_used = _resolve_applied_control(
        solved_u=solved,
        solve_time=0.052,
        deadline_s=0.05,
        previous_applied_u=previous,
        enforce_deadline=True,
    )

    assert fallback_used is True
    assert applied.shape == (1, 1)
    assert applied[0, 0] == 0.0


def test_late_solution_is_still_applied_in_unbounded_mode():
    solved = np.array([[1.25]])
    previous = np.array([[-0.75]])

    applied, fallback_used = _resolve_applied_control(
        solved_u=solved,
        solve_time=0.041,
        deadline_s=0.04,
        previous_applied_u=previous,
        enforce_deadline=False,
    )

    assert fallback_used is False
    assert applied.shape == (1, 1)
    assert applied[0, 0] == 1.25
