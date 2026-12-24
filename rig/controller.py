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
from simulation import build_controller, correct_near_upright, solve_from_estimate
from state_estimator import FORCE_LAG_LIMITS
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
        estimator = self._mpc.state_estimator
        estimator.allow_rate_drift(rig.rate_drift)
        # The firmware makes the cart follow the expected speed.  That removes the cart's friction,
        # but it also hides the forces from which the estimator would learn the rest, and it then
        # settles on wrong values.  So it only estimates the state, and trusts the rig file.
        estimator.expect("mass_scale", 1.0, rig.mass_uncertainty)
        for name, value in (
            ("cart_damping_scale", 1.0), ("joint_damping_scale", 1.0), ("cart_dry_friction_n", 0.0),
            ("joint_dry_friction_nm", 0.0), ("force_lag_ticks", FORCE_LAG_LIMITS[0]),
        ):
            estimator.expect(name, value, 0.0)
        estimator.offset_std = 0.0
        # What is left for the solver once the answer's way to the cart is paid for.
        self._mpc.deadline_s = self.params.t_step - LINK_LATENCY_S
        self._planned = 0.0
        self._started = False
        self._warm_up()

    def positions(self, telemetry: Telemetry) -> np.ndarray:
        """Return [ticks, 1 + links] cart positions and joint angles, the first one from upright."""
        relative = self._signs * (telemetry.joint[:, : self.rig.n_links] - self.joint_zero)
        relative[:, 0] += np.pi
        return np.column_stack((telemetry.cart, relative))

    def _warm_up(self) -> None:
        """Run everything once, so that nothing is built during the first interval of a run."""
        hanging = np.concatenate(([0.0, np.pi], np.zeros(self.rig.n_links - 1)))
        readings = np.tile(hanging, (TICKS, 1))
        self.start(readings[-1])
        for _ in range(3):
            self._advance(readings, np.zeros(TICKS), lambda push: None)
        self.start(readings[-1])

    def start(self, first_reading: np.ndarray) -> None:
        """Forget the previous run and begin from a chain at rest."""
        self._mpc.start_run()
        self._mpc.state_estimator.reset(first_reading)
        self._planned = 0.0

    def step(self, telemetry: Telemetry, send_correction: Callable[[Push], None]) -> Step:
        """Answer one interval.  ``send_correction`` is called as soon as the estimate is ready."""
        return self._advance(self.positions(telemetry), telemetry.force, send_correction)

    def absorb(self, telemetry: Telemetry) -> None:
        """Keep the estimate up to date with an interval that is too old to answer."""
        self._mpc.state_estimator.update(self.positions(telemetry), telemetry.force)

    def _advance(self, readings: np.ndarray, forces: np.ndarray, send_correction: Callable[[Push], None]) -> Step:
        mpc, began = self._mpc, time.perf_counter()
        estimator = mpc.state_estimator
        state = estimator.update(readings, forces)
        scale = estimator.scale
        correction = correct_near_upright(mpc, self._planned, estimator.lead(state, estimator.acting_force), self.params)
        # The planned force acts until the correction arrives.
        arrives = min(TICKS, math.ceil((time.perf_counter() - began + LINK_LATENCY_S) / PHYSICS_DT_S))
        upcoming = np.full(TICKS, correction)
        upcoming[:arrives] = self._planned
        speed = 1 + self.rig.n_links
        end, acting_force = estimator.predict(upcoming)
        now = Push(correction, float(state[speed]), float(end[speed]))
        send_correction(now)
        command, solve_time, recovered = solve_from_estimate(
            mpc, end, acting_force, self.params, time_used_s=time.perf_counter() - began,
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
