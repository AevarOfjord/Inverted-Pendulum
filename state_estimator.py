"""Estimate the full state, and what is unknown about the chain, from noisy encoder readings.

Real sensors read the cart position and the joint angles, not the rates.  Every reading is
slightly wrong, the encoders' zero points are slightly off, and the chain's masses and
friction differ from the model.  A long chain cannot be balanced on such readings directly.
This estimator combines every reading with the model instead.

It is an extended Kalman filter for the state, the numbers in ``ChainUnknowns`` and one zero
offset per joint encoder.  The absolute angles are never measured: gravity reveals the
offsets, because the chain only moves the way it does if upright is where it really is.
Encoders are read once per physics tick (1 kHz), and the readings of one control interval
are processed together:

1. Simulate the interval from the last estimate, and linearize along that motion.
2. Find the correction at the start of the interval that best explains all readings,
   weighed against how certain the last estimate was.
3. Carry the corrected estimate to the end of the interval.
"""
from __future__ import annotations

from typing import Any

import casadi as ca
import numpy as np

from chain_friction import (
    ChainUnknowns,
    build_chain_dynamics,
    joint_matrix,
    model_friction_curve,
)
from constants import PHYSICS_DT_S
from mass_estimator import MAX_SCALE, MIN_SCALE, PRIOR_STD
from params_schema import SimulationParams
from template_simulator import rk4_step

# How far each unknown may be from its nominal value before any motion is seen.
DAMPING_SCALE_STD = 0.2
CART_DRY_FRICTION_STD_N = 1.0
JOINT_DRY_FRICTION_STD_NM = 5.0e-4
LOG_FRICTION_SPEED_STD = 0.7  # a factor of two either way
DEFAULT_OFFSET_STD_RAD = 3.0e-3
# The chain starts close to rest, but not exactly.
INITIAL_RATE_STD = 0.02
# Rate error the model may pick up in one control interval for reasons it does not know.
# Larger values forget old readings sooner.
RATE_DRIFT_STD = 2.0e-4
# Readings are never trusted beyond this, so that perfect ones stay well-conditioned.
MIN_READING_STD = 1.0e-6
# Readings this many standard deviations less likely than expected mean that something pushed
# the chain.  A push is then estimated too: a horizontal force on every link during the interval.
SURPRISE_LIMIT = 6.0
PUSH_STD_N = 1.0
# The linearization is refreshed this often; the motion itself is stepped every tick.
LINEARIZATION_TICKS = 5


class _IntervalFunctions:
    """The model's motion over one control interval, compiled."""

    def __init__(self, params: SimulationParams, ticks: int):
        dynamics, self.jacobian = build_chain_dynamics(params, model_friction_curve)
        n = params.n_links
        nx, n_unknowns = dynamics.size1_in(0), dynamics.size1_in(2)
        no_push = ca.DM.zeros(n)
        x, u, p = ca.SX.sym("x", nx), ca.SX.sym("u"), ca.SX.sym("p", n_unknowns)
        end = rk4_step(lambda state, force, unknowns: dynamics(state, force, unknowns, no_push), x, u, p, PHYSICS_DT_S)
        tick = ca.Function("tick", [x, u, p], [end], {"cse": True})
        # The planned force leaves out how the cart's friction differs from the nominal damping.
        speed = x[1 + n]
        friction = (
            p[2 * n + 1] * model_friction_curve(speed / ca.exp(p[-2]))
            + (p[n] - 1.0) * params.cart_damping * speed
        )
        total = ca.fmax(ca.fmin(u + friction, params.force_limit), -params.force_limit)
        compensate = ca.Function("compensate", [x, u, p], [total])

        x, forces, p = ca.MX.sym("x", nx), ca.MX.sym("u", ticks), ca.MX.sym("p", n_unknowns)
        states = [x]
        for index in range(ticks):
            states.append(tick(states[-1], forces[index], p))
        # (state, force per tick, unknowns) -> state after every tick
        self.motion = ca.Function("motion", [x, forces, p], [ca.horzcat(*states[1:])])

        planned, state, applied = forces, x, []
        for index in range(ticks):
            applied.append(compensate(state, planned[index], p))
            state = tick(state, applied[-1], p)
        # (state, planned force per tick, unknowns) -> state at the end, force to apply per tick
        self.compensated = ca.Function("compensated", [x, planned, p], [state, ca.vertcat(*applied)])

        n_inputs = n_unknowns + n
        sensitivity = ca.horzcat(ca.DM.eye(nx), ca.DM.zeros(nx, n_inputs))
        lower = ca.horzcat(ca.DM.zeros(n_inputs, nx), ca.DM.eye(n_inputs))
        sensitivities = []
        for first in range(0, ticks, LINEARIZATION_TICKS):
            length = min(LINEARIZATION_TICKS, ticks - first)
            middle = first + length // 2
            slope = PHYSICS_DT_S * self.jacobian(states[middle], forces[middle], p, no_push)[1]
            for _ in range(length):
                change = slope @ ca.vertcat(sensitivity, lower)
                sensitivity = sensitivity + change + 0.5 * (slope[:, :nx] @ change)
                sensitivities.append(sensitivity)
        # As ``motion``, and per tick the derivative of the state by (initial state, unknowns, push)
        self.linearized = ca.Function(
            "linearized", [x, forces, p], [ca.horzcat(*states[1:]), ca.horzcat(*sensitivities)],
        )


class StateEstimator:
    """Estimates the state and the chain's unknowns from cart and joint encoder readings."""

    def __init__(self, params: SimulationParams, reading_std: float, offset_std: float = DEFAULT_OFFSET_STD_RAD):
        self.n_links = n = int(params.n_links)
        self.n_readings = 1 + n
        self._nx = 2 * self.n_readings
        self._n_dynamic = self._nx + 3 * n + 4  # what the motion depends on
        self._size = self._n_dynamic + n  # and the encoder offsets
        self.ticks = max(1, round(float(params.t_step) / PHYSICS_DT_S))
        self._functions = _IntervalFunctions(params, self.ticks)
        self.reading_std = max(float(reading_std), MIN_READING_STD)
        # Readings are encoder @ positions + offsets.
        self._encoder = np.eye(self.n_readings)
        self._encoder[1:, 1:] = joint_matrix(n)

        self._drift = np.zeros(self._size)
        self._drift[self.n_readings : self._nx] = RATE_DRIFT_STD**2
        self._prior_std = np.concatenate((
            np.full(n, PRIOR_STD), np.full(n + 1, DAMPING_SCALE_STD),
            [CART_DRY_FRICTION_STD_N], np.full(n, JOINT_DRY_FRICTION_STD_NM),
            np.full(2, LOG_FRICTION_SPEED_STD),
        ))
        self._offset_std = float(offset_std)
        self._speed_logs = ChainUnknowns.nominal(n).vector()[-2:]
        self._lower = np.concatenate((np.full(n, MIN_SCALE), np.zeros(n + 1), [-10.0], np.zeros(n), self._speed_logs - 2.5))
        self._upper = np.concatenate((np.full(n, MAX_SCALE), np.full(n + 1, 3.0), [10.0], np.full(n, 1.0e-2), self._speed_logs + 2.5))
        self.reset(np.zeros(self.n_readings))

    def reset(self, first_reading: np.ndarray) -> None:
        """Start from one reading of a chain at rest, knowing nothing but the nominal model."""
        decode = np.linalg.inv(self._encoder)
        positions = decode @ np.asarray(first_reading, dtype=float).reshape(-1)
        self.state = np.concatenate((positions, np.zeros(self.n_readings)))
        self.unknowns = ChainUnknowns.nominal(self.n_links).vector()
        self.offsets = np.zeros(self.n_links)
        self.pushed = False

        covariance = np.zeros((self._size, self._size))
        reading_error = np.eye(self.n_readings) * self.reading_std**2
        reading_error[1:, 1:] += np.eye(self.n_links) * self._offset_std**2
        covariance[: self.n_readings, : self.n_readings] = decode @ reading_error @ decode.T
        rates = slice(self.n_readings, self._nx)
        covariance[rates, rates] = np.eye(self.n_readings) * INITIAL_RATE_STD**2
        dynamic = slice(self._nx, self._n_dynamic)
        covariance[dynamic, dynamic] = np.diag(self._prior_std**2)
        # An offset that reads high makes the first angles come out high too.
        offsets = slice(self._n_dynamic, self._size)
        covariance[offsets, offsets] = np.eye(self.n_links) * self._offset_std**2
        covariance[: self.n_readings, offsets] = -decode[:, 1:] * self._offset_std**2
        covariance[offsets, : self.n_readings] = covariance[: self.n_readings, offsets].T
        self.covariance = covariance

    @property
    def scale(self) -> np.ndarray:
        """The estimated relative link masses."""
        return self.unknowns[: self.n_links]

    @property
    def joint_friction(self) -> tuple[np.ndarray, np.ndarray, float]:
        """The estimated relative joint damping, dry friction, and speed at which that develops."""
        n = self.n_links
        return self.unknowns[n + 1 : 2 * n + 1], self.unknowns[2 * n + 2 : -2], float(np.exp(self.unknowns[-1]))

    def _per_tick(self, force: Any) -> np.ndarray:
        return np.broadcast_to(np.asarray(force, dtype=float).reshape(-1), (self.ticks,))

    def predict(self, force: Any) -> np.ndarray:
        """Return the state one interval from now under ``force``: one value, or one per tick."""
        return np.asarray(self._functions.motion(self.state, self._per_tick(force), self.unknowns))[:, -1]

    def compensate(self, state: np.ndarray, planned_force: Any) -> tuple[np.ndarray, np.ndarray]:
        """Add the cart friction that the solver's model leaves out to its force.

        Returns the state one interval after ``state``, and the force to apply in each tick.
        """
        end, forces = self._functions.compensated(state, self._per_tick(planned_force), self.unknowns)
        return np.asarray(end).reshape(-1), np.asarray(forces).reshape(-1)

    def upright_slope(self) -> np.ndarray:
        """Return the Jacobian of the motion at upright by (state, force), once cart friction is compensated."""
        n = self.n_links
        unknowns = self.unknowns.copy()
        unknowns[n], unknowns[2 * n + 1] = 1.0, 0.0
        zeros = np.zeros(self._nx)
        by_state = np.asarray(self._functions.jacobian(zeros, 0.0, unknowns, np.zeros(n))[1])[:, : self._nx]
        still, pushed = (np.asarray(self._functions.jacobian(zeros, force, unknowns, np.zeros(n))[0]) for force in (0.0, 1.0))
        return np.hstack((by_state, pushed - still))

    def update(self, readings: np.ndarray, force: Any) -> np.ndarray:
        """Use the readings after each tick of one interval, and return the state at its end.

        ``force`` acted during the interval: one value, or one per tick.
        """
        predicted, stacked = (np.asarray(p) for p in self._functions.linearized(self.state, self._per_tick(force), self.unknowns))
        expected = predicted[: self.n_readings].T @ self._encoder.T
        expected[:, 1:] += self.offsets
        errors = (np.asarray(readings, dtype=float) - expected).reshape(-1) / self.reading_std
        # sensitivity[i, j, k]: change of state i at tick j by unknown k, the pushes last.
        sensitivity = stacked.reshape(self._nx, self.ticks, -1)
        by_push = sensitivity[:, :, self._n_dynamic :]
        sensitivity = sensitivity[:, :, : self._n_dynamic]
        observed = np.zeros((self.ticks, self.n_readings, self._size))
        observed[:, :, : self._n_dynamic] = np.tensordot(self._encoder, sensitivity[: self.n_readings], 1).transpose(1, 0, 2)
        observed[:, 1:, self._n_dynamic :] = np.eye(self.n_links)
        if not (np.all(np.isfinite(errors)) and np.all(np.isfinite(observed))):
            raise FloatingPointError("The state estimate diverged.")

        # Work with a square root of the covariance: its entries differ by many orders of magnitude.
        spread = np.sqrt(np.diag(self.covariance)) + 1.0e-12
        root = spread[:, None] * np.linalg.cholesky(self.covariance / np.outer(spread, spread) + 1.0e-10 * np.eye(self._size))
        transition = np.eye(self._size)
        transition[: self._nx, : self._n_dynamic] = sensitivity[:, -1]
        carried = transition @ root
        scaled = observed.reshape(-1, self._size) @ root / self.reading_std
        solution, information = self._explain(scaled, errors)
        surprise = errors @ (errors - scaled @ solution)
        self.pushed = bool(surprise > errors.size + SURPRISE_LIMIT * np.sqrt(2.0 * errors.size))
        if self.pushed:
            observed_push = np.tensordot(self._encoder, by_push[: self.n_readings], 1).transpose(1, 0, 2)
            scaled_push = observed_push.reshape(-1, self.n_links) * PUSH_STD_N / self.reading_std
            carried_push = np.zeros((self._size, self.n_links))
            carried_push[: self._nx] = by_push[:, -1] * PUSH_STD_N
            root = np.hstack((root, np.zeros_like(carried_push)))
            carried = np.hstack((carried, carried_push))
            solution, information = self._explain(np.hstack((scaled, scaled_push)), errors)

        correction = root @ solution
        self.state = predicted[:, -1] + carried[: self._nx] @ solution
        self.unknowns = np.clip(self.unknowns + correction[self._nx : self._n_dynamic], self._lower, self._upper)
        self.offsets = self.offsets + correction[self._n_dynamic :]
        covariance = carried @ np.linalg.solve(information, carried.T) + np.diag(self._drift)
        self.covariance = 0.5 * (covariance + covariance.T)
        return self.state

    @staticmethod
    def _explain(scaled: np.ndarray, errors: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """Return the likeliest unknowns for these errors, all in standard deviations, and their information."""
        information = np.eye(scaled.shape[1]) + scaled.T @ scaled
        return np.linalg.solve(information, scaled.T @ errors), information
