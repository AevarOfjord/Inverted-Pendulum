"""The project's own MPC solver, a drop-in replacement for the acados one.

The solver itself is C++ (``cpp_solver/``) and is compiled once per machine, on first use.
Masses, weights, horizon and limits are plain run-time data, so changing them never needs
code generation or a rebuild.  See docs/chain_solver.md.
"""
from __future__ import annotations

import ctypes
import hashlib
import math
import os
import platform
import shutil
import subprocess
import tempfile
from functools import cache
from pathlib import Path
from typing import Any, Callable, Optional

import casadi as ca
import numpy as np

from constants import (
    CART_SLACK_LINEAR,
    CART_SLACK_QUADRATIC,
    DEADLINE_DEFAULT_MAX_LINKS,
    EXPLICIT_INTEGRATOR_MAX_LINKS,
    PHYSICS_DT_S,
)
from params_schema import SimulationParams
from template_model import build_symbolic_model, get_state_size, upright_lqr_factors
from template_simulator import ROLLOUT_STEP_S

SOURCE_DIRECTORY = Path(__file__).resolve().parent / "cpp_solver"
BUILD_DIRECTORY = Path(__file__).resolve().parent / "c_generated_code" / "chain_solver"
HEADERS = ("simd.hpp", "chain_model.hpp", "chain_solver.h", "controller.hpp")
SOURCES = ("chain_solver.cpp", "controller.cpp")
# Arm compilers spell "tune for this CPU" differently.
NATIVE_FLAG = "-mcpu=native" if platform.machine().lower() in ("arm64", "aarch64") else "-march=native"
COMPILER_FLAGS = ("-std=c++17", "-O3", NATIVE_FLAG, "-fno-math-errno", "-fPIC", "-shared")

# Longest Runge-Kutta step of the prediction.  Six or more links whip around faster.
PREDICTION_STEP_S = 0.01
LONG_CHAIN_PREDICTION_STEP_S = 0.005
# Iterations per control interval, stopped earlier on convergence or when time runs out.
MAX_SQP_ITERATIONS = 3
MAX_SQP_ITERATIONS_8_LINKS = 6
# Added to the Hessian, and the (linear, quadratic) penalty on breaking a soft limit.
DAMPING_TERM = 1.0e-2
SLACK = (100.0, 50.0)

_Links = ctypes.c_double * 8
_Weights = ctypes.c_double * 5
_DOUBLES = ctypes.POINTER(ctypes.c_double)


class _ProblemData(ctypes.Structure):
    """Must match ProblemData in cpp_solver/chain_solver.h."""

    _fields_ = [
        *((name, ctypes.c_double) for name in ("cart_mass", "cart_damping", "gravity", "regularization")),
        *((name, _Links) for name in ("masses", "lengths", "com", "inertias", "damping")),
        ("horizon", ctypes.c_int), ("substeps", ctypes.c_int),
        ("dt", ctypes.c_double), ("energy_scale", ctypes.c_double),
        ("stage_weights", _Weights), ("terminal_weights", _Weights),
        *((name, ctypes.c_double) for name in (
            "input_weight", "terminal_lqr_scale", "damping_term",
            "force_limit", "cart_position_bound", "cart_velocity_bound", "rate_bound",
            "cart_slack_linear", "cart_slack_quadratic", "slack_linear", "slack_quadratic",
            "tolerance",
        )),
        ("max_qp_iterations", ctypes.c_int),
    ]


class SolveStats(ctypes.Structure):
    """What the last solve did.  Must match Stats in cpp_solver/chain_solver.h."""

    _fields_ = [
        *((name, ctypes.c_double) for name in ("cost", "defect", "step", "seconds")),
        *((name, ctypes.c_int) for name in ("sqp_iterations", "qp_iterations", "riccati_sweeps", "line_search_trials")),
    ]


def _cpu_identity() -> str:
    """Name the CPU the library is compiled for, so a copied checkout is rebuilt elsewhere."""
    try:
        lines = Path("/proc/cpuinfo").read_text(encoding="utf-8").splitlines()
        return "".join(sorted({line for line in lines if line.startswith(("model name", "flags"))}))
    except OSError:
        return platform.processor() or platform.machine()


@cache
def load_library() -> ctypes.CDLL:
    """Compile the solver if needed and load it."""
    compiler = os.environ.get("CXX") or shutil.which("c++") or shutil.which("g++") or shutil.which("clang++")
    digest = hashlib.sha256(repr((COMPILER_FLAGS, compiler, _cpu_identity())).encode())
    for name in (*HEADERS, *SOURCES):
        digest.update((SOURCE_DIRECTORY / name).read_bytes())
    path = BUILD_DIRECTORY / f"libchain_solver_{digest.hexdigest()[:16]}.so"
    if not path.exists():
        if compiler is None:
            raise RuntimeError("The chain solver needs a C++ compiler (c++, g++ or clang++).")
        BUILD_DIRECTORY.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=BUILD_DIRECTORY) as scratch:
            built = Path(scratch) / path.name
            command = [compiler, *COMPILER_FLAGS, "-o", str(built), *(str(SOURCE_DIRECTORY / name) for name in SOURCES)]
            result = subprocess.run(command, capture_output=True, text=True)
            if result.returncode != 0:
                raise RuntimeError(f"Compiling the chain solver failed:\n{result.stderr}")
            os.replace(built, path)  # atomic, so parallel workers never load half a file
    library = ctypes.CDLL(str(path))
    pointer, number = ctypes.c_void_p, ctypes.c_double
    signatures = {
        "chain_problem_size": (ctypes.c_int, []),
        "chain_simd_width": (ctypes.c_int, []),
        "chain_create": (pointer, [ctypes.c_int, ctypes.POINTER(_ProblemData)]),
        "chain_destroy": (None, [pointer]),
        "chain_set_mass_scale": (None, [pointer, _DOUBLES]),
        "chain_set_joint_friction": (None, [pointer, _DOUBLES, _DOUBLES, number]),
        "chain_set_lqr": (None, [pointer, _DOUBLES]),
        "chain_states": (_DOUBLES, [pointer]),
        "chain_inputs": (_DOUBLES, [pointer]),
        "chain_feedback": (_DOUBLES, [pointer]),
        "chain_solve": (ctypes.c_int, [pointer, _DOUBLES, ctypes.c_int, number, ctypes.POINTER(SolveStats)]),
        "chain_rollout": (None, [pointer, _DOUBLES, _DOUBLES, ctypes.c_int, number, ctypes.c_int, _DOUBLES]),
        "chain_sensitivity": (None, [pointer, _DOUBLES, number, number, ctypes.c_int, _DOUBLES]),
        "chain_mass_sensitivity": (None, [pointer, _DOUBLES, number, number, ctypes.c_int, _DOUBLES]),
    }
    for name, (result_type, argument_types) in signatures.items():
        function = getattr(library, name)
        function.restype, function.argtypes = result_type, argument_types
    if library.chain_problem_size() != ctypes.sizeof(_ProblemData):
        raise RuntimeError("chain_solver.py and cpp_solver/chain_solver.h disagree on ProblemData.")
    return library


def _problem_data(params: SimulationParams, substeps: int, damping_term: float, slack: tuple[float, float]) -> _ProblemData:
    def weights(kind: str) -> _Weights:
        names = ("energy", "upright", "angular_velocity", "cart_position", "cart_velocity")
        return _Weights(*(float(params[f"w_{name}_{kind}"]) for name in names))

    def links(values: Any) -> _Links:
        return _Links(*np.asarray(values, dtype=float).tolist())

    stage_weights = weights("stage")
    if not params.include_energy_stage_residual:
        stage_weights[0] = 0.0
    return _ProblemData(
        cart_mass=params.m_cart, cart_damping=params.cart_damping, gravity=params.g,
        regularization=params.mass_matrix_regularization,
        masses=links(params.link_masses), lengths=links(params.link_lengths), com=links(params.com_positions),
        inertias=links(params.link_inertias), damping=links(params.joint_damping),
        horizon=params.n_horizon, substeps=substeps, dt=params.t_step, energy_scale=params.energy_scale,
        stage_weights=stage_weights, terminal_weights=weights("terminal"),
        input_weight=params.input_regularization, terminal_lqr_scale=params.terminal_lqr_scale,
        damping_term=damping_term, force_limit=params.force_limit,
        cart_position_bound=params.cart_position_limit - params.cart_position_margin,
        cart_velocity_bound=params.cart_velocity_limit, rate_bound=params.angular_velocity_limit,
        cart_slack_linear=CART_SLACK_LINEAR, cart_slack_quadratic=CART_SLACK_QUADRATIC,
        slack_linear=slack[0], slack_quadratic=slack[1], tolerance=1.0e-4, max_qp_iterations=30,
    )


def solver_settings(params: SimulationParams) -> tuple[int, int]:
    """Return the project's (prediction steps per interval, solver iterations) for this link count."""
    n_links = int(params.n_links)
    step = PREDICTION_STEP_S if n_links <= EXPLICIT_INTEGRATOR_MAX_LINKS else LONG_CHAIN_PREDICTION_STEP_S
    return max(1, round(params.t_step / step)), MAX_SQP_ITERATIONS if n_links < 8 else MAX_SQP_ITERATIONS_8_LINKS


def terminal_lqr_factors(params: SimulationParams) -> np.ndarray:
    """Return the terminal cost factor for nominal masses, then its derivative by each mass scale."""
    symbolic = build_symbolic_model(params)
    scale = symbolic["p"] if symbolic["p"].numel() else ca.SX.sym("scale", int(params.n_links))
    dynamics = ca.Function("f_expl", [symbolic["x"], symbolic["u"], scale], [symbolic["f_expl"]])
    factors, slopes = upright_lqr_factors(symbolic["params"], dynamics)
    if not params.estimate_link_masses:
        slopes = np.zeros_like(slopes)
    return np.ascontiguousarray(np.concatenate((factors[None], slopes)), dtype=float)


def _pointer(array: np.ndarray) -> Any:
    return array.ctypes.data_as(_DOUBLES)


class ChainSolver:
    """Has the interface of ``template_mpc.AcadosSolverWrapper``, so the control loop accepts either."""

    def __init__(
        self, params: SimulationParams, *, substeps: int, max_iterations: int, deadline_s: float = 0.0,
        damping_term: float = DAMPING_TERM, slack: tuple[float, float] = SLACK,
    ) -> None:
        if not params.soft_state_bounds:
            raise ValueError("The chain solver only supports soft_state_bounds=True.")
        self._library = load_library()
        self.n_links = int(params.n_links)
        self.nx = get_state_size(self.n_links)
        self.N = int(params.n_horizon)
        self._handle: Optional[int] = self._library.chain_create(
            self.n_links, ctypes.byref(_problem_data(params, substeps, damping_term, slack)),
        )
        # Views of the solver's own memory: writing to them sets the next guess.
        self.states = np.ctypeslib.as_array(self._library.chain_states(self._handle), (self.N + 1, self.nx))
        self.inputs = np.ctypeslib.as_array(self._library.chain_inputs(self._handle), (self.N,))
        # How the first force of the last solution changes with the state it starts from.
        self.feedback = np.ctypeslib.as_array(self._library.chain_feedback(self._handle), (self.nx,))
        self.states[:] = 0.0
        self.inputs[:] = 0.0
        self._start = np.zeros(self.nx)
        self.stats = SolveStats()
        self.max_iterations = max_iterations
        if params.terminal_lqr_scale > 0.0:
            self._library.chain_set_lqr(self._handle, _pointer(terminal_lqr_factors(params)))
        self.set_mass_scale(np.ones(self.n_links))

        # State used by the control loop in simulation.py, as in AcadosSolverWrapper.
        self.reset_state_guess_each_step = False
        self.reset_full_guess_on_failure = True
        self.suppress_solver_output = False
        self.export_directory = Path(params.code_export_directory).resolve()
        self.compiled_max_iter = max_iterations
        self.deadline_s = deadline_s
        self.initialized_guess = False
        self.last_successful_u: Optional[np.ndarray] = None
        self.native_output_already_suppressed = True  # it never prints
        self.initial_plan: Any = None
        self.planned_command: Optional[np.ndarray] = None
        self.recovery_model: Any = None
        self.mass_estimator: Any = None
        self.command_state: Optional[np.ndarray] = None
        self.state_estimator: Any = None
        self.balance_feedback: Any = None
        self.expected_state: Optional[np.ndarray] = None  # where the running interval should end
        self.deadline_terminated = False

    def __del__(self) -> None:
        if getattr(self, "_handle", None):
            self._library.chain_destroy(self._handle)
            self._handle = None

    def set(self, stage: int, field: str, value: Any) -> None:
        if field == "x":
            self.states[stage] = np.asarray(value, dtype=float).reshape(-1)
        elif field == "u":
            self.inputs[stage] = np.asarray(value, dtype=float).reshape(-1)[0]
        elif field in ("lbx", "ubx") and stage == 0:
            self._start[:] = np.asarray(value, dtype=float).reshape(-1)
        else:
            raise ValueError(f"The chain solver has no field {field!r} at stage {stage}.")

    def get(self, stage: int, field: str) -> np.ndarray:
        if field == "x":
            return self.states[stage].copy()
        if field == "u":
            return self.inputs[stage : stage + 1].copy()
        raise ValueError(f"The chain solver has no field {field!r}.")

    def solve(self, budget_s: float = float("inf")) -> int:
        """Improve the current guess.  Returns 0 (converged), 2 (stopped earlier) or a failure code."""
        return int(self._library.chain_solve(
            self._handle, _pointer(self._start), self.max_iterations, budget_s, ctypes.byref(self.stats),
        ))

    def reset(self, reset_qp_solver_mem: int = 1) -> None:
        self.states[:] = 0.0
        self.inputs[:] = 0.0
        self.initialized_guess = False
        self.last_successful_u = None

    def start_run(self) -> None:
        """Forget the previous run, including the link masses learned in it."""
        self.reset()
        self.command_state = None
        self.expected_state = None
        if self.balance_feedback is not None:
            self.balance_feedback.reset()
        if self.state_estimator is not None:
            self.set_mass_scale(np.ones(self.n_links))
            self.set_joint_friction(np.ones(self.n_links), np.zeros(self.n_links), 1.0)
        elif self.mass_estimator is not None:
            self.mass_estimator.reset()
            self.set_mass_scale(self.mass_estimator.scale)

    def set_mass_scale(self, scale: np.ndarray) -> None:
        """Make the solver and its prediction model use these relative link masses."""
        values = np.ascontiguousarray(scale, dtype=float)
        self._library.chain_set_mass_scale(self._handle, _pointer(values))
        if getattr(self, "recovery_model", None) is not None:
            self.recovery_model.mass_scale = values.copy()

    def set_joint_friction(self, damping_scale: np.ndarray, dry_friction_nm: np.ndarray, speed_rad_s: float) -> None:
        """Make the solver plan with this relative joint damping, and dry friction developed above ``speed_rad_s``."""
        damping, dry = (np.ascontiguousarray(values, dtype=float) for values in (damping_scale, dry_friction_nm))
        self._library.chain_set_joint_friction(self._handle, _pointer(damping), _pointer(dry), speed_rad_s)

    def get_cost(self) -> float:
        return float(self.stats.cost)

    def dynamics_residual(self) -> float:
        """Return the largest violation of the shooting equalities."""
        return float(self.stats.defect)

    def mass_sensitivity(self, state: np.ndarray, force: float, interval_s: float, steps: int) -> np.ndarray:
        """Return the derivative of the state one interval later by the mass scales."""
        start = np.ascontiguousarray(state, dtype=float).reshape(-1)
        result = np.empty((self.nx, self.n_links))
        self._library.chain_mass_sensitivity(self._handle, _pointer(start), float(force), interval_s, steps, _pointer(result))
        return result

    def options_set(self, field: str, value: Any) -> None:
        if field != "max_iter":
            raise ValueError(f"The chain solver has no run-time option {field!r}.")
        self.max_iterations = int(value)

    def one_step_sensitivity(self, state: np.ndarray, force: float, interval_s: float, steps: int) -> tuple[np.ndarray, np.ndarray]:
        """Return the end state of one interval and its derivative by (start state, force)."""
        start = np.ascontiguousarray(state, dtype=float).reshape(-1)
        result = np.empty(self.nx + self.nx * (self.nx + 1))
        self._library.chain_sensitivity(self._handle, _pointer(start), float(force), interval_s, steps, _pointer(result))
        return result[: self.nx].copy(), result[self.nx :].reshape(self.nx, self.nx + 1).copy()


class NativeRk4Model:
    """``template_simulator.Rk4Model`` in C++: the model the controller predicts and recovers with."""

    def __init__(self, params: SimulationParams):
        self._library = load_library()
        self._state_size = get_state_size(params.n_links)
        self.mass_scale = np.ones(int(params.n_links))
        data = _problem_data(params.with_overrides(n_horizon=1, terminal_lqr_scale=0.0), 1, 0.0, (0.0, 0.0))
        self._handle: Optional[int] = self._library.chain_create(int(params.n_links), ctypes.byref(data))

    def __del__(self) -> None:
        if getattr(self, "_handle", None):
            self._library.chain_destroy(self._handle)
            self._handle = None

    def _simulate(self, state: np.ndarray, forces: np.ndarray, interval_s: float, steps: int, scale: np.ndarray) -> np.ndarray:
        scales = np.array(scale, dtype=float).reshape(-1)
        start = np.array(state, dtype=float).reshape(-1)
        sequence = np.array(forces, dtype=float).reshape(-1)
        if start.size != self._state_size or scales.size != self.mass_scale.size:
            raise ValueError("The state or the mass scales do not fit this model.")
        result = np.empty((sequence.size + 1, self._state_size))
        self._library.chain_set_mass_scale(self._handle, _pointer(scales))
        self._library.chain_rollout(
            self._handle, _pointer(start), _pointer(sequence), sequence.size, interval_s, steps, _pointer(result),
        )
        return result

    def advance_function(self, duration_s: float) -> Callable[[np.ndarray, float, np.ndarray], np.ndarray]:
        """Return (state, force, mass scales) -> state after holding the force for the duration."""
        ticks = max(1, round(duration_s / PHYSICS_DT_S))
        return lambda state, force, scale: self._simulate(state, np.array([force]), ticks * PHYSICS_DT_S, ticks, scale)[1]

    def advance(self, state: np.ndarray, force: float, duration_s: float) -> np.ndarray:
        """Return the state after holding one force for the given duration."""
        return self.advance_function(duration_s)(state, force, self.mass_scale)

    def tick_states(self, state: np.ndarray, force: Any, duration_s: float) -> np.ndarray:
        """Return the state after every physics tick, under one force or one force per tick."""
        ticks = max(1, round(duration_s / PHYSICS_DT_S))
        forces = np.broadcast_to(np.asarray(force, dtype=float).reshape(-1), (ticks,))
        return self._simulate(state, forces, PHYSICS_DT_S, 1, self.mass_scale)[1:]

    def rollout(self, state: np.ndarray, forces: np.ndarray, interval_s: float) -> np.ndarray:
        """Return the states reached under a force sequence, including the start."""
        steps = max(1, math.ceil(interval_s / ROLLOUT_STEP_S - 1.0e-9))
        return self._simulate(state, forces, interval_s, steps, self.mass_scale)


def build_chain_solver(params: SimulationParams, force_deadline: Optional[bool] = None) -> ChainSolver:
    """Build the solver with the project's settings for this link count."""
    n_links = int(params.n_links)
    substeps, iterations = solver_settings(params)
    enforce = n_links <= DEADLINE_DEFAULT_MAX_LINKS["chain"] if force_deadline is None else force_deadline
    return ChainSolver(
        params, substeps=substeps, max_iterations=iterations,
        deadline_s=float(params.t_step) if enforce else 0.0,
    )
