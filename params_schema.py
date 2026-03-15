"""TypedDict schema for the simulation parameter dictionary.

Usage — narrow the type of an existing params dict:
    from params_schema import SimulationParams
    params: SimulationParams = get_default_parameters(n_links)

This is intentionally definition-only: no runtime validation, no migration of
existing Dict[str, Any] call sites needed.  A type checker (mypy, pyright)
will flag typos in key names wherever SimulationParams is used as the
annotation.
"""
from __future__ import annotations

from typing import Any

import numpy as np

try:
    from typing import TypedDict
except ImportError:  # Python < 3.8
    from typing_extensions import TypedDict  # type: ignore[assignment]


class SimulationParams(TypedDict, total=False):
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
    link_masses: Any          # np.ndarray, shape (n_links,)
    link_lengths: Any         # np.ndarray, shape (n_links,)
    joint_damping: Any        # np.ndarray, shape (n_links,)
    com_positions: Any        # np.ndarray, shape (n_links,) or None before finalization
    link_inertias: Any        # np.ndarray, shape (n_links,) or None before finalization

    # --- Gravity ---
    g: float

    # --- Cost function weights ---
    input_regularization: float
    force_limit: float
    angular_velocity_limit: float

    # --- Energy reference values (derived) ---
    upright_potential_energy: float
    hanging_potential_energy: float
    energy_scale: float

    # --- Initial condition ---
    initial_theta: Any        # np.ndarray, shape (n_links,)

    # --- MPC solver settings ---
    n_horizon: int
    t_step: float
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
