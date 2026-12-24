"""The controller as the rig sees it: twenty readings in, forces for the next intervals out."""
from __future__ import annotations

import math
import time
from dataclasses import dataclass
from typing import Callable, Optional

import numpy as np

from constants import PHYSICS_DT_S
from metrics import state_within_balance_thresholds
from rig.config import Rig
from rig.protocol import TICKS, Push, Telemetry
from simulation import build_controller, compute_control
from swingup_plan import compute_plan

# Time from sending an answer to the firmware acting on it, and back.
LINK_LATENCY_S = 0.002


@dataclass(frozen=True)
class Step:
    """One control interval as the controller saw it."""

    state: np.ndarray
    correction: Push  # for the interval that is running
    push: Push        # for the next one
    reserve: Push     # for the one after, in case the next answer is late
    mass_scale: np.ndarray
    solve_time: float
    late: bool
    recovered: bool
    balanced: bool


class RigController:
    """Runs the project's estimator and solver on encoder readings."""

    def __init__(self, rig: Rig, joint_zero: np.ndarray):
        """``joint_zero`` holds the raw joint readings of the chain hanging at rest."""
        self.rig = rig
        self.params = rig.controller_params()
        if round(self.params.t_step / PHYSICS_DT_S) != TICKS:
            raise ValueError(f"The firmware works in intervals of {TICKS} ms.")
        self.joint_zero = np.asarray(joint_zero, dtype=float)[: rig.n_links]
        self._signs = np.asarray(rig.joint_signs, dtype=float)
        self._mpc = build_controller(self.params, verbose=False, force_deadline=True, reading_std=rig.joint_noise)
        # A plan made for other masses and lengths can leave the solver stuck near hanging.
        plan = compute_plan(self._mpc, self.params, time_budget_s=20.0)
        self._mpc.initial_plan = (np.array(plan["states"]), np.array(plan["inputs"]))
        # Joint friction changes the rates in ways the model does not predict, much more than the
        # tiny drift the estimator allows for a frictionless chain.
        rates = slice(2 + rig.n_links, 2 + 2 * rig.n_links)
        self._mpc.state_estimator._drift[rates] = rig.rate_drift**2
        # What is left for the solver once the answer's way to the cart is paid for.
        self._mpc.deadline_s = self.params.t_step - LINK_LATENCY_S
        self._planned = 0.0
        self._started = False
        self._warm_up()

    def positions(self, telemetry: Telemetry) -> np.ndarray:
        """Return [ticks, 1 + links] cart positions and link angles from upright."""
        relative = self._signs * (telemetry.joint[:, : self.rig.n_links] - self.joint_zero)
        return np.column_stack((telemetry.cart, np.pi + np.cumsum(relative, axis=1)))

    def _warm_up(self) -> None:
        """Run everything once, so that nothing is built during the first interval of a run."""
        hanging = np.concatenate(([0.0], np.full(self.rig.n_links, np.pi)))
        readings = np.tile(hanging, (TICKS, 1))
        self.start(readings[-1])
        for _ in range(3):
            self._advance(readings, np.zeros(TICKS), lambda push: None)
        self._mpc.balance_feedback.gain(np.ones(self.rig.n_links))
        self.start(readings[-1])

    def start(self, first_reading: np.ndarray) -> None:
        """Forget the previous run and begin from a chain at rest."""
        self._mpc.start_run()
        self._mpc.state_estimator.reset(first_reading)
        # The parts of a rig can be weighed.  Leaving the masses open would let the estimator
        # explain friction by wrong masses, and with speed tracking nothing corrects it.
        masses = slice(2 + 2 * self.rig.n_links, None)
        self._mpc.state_estimator.covariance[masses, masses] = np.eye(self.rig.n_links) * self.rig.mass_uncertainty**2
        self._mpc.command_state = None
        self._planned = 0.0

    def step(self, telemetry: Telemetry, send_correction: Callable[[Push], None]) -> Step:
        """Answer one interval.  ``send_correction`` is called as soon as the estimate is ready."""
        return self._advance(self.positions(telemetry), telemetry.force, send_correction)

    def absorb(self, telemetry: Telemetry) -> None:
        """Keep the estimate up to date with an interval that is too old to answer."""
        self._mpc.state_estimator.update(self.positions(telemetry), telemetry.force)

    def _advance(self, readings: np.ndarray, forces: np.ndarray, send_correction: Callable[[Push], None]) -> Step:
        mpc, began = self._mpc, time.perf_counter()
        state = mpc.state_estimator.update(readings, forces)
        scale = mpc.state_estimator.scale
        correction = mpc.balance_feedback.correct(self._planned, getattr(mpc, "command_state", None), state, scale)
        # The planned force acts until the correction arrives.
        arrives = min(TICKS, math.ceil((time.perf_counter() - began + LINK_LATENCY_S) / PHYSICS_DT_S))
        upcoming = np.full(TICKS, correction)
        upcoming[:arrives] = self._planned
        mpc.set_mass_scale(scale)
        speed = 1 + self.rig.n_links
        expected = mpc.recovery_model.tick_states(state, upcoming, self.params.t_step)
        now = Push(correction, float(state[speed]), float(expected[-1][speed]))
        send_correction(now)
        command, solve_time, recovered = compute_control(
            mpc, state, upcoming, self.params, time_used_s=time.perf_counter() - began,
        )
        # The solver has already shifted its plan by one interval: its first state is where the
        # command ends, and its first input follows the command.
        self._planned = float(command[0, 0])
        after = [float(mpc.get(stage, "x")[speed]) for stage in (0, 1)]
        push = Push(self._planned, now.speed_end, after[0])
        return Step(
            state=state.copy(), correction=now, push=push, reserve=Push(float(mpc.get(0, "u")[0]), *after),
            mass_scale=scale.copy(),
            solve_time=solve_time, late=solve_time > mpc.deadline_s, recovered=recovered,
            balanced=state_within_balance_thresholds(state, self.params),
        )


def find_joint_zero(telemetry: Telemetry) -> Optional[np.ndarray]:
    """Return the mean raw joint readings, or None while the chain still moves."""
    if np.max(np.ptp(telemetry.joint, axis=0)) > 2.0e-3 or np.ptp(telemetry.cart) > 2.0e-4:
        return None
    return telemetry.joint.mean(axis=0)
