from __future__ import annotations

import math
from pathlib import Path
from typing import Any, Mapping, Optional

import casadi as ca
import numpy as np

from template_model import build_symbolic_model, template_model

try:
    from acados_template import AcadosSim, AcadosSimSolver
except ImportError:  # pragma: no cover - handled at runtime when acados is not installed.
    AcadosSim = None
    AcadosSimSolver = None


def _shared_lib_suffix() -> str:
    import sys

    if sys.platform == "darwin":
        return ".dylib"
    if sys.platform.startswith("win"):
        return ".dll"
    return ".so"


def symbolic_parameter_count(model: Any) -> int:
    """Return the number of runtime parameters (link mass scales) of an acados model."""
    return int(model.p.numel()) if isinstance(model.p, (ca.SX, ca.MX)) else 0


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


class AcadosSimulator:
    """Thin wrapper around the generated acados sim solver."""

    def __init__(self, solver: Any, state_size: int):
        self.solver = solver
        self.state_size = state_size
        self.x0 = np.zeros((state_size, 1), dtype=float)
        self.current_state = self.x0.copy()

    def set_initial_state(self, x0: np.ndarray) -> None:
        """Set the current simulator state."""
        self.x0 = np.asarray(x0, dtype=float).reshape(self.state_size, 1)
        self.current_state = self.x0.copy()

    def make_step(self, u: np.ndarray) -> np.ndarray:
        """Advance the system by one time step with the generated acados sim solver."""
        x_next = self.solver.simulate(
            x=np.asarray(self.current_state, dtype=float).reshape(self.state_size),
            u=np.asarray(u, dtype=float).reshape(1),
        )
        self.current_state = np.asarray(x_next, dtype=float).reshape(self.state_size, 1)
        return self.current_state.copy()


def _build_acados_simulator(params: Mapping[str, Any], export_directory: Path) -> AcadosSimulator:
    """Load or build the generated acados sim shared library for the current model."""
    if AcadosSim is None or AcadosSimSolver is None:
        raise ImportError("acados_template is not installed. Install acados and acados_template first.")

    export_directory = export_directory.resolve()
    model = template_model(params)
    shared_lib_path = export_directory / f"libacados_sim_solver_{model.name}{_shared_lib_suffix()}"

    acados_sim = AcadosSim(acados_path=str(params["acados_source_dir"]) if isinstance(params, dict) else str(params.acados_source_dir))
    acados_sim.model = model
    acados_sim.code_export_directory = str(export_directory)
    acados_sim.acados_include_path = str(params["acados_include_path"]) if isinstance(params, dict) else str(params.acados_include_path)
    acados_sim.acados_lib_path = str(params["acados_lib_path"]) if isinstance(params, dict) else str(params.acados_lib_path)
    acados_sim.solver_options.integrator_type = "IRK"
    acados_sim.solver_options.collocation_type = "GAUSS_LEGENDRE"
    acados_sim.solver_options.num_stages = int(params["sim_method_num_stages"]) if isinstance(params, dict) else int(params.sim_method_num_stages)
    acados_sim.solver_options.num_steps = int(params["sim_method_num_steps"]) if isinstance(params, dict) else int(params.sim_method_num_steps)
    acados_sim.solver_options.newton_iter = 3
    acados_sim.solver_options.newton_tol = 0.0
    acados_sim.solver_options.T = float(params["t_step"]) if isinstance(params, dict) else float(params.t_step)
    acados_sim.parameter_values = np.ones(symbolic_parameter_count(model))  # nominal masses

    solver = AcadosSimSolver(
        acados_sim,
        generate=False,
        build=not shared_lib_path.exists(),
        verbose=False,
    )
    state_size = int(params["state_size"]) if isinstance(params, dict) else int(params.state_size)
    return AcadosSimulator(solver=solver, state_size=state_size)


def _build_cvodes_simulator(params: Mapping[str, Any]) -> CasadiSimulator:
    """Build a CVODES plant model as a fallback when acados sim is unavailable."""
    symbolic = build_symbolic_model(params)
    nominal_dynamics = ca.substitute(symbolic["f_expl"], symbolic["p"], ca.SX.ones(symbolic["p"].shape))
    integrator = ca.integrator(
        "pendulum_integrator",
        "cvodes",
        {"x": symbolic["x"], "p": symbolic["u"], "ode": nominal_dynamics},
        0.0,
        float(symbolic["params"]["t_step"]),
        {
            "abstol": 1.0e-9,
            "reltol": 1.0e-9,
        },
    )
    return CasadiSimulator(integrator=integrator, state_size=int(symbolic["params"]["state_size"]))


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
        from constants import PHYSICS_DT_S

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
        self._tick_states: dict[int, ca.Function] = {}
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

    def tick_states(self, state: np.ndarray, force: Any, duration_s: float) -> np.ndarray:
        """Return the state after every physics tick, one row per tick.

        ``force`` is held for the duration, or gives one force per tick.
        """
        ticks = max(1, round(duration_s / self._dt))
        if ticks not in self._tick_states:
            self._tick_states[ticks] = self.tick_function.mapaccum(ticks)
        states = self._tick_states[ticks](
            np.asarray(state, dtype=float).reshape(-1),
            np.broadcast_to(np.asarray(force, dtype=float).reshape(-1), (ticks,)).reshape(1, -1),
            np.tile(self.mass_scale.reshape(-1, 1), (1, ticks)),
        )
        return np.asarray(states, dtype=float).T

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


class Rk4Plant:
    """Plant with the interface of ``PhysicsSimulator`` that needs no generated acados code."""

    def __init__(self, params: Mapping[str, Any]):
        self._model = Rk4Model(params)
        self._interval_s = float(params["t_step"])
        self.current_state = np.zeros((int(params["state_size"]), 1))

    def set_initial_state(self, x0: np.ndarray) -> None:
        self.current_state = np.asarray(x0, dtype=float).reshape(-1, 1).copy()

    def make_step(self, u: np.ndarray) -> np.ndarray:
        """Advance by one control interval under constant force."""
        force = float(np.asarray(u, dtype=float).reshape(-1)[0])
        self.current_state = self._model.advance(self.current_state, force, self._interval_s).reshape(-1, 1)
        return self.current_state.copy()


class PhysicsSimulator:
    """Decoupled plant simulator: takes N substeps of PHYSICS_DT_S per control tick.

    Each call to make_step(u) advances the plant by params.t_step seconds,
    internally performing ``substeps`` integration steps of PHYSICS_DT_S each,
    all with the same force u (zero-order hold).

    The inner sim solver's integration period T is overridden to PHYSICS_DT_S
    at runtime — no code regeneration is needed.
    """

    def __init__(self, inner_sim: Any, state_size: int, substeps: int):
        self.inner_sim = inner_sim
        self.state_size = state_size
        self.substeps = substeps

    def set_initial_state(self, x0: np.ndarray) -> None:
        self.inner_sim.set_initial_state(np.asarray(x0, dtype=float).reshape(self.state_size, 1))

    def make_step(self, u: np.ndarray) -> np.ndarray:
        """Advance by one control interval (substeps × physics_dt) under constant u."""
        result = None
        for _ in range(self.substeps):
            result = self.inner_sim.make_step(u)
        return result

    @classmethod
    def build(cls, params: Mapping[str, Any], export_directory: Optional[Path] = None) -> PhysicsSimulator:
        """Build a 1ms physics simulator for the given model parameters.

        Uses the existing sim solver but overrides its integration period T
        to PHYSICS_DT_S at runtime, then loops substeps times per control tick.
        """
        import logging
        import warnings

        from constants import PHYSICS_DT_S

        logger = logging.getLogger(__name__)
        physics_dt = PHYSICS_DT_S
        t_step = float(params["t_step"]) if isinstance(params, dict) else float(params.t_step)
        state_size = int(params["state_size"]) if isinstance(params, dict) else int(params.state_size)

        if t_step < physics_dt:
            warnings.warn(
                f"t_step={t_step} is below PHYSICS_DT_S={physics_dt}; "
                f"using substeps=1 (physics runs at t_step).",
                UserWarning,
                stacklevel=2,
            )
            substeps = 1
            effective_dt = t_step
        else:
            substeps = max(1, round(t_step / physics_dt))
            effective_dt = physics_dt

        resolved_export_directory = (
            export_directory.resolve()
            if export_directory is not None
            else Path(
                str(params["code_export_directory"]) if isinstance(params, dict)
                else str(params.code_export_directory)
            ).resolve()
        )

        # Build the inner simulator using the existing code-gen (at t_step),
        # then override T to effective_dt at runtime.
        inner_sim = None

        # Path A: acados sim solver with runtime T override
        try:
            acados_sim = _build_acados_simulator(params, resolved_export_directory)
            acados_sim.solver.set("T", effective_dt)
            inner_sim = acados_sim
        except Exception as exc:
            logger.debug("acados sim T override failed (%s), trying CVODES fallback", exc)

        # Path B: CVODES fallback — build a new integrator at effective_dt
        if inner_sim is None:
            physics_params = (
                params.with_overrides(t_step=effective_dt)
                if hasattr(params, "with_overrides")
                else dict(params)
            )
            if isinstance(physics_params, dict):
                physics_params["t_step"] = effective_dt
            inner_sim = _build_cvodes_simulator(physics_params)

        return cls(inner_sim=inner_sim, state_size=state_size, substeps=substeps)


def template_simulator(params: Mapping[str, Any], export_directory: Optional[Path] = None) -> Any:
    """Build a closed-loop plant simulator.

    The default path now uses the generated acados sim solver so Python sweeps and
    timing studies match the native runtime's integration scheme. CVODES remains a
    fallback when the sim shared library cannot be loaded or built.
    """
    resolved_export_directory = (
        export_directory.resolve()
        if export_directory is not None
        else Path(str(params["code_export_directory"]) if isinstance(params, dict) else str(params.code_export_directory)).resolve()
    )
    try:
        return _build_acados_simulator(params, resolved_export_directory)
    except Exception:
        return _build_cvodes_simulator(params)
