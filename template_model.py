from __future__ import annotations

import ctypes
import json
import os
import sys
from pathlib import Path
from typing import Any, Dict, Mapping, Optional, Tuple

import casadi as ca
import numpy as np

from constants import DEFAULT_SOLVER_BACKEND
from params_schema import SimulationConfig, SimulationParams
from runtime_env import configure_project_environment

configure_project_environment()

PROJECT_ROOT = Path(__file__).resolve().parent
PROFILES_PATH = PROJECT_ROOT / "configs" / "profiles.json"
LOCAL_ACADOS_ROOT = PROJECT_ROOT / "acados"
LOCAL_ACADOS_LIB = LOCAL_ACADOS_ROOT / "lib"
LOCAL_ACADOS_INTERFACE_ROOT = LOCAL_ACADOS_ROOT / "interfaces" / "acados_template"
LOCAL_ACADOS_INTERFACE = LOCAL_ACADOS_INTERFACE_ROOT / "acados_template"


def _prepend_env_path(name: str, value: Path) -> None:
    """Prepend a path-like environment variable if the target directory exists."""
    if not value.exists():
        return
    current_entries = [entry for entry in os.environ.get(name, "").split(os.pathsep) if entry]
    value_str = str(value)
    if value_str not in current_entries:
        os.environ[name] = os.pathsep.join([value_str, *current_entries]) if current_entries else value_str


def _configure_local_acados_environment() -> None:
    """Pin acados to the repo-local checkout so code generation is reproducible."""
    if not LOCAL_ACADOS_ROOT.exists():
        return

    os.environ["ACADOS_SOURCE_DIR"] = str(LOCAL_ACADOS_ROOT)
    os.environ.setdefault("ACADOS_PYTHON_INTERFACE_PATH", str(LOCAL_ACADOS_INTERFACE))
    interface_root_str = str(LOCAL_ACADOS_INTERFACE_ROOT)
    if interface_root_str not in sys.path:
        sys.path.insert(0, interface_root_str)
    _prepend_env_path("DYLD_LIBRARY_PATH", LOCAL_ACADOS_LIB)
    _prepend_env_path("LD_LIBRARY_PATH", LOCAL_ACADOS_LIB)

    # Preload acados dependencies with absolute paths to avoid relying on shell rpath
    # setup: changing LD_LIBRARY_PATH above does not affect the running process.
    # Keep them out of the global symbol scope: blasfeo exports standard BLAS names,
    # which would otherwise replace the BLAS that SciPy uses and crash it.
    library_names = (
        ("libblasfeo.dylib", "libhpipm.dylib", "libqpOASES_e.dylib", "libacados.dylib")
        if sys.platform == "darwin"
        else ("libblasfeo.so", "libhpipm.so", "libqpOASES_e.so", "libacados.so")
    )
    for library_name in library_names:
        library_path = LOCAL_ACADOS_LIB / library_name
        if library_path.exists():
            try:
                ctypes.CDLL(str(library_path))
            except OSError:
                # The solver constructor will raise a more actionable error if loading still fails.
                pass


_configure_local_acados_environment()

try:
    from acados_template import AcadosModel
except ImportError:  # pragma: no cover - handled at runtime when acados is not installed.
    AcadosModel = None


BASE_LINK_LENGTHS = np.array([0.25, 0.25, 0.25, 0.25, 0.25, 0.25, 0.25, 0.25], dtype=float)
BASE_LINK_MASSES = BASE_LINK_LENGTHS.copy()
_MISSING = object()


def _as_float_array(values: Any, expected_length: int, name: str) -> np.ndarray:
    """Convert an input to a 1-D float array with a fixed length."""
    array = np.asarray(values, dtype=float).reshape(-1)
    if array.size != expected_length:
        raise ValueError(f"{name} must have length {expected_length}, got {array.size}.")
    return array


def _param_value(params: Mapping[str, Any], name: str, default: Any = _MISSING) -> Any:
    """Read a config field from the typed config or a legacy mapping."""
    if hasattr(params, name):
        return getattr(params, name)
    if default is not _MISSING:
        return params.get(name, default)
    return params[name]


def _infer_n_links(state_or_params: Any = None, theta: Optional[np.ndarray] = None) -> int:
    """Infer the number of pendulum links from parameters, theta, or a packed state."""
    if isinstance(state_or_params, Mapping) and "n_links" in state_or_params:
        return int(_param_value(state_or_params, "n_links"))

    if theta is not None:
        return int(np.asarray(theta).reshape(-1).size)

    if state_or_params is None:
        raise ValueError("Unable to infer n_links without parameters, theta, or state.")

    array = np.asarray(state_or_params, dtype=float).reshape(-1)
    if array.size < 4 or (array.size - 2) % 2 != 0:
        raise ValueError(f"Packed state has invalid size {array.size}.")
    return int((array.size - 2) // 2)


def get_state_size(n_links: int) -> int:
    """Return the first-order ODE state dimension for a pendulum chain."""
    return 2 + 2 * int(n_links)


def _get_profile_overrides(n_links: int, *, apply_overrides: bool = True) -> Dict[str, Any]:
    """Return link-count-specific defaults."""
    profiles: Dict[int, Dict[str, Any]] = {
        1: {
            "link_masses": np.array([0.25], dtype=float),
            "link_lengths": np.array([0.25], dtype=float),
            "joint_damping": np.array([0.035], dtype=float),
            "n_horizon": 50,
            "t_step": 0.02,
            "max_swingup_time_s": 7.0,
            "compensate_solve_time": True,
            "estimate_link_masses": True,
            "soft_state_bounds": True,
            "cart_position_margin": 0.05,
            "terminal_lqr_scale": 1.0,
            "force_limit": 80.0,
            "cart_position_limit": 1.5,
            "cart_velocity_limit": 6.0,
            "angular_velocity_limit": 24.0,
            # A short link with friction gets up in one whip or not at all.  A larger weight or a lower
            # rate limit makes waiting for a better moment the cheapest plan, forever.
            "w_energy_stage": 3.0,
            "include_energy_stage_residual": True,
            "w_upright_stage": 2.0,
            "w_angular_velocity_stage": 0.06,
            "w_cart_position_stage": 0.25,
            "w_cart_velocity_stage": 0.05,
            "w_energy_terminal": 6.0,
            "w_upright_terminal": 20.0,
            "w_angular_velocity_terminal": 1.0,
            "w_cart_position_terminal": 2.0,
            "w_cart_velocity_terminal": 0.5,
            "system_label": "Single Inverted Pendulum on a Cart",
            "gif_filename": "single_inverted_pendulum.gif",
            "initial_theta": np.array([np.pi - 0.09], dtype=float),
        },
        2: {
            "link_masses": BASE_LINK_MASSES[:2].copy(),
            "link_lengths": BASE_LINK_LENGTHS[:2].copy(),
            "joint_damping": np.array([0.03, 0.025], dtype=float),
            "n_horizon": 50,
            "t_step": 0.02,
            "max_swingup_time_s": 7.0,
            "compensate_solve_time": True,
            "estimate_link_masses": True,
            "soft_state_bounds": True,
            "cart_position_margin": 0.05,
            "terminal_lqr_scale": 1.0,
            "force_limit": 80.0,
            "cart_position_limit": 1.5,
            "cart_velocity_limit": 7.0,
            "angular_velocity_limit": 15.0,
            "w_energy_stage": 16.0,
            "include_energy_stage_residual": True,
            "w_upright_stage": 2.5,
            "w_angular_velocity_stage": 0.08,
            "w_cart_position_stage": 0.35,
            "w_cart_velocity_stage": 0.08,
            "w_energy_terminal": 8.0,
            "w_upright_terminal": 30.0,
            "w_angular_velocity_terminal": 1.5,
            "w_cart_position_terminal": 3.0,
            "w_cart_velocity_terminal": 0.7,
            "system_label": "Double Inverted Pendulum on a Cart",
            "gif_filename": "double_inverted_pendulum.gif",
            "initial_theta": np.array([np.pi - 0.10, np.pi + 0.07], dtype=float),
        },
        3: {
            "link_masses": BASE_LINK_MASSES[:3].copy(),
            "link_lengths": BASE_LINK_LENGTHS[:3].copy(),
            "joint_damping": np.array([0.03, 0.025, 0.02], dtype=float),
            "n_horizon": 50,
            "t_step": 0.02,
            "max_swingup_time_s": 7.0,
            "compensate_solve_time": True,
            "estimate_link_masses": True,
            "soft_state_bounds": True,
            "cart_position_margin": 0.05,
            "terminal_lqr_scale": 1.0,
            "force_limit": 80.0,
            "cart_position_limit": 1.5,
            "cart_velocity_limit": 8.0,
            "angular_velocity_limit": 20.0,
            "w_energy_stage": 20.0,
            "include_energy_stage_residual": True,
            "w_upright_stage": 3.0,
            "w_angular_velocity_stage": 0.1,
            "w_cart_position_stage": 0.5,
            "w_cart_velocity_stage": 0.1,
            "w_energy_terminal": 10.0,
            "w_upright_terminal": 40.0,
            "w_angular_velocity_terminal": 2.0,
            "w_cart_position_terminal": 5.0,
            "w_cart_velocity_terminal": 1.0,
            "system_label": "Triple Inverted Pendulum on a Cart",
            "gif_filename": "triple_inverted_pendulum.gif",
            "initial_theta": np.array([np.pi - 0.12, np.pi + 0.08, np.pi - 0.05], dtype=float),
        },
        4: {
            "link_masses": BASE_LINK_MASSES[:4].copy(),
            "link_lengths": BASE_LINK_LENGTHS[:4].copy(),
            "joint_damping": np.array([0.03, 0.025, 0.02, 0.018], dtype=float),
            "n_horizon": 50,
            "t_step": 0.02,
            "max_swingup_time_s": 7.0,
            "compensate_solve_time": True,
            "estimate_link_masses": True,
            "soft_state_bounds": True,
            "cart_position_margin": 0.05,
            "terminal_lqr_scale": 1.0,
            "force_limit": 80.0,
            "cart_position_limit": 1.5,
            "cart_velocity_limit": 9.0,
            "angular_velocity_limit": 24.0,
            "w_energy_stage": 24.0,
            "include_energy_stage_residual": True,
            "w_upright_stage": 3.5,
            "w_angular_velocity_stage": 0.12,
            "w_cart_position_stage": 0.55,
            "w_cart_velocity_stage": 0.12,
            "w_energy_terminal": 12.0,
            "w_upright_terminal": 46.0,
            "w_angular_velocity_terminal": 2.5,
            "w_cart_position_terminal": 5.5,
            "w_cart_velocity_terminal": 1.2,
            "system_label": "Quadruple Inverted Pendulum on a Cart",
            "gif_filename": "quadruple_inverted_pendulum.gif",
            "initial_theta": np.array([np.pi - 0.14, np.pi + 0.09, np.pi - 0.06, np.pi + 0.04], dtype=float),
        },
        5: {
            "link_masses": BASE_LINK_MASSES[:5].copy(),
            "link_lengths": BASE_LINK_LENGTHS[:5].copy(),
            "joint_damping": np.array([0.03, 0.025, 0.02, 0.018, 0.016], dtype=float),
            "n_horizon": 60,
            "t_step": 0.02,
            "max_swingup_time_s": 7.0,
            "compensate_solve_time": True,
            "estimate_link_masses": True,
            "soft_state_bounds": True,
            "cart_position_margin": 0.05,
            "terminal_lqr_scale": 0.5,
            "force_limit": 80.0,
            "cart_position_limit": 1.5,
            "cart_velocity_limit": 10.0,
            "angular_velocity_limit": 28.0,
            "w_energy_stage": 28.0,
            "include_energy_stage_residual": True,
            "w_upright_stage": 4.0,
            "w_angular_velocity_stage": 0.14,
            "w_cart_position_stage": 0.6,
            "w_cart_velocity_stage": 0.14,
            "w_energy_terminal": 14.0,
            "w_upright_terminal": 52.0,
            "w_angular_velocity_terminal": 3.0,
            "w_cart_position_terminal": 6.0,
            "w_cart_velocity_terminal": 1.4,
            "system_label": "Quintuple Inverted Pendulum on a Cart",
            "gif_filename": "quintuple_inverted_pendulum.gif",
            "initial_theta": np.array([np.pi - 0.16, np.pi + 0.10, np.pi - 0.07, np.pi + 0.05, np.pi - 0.03], dtype=float),
        },
        6: {
            "link_masses": BASE_LINK_MASSES[:6].copy(),
            "link_lengths": BASE_LINK_LENGTHS[:6].copy(),
            "joint_damping": np.array([0.03, 0.025, 0.02, 0.018, 0.016, 0.014], dtype=float),
            "n_horizon": 75,
            "t_step": 0.02,
            "max_swingup_time_s": 7.0,
            "compensate_solve_time": True,
            "estimate_link_masses": True,
            "soft_state_bounds": True,
            "cart_position_margin": 0.05,
            "terminal_lqr_scale": 0.01,
            "force_limit": 80.0,
            "cart_position_limit": 1.5,
            "cart_velocity_limit": 11.0,
            "angular_velocity_limit": 32.0,
            "w_energy_stage": 13.312779478450873,
            "include_energy_stage_residual": True,
            "w_upright_stage": 19.810851941031682,
            "w_angular_velocity_stage": 0.29851551684672756,
            "w_cart_position_stage": 0.08790559353959938,
            "w_cart_velocity_stage": 0.0061142704041868895,
            "w_energy_terminal": 19.165673357906314,
            "w_upright_terminal": 10.425708248468645,
            "w_angular_velocity_terminal": 0.13668245783358743,
            "w_cart_position_terminal": 37.08135588769836,
            "w_cart_velocity_terminal": 0.17151487584301542,
            "system_label": "Sextuple Inverted Pendulum on a Cart",
            "gif_filename": "sextuple_inverted_pendulum.gif",
            "initial_theta": np.array(
                [np.pi - 0.18, np.pi + 0.11, np.pi - 0.08, np.pi + 0.06, np.pi - 0.04, np.pi + 0.02],
                dtype=float,
            ),
        },
        7: {
            "link_masses": BASE_LINK_MASSES[:7].copy(),
            "link_lengths": BASE_LINK_LENGTHS[:7].copy(),
            "joint_damping": np.array([0.03, 0.025, 0.02, 0.018, 0.016, 0.014, 0.012], dtype=float),
            "n_horizon": 75,
            "t_step": 0.02,
            "max_swingup_time_s": 7.0,
            "compensate_solve_time": True,
            "estimate_link_masses": True,
            "soft_state_bounds": True,
            "cart_position_margin": 0.05,
            "terminal_lqr_scale": 0.0,
            "force_limit": 80.0,
            "cart_position_limit": 1.5,
            "cart_velocity_limit": 12.0,
            "angular_velocity_limit": 36.0,
            "w_energy_stage": 65.30747431865457,
            "include_energy_stage_residual": True,
            "w_upright_stage": 3.26724838019098,
            "w_angular_velocity_stage": 0.1723210996387604,
            "w_cart_position_stage": 0.12034332109420184,
            "w_cart_velocity_stage": 0.04108122808930516,
            "w_energy_terminal": 12.724414838724885,
            "w_upright_terminal": 54.56782468640639,
            "w_angular_velocity_terminal": 1.500414898269637,
            "w_cart_position_terminal": 16.42354215584641,
            "w_cart_velocity_terminal": 2.423846587395818,
            "system_label": "Septuple Inverted Pendulum on a Cart",
            "gif_filename": "septuple_inverted_pendulum.gif",
            "initial_theta": np.array(
                [np.pi - 0.20, np.pi + 0.12, np.pi - 0.09, np.pi + 0.07, np.pi - 0.05, np.pi + 0.03, np.pi - 0.02],
                dtype=float,
            ),
        },
        8: {
            "link_masses": BASE_LINK_MASSES[:8].copy(),
            "link_lengths": BASE_LINK_LENGTHS[:8].copy(),
            "joint_damping": np.array([0.03, 0.025, 0.02, 0.018, 0.016, 0.014, 0.012, 0.010], dtype=float),
            "n_horizon": 75,
            "t_step": 0.02,
            "max_swingup_time_s": 7.0,
            "compensate_solve_time": True,
            "estimate_link_masses": True,
            "soft_state_bounds": True,
            "cart_position_margin": 0.05,
            "terminal_lqr_scale": 0.0,
            "force_limit": 80.0,
            "cart_position_limit": 1.5,
            "cart_velocity_limit": 13.0,
            "angular_velocity_limit": 40.0,
            "w_energy_stage": 40.0,
            "include_energy_stage_residual": True,
            "w_upright_stage": 5.5,
            "w_angular_velocity_stage": 0.2,
            "w_cart_position_stage": 0.75,
            "w_cart_velocity_stage": 0.2,
            "w_energy_terminal": 20.0,
            "w_upright_terminal": 70.0,
            "w_angular_velocity_terminal": 4.2,
            "w_cart_position_terminal": 7.5,
            "w_cart_velocity_terminal": 2.0,
            "system_label": "Octuple Inverted Pendulum on a Cart",
            "gif_filename": "octuple_inverted_pendulum.gif",
            "initial_theta": np.array(
                [np.pi - 0.20, np.pi + 0.12, np.pi - 0.09, np.pi + 0.07, np.pi - 0.05, np.pi + 0.03, np.pi - 0.02, np.pi + 0.01],
                dtype=float,
            ),
        },
    }

    if n_links not in profiles:
        raise ValueError(f"Unsupported pendulum count: {n_links}. Only 1, 2, 3, 4, 5, 6, 7, or 8 are supported.")

    profile = dict(profiles[n_links])
    if apply_overrides and PROFILES_PATH.exists():
        try:
            loaded_profiles = json.loads(PROFILES_PATH.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise RuntimeError(f"Failed to read profile overrides from {PROFILES_PATH}: {exc}") from exc

        override = loaded_profiles.get(str(n_links))
        if isinstance(override, dict):
            for key in (
                "n_horizon",
                "t_step",
                "sim_method_num_stages",
                "sim_method_num_steps",
                "w_energy_stage",
                "include_energy_stage_residual",
                "w_upright_stage",
                "w_angular_velocity_stage",
                "w_cart_position_stage",
                "w_cart_velocity_stage",
                "w_energy_terminal",
                "w_upright_terminal",
                "w_angular_velocity_terminal",
                "w_cart_position_terminal",
                "w_cart_velocity_terminal",
                "input_regularization",
                "mass_matrix_regularization",
            ):
                if key in override:
                    profile[key] = override[key]

    return profile


def _compute_configuration_potential(theta: np.ndarray, params: Mapping[str, Any]) -> float:
    """Potential energy for a static angle configuration."""
    _, com_positions = _compute_numpy_kinematics(0.0, theta, params)
    gravity = float(_param_value(params, "g"))
    link_masses = np.asarray(_param_value(params, "link_masses"), dtype=float)
    return float(sum(mass * gravity * position[1] for mass, position in zip(link_masses, com_positions)))


def _default_integrator_settings(n_links: int) -> Tuple[int, int]:
    """Return link-count-specific acados IRK defaults."""
    return 4, 4


def _finalize_parameters(user_params: Dict[str, Any]) -> SimulationParams:
    """Normalize array-valued parameters and compute derived quantities."""
    raw = dict(user_params)
    n_links = int(raw["n_links"])
    sim_method_num_stages, sim_method_num_steps = _default_integrator_settings(n_links)

    link_masses = _as_float_array(raw["link_masses"], n_links, "link_masses")
    link_lengths = _as_float_array(raw["link_lengths"], n_links, "link_lengths")
    joint_damping = _as_float_array(raw["joint_damping"], n_links, "joint_damping")
    com_positions = (
        0.5 * link_lengths
        if raw.get("com_positions") is None
        else _as_float_array(raw["com_positions"], n_links, "com_positions")
    )
    link_inertias = (
        link_masses * link_lengths ** 2 / 12.0
        if raw.get("link_inertias") is None
        else _as_float_array(raw["link_inertias"], n_links, "link_inertias")
    )
    initial_theta = _as_float_array(raw["initial_theta"], n_links, "initial_theta")

    base_config = SimulationConfig(
        n_links=n_links,
        system_label=str(raw["system_label"]),
        gif_filename=str(raw["gif_filename"]),
        m_cart=float(raw["m_cart"]),
        cart_damping=float(raw["cart_damping"]),
        cart_position_limit=float(raw["cart_position_limit"]),
        cart_velocity_limit=float(raw["cart_velocity_limit"]),
        cart_width=float(raw["cart_width"]),
        cart_height=float(raw["cart_height"]),
        wheel_radius=float(raw["wheel_radius"]),
        track_padding=float(raw["track_padding"]),
        link_masses=link_masses,
        link_lengths=link_lengths,
        joint_damping=joint_damping,
        com_positions=com_positions,
        link_inertias=link_inertias,
        g=float(raw["g"]),
        input_regularization=float(raw["input_regularization"]),
        w_energy_stage=float(raw["w_energy_stage"]),
        include_energy_stage_residual=bool(raw.get("include_energy_stage_residual", True)),
        w_upright_stage=float(raw["w_upright_stage"]),
        w_angular_velocity_stage=float(raw["w_angular_velocity_stage"]),
        w_cart_position_stage=float(raw["w_cart_position_stage"]),
        w_cart_velocity_stage=float(raw["w_cart_velocity_stage"]),
        w_energy_terminal=float(raw["w_energy_terminal"]),
        w_upright_terminal=float(raw["w_upright_terminal"]),
        w_angular_velocity_terminal=float(raw["w_angular_velocity_terminal"]),
        w_cart_position_terminal=float(raw["w_cart_position_terminal"]),
        w_cart_velocity_terminal=float(raw["w_cart_velocity_terminal"]),
        terminal_lqr_scale=float(raw.get("terminal_lqr_scale", 0.0)),
        soft_state_bounds=bool(raw.get("soft_state_bounds", False)),
        cart_position_margin=float(raw.get("cart_position_margin", 0.0)),
        compensate_solve_time=bool(raw.get("compensate_solve_time", False)),
        estimate_link_masses=bool(raw.get("estimate_link_masses", False)),
        solver_backend=str(raw.get("solver_backend") or os.environ.get("PENDULUM_SOLVER", DEFAULT_SOLVER_BACKEND)),
        force_limit=float(raw["force_limit"]),
        angular_velocity_limit=float(raw["angular_velocity_limit"]),
        mass_matrix_regularization=float(raw["mass_matrix_regularization"]),
        upright_potential_energy=0.0,
        hanging_potential_energy=0.0,
        energy_scale=1.0,
        initial_theta=initial_theta,
        n_horizon=int(raw["n_horizon"]),
        t_step=float(raw["t_step"]),
        max_swingup_time_s=float(raw["max_swingup_time_s"]),
        balance_hold_time_s=float(raw["balance_hold_time_s"]),
        simulation_steps=int(round(
            (float(raw["max_swingup_time_s"]) + float(raw["balance_hold_time_s"]))
            / float(raw["t_step"])
        )),
        state_size=get_state_size(n_links),
        sim_method_num_stages=int(raw.get("sim_method_num_stages", sim_method_num_stages)),
        sim_method_num_steps=int(raw.get("sim_method_num_steps", sim_method_num_steps)),
        code_export_directory=f"c_generated_code/pendulum_{n_links}link_ocp",
        acados_source_dir=str(LOCAL_ACADOS_ROOT),
        acados_lib_path=str(LOCAL_ACADOS_LIB),
        acados_include_path=str(LOCAL_ACADOS_ROOT / "include"),
    )

    upright_theta = np.zeros(n_links, dtype=float)
    hanging_theta = np.pi * np.ones(n_links, dtype=float)
    upright_potential_energy = _compute_configuration_potential(upright_theta, base_config)
    hanging_potential_energy = _compute_configuration_potential(hanging_theta, base_config)
    energy_scale = max(abs(upright_potential_energy - hanging_potential_energy), 1.0)

    return base_config.with_overrides(
        upright_potential_energy=upright_potential_energy,
        hanging_potential_energy=hanging_potential_energy,
        energy_scale=energy_scale,
    )


def get_default_parameters(n_links: int = 3) -> SimulationParams:
    """Return a shared configuration object for the selected pendulum configuration."""
    n_links = int(n_links)
    common_params: Dict[str, Any] = {
        "n_links": n_links,
        "m_cart": 1.0,
        "com_positions": None,
        "link_inertias": None,
        "g": 9.81,
        "cart_damping": 0.15,
        "mass_matrix_regularization": 1.0e-9,  # symbolic LU stabilizer only — NOT a singularity guard;
                                                  # for real near-singularity protection use >= 1e-6

        "t_step": 0.05,
        "max_swingup_time_s": 7.0,
        "balance_hold_time_s": 10.0,
        "input_regularization": 5.0e-3,
        "include_energy_stage_residual": True,
        "cart_width": 0.24,
        "cart_height": 0.12,
        "wheel_radius": 0.03,
        "track_padding": 0.25,
    }
    common_params.update(_get_profile_overrides(n_links))
    return _finalize_parameters(common_params)


def pack_state(pos: float, theta: np.ndarray, dpos: float, dtheta: np.ndarray) -> np.ndarray:
    """Pack state components into the column-vector convention."""
    n_links = _infer_n_links(theta=theta)
    theta_array = _as_float_array(theta, n_links, "theta")
    dtheta_array = _as_float_array(dtheta, n_links, "dtheta")
    return np.concatenate(([float(pos)], theta_array, [float(dpos)], dtheta_array)).reshape(get_state_size(n_links), 1)


def unpack_state(
    state: np.ndarray,
    params: Optional[Mapping[str, Any]] = None,
    n_links: Optional[int] = None,
) -> Tuple[float, np.ndarray, float, np.ndarray]:
    """Unpack the model state into scalar and vector components."""
    array = np.asarray(state, dtype=float).reshape(-1)
    inferred_n_links = int(n_links) if n_links is not None else _infer_n_links(params if params is not None else array)
    expected_size = get_state_size(inferred_n_links)
    if array.size != expected_size:
        raise ValueError(f"state must have {expected_size} entries, got {array.size}.")

    pos = float(array[0])
    theta = array[1 : 1 + inferred_n_links].copy()
    dpos = float(array[1 + inferred_n_links])
    dtheta = array[2 + inferred_n_links :].copy()
    return pos, theta, dpos, dtheta


def _compute_numpy_kinematics(
    pos: float,
    theta: np.ndarray,
    params: Mapping[str, Any],
) -> Tuple[np.ndarray, np.ndarray]:
    """Return joint end-points and link center-of-mass positions in Cartesian coordinates."""
    n_links = int(_param_value(params, "n_links"))
    theta_array = _as_float_array(theta, n_links, "theta")
    com_positions = np.asarray(_param_value(params, "com_positions"), dtype=float)
    link_lengths = np.asarray(_param_value(params, "link_lengths"), dtype=float)

    joint_positions = np.zeros((n_links + 1, 2), dtype=float)
    com_cartesian = np.zeros((n_links, 2), dtype=float)
    joint_positions[0] = np.array([float(pos), 0.0], dtype=float)

    current_joint = joint_positions[0].copy()
    for idx in range(n_links):
        direction = np.array([np.sin(theta_array[idx]), np.cos(theta_array[idx])], dtype=float)
        com_cartesian[idx] = current_joint + com_positions[idx] * direction
        current_joint = current_joint + link_lengths[idx] * direction
        joint_positions[idx + 1] = current_joint

    return joint_positions, com_cartesian


def compute_link_points(pos: float, theta: np.ndarray, params: Mapping[str, Any]) -> np.ndarray:
    """Public helper for animation: pivot point plus all link end-points."""
    joint_positions, _ = _compute_numpy_kinematics(pos, theta, params)
    return joint_positions


def evaluate_auxiliaries(
    state: np.ndarray,
    force: float,
    params: Mapping[str, Any],
) -> Dict[str, float]:
    """Evaluate energy and cost-related diagnostics with NumPy."""
    n_links = int(_param_value(params, "n_links"))
    m_cart = float(_param_value(params, "m_cart"))
    link_lengths = np.asarray(_param_value(params, "link_lengths"), dtype=float)
    com_positions = np.asarray(_param_value(params, "com_positions"), dtype=float)
    link_masses = np.asarray(_param_value(params, "link_masses"), dtype=float)
    link_inertias = np.asarray(_param_value(params, "link_inertias"), dtype=float)
    gravity = float(_param_value(params, "g"))
    upright_potential_energy = float(_param_value(params, "upright_potential_energy"))
    pos, theta, dpos, dtheta = unpack_state(state, params=params)

    kinetic_energy = 0.5 * m_cart * dpos ** 2
    potential_energy = 0.0

    for idx in range(n_links):
        dx = dpos
        dy = 0.0
        for parent_idx in range(idx):
            dx += link_lengths[parent_idx] * np.cos(theta[parent_idx]) * dtheta[parent_idx]
            dy -= link_lengths[parent_idx] * np.sin(theta[parent_idx]) * dtheta[parent_idx]

        dx += com_positions[idx] * np.cos(theta[idx]) * dtheta[idx]
        dy -= com_positions[idx] * np.sin(theta[idx]) * dtheta[idx]

        kinetic_energy += 0.5 * link_masses[idx] * (dx ** 2 + dy ** 2)
        kinetic_energy += 0.5 * link_inertias[idx] * dtheta[idx] ** 2

    _, com_cartesian = _compute_numpy_kinematics(pos, theta, params)
    for idx in range(n_links):
        potential_energy += link_masses[idx] * gravity * com_cartesian[idx, 1]

    total_energy = kinetic_energy + potential_energy
    energy_error = total_energy - upright_potential_energy

    return {
        "kinetic_energy": float(kinetic_energy),
        "potential_energy": float(potential_energy),
        "total_energy": float(total_energy),
        "energy_error": float(energy_error),
        "upright_angle_cost": float(np.sum(1.0 - np.cos(theta))),
        "angular_velocity_cost": float(np.dot(dtheta, dtheta)),
        "cart_position_cost": float(pos ** 2),
        "cart_velocity_cost": float(dpos ** 2),
        "force": float(force),
    }


def _build_recursive_multibody_terms(
    pos: ca.SX,
    theta: ca.SX,
    dpos: ca.SX,
    dtheta: ca.SX,
    params: SimulationParams,
    mass_scale: ca.SX,
) -> Dict[str, Any]:
    """Assemble dynamics terms from link Jacobians instead of differentiating the Lagrangian.

    The previous formulation built ``M(q)`` and the nonlinear bias by taking
    Jacobians of the scalar Lagrangian.  That scales poorly because CasADi has
    to symbolically expand large second-order derivatives of already-dense
    expressions.  This path exploits the repo's absolute-angle coordinates:

    - ``M(q)`` is the sum of translational Jacobian products plus diagonal link
      inertias.
    - the velocity-dependent bias is ``sum_i m_i J_i(q)^T * (Jdot_i(q, dq) dq)``
    - gravity remains ``gradient(V, q)``, which is cheap compared with the old
      full Lagrangian differentiation.

    ``mass_scale`` multiplies each link's nominal mass and inertia.
    """
    n_links = params.n_links
    nq = n_links + 1
    q = ca.vertcat(pos, theta)
    dq = ca.vertcat(dpos, dtheta)

    sin_theta = [ca.sin(theta[idx]) for idx in range(n_links)]
    cos_theta = [ca.cos(theta[idx]) for idx in range(n_links)]

    kinetic_energy = 0.5 * params.m_cart * dpos ** 2
    potential_energy = 0.0
    mass_matrix = ca.SX.eye(nq) * 0.0
    mass_matrix[0, 0] = params.m_cart
    velocity_bias = ca.SX.zeros(nq, 1)

    current_joint = ca.vertcat(pos, 0.0)
    for idx in range(n_links):
        link_mass = float(params.link_masses[idx]) * mass_scale[idx]
        link_length = float(params.link_lengths[idx])
        com_offset = float(params.com_positions[idx])
        link_inertia = float(params.link_inertias[idx]) * mass_scale[idx]

        direction = ca.vertcat(sin_theta[idx], cos_theta[idx])
        com_position = current_joint + com_offset * direction
        current_joint = current_joint + link_length * direction

        jacobian_linear = ca.SX.zeros(2, nq)
        jacobian_linear[:, 0] = ca.vertcat(1.0, 0.0)
        bias_acceleration = ca.SX.zeros(2, 1)

        for parent_idx in range(idx):
            jacobian_linear[:, 1 + parent_idx] = ca.vertcat(
                float(params.link_lengths[parent_idx]) * cos_theta[parent_idx],
                -float(params.link_lengths[parent_idx]) * sin_theta[parent_idx],
            )
            bias_acceleration += ca.vertcat(
                -float(params.link_lengths[parent_idx]) * sin_theta[parent_idx] * dtheta[parent_idx] ** 2,
                -float(params.link_lengths[parent_idx]) * cos_theta[parent_idx] * dtheta[parent_idx] ** 2,
            )

        jacobian_linear[:, 1 + idx] = ca.vertcat(
            com_offset * cos_theta[idx],
            -com_offset * sin_theta[idx],
        )
        bias_acceleration += ca.vertcat(
            -com_offset * sin_theta[idx] * dtheta[idx] ** 2,
            -com_offset * cos_theta[idx] * dtheta[idx] ** 2,
        )

        linear_velocity = jacobian_linear @ dq
        kinetic_energy += 0.5 * link_mass * ca.dot(linear_velocity, linear_velocity)
        kinetic_energy += 0.5 * link_inertia * dtheta[idx] ** 2
        potential_energy += link_mass * params.g * com_position[1]

        mass_matrix += link_mass * (jacobian_linear.T @ jacobian_linear)
        mass_matrix[1 + idx, 1 + idx] += link_inertia
        velocity_bias += link_mass * (jacobian_linear.T @ bias_acceleration)

    gravity_forces = ca.gradient(potential_energy, q)
    return {
        "q": q,
        "dq": dq,
        "kinetic_energy": kinetic_energy,
        "potential_energy": potential_energy,
        "mass_matrix": mass_matrix,
        "bias_forces": velocity_bias + gravity_forces,
    }


def compute_upright_lqr_cost(
    params: SimulationParams,
    f_expl: ca.Function,
    mass_scales: Optional[np.ndarray] = None,
) -> np.ndarray:
    """Return the infinite-horizon LQR cost-to-go matrices for the upright equilibrium.

    The linearized plant is discretized at the control interval with a zero-order
    hold, and the stage weights are the ones the MPC itself uses, so the matrix is
    the exact tail cost of the (locally linear, unconstrained) MPC problem.

    ``f_expl`` maps (x, u, mass scale) to the state derivative.  One matrix is
    returned per row of ``mass_scales``, or a single matrix for the nominal masses.
    """
    from scipy.linalg import expm, solve_discrete_are

    nx = get_state_size(params.n_links)
    x = ca.SX.sym("x", nx)
    u = ca.SX.sym("u", 1)
    scale = ca.SX.sym("scale", params.n_links)
    dynamics = f_expl(x, u, scale)
    jacobians = ca.Function("upright_jac", [x, u, scale], [ca.jacobian(dynamics, x), ca.jacobian(dynamics, u)])

    dt = float(params.t_step)
    # sin^2(theta / 2) ~ theta^2 / 4, so the upright residual contributes w / 2.
    n_links = params.n_links
    stage_weights = np.concatenate((
        [params.w_cart_position_stage],
        np.full(n_links, 0.5 * params.w_upright_stage),
        [params.w_cart_velocity_stage],
        np.full(n_links, params.w_angular_velocity_stage),
    ))

    def cost_to_go(masses: np.ndarray) -> np.ndarray:
        a_matrix, b_matrix = (np.asarray(value, dtype=float) for value in jacobians(np.zeros(nx), 0.0, masses))
        augmented = np.block([[a_matrix, b_matrix], [np.zeros((1, nx + 1))]])
        discrete = expm(augmented * dt)
        solution = solve_discrete_are(
            discrete[:nx, :nx], discrete[:nx, nx:],
            np.diag(stage_weights) * dt, np.eye(1) * params.input_regularization * dt,
        )
        return np.asarray(0.5 * (solution + solution.T), dtype=float)

    if mass_scales is None:
        return cost_to_go(np.ones(n_links))
    return np.asarray([cost_to_go(row) for row in np.atleast_2d(mass_scales)])


def upright_lqr_factors(params: SimulationParams, f_expl: ca.Function) -> Tuple[np.ndarray, np.ndarray]:
    """Return the Cholesky factor R (cost-to-go = R'R) for nominal masses and its slope by each mass scale."""
    n_links = params.n_links
    step = 1.0e-3
    offsets = step * np.vstack((np.zeros((1, n_links)), np.eye(n_links), -np.eye(n_links)))
    factors = np.linalg.cholesky(compute_upright_lqr_cost(params, f_expl, 1.0 + offsets)).transpose(0, 2, 1)
    return factors[0], (factors[1 : 1 + n_links] - factors[1 + n_links :]) / (2.0 * step)


def _upright_lqr_square_root(params: SimulationParams, f_expl: ca.Function, mass_scale: ca.SX) -> ca.SX:
    """Return R(mass_scale) with R'R close to the LQR cost-to-go for those masses.

    The cost-to-go of a long chain changes many times over within a few percent of
    mass error, so it has to follow the mass estimate.  Solving the Riccati equation
    online is avoided by expanding its Cholesky factor to first order.
    """
    factor, slopes = upright_lqr_factors(params, f_expl)
    square_root = ca.SX(ca.DM(factor))
    for idx, slope in enumerate(slopes):
        square_root += (mass_scale[idx] - 1.0) * ca.DM(slope)
    return square_root


def build_symbolic_model(params: Optional[Mapping[str, Any]] = None) -> Dict[str, Any]:
    """Build the shared CasADi symbolic dynamics and cost expressions.

    With ``estimate_link_masses`` the returned ``p`` holds one mass scale per link,
    which the dynamics and costs follow.  Otherwise the masses are fixed at their
    nominal values and ``p`` is empty.
    """
    requested_n_links = int(_param_value(params, "n_links", 3)) if params is not None else 3
    combined_params: Dict[str, Any] = get_default_parameters(requested_n_links).to_dict()
    if params is not None:
        combined_params.update(params)
    params = _finalize_parameters(combined_params)

    n_links = params.n_links

    pos = ca.SX.sym("pos")
    theta = ca.SX.sym("theta", n_links, 1)
    dpos = ca.SX.sym("dpos")
    dtheta = ca.SX.sym("dtheta", n_links, 1)
    x = ca.vertcat(pos, theta, dpos, dtheta)
    xdot = ca.SX.sym("xdot", get_state_size(n_links), 1)
    force = ca.SX.sym("force", 1, 1)
    u = ca.vertcat(force)
    scale_symbol = ca.SX.sym("mass_scale", n_links)
    mass_scale = scale_symbol if params.estimate_link_masses else ca.SX.ones(n_links)
    dynamics = _build_recursive_multibody_terms(pos, theta, dpos, dtheta, params, mass_scale)
    kinetic_energy = dynamics["kinetic_energy"]
    potential_energy = dynamics["potential_energy"]
    mass_matrix = dynamics["mass_matrix"]
    bias_forces = dynamics["bias_forces"]

    damping_forces = ca.diag(ca.DM(params.joint_damping)) @ dtheta
    generalized_forces = ca.vertcat(force - params.cart_damping * dpos, -damping_forces)

    # ── Regularization note (N3) ─────────────────────────────────────────
    # 1e-9 is an intentionally negligible symbolic stabilizer for CasADi's LU
    # factorization of the mass matrix.  For a 7-link pendulum, link inertias
    # are O(1e-4)–O(1e-2), so 1e-9 is effectively zero and will NOT protect
    # against physical near-singular configurations.  If true singularity
    # protection is needed, increase to >= 1e-6.
    regularized_mass = mass_matrix + params.mass_matrix_regularization * ca.SX.eye(n_links + 1)
    net_forces = generalized_forces - bias_forces
    ddq = ca.solve(regularized_mass, net_forces)

    total_energy = kinetic_energy + potential_energy
    upright_potential_energy = ca.substitute(potential_energy, theta, ca.SX.zeros(n_links))
    energy_error = total_energy - upright_potential_energy
    upright_angle_cost = ca.sum1(1.0 - ca.cos(theta))
    angular_velocity_cost = ca.dot(dtheta, dtheta)
    cart_position_cost = pos ** 2
    cart_velocity_cost = dpos ** 2

    # ── Cost expressions ────────────────────────────────────────────────
    # Two cost forms are constructed here for reference; only the NLS residuals
    # are consumed by acados (cost_type = NONLINEAR_LS in template_mpc.py).
    #
    # Scalar external cost (NOT used by acados):
    #   stage_cost    uses  (1 - cos θ)   for the upright angle term
    #   terminal_cost uses  (1 - cos θ)   for the upright angle term
    #
    # NLS residuals (ACTIVE path, Gauss-Newton Hessian approximation):
    #   stage_residual    uses  sin(θ/2)  for the upright angle term
    #   terminal_residual uses  sin(θ/2)  for the upright angle term
    #
    # The two objective forms are qualitatively equivalent but NOT numerically
    # identical.  The identity sin²(θ/2) = (1 - cos θ)/2 means the NLS angle
    # cost is half the scalar cost when θ is small, and they converge as θ→π.
    # Both drive θ toward 0 (upright), so the difference affects only the
    # magnitude and curvature of the objective landscape near the extremes.
    stage_cost = (
        params.w_energy_stage * (energy_error / params.energy_scale) ** 2
        + params.w_upright_stage * upright_angle_cost
        + params.w_angular_velocity_stage * angular_velocity_cost
        + params.w_cart_position_stage * cart_position_cost
        + params.w_cart_velocity_stage * cart_velocity_cost
        + params.input_regularization * force ** 2
    )

    terminal_cost = (
        params.w_energy_terminal * (energy_error / params.energy_scale) ** 2
        + params.w_upright_terminal * upright_angle_cost
        + params.w_angular_velocity_terminal * angular_velocity_cost
        + params.w_cart_position_terminal * cart_position_cost
        + params.w_cart_velocity_terminal * cart_velocity_cost
    )

    # Nonlinear least-squares residuals keep the same qualitative objective while
    # enabling acados to exploit a Gauss-Newton Hessian approximation.
    angle_stage_residual = ca.sqrt(2.0 * params.w_upright_stage) * ca.sin(theta / 2.0)
    angle_terminal_residual = ca.sqrt(2.0 * params.w_upright_terminal) * ca.sin(theta / 2.0)
    stage_residual_terms = []
    if params.include_energy_stage_residual:
        stage_residual_terms.append(ca.sqrt(params.w_energy_stage) * energy_error / params.energy_scale)
    stage_residual_terms.extend([
        angle_stage_residual,
        ca.sqrt(params.w_angular_velocity_stage) * dtheta,
        ca.sqrt(params.w_cart_position_stage) * pos,
        ca.sqrt(params.w_cart_velocity_stage) * dpos,
        ca.sqrt(params.input_regularization) * force,
    ])
    stage_residual = ca.vertcat(*stage_residual_terms)
    terminal_residual = ca.vertcat(
        ca.sqrt(params.w_energy_terminal) * energy_error / params.energy_scale,
        angle_terminal_residual,
        ca.sqrt(params.w_angular_velocity_terminal) * dtheta,
        ca.sqrt(params.w_cart_position_terminal) * pos,
        ca.sqrt(params.w_cart_velocity_terminal) * dpos,
    )

    f_expl = ca.vertcat(dpos, dtheta, ddq[0], ddq[1:])
    f_impl = xdot - f_expl

    if params.terminal_lqr_scale > 0.0:
        dynamics_function = ca.Function("f_expl", [x, u, scale_symbol], [f_expl])
        square_root = _upright_lqr_square_root(params, dynamics_function, mass_scale)
        # sin(theta) keeps the sign of the error correct for links that settle at
        # any multiple of 2*pi, which sin(theta / 2) does not.
        upright_error = ca.vertcat(pos, ca.sin(theta), dpos, dtheta)
        terminal_residual = ca.vertcat(
            terminal_residual,
            np.sqrt(params.terminal_lqr_scale) * square_root @ upright_error,
        )

    return {
        "params": params,
        "x": x,
        "u": u,
        "p": scale_symbol if params.estimate_link_masses else ca.SX.zeros(0),
        "xdot": xdot,
        "f_expl": f_expl,
        "f_impl": f_impl,
        "mass_matrix": mass_matrix,
        "bias_forces": bias_forces,
        "regularized_mass": regularized_mass,
        "net_forces": net_forces,
        "stage_residual": stage_residual,
        "terminal_residual": terminal_residual,
        "stage_cost": stage_cost,
        "terminal_cost": terminal_cost,
        "energy_error": energy_error,
        "upright_angle_cost": upright_angle_cost,
        "angular_velocity_cost": angular_velocity_cost,
        "cart_position_cost": cart_position_cost,
        "cart_velocity_cost": cart_velocity_cost,
        "kinetic_energy": kinetic_energy,
        "potential_energy": potential_energy,
        "total_energy": total_energy,
    }


def build_dynamics_function(symbolic: Mapping[str, Any]) -> ca.Function:
    """Return (x, u, p) -> state derivative with a hand-derived Jacobian.

    CasADi would differentiate through the elimination that solves M(q) a = r, once
    per sensitivity direction.  Differentiating the equation itself instead gives
    M da = dr - dM a, which reuses one factorization for every direction.  For 5
    links this needs about a sixth of the operations, and the solver spends much of
    its time here.
    """
    x, u, p = symbolic["x"], symbolic["u"], symbolic["p"]
    mass, forces = symbolic["regularized_mass"], symbolic["net_forces"]
    n_coordinates = mass.shape[0]
    diagonal, upper, permutation = ca.ldl(mass)
    acceleration = ca.ldl_solve(forces, diagonal, upper, permutation)
    held = ca.SX.sym("acceleration", n_coordinates)
    velocity = x[n_coordinates:]

    def derivative_blocks(variable: ca.SX) -> ca.SX:
        forcing = ca.substitute(ca.jacobian(forces - mass @ held, variable), held, acceleration)
        return ca.vertcat(
            ca.jacobian(velocity, variable), ca.ldl_solve(ca.densify(forcing), diagonal, upper, permutation),
        )

    nx, np_ = x.numel(), p.numel()
    unused_output = ca.SX.sym("out_xdot", nx)
    # acados never differentiates by the parameters, so that block is left empty.
    jacobian = ca.Function(
        "jac_dynamics", [x, u, p, unused_output],
        [derivative_blocks(x), derivative_blocks(u), ca.SX(nx, np_)],
        ["x", "u", "p", "out_xdot"], ["jac_xdot_x", "jac_xdot_u", "jac_xdot_p"], {"cse": True},
    )
    return ca.Function(
        "dynamics", [x, u, p], [ca.vertcat(velocity, acceleration)], ["x", "u", "p"], ["xdot"],
        {"custom_jacobian": jacobian, "jac_penalty": 0, "enable_forward": False, "enable_reverse": False,
         "never_inline": True, "cse": True},
    )


_SYMBOLIC_MODEL_CACHE: Dict[Tuple[Any, ...], Dict[str, Any]] = {}


def _symbolic_model_cache_key(params: SimulationParams) -> Tuple[Any, ...]:
    """Return a cache key that tracks all parameters embedded into the symbolic model."""
    return (
        int(params.n_links),
        float(params.m_cart),
        float(params.cart_damping),
        tuple(np.asarray(params.link_masses, dtype=float).tolist()),
        tuple(np.asarray(params.link_lengths, dtype=float).tolist()),
        tuple(np.asarray(params.joint_damping, dtype=float).tolist()),
        tuple(np.asarray(params.com_positions, dtype=float).tolist()),
        tuple(np.asarray(params.link_inertias, dtype=float).tolist()),
        float(params.g),
        float(params.input_regularization),
        float(params.w_energy_stage),
        bool(params.include_energy_stage_residual),
        float(params.w_upright_stage),
        float(params.w_angular_velocity_stage),
        float(params.w_cart_position_stage),
        float(params.w_cart_velocity_stage),
        float(params.w_energy_terminal),
        float(params.w_upright_terminal),
        float(params.w_angular_velocity_terminal),
        float(params.w_cart_position_terminal),
        float(params.w_cart_velocity_terminal),
        float(params.terminal_lqr_scale),
        float(params.t_step) if params.terminal_lqr_scale > 0.0 else 0.0,
        float(params.mass_matrix_regularization),
        float(params.upright_potential_energy),
        float(params.energy_scale),
        bool(params.estimate_link_masses),
    )


def template_model(params: Optional[Mapping[str, Any]] = None) -> AcadosModel:
    """Build an acados-compatible continuous-time model."""
    if AcadosModel is None:
        raise ImportError("acados_template is not installed. Install acados and acados_template first.")

    symbolic = build_symbolic_model(params)
    cache_key = _symbolic_model_cache_key(symbolic["params"])
    if cache_key not in _SYMBOLIC_MODEL_CACHE:
        _SYMBOLIC_MODEL_CACHE[cache_key] = symbolic
    symbolic = _SYMBOLIC_MODEL_CACHE[cache_key]

    model = AcadosModel()
    model.name = f"cart_pendulum_{symbolic['params'].n_links}link"
    # Matrix symbols keep the dynamics as one function call, so that its own Jacobian
    # is used when acados generates the sensitivity code.
    x, u, xdot = (ca.MX.sym(name, symbolic[name].numel()) for name in ("x", "u", "xdot"))
    p = ca.MX.sym("p", symbolic["p"].numel())
    f_expl = build_dynamics_function(symbolic)(x, u, p)
    stage_residual = ca.Function("stage_residual", [symbolic[k] for k in ("x", "u", "p")], [symbolic["stage_residual"]])
    terminal_residual = ca.Function("terminal_residual", [symbolic["x"], symbolic["p"]], [symbolic["terminal_residual"]])
    model.x, model.u, model.xdot = x, u, xdot
    if p.numel() > 0:
        model.p = p
    model.f_expl_expr = f_expl
    model.f_impl_expr = xdot - f_expl
    model.cost_y_expr = stage_residual(x, u, p)
    model.cost_y_expr_e = terminal_residual(x, p)
    # Note: model.cost_expr_ext_cost / cost_expr_ext_cost_e are intentionally
    # NOT set — no profile uses EXTERNAL cost and the branch has been removed
    # from template_mpc.py.  The scalar stage_cost / terminal_cost in the
    # symbolic dict are available for diagnostics only.
    return model
