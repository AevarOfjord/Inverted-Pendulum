"""Reference model of the chain, integrated at the physics rate."""
from __future__ import annotations

import math
from typing import Any, Mapping

import casadi as ca
import numpy as np

from pendulum.model import build_symbolic_model

# Longest integration step in Rk4Model.rollout().
ROLLOUT_STEP_S = 0.01


def rk4_step(dynamics: ca.Function, x: Any, u: Any, scale: Any, dt: float) -> Any:
    """Return the state after one RK4 step of dynamics(state, force, mass scales)."""
    k1 = dynamics(x, u, scale)
    k2 = dynamics(x + 0.5 * dt * k1, u, scale)
    k3 = dynamics(x + 0.5 * dt * k2, u, scale)
    k4 = dynamics(x + dt * k3, u, scale)
    return x + dt / 6.0 * (k1 + 2.0 * k2 + 2.0 * k3 + k4)


class Rk4Model:
    """Explicit RK4 model stepped at the physics rate.

    Used by the controller to predict the state across its own solve time, and by
    the robustness benchmark as a plant whose parameters can differ from the
    controller's without generating and compiling a solver for each one.
    """

    def __init__(self, params: Mapping[str, Any]):
        from pendulum.constants import PHYSICS_DT_S

        symbolic = build_symbolic_model(params)
        x, u, dt = symbolic["x"], symbolic["u"], PHYSICS_DT_S
        # A model without mass estimation still takes scales, and ignores them.
        n_links = int(symbolic["params"].n_links)
        scale = symbolic["p"] if symbolic["p"].numel() else ca.SX.sym("scale", n_links)
        dynamics = ca.Function("f", [x, u, scale], [symbolic["f_expl"]])
        self._dynamics = dynamics
        # One physics tick: (state, force, mass scales) -> next state.
        self.tick_function = ca.Function("tick", [x, u, scale], [rk4_step(dynamics, x, u, scale, dt)])
        self._dt = dt
        self._state_size = int(x.shape[0])
        self._advance: dict[int, ca.Function] = {}
        self._rollouts: dict[tuple[float, int], ca.Function] = {}
        # Relative link masses used by advance() and rollout(); 1 is nominal.
        self.mass_scale = np.ones(n_links)

    def advance_function(self, duration_s: float) -> ca.Function:
        """Return (state, force, mass scales) -> state after holding the force for the duration."""
        ticks = max(1, round(duration_s / self._dt))
        if ticks not in self._advance:
            x = ca.MX.sym("x", self._state_size)
            u = ca.MX.sym("u")
            scale = ca.MX.sym("scale", self.mass_scale.size)
            result = x
            for _ in range(ticks):
                result = self.tick_function(result, u, scale)
            self._advance[ticks] = ca.Function(f"advance_{ticks}", [x, u, scale], [result])
        return self._advance[ticks]

    def advance(self, state: np.ndarray, force: float, duration_s: float) -> np.ndarray:
        """Return the state after holding one force for the given duration."""
        next_state = self.advance_function(duration_s)(
            np.asarray(state, dtype=float).reshape(-1), float(force), self.mass_scale,
        )
        return np.asarray(next_state, dtype=float).reshape(-1)

    def rollout(self, state: np.ndarray, forces: np.ndarray, interval_s: float) -> np.ndarray:
        """Return the states reached under a force sequence, including the start.

        This is a guess for the solver, often needed within one control interval, so
        it is integrated with longer steps than ``advance``.
        """
        sequence = np.asarray(forces, dtype=float).reshape(1, -1)
        key = (interval_s, sequence.size)
        if key not in self._rollouts:
            steps = max(1, math.ceil(interval_s / ROLLOUT_STEP_S - 1.0e-9))
            x, u, scale = ca.SX.sym("x", self._state_size), ca.SX.sym("u"), ca.SX.sym("scale", self.mass_scale.size)
            end = x
            for _ in range(steps):
                end = rk4_step(self._dynamics, end, u, scale, interval_s / steps)
            interval = ca.Function("interval", [x, u, scale], [end], {"cse": True})
            self._rollouts[key] = interval.mapaccum(sequence.size)
        start = np.asarray(state, dtype=float).reshape(-1)
        scales = np.tile(self.mass_scale.reshape(-1, 1), (1, sequence.size))
        states = np.asarray(self._rollouts[key](start, sequence, scales), dtype=float)
        return np.vstack((start, states.T))
