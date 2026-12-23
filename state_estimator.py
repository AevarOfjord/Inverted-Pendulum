"""Estimate the full state and the link masses from noisy position readings.

Real sensors read the cart position and the link angles, not the rates, and every
reading is slightly wrong.  A long chain cannot be balanced on such readings
directly: differentiating them multiplies the noise, and the unstable chain
multiplies it again.  This estimator combines every reading with the model instead.

It is an extended Kalman filter for the state and one mass scale per link (see
``mass_estimator.py`` for what a scale means).  Sensors are read once per physics
tick (1 kHz), and the readings of one control interval are processed together:

1. Simulate the interval from the last estimate, and linearize along that motion.
2. Find the correction at the start of the interval that best explains all
   readings, weighed against how certain the last estimate was.
3. Carry the corrected estimate to the end of the interval.

Everything else in the model (cart mass, lengths, friction) is taken as known.
"""
from __future__ import annotations

from typing import Any, Mapping

import casadi as ca
import numpy as np

from constants import PHYSICS_DT_S
from mass_estimator import MAX_SCALE, MIN_SCALE, PRIOR_STD
from template_model import build_dynamics_function, build_symbolic_model
from template_simulator import Rk4Model

# The chain starts close to rest, but not exactly.
INITIAL_RATE_STD = 0.02
# Rate error the model may pick up in one control interval for reasons other than
# wrong masses.  Larger values forget old readings sooner.
RATE_DRIFT_STD = 2.0e-4
# Readings are never trusted beyond this, so that perfect ones stay well-conditioned.
MIN_READING_STD = 1.0e-6
# The linearization is refreshed this often; the motion itself is stepped every tick.
LINEARIZATION_TICKS = 5


def _interval_function(params: Mapping[str, Any], model: Rk4Model, ticks: int) -> ca.Function:
    """Return (state, force per tick, scales) -> states after each tick, and their sensitivities.

    The sensitivities are stacked per tick: d state / d (initial state, scales).
    """
    symbolic = build_symbolic_model(params)
    nx, n_links = symbolic["x"].numel(), symbolic["p"].numel()
    size = nx + n_links
    arguments = [symbolic["x"], symbolic["u"], symbolic["p"]]
    dynamics = build_dynamics_function(symbolic)
    # build_dynamics_function() leaves out the derivative by the masses.
    by_scale = ca.Function("by_scale", arguments, [ca.jacobian(symbolic["f_expl"], symbolic["p"])], {"cse": True})

    x, forces, p = ca.MX.sym("x", nx), ca.MX.sym("u", ticks), ca.MX.sym("p", n_links)
    states = [x]
    for tick in range(ticks):
        states.append(model.tick_function(states[-1], forces[tick], p))
    u = ca.MX.sym("u")
    linearize = ca.Function("linearize", [x, u, p], [
        ca.horzcat(ca.jtimes(dynamics(x, u, p), x, ca.DM.eye(nx)), by_scale(x, u, p)),
    ])
    sensitivity = ca.horzcat(ca.DM.eye(nx), ca.DM.zeros(nx, n_links))
    lower = ca.horzcat(ca.DM.zeros(n_links, nx), ca.DM.eye(n_links))
    sensitivities = []
    for first in range(0, ticks, LINEARIZATION_TICKS):
        length = min(LINEARIZATION_TICKS, ticks - first)
        slope = PHYSICS_DT_S * linearize(states[first + length // 2], forces[first + length // 2], p)
        for _ in range(length):
            change = slope @ ca.vertcat(sensitivity, lower)
            sensitivity = sensitivity + change + 0.5 * (slope[:, :nx] @ change)
            sensitivities.append(sensitivity)
    assert sensitivities[-1].shape == (nx, size)
    return ca.Function("interval", [x, forces, p], [ca.horzcat(*states[1:]), ca.horzcat(*sensitivities)])


class StateEstimator:
    """Estimates the state and one mass scale per link from position readings."""

    def __init__(self, params: Mapping[str, Any], model: Rk4Model, reading_std: float):
        self.n_links = int(params["n_links"])
        self.n_readings = 1 + self.n_links
        self._nx = 2 * self.n_readings
        self._size = self._nx + self.n_links
        self.ticks = max(1, round(float(params["t_step"]) / PHYSICS_DT_S))
        self._interval = _interval_function(params, model, self.ticks)
        self._drift = np.zeros(self._size)
        self._drift[self.n_readings : self._nx] = RATE_DRIFT_STD**2
        self.reading_std = max(float(reading_std), MIN_READING_STD)
        self.reset(np.zeros(self.n_readings))

    def reset(self, first_reading: np.ndarray) -> None:
        """Start from one reading of a chain at rest with nominal masses."""
        self.state = np.concatenate((np.asarray(first_reading, dtype=float).reshape(-1), np.zeros(self.n_readings)))
        self.scale = np.ones(self.n_links)
        self.covariance = np.diag(np.concatenate((
            np.full(self.n_readings, self.reading_std**2),
            np.full(self.n_readings, INITIAL_RATE_STD**2),
            np.full(self.n_links, PRIOR_STD**2),
        )))

    def update(self, readings: np.ndarray, force: Any) -> np.ndarray:
        """Use the readings after each tick of one interval, and return the state at its end.

        ``force`` acted during the interval: one value, or one per tick.
        """
        forces = np.broadcast_to(np.asarray(force, dtype=float).reshape(-1), (self.ticks,))
        predicted, stacked = (np.asarray(part) for part in self._interval(self.state, forces, self.scale))
        errors = np.asarray(readings, dtype=float) - predicted[: self.n_readings].T
        # sensitivity[i, j, k]: change of state i at tick j by unknown k.
        sensitivity = stacked.reshape(self._nx, self.ticks, self._size)
        observed = sensitivity[: self.n_readings].transpose(1, 0, 2).reshape(-1, self._size) / self.reading_std
        weighted_errors = errors.reshape(-1) / self.reading_std
        if not (np.all(np.isfinite(weighted_errors)) and np.all(np.isfinite(observed))):
            raise FloatingPointError("The state estimate diverged.")

        information = observed.T @ observed
        shrink = np.linalg.solve(np.eye(self._size) + self.covariance @ information, self.covariance)
        correction = shrink @ (observed.T @ weighted_errors)

        transition = np.eye(self._size)
        transition[: self._nx] = sensitivity[:, -1]
        self.state = predicted[:, -1] + transition[: self._nx] @ correction
        self.scale = np.clip(self.scale + correction[self._nx :], MIN_SCALE, MAX_SCALE)
        covariance = transition @ shrink @ transition.T + np.diag(self._drift)
        self.covariance = 0.5 * (covariance + covariance.T)
        return self.state
