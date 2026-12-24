"""The controller as the rig sees it: twenty readings in, forces for the next intervals out."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Optional

import numpy as np

from constants import PHYSICS_DT_S
from metrics import state_within_balance_thresholds
from native_controller import NativeController, Sensors
from rig.config import Rig
from rig.protocol import TICKS, Push, Telemetry
from simulation import build_controller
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
    """Runs the project's C++ controller on encoder readings."""

    def __init__(self, rig: Rig, joint_zero: np.ndarray):
        """``joint_zero`` holds the raw joint readings of the chain hanging at rest."""
        self.rig = rig
        self.params = rig.controller_params()
        if round(self.params.t_step / PHYSICS_DT_S) != TICKS:
            raise ValueError(f"The firmware works in intervals of {TICKS} ms.")
        self.joint_zero = np.asarray(joint_zero, dtype=float)[: rig.n_links]
        self._signs = np.asarray(rig.joint_signs, dtype=float)
        # A plan made for other masses and lengths can leave the solver stuck near hanging.
        plan = compute_plan(build_controller(self.params, verbose=False), self.params, time_budget_s=20.0)
        # The firmware makes the cart follow the expected speed.  That removes the cart's friction,
        # but it also hides the forces from which the estimator would learn the rest, and it then
        # settles on wrong values.  So it only estimates the state, and trusts the rig file.
        expected = {
            "mass_scale": (1.0, rig.mass_uncertainty), "cart_damping_scale": (1.0, 0.0), "joint_damping_scale": (1.0, 0.0),
            "cart_dry_friction_n": (0.0, 0.0), "joint_dry_friction_nm": (0.0, 0.0), "force_lag_ticks": (FORCE_LAG_LIMITS[0], 0.0),
        }
        self._controller = NativeController(
            self.params, enforce_deadline=True, plan=(np.array(plan["states"]), np.array(plan["inputs"])),
            sensors=Sensors(
                reading_std=rig.joint_noise, offset_std=0.0, link_rate_drift=rig.rate_drift, expected=expected,
                compensate_friction=False, answer_delay_s=LINK_LATENCY_S,
            ),
        )
        self._planned = 0.0
        self._warm_up()

    def positions(self, telemetry: Telemetry) -> np.ndarray:
        """Return [ticks, 1 + links] cart positions and joint angles, the first one from upright."""
        relative = self._signs * (telemetry.joint[:, : self.rig.n_links] - self.joint_zero)
        relative[:, 0] += np.pi
        return np.column_stack((telemetry.cart, relative))

    def _warm_up(self) -> None:
        """Run everything once, so that nothing is loaded during the first interval of a run."""
        hanging = np.concatenate(([0.0, np.pi], np.zeros(self.rig.n_links - 1)))
        self.start(hanging)
        for _ in range(3):
            self._advance(np.tile(hanging, (TICKS, 1)), np.zeros(TICKS), lambda push: None)

    def start(self, first_reading: np.ndarray) -> None:
        """Forget the previous run and begin from a chain at rest."""
        self._planned = float(self._controller.begin(first_reading).force)

    def step(self, telemetry: Telemetry, send_correction: Callable[[Push], None]) -> Step:
        """Answer one interval.  ``send_correction`` is called as soon as the estimate is ready."""
        return self._advance(self.positions(telemetry), telemetry.force, send_correction)

    def absorb(self, telemetry: Telemetry) -> None:
        """Keep the estimate up to date with an interval that is too old to answer."""
        if not self._controller.absorb(self.positions(telemetry), telemetry.force):
            raise RuntimeError("the estimate broke down")

    def _advance(self, readings: np.ndarray, forces: np.ndarray, send_correction: Callable[[Push], None]) -> Step:
        controller, speed = self._controller, 1 + self.rig.n_links
        upcoming, usable = controller.react(readings, forces, self._planned)
        if not usable:
            raise RuntimeError("the estimate broke down")
        estimate = controller.estimate
        # The planned force acts until this one arrives.
        now = Push(float(upcoming[-1]), float(estimate.state[speed]), float(controller.expected_state[speed]))
        send_correction(now)
        command = controller.plan()
        if command.failed:
            raise RuntimeError("the solver found no usable force")
        self._planned = float(command.force)
        # The plan begins where the command ends.
        states, inputs = controller.planned
        after = [float(states[stage][speed]) for stage in (0, 1)]
        return Step(
            state=estimate.state, correction=now, push=Push(self._planned, now.speed_end, after[0]),
            reserve=Push(float(inputs[0]), *after), mass_scale=estimate.unknowns[: self.rig.n_links].copy(),
            solve_time=float(command.seconds), late=bool(command.late), recovered=bool(command.recovered),
            balanced=state_within_balance_thresholds(estimate.state, self.params),
        )


def find_joint_zero(telemetry: Telemetry) -> Optional[np.ndarray]:
    """Return the mean raw joint readings, or None while the chain still moves."""
    if np.max(np.ptp(telemetry.joint, axis=0)) > 2.0e-3 or np.ptp(telemetry.cart) > 2.0e-4:
        return None
    return telemetry.joint.mean(axis=0)
