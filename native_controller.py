"""The complete controller in C++ (``cpp_solver/controller.hpp``), and its settings file.

``cpp_runtime`` runs that controller without Python.  ``write_runtime_config`` stores
everything it needs in one JSON file.  ``NativeController`` runs the same C++ code from
Python, so that the robustness benchmark and the tests cover what the runtime executes.
"""
from __future__ import annotations

import ctypes
import json
from pathlib import Path
from typing import Any, Optional

import numpy as np

import mass_estimator
from chain_solver import (
    _DOUBLES,
    DAMPING_TERM,
    SLACK,
    _pointer,
    _problem_data,
    _ProblemData,
    load_library,
    solver_settings,
    terminal_lqr_factors,
)
from constants import (
    CONVERGENCE_ANGLE_THRESHOLD_RAD,
    CONVERGENCE_CART_POSITION_THRESHOLD_M,
    CONVERGENCE_RATE_THRESHOLD_RAD_S,
    DEADLINE_DEFAULT_MAX_LINKS,
    DEADLINE_SAFETY_MARGIN_S,
    PHYSICS_DT_S,
)
from params_schema import SimulationParams
from swingup_plan import (
    HANGING_START_MAX_ANGLE_RAD,
    HANGING_START_MAX_RATE_RAD_S,
    load_initial_guess,
)
from template_model import pack_state
from template_simulator import ROLLOUT_STEP_S
from utils import pendulum_folder_name

PROJECT_ROOT = Path(__file__).resolve().parent


class _ControllerSettings(ctypes.Structure):
    """Must match ControllerSettings in cpp_solver/controller.hpp."""

    _fields_ = [
        *((name, ctypes.c_double) for name in (
            "interval_s", "physics_step_s", "rollout_step_s", "deadline_s", "deadline_margin_s",
            "prior_std", "min_scale", "max_scale", "position_std", "rate_std", "plan_max_angle", "plan_max_rate",
        )),
        ("max_iterations", ctypes.c_int), ("estimate_masses", ctypes.c_int),
    ]


class Command(ctypes.Structure):
    """Result of one control step.  Must match Command in cpp_solver/controller.hpp."""

    _fields_ = [
        ("force", ctypes.c_double), ("seconds", ctypes.c_double),
        *((name, ctypes.c_int) for name in ("iterations", "late", "recovered", "failed")),
    ]


def _controller_inputs(
    params: SimulationParams, enforce_deadline: Optional[bool],
) -> tuple[_ProblemData, _ControllerSettings, Optional[np.ndarray], Any]:
    if not (params.compensate_solve_time and params.soft_state_bounds):
        raise ValueError("The C++ controller needs compensate_solve_time and soft_state_bounds.")
    substeps, iterations = solver_settings(params)
    if enforce_deadline is None:
        enforce_deadline = params.n_links <= DEADLINE_DEFAULT_MAX_LINKS["chain"]
    settings = _ControllerSettings(
        interval_s=params.t_step, physics_step_s=PHYSICS_DT_S, rollout_step_s=ROLLOUT_STEP_S,
        deadline_s=params.t_step if enforce_deadline else 0.0, deadline_margin_s=DEADLINE_SAFETY_MARGIN_S,
        prior_std=mass_estimator.PRIOR_STD, min_scale=mass_estimator.MIN_SCALE, max_scale=mass_estimator.MAX_SCALE,
        position_std=mass_estimator.POSITION_STD, rate_std=mass_estimator.RATE_STD,
        plan_max_angle=HANGING_START_MAX_ANGLE_RAD, plan_max_rate=HANGING_START_MAX_RATE_RAD_S,
        max_iterations=iterations, estimate_masses=int(params.estimate_link_masses),
    )
    problem = _problem_data(params, substeps, DAMPING_TERM, SLACK)
    lqr = terminal_lqr_factors(params) if params.terminal_lqr_scale > 0.0 else None
    return problem, settings, lqr, load_initial_guess(params)


class NativeController:
    """Runs the C++ controller from Python."""

    def __init__(self, params: SimulationParams, enforce_deadline: Optional[bool] = None) -> None:
        self._library = load_library()
        pointer = ctypes.c_void_p
        signatures = {
            "controller_settings_size": (ctypes.c_int, []),
            "controller_command_size": (ctypes.c_int, []),
            "controller_create": (pointer, [
                ctypes.c_int, ctypes.POINTER(_ProblemData), ctypes.POINTER(_ControllerSettings), _DOUBLES, _DOUBLES, _DOUBLES,
            ]),
            "controller_destroy": (None, [pointer]),
            "controller_start_run": (None, [pointer]),
            "controller_compute": (None, [pointer, _DOUBLES, ctypes.c_double, ctypes.POINTER(Command)]),
            "controller_mass_scale": (_DOUBLES, [pointer]),
        }
        for name, (result_type, argument_types) in signatures.items():
            function = getattr(self._library, name)
            function.restype, function.argtypes = result_type, argument_types
        if (self._library.controller_settings_size(), self._library.controller_command_size()) != (
            ctypes.sizeof(_ControllerSettings), ctypes.sizeof(Command),
        ):
            raise RuntimeError("native_controller.py and cpp_solver/controller.hpp disagree on a structure.")
        problem, settings, lqr, plan = _controller_inputs(params, enforce_deadline)
        plan_x, plan_u = (np.ascontiguousarray(part, dtype=float) for part in plan) if plan else (None, None)
        self.state_estimator = None  # needs the full state, unlike a Python controller built for readings
        self._state_size = int(params.state_size)
        self._handle: Optional[int] = self._library.controller_create(
            int(params.n_links), ctypes.byref(problem), ctypes.byref(settings),
            None if lqr is None else _pointer(lqr),
            None if plan_x is None else _pointer(plan_x), None if plan_u is None else _pointer(plan_u),
        )
        if not self._handle:
            raise RuntimeError(f"The C++ controller does not support {params.n_links} links.")
        self.mass_scale = np.ctypeslib.as_array(self._library.controller_mass_scale(self._handle), (int(params.n_links),))

    def __del__(self) -> None:
        if getattr(self, "_handle", None):
            self._library.controller_destroy(self._handle)
            self._handle = None

    def start_run(self) -> None:
        """Forget the previous run, including the link masses learned in it."""
        self._library.controller_start_run(self._handle)

    def compute(self, state: np.ndarray, force: float) -> Command:
        """Return the command for the next interval, from the state measured now and the force applied until then."""
        measured = np.array(state, dtype=float).reshape(-1)
        if measured.size != self._state_size:
            raise ValueError(f"Expected a state with {self._state_size} entries, got {measured.size}.")
        command = Command()
        self._library.controller_compute(self._handle, _pointer(measured), float(force), ctypes.byref(command))
        return command


def _as_dict(structure: ctypes.Structure) -> dict[str, Any]:
    values = {name: getattr(structure, name) for name, *_ in structure._fields_}
    return {name: list(value) if isinstance(value, ctypes.Array) else value for name, value in values.items()}


def build_runtime_config(params: SimulationParams, enforce_deadline: Optional[bool] = None) -> dict[str, Any]:
    """Return everything the native runtime needs to build the controller and simulate a run."""
    problem, settings, lqr, plan = _controller_inputs(params, enforce_deadline)
    return {
        "n_links": int(params.n_links),
        "problem": _as_dict(problem),
        "controller": _as_dict(settings),
        "lqr_factors": None if lqr is None else lqr.reshape(-1).tolist(),
        "plan": None if plan is None else {"states": plan[0].reshape(-1).tolist(), "forces": plan[1].tolist()},
        "initial_state": pack_state(0.0, np.asarray(params.initial_theta), 0.0, np.zeros(params.n_links)).reshape(-1).tolist(),
        "max_swingup_time_s": params.max_swingup_time_s,
        "balance_hold_time_s": params.balance_hold_time_s,
        "cart_position_limit": params.cart_position_limit,
        "balance_angle_rad": CONVERGENCE_ANGLE_THRESHOLD_RAD,
        "balance_rate_rad_s": CONVERGENCE_RATE_THRESHOLD_RAD_S,
        "balance_cart_position_m": CONVERGENCE_CART_POSITION_THRESHOLD_M,
        "system_label": params.system_label,
        "output_folder_name": pendulum_folder_name(int(params.n_links)),
    }


def write_runtime_config(params: SimulationParams, path: Optional[Path] = None) -> Path:
    """Write the native runtime's settings and return where they are."""
    target = path or PROJECT_ROOT / params.code_export_directory / "runtime_config.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(build_runtime_config(params), indent=1, allow_nan=False) + "\n", encoding="utf-8")
    return target
