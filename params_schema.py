"""Shared runtime configuration object for the pendulum toolchain.

The repo historically passed a mutable ``dict[str, Any]`` across model
generation, solver setup, simulation, reporting, and CSV I/O.  That made the
active contract hard to reason about and easy to drift.

``SimulationConfig`` replaces that with a frozen dataclass while still exposing
mapping-style access (``params["n_links"]``) so the rest of the codebase can be
converted incrementally instead of via one large rewrite.
"""
from __future__ import annotations

from dataclasses import MISSING, dataclass, fields, replace
from typing import Any, Dict, Iterator, Mapping

import numpy as np


@dataclass(frozen=True, eq=False)
class SimulationConfig(Mapping[str, Any]):
    _BACKWARD_COMPAT_DEFAULTS = {}

    # --- System identity ---
    n_links: int
    system_label: str
    gif_filename: str

    # --- Cart physical parameters ---
    m_cart: float
    cart_damping: float
    cart_position_limit: float
    cart_velocity_limit: float
    cart_width: float
    cart_height: float
    wheel_radius: float
    track_padding: float

    # --- Link physical parameters (per-link arrays) ---
    link_masses: np.ndarray
    link_lengths: np.ndarray
    joint_damping: np.ndarray
    com_positions: np.ndarray
    link_inertias: np.ndarray

    # --- Gravity ---
    g: float

    # --- Cost function weights ---
    input_regularization: float
    w_energy_stage: float
    include_energy_stage_residual: bool
    w_upright_stage: float
    w_angular_velocity_stage: float
    w_cart_position_stage: float
    w_cart_velocity_stage: float
    w_energy_terminal: float
    w_upright_terminal: float
    w_angular_velocity_terminal: float
    w_cart_position_terminal: float
    w_cart_velocity_terminal: float
    force_limit: float
    angular_velocity_limit: float
    mass_matrix_regularization: float

    # --- Energy reference values (derived) ---
    upright_potential_energy: float
    hanging_potential_energy: float
    energy_scale: float

    # --- Initial condition ---
    initial_theta: np.ndarray

    # --- MPC solver settings ---
    n_horizon: int
    t_step: float
    max_swingup_time_s: float
    balance_hold_time_s: float
    simulation_steps: int
    state_size: int
    sim_method_num_stages: int
    sim_method_num_steps: int

    # --- acados code generation paths ---
    code_export_directory: str
    acados_source_dir: str
    acados_lib_path: str
    acados_include_path: str

    def __getitem__(self, key: str) -> Any:
        try:
            return getattr(self, key)
        except AttributeError as exc:
            raise KeyError(key) from exc

    def __iter__(self) -> Iterator[str]:
        for field in fields(self):
            yield field.name

    def __len__(self) -> int:
        return len(fields(self))

    def to_dict(self) -> Dict[str, Any]:
        """Return a plain dict copy for JSON serialization or legacy APIs."""
        values: Dict[str, Any] = {}
        for field in fields(self):
            if hasattr(self, field.name):
                values[field.name] = getattr(self, field.name)
            elif field.name in self._BACKWARD_COMPAT_DEFAULTS:
                values[field.name] = self._BACKWARD_COMPAT_DEFAULTS[field.name]
            elif field.default is not MISSING:
                values[field.name] = field.default
            elif field.default_factory is not MISSING:  # type: ignore[attr-defined]
                values[field.name] = field.default_factory()
            else:
                raise AttributeError(f"{type(self).__name__!s} object has no attribute {field.name!r}")
        return values

    def with_overrides(self, **overrides: Any) -> "SimulationConfig":
        """Return a copy with a small number of explicit field overrides."""
        values = self.to_dict()
        values.update(overrides)
        return type(self).from_dict(values)

    @classmethod
    def from_dict(cls, values: Mapping[str, Any]) -> "SimulationConfig":
        """Build a config object from a fully normalized mapping."""
        resolved: Dict[str, Any] = {}
        for field in fields(cls):
            if field.name in values:
                resolved[field.name] = values[field.name]
            elif field.name in cls._BACKWARD_COMPAT_DEFAULTS:
                resolved[field.name] = cls._BACKWARD_COMPAT_DEFAULTS[field.name]
            elif field.default is not MISSING:
                resolved[field.name] = field.default
            elif field.default_factory is not MISSING:  # type: ignore[attr-defined]
                resolved[field.name] = field.default_factory()
            else:
                raise KeyError(field.name)
        return cls(**resolved)


# Backwards-compatible name used throughout the current codebase.
SimulationParams = SimulationConfig
