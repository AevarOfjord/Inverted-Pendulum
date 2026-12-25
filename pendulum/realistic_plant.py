"""A simulated chain with the flaws of a real one, which the controller is not told about.

Besides wrong link masses it has friction that differs from the model, a motor that acts late,
takes pushes from outside, and carries joint encoders that read each angle relative to the link
below, with noise and from a zero point that is slightly off.  ``Flaws`` says how large each of
these may be.  The sizes are engineering estimates, not measurements of a real machine.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import casadi as ca
import numpy as np

from pendulum.chain_friction import ChainUnknowns, build_chain_dynamics, joint_matrix
from pendulum.constants import PHYSICS_DT_S
from pendulum.parameters import SimulationParams
from pendulum.simulator import rk4_step

PUSH_DURATION_S = 0.1


@dataclass(frozen=True)
class Flaws:
    """Largest size of every flaw.  Each trial draws the actual sizes at random."""

    damping_error: float = 0.0          # relative, of every joint and the cart
    cart_dry_friction_n: float = 0.0
    joint_dry_friction_nm: float = 0.0
    encoder_offset_rad: float = 0.0     # either way, for every joint
    motor_delay_ticks: int = 0          # whole physics ticks (ms), on top of the lag
    motor_lag_ticks: float = 0.0        # time constant, not random
    push_impulse_ns: float = 0.0        # on a random link, not random in size


FRICTION = {"damping_error": 0.3, "cart_dry_friction_n": 3.0, "joint_dry_friction_nm": 5.0e-4}
OFFSETS = {"encoder_offset_rad": 3.0e-3}
LATE_MOTOR = {"motor_delay_ticks": 1, "motor_lag_ticks": 1.0}
PUSH = {"push_impulse_ns": 0.05}
# The cases of the realism benchmark.
FLAW_CASES = {
    "friction": Flaws(**FRICTION),
    "encoder offsets": Flaws(**OFFSETS),
    "late motor": Flaws(**LATE_MOTOR),
    "push": Flaws(**PUSH),
    "all but push": Flaws(**FRICTION, **OFFSETS, **LATE_MOTOR),
    "all": Flaws(**FRICTION, **OFFSETS, **LATE_MOTOR, **PUSH),
}
# Speeds at which dry friction is fully developed, drawn evenly on a logarithmic scale.
CART_FRICTION_SPEEDS_M_S = (0.005, 0.03)
JOINT_FRICTION_SPEEDS_RAD_S = (0.035, 0.14)


_COMPILED: dict[int, tuple[SimulationParams, ca.Function]] = {}


def _interval_function(params: SimulationParams, ticks: int) -> ca.Function:
    """Return the motion of one interval, compiled once per parameter object."""
    if id(params) in _COMPILED:
        return _COMPILED[id(params)][1]
    dynamics, _ = build_chain_dynamics(params, ca.tanh)
    x, u, unknowns, push = (ca.SX.sym(f"a{i}", dynamics.size1_in(i)) for i in range(4))
    tick = rk4_step(lambda state, force, p: dynamics(state, force, p, push), x, u, unknowns, PHYSICS_DT_S)
    interval = ca.Function("tick", [x, u, unknowns, push], [tick], {"cse": True}).mapaccum(ticks)
    _COMPILED[id(params)] = (params, interval)  # keeping the object keeps its id unique
    return interval


class RealisticPlant:
    """Chain that moves one control interval at a time."""

    def __init__(
        self, params: SimulationParams, unknowns: ChainUnknowns, encoder_offset_rad: Any = 0.0,
        motor_delay_ticks: int = 0, motor_lag_ticks: float = 0.0,
    ):
        self.n_links = params.n_links
        self.ticks = max(1, round(params.t_step / PHYSICS_DT_S))
        self._interval = _interval_function(params, self.ticks)
        self._unknowns = unknowns.vector()
        self._joints = joint_matrix(self.n_links)
        self._offset = np.broadcast_to(np.asarray(encoder_offset_rad, dtype=float), (self.n_links,))

        self._underway = np.zeros(motor_delay_ticks)  # commands that have not reached the motor yet
        self._motor_share = 1.0 if motor_lag_ticks <= 0.0 else 1.0 - float(np.exp(-1.0 / motor_lag_ticks))
        self._motor_force = 0.0

    @classmethod
    def draw(cls, params: SimulationParams, mass_scale: np.ndarray, flaws: Flaws, rng: np.random.Generator) -> RealisticPlant:
        """Return a chain with these relative masses and flaws of random size."""
        n = params.n_links
        cart_speed, joint_speed = (
            float(np.exp(rng.uniform(*np.log(limits)))) for limits in (CART_FRICTION_SPEEDS_M_S, JOINT_FRICTION_SPEEDS_RAD_S)
        )
        unknowns = ChainUnknowns(
            mass_scale=np.asarray(mass_scale, dtype=float),
            cart_damping_scale=1.0 + flaws.damping_error * float(rng.uniform(-1.0, 1.0)),
            joint_damping_scale=1.0 + flaws.damping_error * rng.uniform(-1.0, 1.0, n),
            cart_dry_friction_n=flaws.cart_dry_friction_n * float(rng.uniform()),
            joint_dry_friction_nm=flaws.joint_dry_friction_nm * rng.uniform(0.0, 1.0, n),
            cart_friction_speed_m_s=cart_speed, joint_friction_speed_rad_s=joint_speed,
        )
        offsets = flaws.encoder_offset_rad * rng.uniform(-1.0, 1.0, n)
        delay = int(rng.integers(flaws.motor_delay_ticks + 1))
        return cls(params, unknowns, offsets, delay, flaws.motor_lag_ticks)

    def _motor_forces(self, commands: np.ndarray) -> np.ndarray:
        """Return the force that acts in every tick when these are commanded."""
        queue = np.concatenate((self._underway, commands))
        arriving, self._underway = queue[: self.ticks], queue[self.ticks :]
        acting = np.empty(self.ticks)
        for index, command in enumerate(arriving):
            self._motor_force += self._motor_share * (command - self._motor_force)
            acting[index] = self._motor_force
        return acting

    def tick_states(self, state: np.ndarray, forces: Any, push_n: Any = 0.0) -> np.ndarray:
        """Return the state after every physics tick.

        ``forces`` is the commanded cart force, once or per tick.  ``push_n`` is a horizontal force on
        the cart and on the far end of each link.
        """
        def repeat(vector: Any) -> np.ndarray:
            return np.tile(np.asarray(vector, dtype=float).reshape(-1, 1), (1, self.ticks))

        per_tick = np.broadcast_to(np.asarray(forces, dtype=float).reshape(-1), (self.ticks,))
        push = np.broadcast_to(np.asarray(push_n, dtype=float), (1 + self.n_links,))
        states = self._interval(np.asarray(state, dtype=float).reshape(-1), self._motor_forces(per_tick).reshape(1, -1), repeat(self._unknowns), repeat(push))
        return np.asarray(states, dtype=float).T

    def readings(self, states: np.ndarray, noise: float, rng: np.random.Generator) -> np.ndarray:
        """Return what the cart encoder and the joint encoders read in these states, one row per state."""
        rows = np.atleast_2d(states)
        exact = np.column_stack((rows[:, 0], rows[:, 1 : 1 + self.n_links] @ self._joints.T + self._offset))
        return exact + noise * rng.standard_normal(exact.shape)
