"""Shared pytest configuration and fixtures for the InvertedPendulum test suite."""
import sys
from pathlib import Path

import pytest

# Add project root to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))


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
            "p95_solve_ms": 12.0,
            "max_solve_ms": 15.0,            # less than control_interval_ms=20
            "missed_deadlines": 0,
            "real_time_safe": 1,
            "control_interval_ms": 20,
            "horizon": 30,
            "horizon_time_s": 0.6,
            "error_message": None,
        }
        defaults.update(overrides)
        return defaults

    return _make_row
