"""The complete controller in C++ (``cpp_solver/controller.hpp``), and its settings file.

``cpp_runtime`` runs that controller without Python.  ``write_runtime_config`` stores
everything it needs in one JSON file.  ``NativeController`` runs the same C++ code from
Python, so that the robustness benchmark and the tests cover what the runtime executes.
"""
from __future__ import annotations

import ctypes
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Mapping, Optional

import numpy as np

from pendulum import mass_estimator, state_estimator
from pendulum.chain_solver import (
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
from pendulum.constants import (
    CONVERGENCE_ANGLE_THRESHOLD_RAD,
    CONVERGENCE_CART_POSITION_THRESHOLD_M,
    CONVERGENCE_RATE_THRESHOLD_RAD_S,
    CORRECTION_MAX_ANGLE_RAD,
    CORRECTION_MAX_RATE_RAD_S,
    DEADLINE_SAFETY_MARGIN_S,
    PHYSICS_DT_S,
)
from pendulum.model import pack_state
from pendulum.parameters import SimulationParams
from pendulum.simulator import ROLLOUT_STEP_S
from pendulum.swingup_plan import (
    HANGING_START_MAX_ANGLE_RAD,
    HANGING_START_MAX_RATE_RAD_S,
    load_initial_guess,
)

PROJECT_ROOT = Path(__file__).resolve().parent.parent
# Sensor noise the settings file assumes, about that of a 16-bit encoder.
DEFAULT_READING_STD = 3.0e-5


class _ControllerSettings(ctypes.Structure):
    """Must match ControllerSettings in cpp_solver/controller.hpp."""

    _fields_ = [
        *((name, ctypes.c_double) for name in (
            "interval_s", "physics_step_s", "rollout_step_s", "deadline_s", "deadline_margin_s",
            "prior_std", "min_scale", "max_scale", "position_std", "rate_std", "plan_max_angle", "plan_max_rate",
            "correction_max_angle", "correction_max_rate", "answer_delay_s",
        )),
        *((name, ctypes.c_int) for name in ("max_iterations", "estimate_masses", "compensate_friction")),
    ]


_UNKNOWNS = ctypes.c_double * (3 * 8 + 5)


class _EstimatorSettings(ctypes.Structure):
    """Must match EstimatorSettings in cpp_solver/state_estimator.hpp."""

    _fields_ = [
        *((name, ctypes.c_double) for name in (
            "tick_s", "reading_std", "cart_reading_std", "offset_std", "initial_rate_std", "cart_rate_drift", "link_rate_drift",
            "surprise_limit", "push_std", "cart_friction_curve_error", "relinearization_step",
            "belt_stiffness", "belt_length", "belt_to_motor", "rotor_mass",
        )),
        *((name, _UNKNOWNS) for name in ("prior", "prior_std", "lower", "upper")),
        *((name, ctypes.c_int) for name in (
            "ticks", "linearization_ticks", "relinearized_intervals", "max_linearizations",
        )),
    ]


@dataclass(frozen=True)
class Sensors:
    """What the controller works from when it reads encoders instead of the whole state."""

    reading_std: float  # noise of one reading, rad, and m unless the next one is given
    cart_reading_std: Optional[float] = None
    offset_std: float = state_estimator.DEFAULT_OFFSET_STD_RAD
    link_rate_drift: float = state_estimator.RATE_DRIFT_STD
    # Replaces what is expected of an unknown: name -> (value, std), see StateEstimator.expect.
    expected: Mapping[str, tuple[Any, Any]] = field(default_factory=dict)
    # Whether the forces include the cart's friction.  Turn it off if the motor controller adds that.
    compensate_friction: bool = True
    # Time from the end of the estimate to its forces reaching the motor.  Taken off the deadline too.
    answer_delay_s: float = 0.0
    # If the motor's sensor reads the cart position: the belt loop between them, with its stiffness
    # in N per relative stretch and its lengths in m, and the cart's mass on the motor's side in kg.
    belt_stiffness: float = 0.0
    belt_length: float = 0.0
    belt_to_motor: float = 0.0
    rotor_mass: float = 0.0


@dataclass(frozen=True)
class Estimate:
    """What the controller believes about the chain at the last reading."""

    state: np.ndarray
    unknowns: np.ndarray  # ChainUnknowns.vector() followed by the motor lag in ticks
    offsets: np.ndarray
    acting_force: float
    pushed: bool


def _estimator_settings(params: SimulationParams, sensors: Sensors) -> _EstimatorSettings:
    n = int(params.n_links)
    known = state_estimator.Expectations.nominal(n)
    for name, (value, std) in sensors.expected.items():
        known.expect(n, name, value, std)

    def padded(values: np.ndarray) -> Any:
        return _UNKNOWNS(*values)

    return _EstimatorSettings(
        tick_s=PHYSICS_DT_S, ticks=max(1, round(float(params.t_step) / PHYSICS_DT_S)),
        reading_std=max(float(sensors.reading_std), state_estimator.MIN_READING_STD),
        cart_reading_std=max(
            float(sensors.reading_std if sensors.cart_reading_std is None else sensors.cart_reading_std), state_estimator.MIN_READING_STD,
        ),
        offset_std=sensors.offset_std, initial_rate_std=state_estimator.INITIAL_RATE_STD,
        cart_rate_drift=state_estimator.RATE_DRIFT_STD, link_rate_drift=sensors.link_rate_drift,
        surprise_limit=state_estimator.SURPRISE_LIMIT, push_std=state_estimator.PUSH_STD_N,
        cart_friction_curve_error=state_estimator.CART_FRICTION_CURVE_ERROR,
        relinearization_step=state_estimator.RELINEARIZATION_STEP,
        belt_stiffness=sensors.belt_stiffness, belt_length=sensors.belt_length, belt_to_motor=sensors.belt_to_motor,
        rotor_mass=sensors.rotor_mass,
        prior=padded(known.prior), prior_std=padded(known.std), lower=padded(known.lower), upper=padded(known.upper),
        linearization_ticks=state_estimator.LINEARIZATION_TICKS,
        relinearized_intervals=state_estimator.RELINEARIZED_INTERVALS,
        max_linearizations=state_estimator.MAX_LINEARIZATIONS,
    )


class Command(ctypes.Structure):
    """Result of one control step.  Must match Command in cpp_solver/controller.hpp."""

    _fields_ = [
        ("force", ctypes.c_double), ("seconds", ctypes.c_double),
        *((name, ctypes.c_int) for name in ("iterations", "late", "recovered", "failed")),
    ]


def _controller_inputs(
    params: SimulationParams, enforce_deadline: bool, sensors: Optional[Sensors] = None,
) -> tuple[_ProblemData, _ControllerSettings, Optional[np.ndarray], Any]:
    if not (params.compensate_solve_time and params.soft_state_bounds):
        raise ValueError("The C++ controller needs compensate_solve_time and soft_state_bounds.")
    substeps, iterations = solver_settings(params)
    answer_delay = 0.0 if sensors is None else sensors.answer_delay_s
    settings = _ControllerSettings(
        interval_s=params.t_step, physics_step_s=PHYSICS_DT_S, rollout_step_s=ROLLOUT_STEP_S,
        deadline_s=params.t_step - answer_delay if enforce_deadline else 0.0, deadline_margin_s=DEADLINE_SAFETY_MARGIN_S,
        prior_std=mass_estimator.PRIOR_STD, min_scale=mass_estimator.MIN_SCALE, max_scale=mass_estimator.MAX_SCALE,
        position_std=mass_estimator.POSITION_STD, rate_std=mass_estimator.RATE_STD,
        plan_max_angle=HANGING_START_MAX_ANGLE_RAD, plan_max_rate=HANGING_START_MAX_RATE_RAD_S,
        correction_max_angle=CORRECTION_MAX_ANGLE_RAD, correction_max_rate=CORRECTION_MAX_RATE_RAD_S,
        answer_delay_s=answer_delay, max_iterations=iterations, estimate_masses=int(params.estimate_link_masses),
        compensate_friction=int(sensors is not None and sensors.compensate_friction),
    )
    problem = _problem_data(params, substeps, DAMPING_TERM, SLACK)
    lqr = terminal_lqr_factors(params) if params.terminal_lqr_scale > 0.0 else None
    return problem, settings, lqr, load_initial_guess(params)


class NativeController:
    """Runs the C++ controller from Python.

    Without ``sensors`` it works from the whole state: call ``compute`` once per interval.  With
    them it works from encoder readings: call ``begin`` once, then ``react`` and ``plan`` in every
    interval.  ``plan`` holds the swing-up to start from as (states, forces); the stored one by default.
    """

    def __init__(
        self, params: SimulationParams, enforce_deadline: bool = True, sensors: Optional[Sensors] = None,
        plan: Optional[tuple[np.ndarray, np.ndarray]] = None,
    ) -> None:
        self._library = load_library()
        pointer = ctypes.c_void_p
        signatures = {
            "controller_settings_size": (ctypes.c_int, []),
            "controller_command_size": (ctypes.c_int, []),
            "controller_create": (pointer, [
                ctypes.c_int, ctypes.POINTER(_ProblemData), ctypes.POINTER(_ControllerSettings), _DOUBLES, _DOUBLES, _DOUBLES,
                ctypes.POINTER(_EstimatorSettings),
            ]),
            "controller_destroy": (None, [pointer]),
            "controller_start_run": (None, [pointer]),
            "controller_compute": (None, [pointer, _DOUBLES, ctypes.c_double, ctypes.POINTER(Command)]),
            "controller_mass_scale": (_DOUBLES, [pointer]),
            "controller_estimator_settings_size": (ctypes.c_int, []),
            "controller_begin": (None, [pointer, _DOUBLES, ctypes.POINTER(Command)]),
            "controller_react": (ctypes.c_int, [pointer, _DOUBLES, _DOUBLES, ctypes.c_double, _DOUBLES]),
            "controller_forecast": (None, [pointer, ctypes.c_double, _DOUBLES]),
            "controller_plan": (None, [pointer, ctypes.POINTER(Command)]),
            "controller_absorb": (ctypes.c_int, [pointer, _DOUBLES, _DOUBLES]),
            "controller_estimate": (ctypes.c_int, [pointer, _DOUBLES, _DOUBLES, _DOUBLES, _DOUBLES]),
            "controller_expected_state": (_DOUBLES, [pointer]),
            "controller_planned_states": (_DOUBLES, [pointer]),
            "controller_planned_forces": (_DOUBLES, [pointer]),
        }
        for name, (result_type, argument_types) in signatures.items():
            function = getattr(self._library, name)
            function.restype, function.argtypes = result_type, argument_types
        sizes = tuple(getattr(self._library, f"controller_{name}_size")() for name in ("settings", "command", "estimator_settings"))
        if sizes != tuple(ctypes.sizeof(kind) for kind in (_ControllerSettings, Command, _EstimatorSettings)):
            raise RuntimeError("native_controller.py and cpp_solver/controller.hpp disagree on a structure.")
        problem, settings, lqr, stored_plan = _controller_inputs(params, enforce_deadline, sensors)
        plan = stored_plan if plan is None else plan
        estimator = None if sensors is None else _estimator_settings(params, sensors)
        plan_x, plan_u = (np.ascontiguousarray(part, dtype=float) for part in plan) if plan else (None, None)
        self.sensors = sensors
        self.ticks = max(1, round(float(params.t_step) / PHYSICS_DT_S))
        self.n_links, self._horizon = int(params.n_links), int(params.n_horizon)
        self._state_size = int(params.state_size)
        self._handle: Optional[int] = self._library.controller_create(
            int(params.n_links), ctypes.byref(problem), ctypes.byref(settings),
            None if lqr is None else _pointer(lqr),
            None if plan_x is None else _pointer(plan_x), None if plan_u is None else _pointer(plan_u),
            None if estimator is None else ctypes.byref(estimator),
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

    def _readings(self, readings: np.ndarray, applied: Any) -> tuple[np.ndarray, np.ndarray]:
        self._need_sensors()
        rows = np.array(readings, dtype=float)
        if rows.shape != (self.ticks, 1 + self.n_links):
            raise ValueError(f"Expected {self.ticks} readings of {1 + self.n_links} values, got {rows.shape}.")
        return rows, np.array(np.broadcast_to(np.asarray(applied, dtype=float).reshape(-1), (self.ticks,)))

    def _need_sensors(self) -> None:
        if self.sensors is None:
            raise ValueError("This controller was built without sensors, so it needs the whole state: use compute().")

    def begin(self, first_reading: np.ndarray) -> Command:
        """Start a run from one reading of a resting chain.  Returns the command for the second interval."""
        self._need_sensors()
        reading, command = np.array(first_reading, dtype=float).reshape(-1), Command()
        if reading.size != 1 + self.n_links:
            raise ValueError(f"Expected a reading with {1 + self.n_links} values, got {reading.size}.")
        self._library.controller_begin(self._handle, _pointer(reading), ctypes.byref(command))
        return command

    def react(self, readings: np.ndarray, applied: Any, planned: float) -> tuple[np.ndarray, bool]:
        """Return the force for every tick of the interval that starts now, and whether the estimate is usable.

        ``readings`` holds the cart position and joint angles after every tick of the interval that
        just ended, ``applied`` the forces commanded in it, ``planned`` the last command's force.
        """
        rows, forces_before = self._readings(readings, applied)
        forces = np.empty(self.ticks)
        usable = self._library.controller_react(
            self._handle, _pointer(rows), _pointer(forces_before), float(planned), _pointer(forces),
        )
        return forces, bool(usable)

    def plan(self) -> Command:
        """Compute the command for the next interval.  Call it after every ``react``."""
        self._need_sensors()
        command = Command()
        self._library.controller_plan(self._handle, ctypes.byref(command))
        return command

    def forecast(self, planned: float) -> np.ndarray:
        """Return forces per tick that give ``planned`` in the next interval, with the friction expected there."""
        self._need_sensors()
        forces = np.empty(self.ticks)
        self._library.controller_forecast(self._handle, float(planned), _pointer(forces))
        return forces

    def absorb(self, readings: np.ndarray, applied: Any) -> bool:
        """Only update the estimate, for readings that are too old to answer."""
        rows, forces = self._readings(readings, applied)
        return bool(self._library.controller_absorb(self._handle, _pointer(rows), _pointer(forces)))

    @property
    def estimate(self) -> Estimate:
        """What the controller believes at the moment of the last reading."""
        self._need_sensors()
        n = self.n_links
        state, unknowns, offsets, acting = np.empty(self._state_size), np.empty(3 * n + 5), np.empty(n), np.empty(1)
        pushed = self._library.controller_estimate(self._handle, *(_pointer(part) for part in (state, unknowns, offsets, acting)))
        return Estimate(state, unknowns, offsets, float(acting[0]), bool(pushed))

    @property
    def expected_state(self) -> np.ndarray:
        """Where ``react`` expects the chain at the end of the interval that it returned forces for."""
        self._need_sensors()
        return np.ctypeslib.as_array(self._library.controller_expected_state(self._handle), (self._state_size,)).copy()

    @property
    def planned(self) -> tuple[np.ndarray, np.ndarray]:
        """The (states, forces) planned from the end of the last command's interval on."""
        states = np.ctypeslib.as_array(self._library.controller_planned_states(self._handle), (self._horizon + 1, self._state_size))
        forces = np.ctypeslib.as_array(self._library.controller_planned_forces(self._handle), (self._horizon,))
        return states.copy(), forces.copy()


def _as_dict(structure: ctypes.Structure) -> dict[str, Any]:
    values = {name: getattr(structure, name) for name, *_ in structure._fields_}
    return {name: list(value) if isinstance(value, ctypes.Array) else value for name, value in values.items()}


def build_runtime_config(
    params: SimulationParams, enforce_deadline: bool = True, sensors: Sensors = Sensors(DEFAULT_READING_STD),
) -> dict[str, Any]:
    """Return everything the native runtime needs to build the controller and simulate a run."""
    problem, settings, lqr, plan = _controller_inputs(params, enforce_deadline, sensors)
    return {
        "n_links": int(params.n_links),
        "problem": _as_dict(problem),
        "controller": _as_dict(settings),
        "estimator": _as_dict(_estimator_settings(params, sensors)),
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
        "output_folder_name": f"{params.n_links}_link",
    }


def write_runtime_config(params: SimulationParams, path: Optional[Path] = None) -> Path:
    """Write the native runtime's settings and return where they are."""
    target = path or PROJECT_ROOT / "build" / "runtime" / f"{params.n_links}_link.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(build_runtime_config(params), indent=1, allow_nan=False) + "\n", encoding="utf-8")
    return target
