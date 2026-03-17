from __future__ import annotations

from typing import Any, Mapping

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


def template_simulator(params: Mapping[str, Any]) -> CasadiSimulator:
    """Build a continuous-time simulator consistent with the acados model.

    Integrator mismatch note (N6):
      This simulator uses CasADi CVODES — a variable-step, explicit Adams/BDF
      solver with abstol=1e-9 and reltol=1e-9.  The OCP solver in template_mpc.py
      uses acados IRK — a fixed-step, implicit Runge-Kutta method with 4 stages
      × 4 steps per shooting interval.

      The two integrators are numerically different, especially for stiff near-
      singular configurations (e.g., a 7-link pendulum near the upright).  For
      most operating conditions the discrepancy is negligible in practice, but it
      means the Python plant model and the OCP model are not the same dynamical
      system at the integration level.

      The C++ runtime avoids this by using the acados sim solver export (acados_sim),
      which runs precisely the IRK scheme used inside the OCP.  If exact consistency
      is required here, replace this function with an acados AcadosSimSolver instance.
    """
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
