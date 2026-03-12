from __future__ import annotations

from typing import Any, Dict

import casadi as ca
import numpy as np

from template_model import build_symbolic_model


class CasadiSimulator:
    """Minimal simulator wrapper with a do-mpc-like make_step interface."""

    def __init__(self, integrator: ca.Function, state_size: int):
        self.integrator = integrator
        self.state_size = state_size
        self.x0 = np.zeros((state_size, 1), dtype=float)
        self.current_state = self.x0.copy()

    def set_initial_state(self, x0: np.ndarray) -> None:
        """Set the current simulator state."""
        self.x0 = np.asarray(x0, dtype=float).reshape(self.state_size, 1)
        self.current_state = self.x0.copy()

    def make_step(self, u: np.ndarray) -> np.ndarray:
        """Advance the system by one time step."""
        result = self.integrator(x0=self.current_state, p=np.asarray(u, dtype=float).reshape(1, 1))
        self.current_state = np.asarray(result["xf"], dtype=float).reshape(self.state_size, 1)
        return self.current_state.copy()


def template_simulator(params: Dict[str, Any]) -> CasadiSimulator:
    """Build a continuous-time simulator consistent with the acados model."""
    symbolic = build_symbolic_model(params)
    integrator = ca.integrator(
        "pendulum_integrator",
        "cvodes",
        {"x": symbolic["x"], "p": symbolic["u"], "ode": symbolic["f_expl"]},
        0.0,
        float(symbolic["params"]["t_step"]),
        {
            "abstol": 1.0e-9,
            "reltol": 1.0e-9,
        },
    )

    return CasadiSimulator(integrator=integrator, state_size=int(symbolic["params"]["state_size"]))
