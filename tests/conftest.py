"""Shared pytest configuration and fixtures for the InvertedPendulum test suite."""
import pytest


@pytest.fixture(scope="function")
def make_row():
    """Build a minimal sweep result row dict with passing default values."""
    def _make_row(**overrides):
        defaults = {
            "status": "success",
            "converged": 1,
            "convergence_time_s": 5.0,
            "max_wrapped_angle_rad": 0.02,
            "max_angular_rate_rad_s": 0.10,
            "max_cart_excursion_m": 0.5,    # within TRACK_HALF_LENGTH_M=1.0
            "avg_solve_ms": 8.0,
            "solve_time_std_ms": 1.2,
            "p95_solve_ms": 12.0,
            "p99_solve_ms": 13.5,
            "max_solve_ms": 15.0,            # less than control_interval_ms=20
            "deadline_margin_min_ms": 5.0,
            "p95_deadline_ratio": 0.6,
            "max_deadline_ratio": 0.75,
            "missed_deadlines": 0,
            "deadline_overrun_rate": 0.0,
            "deadline_overrun_total_ms": 0.0,
            "real_time_safe": 1,
            "retry_count": 0,
            "retry_rate": 0.0,
            "peak_cart_accel_m_s2": 4.0,
            "rms_cart_accel_m_s2": 2.5,
            "control_effort_l1": 30.0,
            "max_accel_utilization": 0.4,
            "peak_derived_force_N": 8.0,
            "rms_derived_force_N": 5.0,
            "rms_cart_position_m": 0.22,
            "max_cart_utilization": 0.5,
            "balance_hold_time_s": 10.0,
            "first_balance_time_s": 2.5,
            "balance_fraction": 1.0,
            "balance_entry_count": 1,
            "balance_exit_count": 0,
            "final_hold_duration_s": 12.0,
            "control_interval_ms": 20,
            "control_interval_s": 0.02,
            "horizon": 30,
            "horizon_time_s": 0.6,
            "cart_position_limit": 1.0,
            "csv_path": "",
            "failure_category": "none",
            "error_message": None,
        }
        defaults.update(overrides)
        return defaults

    return _make_row
