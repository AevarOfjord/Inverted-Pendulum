"""The controller as the rig sees it: twenty readings in, forces for the next intervals out."""
from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Callable, Dict, Optional

import numpy as np

from pendulum.constants import PHYSICS_DT_S
from pendulum.metrics import state_within_balance_thresholds
from pendulum.native_controller import NativeController, Sensors
from pendulum.simulation import build_controller
from pendulum.swingup_plan import compute_plan
from rig.config import Rig
from rig.protocol import TICKS, Telemetry

# From the last reading of an interval to its arrival at the microcontroller, and from there to
# the computer and back.
RADIO_DELAY_S = 0.003
USB_DELAY_S = 0.002
OVERHEAD_S = 0.0015  # computing that the solver does not see, so that a solve that uses all its time is not late


@dataclass(frozen=True)
class Step:
    """One control interval as the controller saw it."""

    state: np.ndarray
    correction: np.ndarray  # N, for every tick of the interval that is running
    forces: np.ndarray      # N, for every tick of the next one
    reserve: float          # N, for the one after, in case the next answer is late
    mass_scale: np.ndarray
    solve_time: float
    late: bool
    recovered: bool
    balanced: bool


class RigController:
    """Runs the project's C++ controller on encoder readings."""

    def __init__(self, rig: Rig, joint_zero: np.ndarray, plan: Optional[Dict[str, Any]] = None):
        """``joint_zero`` holds the raw joint readings of the chain hanging at rest."""
        self.rig = rig
        self.params = rig.controller_params()
        if round(self.params.t_step / PHYSICS_DT_S) != TICKS:
            raise ValueError(f"The firmware works in intervals of {TICKS} ms.")
        self.joint_zero = np.asarray(joint_zero, dtype=float)[: rig.n_links]
        self._signs = np.asarray(rig.joint_signs, dtype=float)
        plan = load_plan(rig) if plan is None else plan
        if plan is None:  # one made for other masses and lengths can leave the solver stuck near hanging
            plan = compute_plan(build_controller(self.params), self.params, time_budget_s=20.0)
        friction = rig.link_values("dry_friction")
        expected = {
            "mass_scale": (1.0, rig.mass_uncertainty), "cart_dry_friction_n": (rig.dry_friction, rig.dry_friction_error),
            "joint_dry_friction_nm": (friction, 0.5 * friction),
        }
        self._controller = NativeController(
            self.params, enforce_deadline=True, plan=(np.array(plan["states"]), np.array(plan["inputs"])),
            sensors=Sensors(
                reading_std=rig.joint_noise, cart_reading_std=rig.cart_noise, offset_std=rig.sensor_offset, link_rate_drift=rig.rate_drift, expected=expected,
                answer_delay_s=RADIO_DELAY_S + USB_DELAY_S + OVERHEAD_S,
                belt_stiffness=rig.belt_stiffness, belt_length=rig.belt_length, belt_to_motor=rig.belt_to_motor, rotor_mass=rig.rotor_mass,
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
            self._advance(np.tile(hanging, (TICKS, 1)), np.zeros(TICKS), lambda forces: None)

    def start(self, first_reading: np.ndarray) -> None:
        """Forget the previous run and begin from a chain at rest."""
        self._planned = float(self._controller.begin(first_reading).force)

    def step(self, telemetry: Telemetry, send_correction: Callable[[np.ndarray], None]) -> Step:
        """Answer one interval.  ``send_correction`` is called as soon as the estimate is ready."""
        return self._advance(self.positions(telemetry), telemetry.force, send_correction)

    def absorb(self, telemetry: Telemetry) -> None:
        """Keep the estimate up to date with an interval that is too old to answer."""
        if not self._controller.absorb(self.positions(telemetry), telemetry.force):
            raise RuntimeError("the estimate broke down")

    def _advance(self, readings: np.ndarray, forces: np.ndarray, send_correction: Callable[[np.ndarray], None]) -> Step:
        controller = self._controller
        upcoming, usable = controller.react(readings, forces, self._planned)
        if not usable:
            raise RuntimeError("the estimate broke down")
        estimate = controller.estimate
        send_correction(upcoming)
        command = controller.plan()
        if command.failed:
            raise RuntimeError("the solver found no usable force")
        self._planned = float(command.force)
        return Step(
            state=estimate.state, correction=upcoming, forces=controller.forecast(self._planned),
            reserve=float(controller.planned[1][0]), mass_scale=estimate.unknowns[: self.rig.n_links].copy(),
            solve_time=float(command.seconds), late=bool(command.late), recovered=bool(command.recovered),
            balanced=state_within_balance_thresholds(estimate.state, self.params),
        )


def physical_values(rig: Rig) -> Dict[str, Any]:
    """The values that a swing-up plan depends on."""
    return {
        "moving_mass": rig.moving_mass,
        "links": [{name: link[name] for name in ("length", "mass", "com", "inertia")} for link in rig.links],
    }


def load_plan(rig: Rig) -> Optional[Dict[str, Any]]:
    """Return the stored swing-up plan, unless there is none or it was made for a different rig."""
    if not rig.plan_file.exists():
        return None
    plan: Dict[str, Any] = json.loads(rig.plan_file.read_text(encoding="utf-8"))
    made_for, now = plan["made_for"], physical_values(rig)
    pairs = [(made_for["moving_mass"], now["moving_mass"])]
    pairs += [(old[name], new[name]) for old, new in zip(made_for["links"], now["links"]) for name in new]
    if len(made_for["links"]) != rig.n_links or any(abs(new / old - 1.0) > 0.03 for old, new in pairs):
        print(f"{rig.plan_file.name} was made for other weights.  Make a new one with: python -m rig plan --links {rig.n_links}")
        return None
    return plan


def find_joint_zero(telemetry: Telemetry, n_links: int) -> Optional[np.ndarray]:
    """Return the mean raw joint readings, or None while the chain still moves or a reading is missing."""
    joint = telemetry.joint[:, :n_links]
    if not np.all(np.isfinite(joint)) or np.max(np.ptp(joint, axis=0)) > 2.0e-3 or np.ptp(telemetry.cart) > 2.0e-4:
        return None
    return joint.mean(axis=0)
