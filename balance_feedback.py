"""Correct the force of a finished MPC solve with readings that arrived since.

With solve-time compensation, the force for interval k is computed during interval
k-1 from the state predicted for the start of k.  By then newer readings have shown
how wrong that prediction was.  Near upright the correction this calls for is known
in advance: it is the LQR feedback on the difference.  It costs microseconds, so it
can use the newest estimate, which removes one interval of delay from the loop.

A chain amplifies noise much more for every millisecond of delay, and longer chains
do so more strongly.  Away from upright the linear feedback does not apply and the
MPC force is used unchanged.
"""
from __future__ import annotations

from typing import Any, Optional

import casadi as ca
import numpy as np
from scipy.linalg import expm, solve_discrete_are

from params_schema import SimulationParams
from template_model import build_symbolic_model

# The feedback acts while every link is this close to upright and this slow.
MAX_ANGLE_RAD = 0.3
MAX_RATE_RAD_S = 3.0
# Deviations and force that weigh the same in the feedback's cost.  The rates get
# the most weight, because noise shows up there first.
CART_POSITION_SCALE_M = 0.1
ANGLE_SCALE_RAD = 0.05
CART_VELOCITY_SCALE_M_S = 0.5
RATE_SCALE_RAD_S = 0.08
FORCE_SCALE_N = 20.0


class BalanceFeedback:
    """LQR correction of the MPC force around the upright position."""

    def __init__(self, params: SimulationParams):
        self.n_links = params.n_links
        self._interval_s = float(params.t_step)
        self._force_limit = float(params.force_limit)
        symbolic = build_symbolic_model(params)
        x, u, p = symbolic["x"], symbolic["u"], symbolic["p"]
        slope = ca.jacobian(symbolic["f_expl"], ca.vertcat(x, u))
        upright = ca.substitute(slope, ca.vertcat(x, u), ca.DM.zeros(x.numel() + 1))
        self._linearize = ca.Function("linearize_upright", [p], [upright], {"cse": True})
        self.reset()

    def reset(self) -> None:
        """Forget the gain, which belongs to the link masses of one run."""
        self._gain: Optional[np.ndarray] = None

    def gain(self, mass_scale: np.ndarray) -> np.ndarray:
        """Return the LQR gain for a force held over one control interval."""
        slope = np.asarray(self._linearize(mass_scale), dtype=float)
        nx = slope.shape[0]
        augmented = np.zeros((nx + 1, nx + 1))
        augmented[:nx] = slope * self._interval_s
        discrete = expm(augmented)[:nx]
        a, b = discrete[:, :nx], discrete[:, nx:]
        scales = np.concatenate((
            [CART_POSITION_SCALE_M], np.full(self.n_links, ANGLE_SCALE_RAD),
            [CART_VELOCITY_SCALE_M_S], np.full(self.n_links, RATE_SCALE_RAD_S),
        ))
        force_cost = np.array([[FORCE_SCALE_N**-2]])
        cost_to_go = solve_discrete_are(a, b, np.diag(scales**-2.0), force_cost)
        return np.linalg.solve(b.T @ cost_to_go @ b + force_cost, b.T @ cost_to_go @ a).reshape(-1)

    def near_upright(self, state: np.ndarray) -> bool:
        """Return True where the linear feedback is valid."""
        angles = state[1 : 1 + self.n_links]
        wrapped = np.arctan2(np.sin(angles), np.cos(angles))
        rates = state[2 + self.n_links :]
        return bool(np.max(np.abs(wrapped)) < MAX_ANGLE_RAD and np.max(np.abs(rates)) < MAX_RATE_RAD_S)

    def correct(self, force: float, planned_state: Any, state: np.ndarray, mass_scale: np.ndarray) -> float:
        """Return the force to apply at ``state`` when it was computed for ``planned_state``."""
        actual = np.asarray(state, dtype=float).reshape(-1)
        if planned_state is None or not self.near_upright(actual):
            return float(force)
        if self._gain is None:
            self._gain = self.gain(mass_scale)
        deviation = actual - np.asarray(planned_state, dtype=float).reshape(-1)
        return float(np.clip(force - self._gain @ deviation, -self._force_limit, self._force_limit))
