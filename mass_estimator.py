"""Online estimate of the link masses from the measured motion.

A long chain is so sensitive that a controller built for the wrong masses cannot
balance it, however fast it solves.  The motion itself shows the masses: over one
control interval the model predicts where the chain should be for the masses it
assumes, and the difference to the measured state says which links are heavier or
lighter than assumed.

The estimator is a recursive least-squares (extended Kalman) filter for one scale
per link.  A scale multiplies the link's nominal mass and inertia together, so it
stands for a link of known shape and unknown density.  Everything else in the
model (cart mass, lengths, friction) is taken as known.
"""
from __future__ import annotations

import math
from typing import Any, Mapping, Optional

import casadi as ca
import numpy as np

from template_model import build_symbolic_model
from template_simulator import Rk4Model, rk4_step

# Before any motion is seen: masses are probably within about 5% of nominal.
PRIOR_STD = 0.05
# Estimates are kept inside this range so that a bad measurement cannot produce
# a model the solver cannot handle.
MIN_SCALE, MAX_SCALE = 0.7, 1.3
# How far one interval's measured state may differ from the prediction for
# reasons other than wrong masses.  Smaller values trust the motion more.
POSITION_STD = 1.0e-4
RATE_STD = 1.0e-3


# The sensitivity only steers the correction, so it can use much longer
# integration steps than the prediction it corrects.
SENSITIVITY_STEP_S = 0.02


def _mass_sensitivity(params: Mapping[str, Any], interval_s: float) -> ca.Function:
    """Return (state, force, scales) -> derivative of the state one interval later by the scales."""
    symbolic = build_symbolic_model(params)
    x, u, scale = symbolic["x"], symbolic["u"], symbolic["p"]
    dynamics = ca.Function("f", [x, u, scale], [symbolic["f_expl"]])
    steps = max(1, math.ceil(interval_s / SENSITIVITY_STEP_S - 1.0e-9))
    dt = interval_s / steps
    end = x
    for _ in range(steps):
        end = rk4_step(dynamics, end, u, scale, dt)
    derivative = ca.jtimes(end, scale, ca.DM.eye(scale.numel()))
    return ca.Function("mass_sensitivity", [x, u, scale], [derivative], {"cse": True})


class LinkMassEstimator:
    """Estimates one mass scale per link from successive measured states."""

    def __init__(self, params: Mapping[str, Any], model: Rk4Model):
        self.n_links = int(params["n_links"])
        self._interval_s = float(params["t_step"])
        self._model = model
        self._sensitivity = _mass_sensitivity(params, self._interval_s)
        half = 1 + self.n_links
        self._noise = np.diag(np.concatenate((np.full(half, POSITION_STD**2), np.full(half, RATE_STD**2))))
        self.reset()

    def reset(self) -> None:
        """Forget everything learned and return to the nominal masses."""
        self.scale = np.ones(self.n_links)
        self.covariance = np.eye(self.n_links) * PRIOR_STD**2
        self._last_state: Optional[np.ndarray] = None
        self._last_force: Optional[float] = None

    def observe(self, state: np.ndarray, force_until_now: Optional[float] = None) -> np.ndarray:
        """Use the state measured one interval after the last one, and return the scales.

        ``force_until_now`` is the force applied during that interval.  It can be
        left out when it was already announced with ``announce_force``.
        """
        measured = np.asarray(state, dtype=float).reshape(-1)
        force = self._last_force if force_until_now is None else force_until_now
        if self._last_state is not None and force is not None:
            self._update(self._last_state, float(force), measured)
        self._last_state, self._last_force = measured.copy(), None
        return self.scale

    def announce_force(self, force: float) -> None:
        """Tell the estimator which force acts from the last measurement on."""
        self._last_force = float(force)

    def _update(self, start: np.ndarray, force: float, measured: np.ndarray) -> None:
        predicted = self._model.advance_function(self._interval_s)(start, force, self.scale)
        error = measured - np.asarray(predicted, dtype=float).reshape(-1)
        jacobian = np.asarray(self._sensitivity(start, force, self.scale), dtype=float)
        if not (np.all(np.isfinite(error)) and np.all(np.isfinite(jacobian))):
            return
        innovation = jacobian @ self.covariance @ jacobian.T + self._noise
        gain = np.linalg.solve(innovation, jacobian @ self.covariance).T
        self.scale = np.clip(self.scale + gain @ error, MIN_SCALE, MAX_SCALE)
        # Joseph form keeps the covariance positive definite.
        keep = np.eye(self.n_links) - gain @ jacobian
        self.covariance = keep @ self.covariance @ keep.T + gain @ self._noise @ gain.T
