from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional

import numpy as np

from constants import (
    CART_SLACK_LINEAR,
    CART_SLACK_QUADRATIC,
    CONVERGENCE_ANGLE_THRESHOLD_RAD,
    CONVERGENCE_CART_POSITION_THRESHOLD_M,
    CONVERGENCE_RATE_THRESHOLD_RAD_S,
    DEADLINE_DEFAULT_MAX_LINKS,
    EXPLICIT_INTEGRATOR_MAX_LINKS,
    HARD_RATE_BOUND_MAX_LINKS,
    PHYSICS_DT_S,
)
from params_schema import SimulationParams
from template_model import PROFILES_PATH, get_state_size, template_model

try:
    from acados_template import AcadosOcp, AcadosOcpSolver
except ImportError:  # pragma: no cover - handled at runtime when acados is not installed.
    AcadosOcp = None
    AcadosOcpSolver = None


RUNTIME_SETTABLE_SOLVER_OPTIONS: List[str] = [
    "tol_stat",
    "tol_eq",
    "tol_ineq",
    "tol_comp",
    "max_iter",
    "levenberg_marquardt",
]


# Smaller changes of the estimated masses than this do not affect the solution.
MASS_SCALE_STEP = 1.0e-5


class AcadosSolverWrapper:
    """Type-safe wrapper around AcadosOcpSolver to track state without monkey-patching."""

    def __init__(
        self,
        solver: Any,
        reset_state_guess_each_step: bool,
        reset_full_guess_on_failure: bool,
        suppress_solver_output: bool,
        horizon_steps: int,
        export_directory: Path,
        compiled_max_iter: int = 1,
        deadline_s: float = 0.0,
    ) -> None:
        self._solver = solver
        self.reset_state_guess_each_step = reset_state_guess_each_step
        self.reset_full_guess_on_failure = reset_full_guess_on_failure
        self.suppress_solver_output = suppress_solver_output
        self.N = horizon_steps
        self.export_directory = export_directory
        self.compiled_max_iter = compiled_max_iter
        self.deadline_s = deadline_s

        self.initialized_guess: bool = False
        self.last_successful_u: np.ndarray | None = None
        self.native_output_already_suppressed: bool = False
        # (states, inputs) used to warm-start a solve from the hanging position.
        self.initial_plan: Any = None
        # What the previous solve planned to apply next; used when a solve is late.
        self.planned_command: np.ndarray | None = None
        # The state the newest command was computed for.
        self.command_state: np.ndarray | None = None
        # Rk4Model used to rebuild a consistent guess after a failed solve.
        self.recovery_model: Any = None
        # LinkMassEstimator, or None to trust the nominal masses.
        self.mass_estimator: Any = None
        self._mass_scale: np.ndarray | None = None
        # StateEstimator and BalanceFeedback, or None when the state is measured exactly.
        # The state estimator also estimates the masses and replaces mass_estimator.
        self.state_estimator: Any = None
        self.balance_feedback: Any = None
        self.expected_state: Optional[np.ndarray] = None  # where the running interval should end
        self.deadline_terminated: bool = False

    def set(self, stage: int, field: str, value: Any) -> None:
        self._solver.set(stage, field, value)

    def get(self, stage: int, field: str) -> Any:
        return self._solver.get(stage, field)

    def solve(self) -> int:
        return int(self._solver.solve())

    def reset(self, reset_qp_solver_mem: int = 1) -> None:
        self._solver.reset(reset_qp_solver_mem=reset_qp_solver_mem)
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
            self.set_mass_scale(np.ones(self.state_estimator.n_links))
        elif self.mass_estimator is not None:
            self.mass_estimator.reset()
            self.set_mass_scale(self.mass_estimator.scale)

    def set_joint_friction(self, damping_scale: np.ndarray, dry_friction_nm: np.ndarray, speed_rad_s: float) -> None:
        """Do nothing: joint friction is compiled into the generated solver."""

    def set_mass_scale(self, scale: np.ndarray) -> None:
        """Make the solver and its prediction model use these relative link masses."""
        if self._mass_scale is not None and np.max(np.abs(scale - self._mass_scale)) < MASS_SCALE_STEP:
            return  # setting every stage takes a noticeable part of the interval
        self._mass_scale = np.array(scale, dtype=float)
        for stage in range(self.N + 1):
            self._solver.set(stage, "p", scale)
        if self.recovery_model is not None:
            self.recovery_model.mass_scale = np.array(scale, dtype=float)

    def get_cost(self) -> float:
        return float(self._solver.get_cost())

    def dynamics_residual(self) -> float:
        """Return the largest violation of the shooting equalities."""
        return float(np.max(self._solver.get_residuals()[1]))

    def options_set(self, field: str, value: Any) -> None:
        self._solver.options_set(field, value)


def _shared_lib_suffix() -> str:
    if sys.platform == "darwin":
        return ".dylib"
    if sys.platform.startswith("win"):
        return ".dll"
    return ".so"


def _solver_profile(n_links: int, t_step_s: float = 0.05, *, apply_overrides: bool = True) -> Dict[str, Any]:
    """Return fixed per-link solver parameters.

    Every link count uses a few SQP iterations with a merit-function line search.
    A single full real-time-iteration step (SQP_RTI / FIXED_STEP) is faster but
    regularly diverges when a swing-up starts away from the tuned pose.

    Links 1-5 integrate the prediction with explicit RK4, which is several times
    cheaper than the implicit scheme.  Links 6+ reach angular rates where RK4 is
    too inaccurate at an affordable step, so they keep the implicit integrator.
    """
    explicit = n_links <= EXPLICIT_INTEGRATOR_MAX_LINKS
    profile = {
        "qp_solver": "PARTIAL_CONDENSING_HPIPM",
        "cost_type": "NONLINEAR_LS",
        "hessian_approx": "GAUSS_NEWTON",
        "nlp_solver_type": "SQP",
        "nlp_solver_max_iter": 3,
        "globalization": "MERIT_BACKTRACKING",
        "globalization_line_search_use_sufficient_descent": 1,
        "regularize_method": "CONVEXIFY",
        "levenberg_marquardt": 1.0e-2,
        "qp_solver_iter_max": 200 if n_links <= 3 else 100 * n_links,
        "qp_solver_cond_N": 10,
        "tol": 1.0e-4,
        "tol_stat": 1.0e-4,
        "tol_eq": 1.0e-4,
        "tol_ineq": 1.0e-4,
        "tol_comp": 1.0e-4,
        "reset_state_guess_each_step": False,
        "reset_full_guess_on_failure": True,
        "integrator_type": "ERK" if explicit else "IRK",
        "ocp_integrator_step_s": 0.01 if explicit else 0.02,
    }
    return _apply_solver_profile_overrides(n_links, profile) if apply_overrides else profile


def _apply_solver_profile_overrides(n_links: int, profile: Dict[str, Any]) -> Dict[str, Any]:
    """Allow configs/profiles.json to override solver-profile settings per link count."""
    if not PROFILES_PATH.exists():
        return profile

    try:
        loaded_profiles = json.loads(PROFILES_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"Failed to read solver profile overrides from {PROFILES_PATH}: {exc}") from exc

    override = loaded_profiles.get(str(n_links))
    if not isinstance(override, dict):
        return profile

    override_keys = (
        "qp_solver",
        "cost_type",
        "hessian_approx",
        "nlp_solver_type",
        "nlp_solver_max_iter",
        "globalization",
        "globalization_line_search_use_sufficient_descent",
        "regularize_method",
        "levenberg_marquardt",
        "qp_solver_iter_max",
        "qp_solver_cond_N",
        "tol",
        "tol_stat",
        "tol_eq",
        "tol_ineq",
        "tol_comp",
        "reset_state_guess_each_step",
        "reset_full_guess_on_failure",
        "hpipm_mode",
        "integrator_type",
        "ocp_integrator_step_s",
        "slack_zl",
        "slack_Zl",
    )
    merged = dict(profile)
    for key in override_keys:
        if key in override:
            merged[key] = override[key]
    return merged


def _solver_signature(params: SimulationParams) -> Dict[str, Any]:
    n_links = params.n_links
    profile = _solver_profile(n_links, t_step_s=params.t_step)
    return {
        "cache_version": 19,
        "n_links": n_links,
        "t_step": params.t_step,
        "n_horizon": params.n_horizon,
        "link_masses": np.asarray(params.link_masses, dtype=float).tolist(),
        "link_lengths": np.asarray(params.link_lengths, dtype=float).tolist(),
        "joint_damping": np.asarray(params.joint_damping, dtype=float).tolist(),
        "estimate_link_masses": params.estimate_link_masses,
        "terminal_lqr_scale": params.terminal_lqr_scale,
        "soft_state_bounds": params.soft_state_bounds,
        "cart_position_margin": params.cart_position_margin,
        "slack_zl": profile.get("slack_zl", 100.0),
        "slack_Zl": profile.get("slack_Zl", 50.0),
        "force_limit": params.force_limit,
        "cart_position_limit": params.cart_position_limit,
        "cart_velocity_limit": params.cart_velocity_limit,
        "angular_velocity_limit": params.angular_velocity_limit,
        "w_energy_stage": params.w_energy_stage,
        "include_energy_stage_residual": bool(params.include_energy_stage_residual),
        "w_upright_stage": params.w_upright_stage,
        "w_angular_velocity_stage": params.w_angular_velocity_stage,
        "w_cart_position_stage": params.w_cart_position_stage,
        "w_cart_velocity_stage": params.w_cart_velocity_stage,
        "w_energy_terminal": params.w_energy_terminal,
        "w_upright_terminal": params.w_upright_terminal,
        "w_angular_velocity_terminal": params.w_angular_velocity_terminal,
        "w_cart_position_terminal": params.w_cart_position_terminal,
        "w_cart_velocity_terminal": params.w_cart_velocity_terminal,
        "qp_solver": profile["qp_solver"],
        "cost_type": profile["cost_type"],
        "hessian_approx": profile["hessian_approx"],
        "hpipm_mode": profile.get("hpipm_mode", "BALANCE"),
        "integrator_type": profile.get("integrator_type", "IRK"),
        "ocp_integrator_step_s": profile.get("ocp_integrator_step_s", 0.025),
        "nlp_solver_type": profile["nlp_solver_type"],
        "nlp_solver_max_iter": profile["nlp_solver_max_iter"],
        "globalization": profile["globalization"],
        "regularize_method": profile["regularize_method"],
        "levenberg_marquardt": profile["levenberg_marquardt"],
        "qp_solver_iter_max": profile["qp_solver_iter_max"],
        "qp_solver_cond_N": profile["qp_solver_cond_N"],
        "sim_method_num_stages": params.sim_method_num_stages,
        "sim_method_num_steps": params.sim_method_num_steps,
        "sim_method_jac_reuse": profile["nlp_solver_type"] == "SQP_RTI",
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

    return bool(cached_signature != signature)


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


def _initial_guess_payload(params: SimulationParams) -> Optional[Dict[str, Any]]:
    """Return the stored swing-up plan resampled to the solver grid, for the native runtime."""
    from swingup_plan import load_initial_guess

    guess = load_initial_guess(params)
    if guess is None:
        return None
    states, inputs = guess
    return {"x": np.asarray(states).tolist(), "u": np.asarray(inputs).tolist()}


def _build_runtime_config(params: SimulationParams, profile: Dict[str, Any]) -> Dict[str, Any]:
    """Create a small manifest for the native C++ runtime."""
    n_links = params.n_links
    initial_state = np.concatenate(
        (
            [0.0],
            np.asarray(params.initial_theta, dtype=float).reshape(-1),
            [0.0],
            np.zeros(n_links, dtype=float),
        )
    )
    from utils import pendulum_folder_name
    folder_name = pendulum_folder_name(n_links)

    return {
        "n_links": n_links,
        "state_size": params.state_size,
        "input_size": 1,
        "n_horizon": params.n_horizon,
        "t_step": params.t_step,
        "max_simulation_steps": params.simulation_steps,
        "max_swingup_time_s": params.max_swingup_time_s,
        "balance_hold_time_s": params.balance_hold_time_s,
        "physics_dt": float(PHYSICS_DT_S),
        "force_limit": params.force_limit,
        "cart_position_limit": params.cart_position_limit,
        "cart_velocity_limit": params.cart_velocity_limit,
        "angular_velocity_limit": params.angular_velocity_limit,
        "system_label": params.system_label,
        "gif_filename": params.gif_filename,
        "output_folder_name": folder_name,
        "initial_state": initial_state.tolist(),
        "reset_state_guess_each_step": bool(profile.get("reset_state_guess_each_step", False)),
        "reset_full_guess_on_failure": bool(profile.get("reset_full_guess_on_failure", False)),
        "convergence_angle_threshold_rad": float(CONVERGENCE_ANGLE_THRESHOLD_RAD),
        "convergence_rate_threshold_rad_s": float(CONVERGENCE_RATE_THRESHOLD_RAD_S),
        "convergence_cart_position_threshold_m": float(CONVERGENCE_CART_POSITION_THRESHOLD_M),
        "compensate_solve_time": bool(params.compensate_solve_time),
        "initial_guess": _initial_guess_payload(params),
    }


def _write_runtime_config(export_directory: Path, params: SimulationParams, profile: Dict[str, Any]) -> None:
    """Persist the runtime manifest alongside the generated solver code."""
    export_directory.mkdir(parents=True, exist_ok=True)
    runtime_config_path = export_directory / "runtime_config.json"
    runtime_config = _build_runtime_config(params, profile)
    runtime_config_path.write_text(json.dumps(runtime_config, indent=2, sort_keys=True))


def _solver_cache_key(signature: Dict[str, Any]) -> str:
    """Return a stable short cache key for a solver signature."""
    signature_json = json.dumps(signature, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(signature_json.encode("utf-8")).hexdigest()[:16]


def _resolve_export_directory(
    params: SimulationParams,
    model_name: str,
    signature: Dict[str, Any],
    cache_root: Optional[Path],
) -> Path:
    """Return the directory that should hold generated solver artifacts."""
    if cache_root is None:
        return Path(params.code_export_directory).resolve()
    cache_key = _solver_cache_key(signature)
    return cache_root.resolve() / model_name / cache_key


def template_mpc(
    params: SimulationParams,
    verbose: bool = True,
    cache_root: Optional[Path] = None,
    runtime_metadata_directory: Optional[Path] = None,
    force_deadline: Optional[bool] = None,
) -> Any:
    """
    Configure an acados OCP solver for swing-up, transition, and balancing.

    See docs/solver_design.md for why each part of the configuration is there.
    """
    if AcadosOcp is None or AcadosOcpSolver is None:
        raise ImportError("acados_template is not installed. Install acados and acados_template first.")

    model = template_model(params)
    n_links = params.n_links
    profile = _solver_profile(n_links, t_step_s=params.t_step)
    nx = get_state_size(n_links)
    nu = 1
    horizon_steps = params.n_horizon
    signature = _solver_signature(params)
    export_directory = _resolve_export_directory(params, model.name, signature, cache_root)
    runtime_directory = (
        runtime_metadata_directory.resolve()
        if runtime_metadata_directory is not None else export_directory
    )

    ocp = AcadosOcp()
    ocp.model = model
    if params.estimate_link_masses:
        ocp.parameter_values = np.ones(n_links)  # nominal masses until an estimate is set
    ocp.solver_options.N_horizon = horizon_steps
    ocp.solver_options.tf = horizon_steps * params.t_step
    ocp.acados_lib_path = params.acados_lib_path
    export_directory.mkdir(parents=True, exist_ok=True)
    ocp.code_export_directory = str(export_directory)

    # All solver profiles use NONLINEAR_LS cost (Gauss-Newton Hessian approximation).
    # The EXTERNAL cost path (scalar stage_cost / terminal_cost from build_symbolic_model)
    # was never wired to any profile and has been removed.  See template_model.py:
    # build_symbolic_model() for the relationship between the two cost forms.
    ocp.cost.cost_type = "NONLINEAR_LS"
    ocp.cost.cost_type_e = "NONLINEAR_LS"
    stage_residual_size = int(model.cost_y_expr.shape[0])
    terminal_residual_size = int(model.cost_y_expr_e.shape[0])
    ocp.cost.W = np.eye(stage_residual_size)
    ocp.cost.W_e = np.eye(terminal_residual_size)
    ocp.cost.yref = np.zeros(stage_residual_size)
    ocp.cost.yref_e = np.zeros(terminal_residual_size)

    ocp.constraints.lbu = np.array([-params.force_limit], dtype=float)
    ocp.constraints.ubu = np.array([params.force_limit], dtype=float)
    ocp.constraints.idxbu = np.array([0], dtype=int)

    cart_bound = params.cart_position_limit - params.cart_position_margin
    lower_state_bounds = np.array(
        [-cart_bound, -params.cart_velocity_limit, *(-params.angular_velocity_limit * np.ones(n_links))],
        dtype=float,
    )
    upper_state_bounds = np.array(
        [cart_bound, params.cart_velocity_limit, *(params.angular_velocity_limit * np.ones(n_links))],
        dtype=float,
    )
    ocp.constraints.idxbx = np.array([0, 1 + n_links, *range(2 + n_links, nx)], dtype=int)
    ocp.constraints.lbx = lower_state_bounds
    ocp.constraints.ubx = upper_state_bounds
    ocp.constraints.idxbx_e = ocp.constraints.idxbx.copy()
    ocp.constraints.lbx_e = lower_state_bounds.copy()
    ocp.constraints.ubx_e = upper_state_bounds.copy()

    # Soft constraints on angular velocities for 4+ link systems.
    # Hard angular velocity bounds cause QP infeasibility (HPIPM status 3)
    # during swing-up when the solver needs to transiently exceed limits.
    # With soft_state_bounds the cart bounds are softened too: a hard cart bound
    # makes the QP infeasible as soon as a disturbance pushes the prediction past
    # the track end, and the solver then has no usable command to recover with.
    softened: List[int] = []
    if params.soft_state_bounds:
        softened.extend([0, 1])
    if n_links > HARD_RATE_BOUND_MAX_LINKS or params.soft_state_bounds:
        softened.extend(range(2, n_links + 2))
    if softened:
        slack_zl = float(profile.get("slack_zl", 100.0))
        slack_Zl = float(profile.get("slack_Zl", 50.0))
        # Indices within idxbx: 0 cart position, 1 cart velocity, 2.. link rates.
        idxsbx = np.array(softened, dtype=int)
        linear = np.array([CART_SLACK_LINEAR if idx == 0 else slack_zl for idx in softened])
        quadratic = np.array([CART_SLACK_QUADRATIC if idx == 0 else slack_Zl for idx in softened])
        ocp.constraints.idxsbx = idxsbx
        ocp.constraints.idxsbx_e = idxsbx.copy()
        for suffix in ("", "_e"):
            setattr(ocp.cost, f"zl{suffix}", linear.copy())
            setattr(ocp.cost, f"zu{suffix}", linear.copy())
            setattr(ocp.cost, f"Zl{suffix}", quadratic.copy())
            setattr(ocp.cost, f"Zu{suffix}", quadratic.copy())

    zero_state = np.zeros(nx)
    ocp.constraints.x0 = zero_state

    ocp.solver_options.qp_solver = profile["qp_solver"]
    ocp.solver_options.hessian_approx = profile["hessian_approx"]
    integrator_type = str(profile.get("integrator_type", "IRK"))
    ocp.solver_options.integrator_type = integrator_type
    ocp.solver_options.nlp_solver_type = profile["nlp_solver_type"]
    ocp.solver_options.nlp_solver_max_iter = profile["nlp_solver_max_iter"]
    ocp.solver_options.globalization = profile["globalization"]
    ocp.solver_options.line_search_use_sufficient_descent = profile[
        "globalization_line_search_use_sufficient_descent"
    ]
    ocp.solver_options.regularize_method = profile["regularize_method"]
    ocp.solver_options.levenberg_marquardt = profile["levenberg_marquardt"]
    ocp.solver_options.qp_solver_iter_max = profile["qp_solver_iter_max"]
    ocp.solver_options.hpipm_mode = str(profile.get("hpipm_mode", "BALANCE"))
    ocp.solver_options.print_level = 0
    ocp.solver_options.sim_method_num_stages = params.sim_method_num_stages
    # Compute num_steps dynamically from the control interval so every sweep job
    # uses an integration budget matched to its timestep: short CI = fewer steps,
    # long CI = more steps.  1 step per 25 ms, minimum 1.
    effective_num_steps = max(
        1, round(params.t_step / float(profile.get("ocp_integrator_step_s", 0.025)))
    )
    ocp.solver_options.sim_method_num_steps = effective_num_steps
    if integrator_type == "IRK" and profile["nlp_solver_type"] == "SQP_RTI":
        ocp.solver_options.sim_method_jac_reuse = np.array([1] * horizon_steps)
    # Compute cond_N dynamically from the actual horizon using the sqrt heuristic.
    # This ensures every sweep job is benchmarked at its own optimal condensing
    # level rather than a fixed cap that over-condenses small horizons and
    # under-condenses large ones.  The profile value, if set, acts as a hard
    # override for cases that need manual tuning.
    if profile.get("qp_solver_cond_N") is not None:
        effective_cond_N = int(profile["qp_solver_cond_N"])
    else:
        effective_cond_N = max(2, round(horizon_steps ** 0.5))
    effective_cond_N = min(effective_cond_N, horizon_steps)
    ocp.solver_options.qp_solver_cond_N = effective_cond_N
    ocp.solver_options.tol = profile["tol"]

    rebuild_solver = _should_rebuild(export_directory, model.name, signature)

    json_file = str(export_directory / f"{model.name}.json")
    if rebuild_solver:
        AcadosOcpSolver.generate(ocp, json_file=json_file)
        _sanitize_generated_makefile(export_directory)
        AcadosOcpSolver.build(str(export_directory), verbose=verbose)

    solver = AcadosOcpSolver(
        ocp,
        json_file=json_file,
        build=False,
        generate=False,
        verbose=verbose,
    )
    _write_runtime_config(runtime_directory, params, profile)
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
        suppress_solver_output=bool(getattr(params, "suppress_solver_output", False)),
        horizon_steps=horizon_steps,
        export_directory=export_directory,
        compiled_max_iter=int(profile["nlp_solver_max_iter"]),
        deadline_s=(
            float(params.t_step) if force_deadline is True
            else 0.0 if force_deadline is False
            else float(params.t_step) if params.n_links <= DEADLINE_DEFAULT_MAX_LINKS["acados"] else 0.0
        ),
    )

    _apply_runtime_solver_overrides(wrapper, params)

    return wrapper


def _apply_runtime_solver_overrides(solver: Any, params: Mapping[str, Any]) -> None:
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
            if field == "max_iter":
                solver.options_set(field, int(value))
            else:
                solver.options_set(field, float(value))
