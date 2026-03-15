"""Unit tests for metrics.py — timing and convergence metrics."""
import math

import numpy as np
import pytest

from metrics import (
    compute_convergence_metrics,
    compute_timing_metrics,
    compute_trajectory_metrics,
)
from constants import (
    CONVERGENCE_ANGLE_THRESHOLD_RAD,
    CONVERGENCE_CART_POSITION_THRESHOLD_M,
    CONVERGENCE_RATE_THRESHOLD_RAD_S,
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _make_states(n_steps: int, n_links: int, pos=0.0, theta=0.0, dpos=0.0, dtheta=0.0) -> np.ndarray:
    """Build a uniform state array. State layout: [pos, theta_1..N, dpos, dtheta_1..N]."""
    state_size = 2 * (1 + n_links)
    states = np.zeros((n_steps, state_size))
    states[:, 0] = pos
    for i in range(n_links):
        states[:, 1 + i] = theta
    states[:, 1 + n_links] = dpos
    for i in range(n_links):
        states[:, 2 + n_links + i] = dtheta
    return states


# ---------------------------------------------------------------------------
# compute_timing_metrics
# ---------------------------------------------------------------------------

class TestTimingEmptyArray:
    def test_timing_empty_array(self):
        result = compute_timing_metrics(np.array([]), deadline=0.05)
        assert result["samples"] == 0
        assert math.isnan(result["avg_ms"])
        assert result["real_time_safe"] is False
        assert result["missed_deadlines"] == 0


class TestTimingAllWithinDeadline:
    def test_timing_all_within_deadline(self):
        times = np.full(10, 0.01)  # 10 ms each, deadline 50 ms
        result = compute_timing_metrics(times, deadline=0.05)
        assert result["missed_deadlines"] == 0
        assert result["real_time_safe"] is True
        assert result["avg_ms"] == pytest.approx(10.0)
        assert result["max_ms"] == pytest.approx(10.0)


class TestTimingSomeExceedDeadline:
    def test_timing_some_exceed_deadline(self):
        times = np.array([0.01] * 9 + [0.10])  # one exceeds 0.05 deadline
        result = compute_timing_metrics(times, deadline=0.05)
        assert result["missed_deadlines"] == 1
        assert result["real_time_safe"] is False


class TestTimingDeadlineExactlyHit:
    def test_timing_deadline_exactly_hit(self):
        # Strictly greater-than check: exactly at deadline should NOT miss
        times = np.array([0.05])
        result = compute_timing_metrics(times, deadline=0.05)
        assert result["missed_deadlines"] == 0


# ---------------------------------------------------------------------------
# compute_convergence_metrics
# ---------------------------------------------------------------------------

class TestConvergenceFullyConverged:
    def test_convergence_fully_converged(self):
        n_links = 1
        n_steps = 30
        params = {"n_links": n_links, "t_step": 0.1}

        states = np.zeros((n_steps, 2 * (1 + n_links)))
        # First 10 steps: pendulum hanging down (theta=pi)
        states[:10, 1] = math.pi
        # Last 20 steps: perfectly upright — all zeros (theta=0, dtheta=0, pos=0)
        # (already zero from np.zeros)

        result = compute_convergence_metrics(states, params)
        assert result["converged"] == 1
        # First converged index is 10 → 10 * 0.1 = 1.0 s
        assert result["convergence_time_s"] == pytest.approx(1.0)


class TestConvergenceNeverConverges:
    def test_convergence_never_converges(self):
        n_links = 1
        n_steps = 20
        params = {"n_links": n_links, "t_step": 0.1}

        # All steps have theta=pi (hanging, never upright)
        states = _make_states(n_steps, n_links, theta=math.pi)

        result = compute_convergence_metrics(states, params)
        assert result["converged"] == 0
        assert math.isnan(result["convergence_time_s"])


class TestConvergenceThresholdBoundary:
    def test_exactly_at_threshold_is_balanced(self):
        """A state exactly at each threshold value should count as balanced (<= not <)."""
        n_links = 1
        n_steps = 5
        params = {"n_links": n_links, "t_step": 0.1}

        states = np.zeros((n_steps, 2 * (1 + n_links)))
        # Set every step to exactly the threshold values
        states[:, 0] = CONVERGENCE_CART_POSITION_THRESHOLD_M   # pos at threshold
        states[:, 1] = CONVERGENCE_ANGLE_THRESHOLD_RAD          # theta at threshold
        states[:, 2 + n_links] = CONVERGENCE_RATE_THRESHOLD_RAD_S  # dtheta at threshold

        result = compute_convergence_metrics(states, params)
        assert result["converged"] == 1
        assert result["convergence_time_s"] == pytest.approx(0.0)


# ---------------------------------------------------------------------------
# compute_trajectory_metrics
# ---------------------------------------------------------------------------

class TestComputeTrajectoryMetrics:
    def test_max_cart_excursion(self):
        n_links = 1
        n_steps = 20
        # Cart positions from -0.8 to 0.8
        states = np.zeros((n_steps, 2 * (1 + n_links)))
        states[:, 0] = np.linspace(-0.8, 0.8, n_steps)

        result = compute_trajectory_metrics(states)
        assert result["max_cart_excursion_m"] == pytest.approx(0.8)
