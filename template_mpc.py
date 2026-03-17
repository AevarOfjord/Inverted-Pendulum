from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict, List

import numpy as np

RUNTIME_SETTABLE_SOLVER_OPTIONS: List[str] = [

    "tol_stat",
    "tol_eq",
    "tol_ineq",
    "tol_comp",
    "nlp_solver_max_iter",
    "levenberg_marquardt",
]

from constants import (
    CONVERGENCE_ANGLE_THRESHOLD_RAD,
    CONVERGENCE_CART_POSITION_THRESHOLD_M,
    CONVERGENCE_RATE_THRESHOLD_RAD_S,
)
from template_model import get_state_size, template_model

try:
    from acados_template import AcadosOcp, AcadosOcpSolver
except ImportError:  # pragma: no cover - handled at runtime when acados is not installed.
    AcadosOcp = None
    AcadosOcpSolver = None


class AcadosSolverWrapper:
    """Type-safe wrapper around AcadosOcpSolver to track state without monkey-patching."""

    def __init__(
        self,
        solver: Any,
        reset_state_guess_each_step: bool,
        reset_full_guess_on_failure: bool,
        suppress_solver_output: bool,
        horizon_steps: int,
    ) -> None:
        self._solver = solver
        self.reset_state_guess_each_step = reset_state_guess_each_step
        self.reset_full_guess_on_failure = reset_full_guess_on_failure
        self.suppress_solver_output = suppress_solver_output
        self.N = horizon_steps
        
        self.initialized_guess: bool = False
        self.last_successful_u: np.ndarray | None = None

    def set(self, stage: int, field: str, value: Any) -> None:
        self._solver.set(stage, field, value)

    def get(self, stage: int, field: str) -> Any:
        return self._solver.get(stage, field)

    def solve(self) -> int:
        return self._solver.solve()

    def reset(self, reset_qp_solver_mem: int = 1) -> None:
        self._solver.reset(reset_qp_solver_mem=reset_qp_solver_mem)
        self.initialized_guess = False
        self.last_successful_u = None

    def options_set(self, field: str, value: Any) -> None:
        self._solver.options_set(field, value)


def _shared_lib_suffix() -> str:
    if sys.platform == "darwin":
        return ".dylib"
    if sys.platform.startswith("win"):
        return ".dll"
    return ".so"


def _solver_profile(n_links: int) -> Dict[str, Any]:
    """Select a speed/robustness tradeoff based on system size."""
    if n_links <= 3:
        return {
            "qp_solver": "PARTIAL_CONDENSING_HPIPM",
            "cost_type": "NONLINEAR_LS",
            "hessian_approx": "GAUSS_NEWTON",
            "nlp_solver_type": "SQP_RTI",
            "nlp_solver_max_iter": 1,
            "globalization": "FIXED_STEP",
            "globalization_line_search_use_sufficient_descent": 0,
            "regularize_method": "CONVEXIFY",
            "levenberg_marquardt": 1.0e-3,
            "qp_solver_iter_max": 200,
            "qp_solver_cond_N": 10,
            "tol": 1.0e-4,
            "tol_stat": 1.0e-4,
            "tol_eq": 1.0e-4,
            "tol_ineq": 1.0e-4,
            "tol_comp": 1.0e-4,
        }

    # Four to seven links need a more conservative configuration than the
    # smaller systems to avoid HPIPM MINSTEP failures during the most nonlinear
    # part of swing-up, but they are still tractable with a moderate SQP setup.
    # NLP iterations and tolerance scale with link count: higher link counts
    # have more nonlinear dynamics and benefit from extra iterations, while
    # relaxed tolerance lets the solver converge in fewer steps.
    if 4 <= n_links <= 7:
        scaled_max_iter = {4: 4, 5: 6, 6: 8, 7: 8}[n_links]
        scaled_tol = {4: 1.0e-4, 5: 5.0e-4, 6: 1.0e-3, 7: 1.0e-3}[n_links]
        scaled_qp_iter = {4: 400, 5: 500, 6: 600, 7: 600}[n_links]
        return {
            "qp_solver": "PARTIAL_CONDENSING_HPIPM",
            "cost_type": "NONLINEAR_LS",
            "hessian_approx": "GAUSS_NEWTON",
            "nlp_solver_type": "SQP",
            "nlp_solver_max_iter": scaled_max_iter,
            "globalization": "MERIT_BACKTRACKING",
            "globalization_line_search_use_sufficient_descent": 1,
            "regularize_method": "CONVEXIFY",
            "levenberg_marquardt": 1.0e-2,
            "qp_solver_iter_max": scaled_qp_iter,
            "qp_solver_cond_N": 8,
            "tol": scaled_tol,
            "tol_stat": scaled_tol,
            "tol_eq": scaled_tol,
            "tol_ineq": scaled_tol,
            "tol_comp": scaled_tol,
            "reset_state_guess_each_step": False,
            "reset_full_guess_on_failure": True,
        }

    raise ValueError(f"Unsupported pendulum count for solver profile: {n_links}. Only 1-7 are supported.")


def _solver_signature(params: Dict[str, Any]) -> Dict[str, Any]:
    n_links = int(params["n_links"])
    profile = _solver_profile(n_links)
    return {
        "cache_version": 12,
        "n_links": n_links,
        "t_step": float(params["t_step"]),
        "n_horizon": int(params["n_horizon"]),
        "link_masses": np.asarray(params["link_masses"], dtype=float).tolist(),
        "link_lengths": np.asarray(params["link_lengths"], dtype=float).tolist(),
        "joint_damping": np.asarray(params["joint_damping"], dtype=float).tolist(),
        "force_limit": float(params["force_limit"]),
        "cart_position_limit": float(params["cart_position_limit"]),
        "cart_velocity_limit": float(params["cart_velocity_limit"]),
        "angular_velocity_limit": float(params["angular_velocity_limit"]),
        "w_energy_stage": float(params["w_energy_stage"]),
        "w_upright_stage": float(params["w_upright_stage"]),
        "w_angular_velocity_stage": float(params["w_angular_velocity_stage"]),
        "w_cart_position_stage": float(params["w_cart_position_stage"]),
        "w_cart_velocity_stage": float(params["w_cart_velocity_stage"]),
        "w_energy_terminal": float(params["w_energy_terminal"]),
        "w_upright_terminal": float(params["w_upright_terminal"]),
        "w_angular_velocity_terminal": float(params["w_angular_velocity_terminal"]),
        "w_cart_position_terminal": float(params["w_cart_position_terminal"]),
        "w_cart_velocity_terminal": float(params["w_cart_velocity_terminal"]),
        "qp_solver": profile["qp_solver"],
        "cost_type": profile["cost_type"],
        "hessian_approx": profile["hessian_approx"],
        "integrator_type": "IRK",
        "nlp_solver_type": profile["nlp_solver_type"],
        "nlp_solver_max_iter": profile["nlp_solver_max_iter"],
        "globalization": profile["globalization"],
        "regularize_method": profile["regularize_method"],
        "levenberg_marquardt": profile["levenberg_marquardt"],
        "qp_solver_iter_max": profile["qp_solver_iter_max"],
        "qp_solver_cond_N": profile["qp_solver_cond_N"],
        "sim_method_num_stages": int(params["sim_method_num_stages"]),
        "sim_method_num_steps": int(params["sim_method_num_steps"]),
        "tol": profile["tol"],
        "reset_state_guess_each_step": bool(profile.get("reset_state_guess_each_step", False)),
        "reset_full_guess_on_failure": bool(profile.get("reset_full_guess_on_failure", False)),
    }


def _cache_paths(export_directory: Path, model_name: str) -> Dict[str, Path]:
    return {
        "json": export_directory / f"{model_name}.json",
        "signature": export_directory / "solver_cache_signature.json",
        "shared_lib": export_directory / f"libacados_ocp_solver_{model_name}{_shared_lib_suffix()}",
    }


def _should_rebuild(export_directory: Path, model_name: str, signature: Dict[str, Any]) -> bool:
    paths = _cache_paths(export_directory, model_name)
    if not paths["json"].exists() or not paths["shared_lib"].exists() or not paths["signature"].exists():
        return True

    try:
        cached_signature = json.loads(paths["signature"].read_text())
    except json.JSONDecodeError:
        return True

    return cached_signature != signature


def _write_signature(export_directory: Path, model_name: str, signature: Dict[str, Any]) -> None:
    paths = _cache_paths(export_directory, model_name)
    paths["signature"].write_text(json.dumps(signature, indent=2, sort_keys=True))


def _sanitize_generated_makefile(export_directory: Path) -> None:
    """Remove empty external-library linker flags from the generated acados Makefile."""
    makefile_path = export_directory / "Makefile"
    if not makefile_path.exists():
        return

    original_text = makefile_path.read_text()
    sanitized_text = original_text.replace(
        "$(CC) -shared $^ -o $(LIBACADOS_OCP_SOLVER) $(LDFLAGS) $(LDLIBS) \\\n\t-L$(EXTERNAL_DIR) -l$(EXTERNAL_LIB)\n",
        "$(CC) -shared $^ -o $(LIBACADOS_OCP_SOLVER) $(LDFLAGS) $(LDLIBS)\n",
    )
    if sanitized_text != original_text:
        makefile_path.write_text(sanitized_text)


def _build_runtime_config(params: Dict[str, Any], profile: Dict[str, Any]) -> Dict[str, Any]:
    """Create a small manifest for the native C++ runtime."""
    n_links = int(params["n_links"])
    initial_state = np.concatenate(
        (
            [0.0],
            np.asarray(params["initial_theta"], dtype=float).reshape(-1),
            [0.0],
            np.zeros(n_links, dtype=float),
        )
    )
    from utils import pendulum_folder_name
    folder_name = pendulum_folder_name(n_links)

    return {
        "n_links": n_links,
        "state_size": int(params["state_size"]),
        "input_size": 1,
        "n_horizon": int(params["n_horizon"]),
        "t_step": float(params["t_step"]),
        "max_simulation_steps": int(params["simulation_steps"]),
        "balance_hold_time_s": float(params["balance_hold_time_s"]),
        "force_limit": float(params["force_limit"]),
        "cart_position_limit": float(params["cart_position_limit"]),
        "cart_velocity_limit": float(params["cart_velocity_limit"]),
        "angular_velocity_limit": float(params["angular_velocity_limit"]),
        "system_label": str(params["system_label"]),
        "gif_filename": str(params["gif_filename"]),
        "output_folder_name": folder_name,
        "initial_state": initial_state.tolist(),
        "reset_state_guess_each_step": bool(profile.get("reset_state_guess_each_step", False)),
        "reset_full_guess_on_failure": bool(profile.get("reset_full_guess_on_failure", False)),
        "convergence_angle_threshold_rad": float(CONVERGENCE_ANGLE_THRESHOLD_RAD),
        "convergence_rate_threshold_rad_s": float(CONVERGENCE_RATE_THRESHOLD_RAD_S),
        "convergence_cart_position_threshold_m": float(CONVERGENCE_CART_POSITION_THRESHOLD_M),
    }


def _write_runtime_config(export_directory: Path, params: Dict[str, Any], profile: Dict[str, Any]) -> None:
    """Persist the runtime manifest alongside the generated solver code."""
    runtime_config_path = export_directory / "runtime_config.json"
    runtime_config = _build_runtime_config(params, profile)
    runtime_config_path.write_text(json.dumps(runtime_config, indent=2, sort_keys=True))


def template_mpc(params: Dict[str, Any], verbose: bool = True) -> Any:
    """
    Configure an acados OCP solver for swing-up, transition, and balancing.

    SQP_RTI plus partial condensing is chosen as a speed-oriented starting point.
    If swing-up becomes too weak after backend changes, increase n_horizon or
    the energy weights before increasing model complexity further.
    """
    if AcadosOcp is None or AcadosOcpSolver is None:
        raise ImportError("acados_template is not installed. Install acados and acados_template first.")

    model = template_model(params)
    n_links = int(params["n_links"])
    profile = _solver_profile(n_links)
    nx = get_state_size(n_links)
    nu = 1
    horizon_steps = int(params["n_horizon"])

    ocp = AcadosOcp()
    ocp.model = model
    ocp.solver_options.N_horizon = horizon_steps
    ocp.solver_options.tf = horizon_steps * float(params["t_step"])
    ocp.code_gen_opts.acados_lib_path = str(params["acados_lib_path"])
    export_directory = Path(params["code_export_directory"]).resolve()
    export_directory.mkdir(parents=True, exist_ok=True)
    ocp.code_gen_opts.code_export_directory = str(export_directory)

    # All solver profiles use NONLINEAR_LS cost (Gauss-Newton Hessian approximation).
    # The EXTERNAL cost path (scalar stage_cost / terminal_cost from build_symbolic_model)
    # was never wired to any profile and has been removed.  See template_model.py:
    # build_symbolic_model() for the relationship between the two cost forms.
    ocp.cost.cost_type = "NONLINEAR_LS"
    ocp.cost.cost_type_e = "NONLINEAR_LS"
    ocp.cost.W = np.eye(2 * n_links + 4)
    ocp.cost.W_e = np.eye(2 * n_links + 3)
    ocp.cost.yref = np.zeros(2 * n_links + 4)
    ocp.cost.yref_e = np.zeros(2 * n_links + 3)

    ocp.constraints.lbu = np.array([-float(params["force_limit"])], dtype=float)
    ocp.constraints.ubu = np.array([float(params["force_limit"])], dtype=float)
    ocp.constraints.idxbu = np.array([0], dtype=int)

    lower_state_bounds = np.array(
        [-float(params["cart_position_limit"]), -float(params["cart_velocity_limit"]), *(-float(params["angular_velocity_limit"]) * np.ones(n_links))],
        dtype=float,
    )
    upper_state_bounds = np.array(
        [float(params["cart_position_limit"]), float(params["cart_velocity_limit"]), *(float(params["angular_velocity_limit"]) * np.ones(n_links))],
        dtype=float,
    )
    ocp.constraints.idxbx = np.array([0, 1 + n_links, *range(2 + n_links, nx)], dtype=int)
    ocp.constraints.lbx = lower_state_bounds
    ocp.constraints.ubx = upper_state_bounds
    ocp.constraints.idxbx_e = ocp.constraints.idxbx.copy()
    ocp.constraints.lbx_e = lower_state_bounds.copy()
    ocp.constraints.ubx_e = upper_state_bounds.copy()

    zero_state = np.zeros(nx)
    ocp.constraints.x0 = zero_state

    ocp.solver_options.qp_solver = profile["qp_solver"]
    ocp.solver_options.hessian_approx = profile["hessian_approx"]
    ocp.solver_options.integrator_type = "IRK"
    ocp.solver_options.nlp_solver_type = profile["nlp_solver_type"]
    ocp.solver_options.nlp_solver_max_iter = profile["nlp_solver_max_iter"]
    ocp.solver_options.globalization = profile["globalization"]
    ocp.solver_options.globalization_line_search_use_sufficient_descent = profile[
        "globalization_line_search_use_sufficient_descent"
    ]
    ocp.solver_options.regularize_method = profile["regularize_method"]
    ocp.solver_options.levenberg_marquardt = profile["levenberg_marquardt"]
    ocp.solver_options.qp_solver_iter_max = profile["qp_solver_iter_max"]
    ocp.solver_options.print_level = 0
    ocp.solver_options.sim_method_num_stages = int(params["sim_method_num_stages"])
    ocp.solver_options.sim_method_num_steps = int(params["sim_method_num_steps"])
    if profile["qp_solver_cond_N"] is not None:
        ocp.solver_options.qp_solver_cond_N = min(int(profile["qp_solver_cond_N"]), horizon_steps)
    ocp.solver_options.tol = profile["tol"]

    signature = _solver_signature(params)
    rebuild_solver = _should_rebuild(export_directory, model.name, signature)

    json_file = str(export_directory / f"{model.name}.json")
    if rebuild_solver:
        AcadosOcpSolver.generate(ocp, json_file=json_file, verbose=verbose)
        _sanitize_generated_makefile(export_directory)
        AcadosOcpSolver.build(str(export_directory), verbose=verbose)

    solver = AcadosOcpSolver(
        None,
        json_file=json_file,
        build=False,
        generate=False,
        verbose=verbose,
    )
    _write_runtime_config(export_directory, params, profile)
    if rebuild_solver:
        _write_signature(export_directory, model.name, signature)

    zero_input = np.zeros(nu)
    for stage in range(horizon_steps + 1):
        solver.set(stage, "x", zero_state)
        if stage < horizon_steps:
            solver.set(stage, "u", zero_input)

    wrapper = AcadosSolverWrapper(
        solver=solver,
        reset_state_guess_each_step=bool(profile.get("reset_state_guess_each_step", False)),
        reset_full_guess_on_failure=bool(profile.get("reset_full_guess_on_failure", False)),
        suppress_solver_output=bool(params.get("suppress_solver_output", False)),
        horizon_steps=horizon_steps,
    )

    _apply_runtime_solver_overrides(wrapper, params)

    return wrapper


def reset_solver_state(solver: Any, params: Dict[str, Any]) -> None:
    """Fully reset the solver so it starts from a clean slate.

    Uses the built-in ``solver.reset()`` which zeros all primal variables
    (x, u), dual variables (pi, lam), slack variables, AND the QP solver
    warm-start memory.  Also clears Python-level attributes set by
    ``_timed_make_step()`` (e.g. ``_initialized_guess``) so the next
    simulation properly initializes the stage guesses from the hanging
    initial condition instead of skipping initialization.
    """
    solver.reset(reset_qp_solver_mem=1)
    # Clear Python-side flags that gate one-shot initialization logic
    # in _timed_make_step().  Without this, a reused solver object would
    # skip the full-guess reset and start from all-zeros at every stage —
    # fatal for RTI solvers that get only 1 QP iteration.
    for attr in ("_initialized_guess", "_last_successful_u"):
        if hasattr(solver, attr):
            delattr(solver, attr)


def _apply_runtime_solver_overrides(solver: Any, params: Dict[str, Any]) -> None:
    """Apply runtime-settable solver option overrides from params.

    These options can be changed on an already-compiled acados solver via
    ``solver.options_set()`` without triggering recompilation.  The params
    dict may contain override keys matching RUNTIME_SETTABLE_SOLVER_OPTIONS;
    any key present is forwarded to the solver.
    """
    for field in RUNTIME_SETTABLE_SOLVER_OPTIONS:
        override_key = f"{field}_override"
        if override_key in params:
            value = params[override_key]
            if field == "nlp_solver_max_iter":
                solver.options_set(field, int(value))
            else:
                solver.options_set(field, float(value))
