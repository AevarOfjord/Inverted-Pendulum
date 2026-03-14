from __future__ import annotations

from typing import Any, Dict

import casadi as ca
import numpy as np

from model import build_symbolic_model


class CasadiSimulator:
    """Minimal CasADi-based simulator with a make_step interface."""

    def __init__(self, integrator: ca.Function, state_size: int):
        self.integrator    = integrator
        self.state_size    = state_size
        self.current_state = np.zeros((state_size, 1), dtype=float)

    def set_initial_state(self, x0: np.ndarray) -> None:
        self.current_state = np.asarray(x0, dtype=float).reshape(self.state_size, 1)

    def make_step(self, u: np.ndarray) -> np.ndarray:
        """Advance the system by one time step and return the new state."""
        result = self.integrator(
            x0=self.current_state,
            p=np.asarray(u, dtype=float).reshape(1, 1),
        )
        self.current_state = np.asarray(result["xf"], dtype=float).reshape(self.state_size, 1)
        return self.current_state.copy()


def template_simulator(params: Dict[str, Any] = None) -> CasadiSimulator:
    """Build a continuous-time CasADi simulator consistent with the acados model."""
    sym = build_symbolic_model(params)
    integrator = ca.integrator(
        "furuta_integrator",
        "cvodes",
        {"x": sym["x"], "p": sym["u"], "ode": sym["f_expl"]},
        0.0,
        float(sym["params"]["t_step"]),
        {"abstol": 1.0e-9, "reltol": 1.0e-9},
    )
    return CasadiSimulator(
        integrator=integrator,
        state_size=int(sym["params"]["state_size"]),
    )
