"""When a state counts as balanced."""
from __future__ import annotations

from typing import Any, Mapping

import numpy as np

from pendulum.constants import (
    CONVERGENCE_ANGLE_THRESHOLD_RAD,
    CONVERGENCE_CART_POSITION_THRESHOLD_M,
    CONVERGENCE_RATE_THRESHOLD_RAD_S,
)
from pendulum.parameters import SimulationParams


def state_within_balance_thresholds(
    state: np.ndarray,
    params: SimulationParams | Mapping[str, Any],
) -> bool:
    """Return True when the current state is inside the upright hold region."""
    from pendulum.model import unpack_state  # local import avoids circular dep

    _, theta, _, dtheta = unpack_state(state, params=params)
    wrapped_theta = np.arctan2(np.sin(theta), np.cos(theta))
    return bool(
        np.max(np.abs(wrapped_theta)) <= CONVERGENCE_ANGLE_THRESHOLD_RAD
        and np.max(np.abs(dtheta)) <= CONVERGENCE_RATE_THRESHOLD_RAD_S
        and abs(float(state.reshape(-1)[0])) <= CONVERGENCE_CART_POSITION_THRESHOLD_M
    )
