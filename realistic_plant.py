"""A simulated chain with the flaws of a real one, which the controller is not told about.

Besides wrong link masses it has friction that differs from the model, takes pushes from
outside, and carries joint encoders that read each angle relative to the link below, with
noise and from a zero point that is slightly off.  ``robustness.py`` draws the flaws.
"""
from __future__ import annotations

from functools import cache
from typing import Any

import casadi as ca
import numpy as np

from chain_friction import ChainUnknowns, build_chain_dynamics, joint_matrix
from constants import PHYSICS_DT_S
from params_schema import SimulationParams
from template_model import get_default_parameters
from template_simulator import rk4_step


@cache
def _interval_function(n_links: int, ticks: int) -> ca.Function:
    dynamics, _ = build_chain_dynamics(get_default_parameters(n_links), ca.tanh)
    x, u, unknowns, push = (ca.SX.sym(f"a{i}", dynamics.size1_in(i)) for i in range(4))
    tick = rk4_step(lambda state, force, p: dynamics(state, force, p, push), x, u, unknowns, PHYSICS_DT_S)
    return ca.Function("tick", [x, u, unknowns, push], [tick], {"cse": True}).mapaccum(ticks)


class RealisticPlant:
    """Chain that moves one control interval at a time."""

    def __init__(self, params: SimulationParams, unknowns: ChainUnknowns, encoder_offset_rad: Any = 0.0):
        self.n_links = params.n_links
        self.ticks = max(1, round(params.t_step / PHYSICS_DT_S))
        self._interval = _interval_function(self.n_links, self.ticks)
        self._unknowns = unknowns.vector()
        self._joints = joint_matrix(self.n_links)
        self._offset = np.broadcast_to(np.asarray(encoder_offset_rad, dtype=float), (self.n_links,))

    def tick_states(self, state: np.ndarray, forces: Any, push_n: Any = 0.0) -> np.ndarray:
        """Return the state after every physics tick.

        ``forces`` is the cart force, once or per tick.  ``push_n`` is a horizontal force on
        the far end of each link.
        """
        def repeat(vector: Any) -> np.ndarray:
            return np.tile(np.asarray(vector, dtype=float).reshape(-1, 1), (1, self.ticks))

        per_tick = np.broadcast_to(np.asarray(forces, dtype=float).reshape(-1), (self.ticks,)).reshape(1, -1)
        push = np.broadcast_to(np.asarray(push_n, dtype=float), (self.n_links,))
        states = self._interval(np.asarray(state, dtype=float).reshape(-1), per_tick, repeat(self._unknowns), repeat(push))
        return np.asarray(states, dtype=float).T

    def readings(self, states: np.ndarray, noise: float, rng: np.random.Generator) -> np.ndarray:
        """Return what the cart encoder and the joint encoders read in these states, one row per state."""
        rows = np.atleast_2d(states)
        exact = np.column_stack((rows[:, 0], rows[:, 1 : 1 + self.n_links] @ self._joints.T + self._offset))
        return exact + noise * rng.standard_normal(exact.shape)
