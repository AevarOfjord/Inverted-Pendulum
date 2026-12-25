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

from dataclasses import dataclass
from typing import Any

import casadi as ca
import numpy as np

from pendulum.chain_friction import (
    ChainUnknowns,
    build_chain_dynamics,
    joint_matrix,
    model_friction_curve,
)
from pendulum.constants import PHYSICS_DT_S
from pendulum.mass_estimator import MAX_SCALE, MIN_SCALE, PRIOR_STD
from pendulum.parameters import SimulationParams
from pendulum.simulator import rk4_step

# How far each unknown may be from its nominal value before any motion is seen.
DAMPING_SCALE_STD = 0.2
CART_DRY_FRICTION_STD_N = 3.0
JOINT_DRY_FRICTION_STD_NM = 5.0e-4
LOG_FRICTION_SPEED_STD = 0.7  # a factor of two either way
DEFAULT_OFFSET_STD_RAD = 3.0e-3
# Time constant with which the motor force follows the command, in physics ticks (ms).
NOMINAL_FORCE_LAG = 1.0
FORCE_LAG_STD = 1.0
FORCE_LAG_LIMITS = (0.05, 10.0)
# The chain starts close to rest, but not exactly.
INITIAL_RATE_STD = 0.02
# Rate error the model may pick up in one control interval for reasons it does not know.
# Larger values forget old readings sooner.
RATE_DRIFT_STD = 2.0e-4
# Readings are never trusted beyond this, so that perfect ones stay well-conditioned.
MIN_READING_STD = 1.0e-6
# Readings this many standard deviations less likely than expected mean that something pushed
# the chain.  A push is then estimated too: a horizontal force on the cart and every link.
SURPRISE_LIMIT = 6.0
PUSH_STD_N = 1.0
# Dry friction does not follow the model's curve exactly around zero speed.  The cart force may
# differ from the model's in every interval by this share of the cart's dry friction.
CART_FRICTION_CURVE_ERROR = 0.03
# While little is known, in the first second, an interval is simulated again from the improved
# estimate as long as the last step was larger than this many standard deviations.
RELINEARIZED_INTERVALS = 50
RELINEARIZATION_STEP = 0.5
MAX_LINEARIZATIONS = 3
# The linearization is refreshed this often; the motion itself is stepped every tick.
LINEARIZATION_TICKS = 5


class _IntervalFunctions:
    """The model's motion over one control interval, compiled."""

    def __init__(self, params: SimulationParams, ticks: int):
        dynamics, self.jacobian = build_chain_dynamics(params, model_friction_curve)
        n = params.n_links
        nx, n_unknowns = dynamics.size1_in(0), dynamics.size1_in(2)
        no_push = ca.DM.zeros(n + 1)
        x, u, p, duration = ca.SX.sym("x", nx), ca.SX.sym("u"), ca.SX.sym("p", n_unknowns), ca.SX.sym("t")
        end = rk4_step(lambda state, force, unknowns: dynamics(state, force, unknowns, no_push), x, u, p, duration)
        advance = ca.Function("advance", [x, u, p, duration], [end], {"cse": True})
        # The planned force leaves out how the cart's friction differs from the nominal damping.
        speed = x[1 + n]
        friction = (
            p[2 * n + 1] * model_friction_curve(speed / ca.exp(p[-2]))
            + (p[n] - 1.0) * params.cart_damping * speed
        )
        total = ca.fmax(ca.fmin(u + friction, params.force_limit), -params.force_limit)
        compensate = ca.Function("compensate", [x, u, p], [total])

        # The acting force approaches the commanded one exponentially, which stands for every
        # delay between the command and the motor's force.
        x, acting, forces, unknowns = ca.MX.sym("x", nx), ca.MX.sym("a"), ca.MX.sym("u", ticks), ca.MX.sym("p", n_unknowns + 1)
        p, lag = unknowns[:-1], unknowns[-1]
        share = 1.0 - ca.exp(-1.0 / lag)
        share_slope = -ca.exp(-1.0 / lag) / lag**2
        states, actings, by_lag = [x], [acting], [ca.MX(0.0)]
        for index in range(ticks):
            missing = forces[index] - actings[-1]
            by_lag.append(by_lag[-1] * (1.0 - share) + share_slope * missing)
            actings.append(actings[-1] + share * missing)
            states.append(advance(states[-1], actings[-1], p, PHYSICS_DT_S))
        # (state, acting force, commanded force per tick, unknowns) -> state after every tick, acting force
        arguments = [x, acting, forces, unknowns]
        self.motion = ca.Function("motion", arguments, [ca.horzcat(*states[1:]), actings[-1]])

        state, force, commanded = x, acting, []
        for index in range(ticks):
            commanded.append(compensate(state, forces[index], p))
            force = force + share * (commanded[-1] - force)
            state = advance(state, force, p, PHYSICS_DT_S)
        # The same for a planned force per tick -> state at the end, acting force, force to command per tick
        self.compensated = ca.Function("compensated", arguments, [state, force, ca.vertcat(*commanded)])
        # (state, acting force, unknowns) -> state when a command given now takes effect
        self.lead = ca.Function("lead", [x, acting, unknowns], [advance(x, acting, p, lag * PHYSICS_DT_S)])

        n_inputs = n_unknowns + n + 1
        sensitivity = ca.horzcat(ca.DM.eye(nx), ca.DM.zeros(nx, n_inputs))
        lower = ca.horzcat(ca.DM.zeros(n_inputs, nx), ca.DM.eye(n_inputs))
        lag_sensitivity, sensitivities = ca.DM.zeros(nx), []
        for first in range(0, ticks, LINEARIZATION_TICKS):
            length = min(LINEARIZATION_TICKS, ticks - first)
            middle = first + length // 2
            slope = PHYSICS_DT_S * self.jacobian(states[middle], actings[middle + 1], p, no_push)[1]
            by_force = slope[:, nx + n_unknowns]
            for index in range(first, first + length):
                change = slope @ ca.vertcat(sensitivity, lower)
                sensitivity = sensitivity + change + 0.5 * (slope[:, :nx] @ change)
                change = slope[:, :nx] @ lag_sensitivity + by_force * by_lag[index + 1]
                lag_sensitivity = lag_sensitivity + change + 0.5 * (slope[:, :nx] @ change)
                sensitivities.append(ca.horzcat(
                    sensitivity[:, : nx + n_unknowns], lag_sensitivity, sensitivity[:, nx + n_unknowns :],
                ))
        # As ``motion``, and per tick the derivative of the state by (initial state, unknowns, push)
        self.linearized = ca.Function(
            "linearized", arguments, [ca.horzcat(*states[1:]), actings[-1], ca.horzcat(*sensitivities)],
        )


@dataclass
class Expectations:
    """What is known about the chain's unknowns before any motion is seen.

    Each vector holds the ``ChainUnknowns`` followed by the force lag.
    """

    prior: np.ndarray
    std: np.ndarray
    lower: np.ndarray
    upper: np.ndarray

    @classmethod
    def nominal(cls, n: int) -> Expectations:
        nominal = ChainUnknowns.nominal(n).vector()
        speed_logs = nominal[-2:]
        return cls(
            prior=np.append(nominal, NOMINAL_FORCE_LAG),
            std=np.concatenate((
                np.full(n, PRIOR_STD), np.full(n + 1, DAMPING_SCALE_STD),
                [CART_DRY_FRICTION_STD_N], np.full(n, JOINT_DRY_FRICTION_STD_NM),
                np.full(2, LOG_FRICTION_SPEED_STD), [FORCE_LAG_STD],
            )),
            lower=np.concatenate((
                np.full(n, MIN_SCALE), np.zeros(n + 1), [-20.0], np.zeros(n), speed_logs - 2.5, FORCE_LAG_LIMITS[:1],
            )),
            upper=np.concatenate((
                np.full(n, MAX_SCALE), np.full(n + 1, 3.0), [20.0], np.full(n, 1.0e-2), speed_logs + 2.5,
                FORCE_LAG_LIMITS[1:],
            )),
        )

    def expect(self, n: int, name: str, value: Any, std: Any) -> None:
        """Replace one unknown, as for ``StateEstimator.expect``."""
        where = {
            "mass_scale": slice(0, n), "cart_damping_scale": slice(n, n + 1),
            "joint_damping_scale": slice(n + 1, 2 * n + 1), "cart_dry_friction_n": slice(2 * n + 1, 2 * n + 2),
            "joint_dry_friction_nm": slice(2 * n + 2, 3 * n + 2), "force_lag_ticks": slice(3 * n + 4, 3 * n + 5),
        }[name]
        self.prior[where], self.std[where] = value, std


class StateEstimator:
    """Estimates the state and the chain's unknowns from cart and joint encoder readings."""

    def __init__(self, params: SimulationParams, reading_std: float, offset_std: float = DEFAULT_OFFSET_STD_RAD):
        self.n_links = n = int(params.n_links)
        self.n_readings = 1 + n
        self._nx = 2 * self.n_readings
        self._n_dynamic = self._nx + 3 * n + 5  # what the motion depends on
        self._size = self._n_dynamic + n  # and the encoder offsets
        self.ticks = max(1, round(float(params.t_step) / PHYSICS_DT_S))
        self._functions = _IntervalFunctions(params, self.ticks)
        self.reading_std = max(float(reading_std), MIN_READING_STD)
        # Readings are encoder @ positions + offsets.
        self._encoder = np.eye(self.n_readings)
        self._encoder[1:, 1:] = joint_matrix(n)

        self._drift = np.zeros(self._size)
        self._drift[self.n_readings : self._nx] = RATE_DRIFT_STD**2
        self._expected = Expectations.nominal(n)
        self._lower, self._upper = self._expected.lower, self._expected.upper
        self.offset_std = float(offset_std)  # used from the next reset on
        self.reset(np.zeros(self.n_readings))

    def expect(self, name: str, value: Any, std: Any) -> None:
        """Replace what is expected of one unknown from the next ``reset`` on.

        ``name`` is a field of ``ChainUnknowns``, except for the two speeds, or ``force_lag_ticks``.
        A ``std`` of 0 fixes the value.
        """
        self._expected.expect(self.n_links, name, value, std)

    def allow_rate_drift(self, std: float) -> None:
        """Set the link rate error per interval that the model may not be able to explain."""
        self._drift[self.n_readings + 1 : self._nx] = std**2

    def reset(self, first_reading: np.ndarray) -> None:
        """Start from one reading of a chain at rest, knowing nothing but the nominal model."""
        decode = np.linalg.inv(self._encoder)
        positions = decode @ np.asarray(first_reading, dtype=float).reshape(-1)
        self.state = np.concatenate((positions, np.zeros(self.n_readings)))
        self.acting_force = 0.0  # what the motor delivers at the moment of ``state``
        self.unknowns = self._expected.prior.copy()
        self.offsets = np.zeros(self.n_links)
        self.pushed = False
        self._intervals = 0

        covariance = np.zeros((self._size, self._size))
        reading_error = np.eye(self.n_readings) * self.reading_std**2
        reading_error[1:, 1:] += np.eye(self.n_links) * self.offset_std**2
        covariance[: self.n_readings, : self.n_readings] = decode @ reading_error @ decode.T
        rates = slice(self.n_readings, self._nx)
        covariance[rates, rates] = np.eye(self.n_readings) * INITIAL_RATE_STD**2
        dynamic = slice(self._nx, self._n_dynamic)
        covariance[dynamic, dynamic] = np.diag(self._expected.std**2)
        # An offset that reads high makes the first angles come out high too.
        offsets = slice(self._n_dynamic, self._size)
        covariance[offsets, offsets] = np.eye(self.n_links) * self.offset_std**2
        covariance[: self.n_readings, offsets] = -decode[:, 1:] * self.offset_std**2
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
        return self.unknowns[n + 1 : 2 * n + 1], self.unknowns[2 * n + 2 : -3], float(np.exp(self.unknowns[-2]))

    def _per_tick(self, force: Any) -> np.ndarray:
        return np.broadcast_to(np.asarray(force, dtype=float).reshape(-1), (self.ticks,))

    def predict(self, force: Any) -> tuple[np.ndarray, float]:
        """Return the state and acting force one interval from now under a command, one or per tick."""
        states, acting = self._functions.motion(self.state, self.acting_force, self._per_tick(force), self.unknowns)
        return np.asarray(states)[:, -1], float(acting)

    def compensate(self, state: np.ndarray, acting_force: float, planned_force: Any) -> tuple[np.ndarray, float, np.ndarray]:
        """Add the cart friction that the solver's model leaves out to its force.

        Returns the state and acting force one interval later, and the force to command in each tick.
        """
        end, acting, forces = self._functions.compensated(
            state, acting_force, self._per_tick(planned_force), self.unknowns,
        )
        return np.asarray(end).reshape(-1), float(acting), np.asarray(forces).reshape(-1)

    def lead(self, state: np.ndarray, acting_force: float) -> np.ndarray:
        """Return the state at the moment when a command given at ``state`` takes effect."""
        return np.asarray(self._functions.lead(state, acting_force, self.unknowns)).reshape(-1)

    def update(self, readings: np.ndarray, force: Any) -> np.ndarray:
        """Use the readings after each tick of one interval, and return the state at its end.

        ``force`` was commanded during the interval: one value, or one per tick.
        """
        # Work with a square root of the covariance: its entries differ by many orders of magnitude.
        spread = np.sqrt(np.diag(self.covariance)) + 1.0e-12
        root = spread[:, None] * np.linalg.cholesky(self.covariance / np.outer(spread, spread) + 1.0e-10 * np.eye(self._size))
        friction_error = CART_FRICTION_CURVE_ERROR * abs(self.unknowns[2 * self.n_links + 1])
        push_std = np.concatenate(([friction_error], np.zeros(self.n_links)))

        # Everything unknown is counted in standard deviations from the last estimate.
        found, solution = np.zeros(self._size), np.zeros(self._size)
        self._intervals += 1
        for _ in range(MAX_LINEARIZATIONS):
            shift = root @ found
            state = self.state + shift[: self._nx]
            unknowns = np.clip(self.unknowns + shift[self._nx : self._n_dynamic], self._lower, self._upper)
            offsets = self.offsets + shift[self._n_dynamic :]
            end, acting, errors, observed, carried = self._linearize(state, unknowns, offsets, readings, force)
            known = np.hstack((observed[:, : self._size] @ root, observed[:, self._size :]))
            target = errors + known[:, : self._size] @ found
            carried = np.hstack((carried[:, : self._size] @ root, carried[:, self._size :]))

            solution, information, surprise = self._explain(known, target, push_std)
            self.pushed = bool(surprise > errors.size + SURPRISE_LIMIT * np.sqrt(2.0 * errors.size))
            stds = np.full(self.n_readings, PUSH_STD_N) if self.pushed else push_std
            if self.pushed:
                solution, information, _ = self._explain(known, target, stds)
            carried[:, self._size :] *= stds
            step = solution[: self._size] - found
            if self._intervals > RELINEARIZED_INTERVALS or np.max(np.abs(step)) < RELINEARIZATION_STEP:
                break
            found = solution[: self._size]

        # ``step`` and the pushes are what the last simulation did not include yet.
        remaining = np.concatenate((step, solution[self._size :]))
        shift = root @ solution[: self._size]
        self.state = end + carried[: self._nx] @ remaining
        self.acting_force = acting
        self.unknowns = np.clip(self.unknowns + shift[self._nx : self._n_dynamic], self._lower, self._upper)
        self.offsets = self.offsets + shift[self._n_dynamic :]
        covariance = carried @ np.linalg.solve(information, carried.T) + np.diag(self._drift)
        self.covariance = 0.5 * (covariance + covariance.T)
        return self.state

    def _linearize(
        self, state: np.ndarray, unknowns: np.ndarray, offsets: np.ndarray, readings: np.ndarray, force: Any,
    ) -> tuple[np.ndarray, float, np.ndarray, np.ndarray, np.ndarray]:
        """Simulate the interval from this estimate and compare it with the readings.

        Returns the end state, the acting force at the end, the errors of all readings in standard
        deviations, their derivative by everything unknown followed by the pushes, and the
        derivative of the estimate at the end by the same.
        """
        predicted, acting, stacked = (np.asarray(part) for part in self._functions.linearized(
            state, self.acting_force, self._per_tick(force), unknowns,
        ))
        expected = predicted[: self.n_readings].T @ self._encoder.T
        expected[:, 1:] += offsets
        errors = (np.asarray(readings, dtype=float) - expected).reshape(-1) / self.reading_std
        # sensitivity[i, j, k]: change of state i at tick j by unknown k, the pushes last.
        sensitivity = stacked.reshape(self._nx, self.ticks, -1)
        dynamic, pushes = slice(0, self._n_dynamic), slice(self._size, self._size + self.n_readings)
        observed = np.zeros((self.ticks, self.n_readings, self._size + self.n_readings))
        by_reading = np.tensordot(self._encoder, sensitivity[: self.n_readings], 1).transpose(1, 0, 2)
        observed[:, :, dynamic] = by_reading[:, :, dynamic]
        observed[:, 1:, self._n_dynamic : self._size] = np.eye(self.n_links)
        observed[:, :, pushes] = by_reading[:, :, self._n_dynamic :]
        if not (np.all(np.isfinite(errors)) and np.all(np.isfinite(observed))):
            raise FloatingPointError("The state estimate diverged.")
        carried = np.eye(self._size, self._size + self.n_readings)
        carried[: self._nx, dynamic] = sensitivity[:, -1, dynamic]
        carried[: self._nx, pushes] = sensitivity[:, -1, self._n_dynamic :]
        return predicted[:, -1], float(acting.item()), errors, observed.reshape(errors.size, -1) / self.reading_std, carried

    def _explain(self, known: np.ndarray, target: np.ndarray, push_std: np.ndarray) -> tuple[np.ndarray, np.ndarray, float]:
        """Return the likeliest unknowns, their information matrix, and how unlikely the readings still are."""
        scaled = known.copy()
        scaled[:, self._size :] *= push_std
        information = np.eye(scaled.shape[1]) + scaled.T @ scaled
        solution = np.linalg.solve(information, scaled.T @ target)
        return solution, information, float(target @ (target - scaled @ solution))
