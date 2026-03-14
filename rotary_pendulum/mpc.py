from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict

import numpy as np

from model import get_default_parameters, get_state_size, pack_state, template_model

try:
    from acados_template import AcadosOcp, AcadosOcpSolver
except ImportError:
    AcadosOcp = None
    AcadosOcpSolver = None


def _shared_lib_suffix() -> str:
    if sys.platform == "darwin":
        return ".dylib"
    if sys.platform.startswith("win"):
        return ".dll"
    return ".so"


def _solver_profile(n_links: int = 1) -> Dict[str, Any]:
    """SQP_RTI profile. Multi-link systems need stronger regularisation."""
    # More links → more nonlinearity → higher LM regularisation keeps HPIPM stable.
    # Two parallel links have near-singular linearizations when θ1≈θ2; aggressive
    # LM regularisation avoids ACADOS_MINSTEP errors in HPIPM.
    lm = 1.0e-3 if n_links <= 1 else 5.0e-2 * (n_links ** 2)
    # For multi-link, increase QP iterations to give HPIPM more room when
    # the condensed problem is ill-conditioned during swing-up.
    qp_iter = 200 if n_links <= 1 else 500
    return {
        "qp_solver":          "PARTIAL_CONDENSING_HPIPM",
        "cost_type":          "NONLINEAR_LS",
        "hessian_approx":     "GAUSS_NEWTON",
        "nlp_solver_type":    "SQP_RTI",
        "nlp_solver_max_iter": 1,
        "globalization":      "FIXED_STEP",
        "globalization_line_search_use_sufficient_descent": 0,
        "regularize_method":  "CONVEXIFY",
        "levenberg_marquardt": lm,
        "qp_solver_iter_max":  qp_iter,
        "qp_solver_cond_N":    10,
        "tol":                 1.0e-4,
    }


def _cache_paths(export_dir: Path, n_links: int = 1) -> Dict[str, Path]:
    suffix = _shared_lib_suffix()
    name = f"furuta_{n_links}link"
    return {
        "json":       export_dir / f"{name}.json",
        "signature":  export_dir / "solver_cache_signature.json",
        "shared_lib": export_dir / f"libacados_ocp_solver_{name}{suffix}",
    }


def _solver_signature(params: Dict[str, Any]) -> Dict[str, Any]:
    profile = _solver_profile(int(params.get("n_links", 1)))
    return {
        "cache_version":   1,
        "n_links":         int(params["n_links"]),
        "t_step":          float(params["t_step"]),
        "n_horizon":       int(params["n_horizon"]),
        "arm_length":      float(params["arm_length"]),
        "arm_mass":        float(params["arm_mass"]),
        "link_length":     float(params["link_length"]),
        "link_mass":       float(params["link_mass"]),
        "torque_limit":    float(params["torque_limit"]),
        "arm_vel_limit":   float(params["arm_vel_limit"]),
        "link_vel_limit":  float(params["link_vel_limit"]),
        "nlp_solver_type": profile["nlp_solver_type"],
        "nlp_solver_max_iter": profile["nlp_solver_max_iter"],
        "globalization":   profile["globalization"],
        "levenberg_marquardt": profile["levenberg_marquardt"],
        "qp_solver_iter_max": profile["qp_solver_iter_max"],
        "tol":             profile["tol"],
        "sim_method_num_stages": int(params["sim_method_num_stages"]),
        "sim_method_num_steps":  int(params["sim_method_num_steps"]),
        "w_energy_stage":           float(params["w_energy_stage"]),
        "w_upright_stage":          float(params["w_upright_stage"]),
        "w_angular_velocity_stage": float(params["w_angular_velocity_stage"]),
        "w_arm_velocity_stage":     float(params["w_arm_velocity_stage"]),
        "w_energy_terminal":           float(params["w_energy_terminal"]),
        "w_upright_terminal":          float(params["w_upright_terminal"]),
        "w_angular_velocity_terminal": float(params["w_angular_velocity_terminal"]),
        "w_arm_velocity_terminal":     float(params["w_arm_velocity_terminal"]),
        "input_regularization": float(params["input_regularization"]),
    }


def _should_rebuild(export_dir: Path, signature: Dict[str, Any]) -> bool:
    n = int(signature.get("n_links", 1))
    paths = _cache_paths(export_dir, n)
    if not all(paths[k].exists() for k in ("json", "shared_lib", "signature")):
        return True
    try:
        cached = json.loads(paths["signature"].read_text())
    except json.JSONDecodeError:
        return True
    return cached != signature


def _write_signature(export_dir: Path, signature: Dict[str, Any]) -> None:
    n = int(signature.get("n_links", 1))
    _cache_paths(export_dir, n)["signature"].write_text(
        json.dumps(signature, indent=2, sort_keys=True)
    )


def _sanitize_generated_makefile(export_dir: Path) -> None:
    mf = export_dir / "Makefile"
    if not mf.exists():
        return
    original = mf.read_text()
    sanitized = original.replace(
        "$(CC) -shared $^ -o $(LIBACADOS_OCP_SOLVER) $(LDFLAGS) $(LDLIBS) \\\n\t-L$(EXTERNAL_DIR) -l$(EXTERNAL_LIB)\n",
        "$(CC) -shared $^ -o $(LIBACADOS_OCP_SOLVER) $(LDFLAGS) $(LDLIBS)\n",
    )
    if sanitized != original:
        mf.write_text(sanitized)


def _build_runtime_config(params: Dict[str, Any]) -> Dict[str, Any]:
    """Create the manifest consumed by the C++ runtime loop."""
    n = int(params["n_links"])
    # Initial state: arm at 0, all links hanging with small asymmetric offsets, velocities 0
    thetas0 = [float(np.pi - 0.10 - 0.05 * k) for k in range(n)]
    initial_state = list(pack_state(0.0, thetas0, 0.0, [0.0] * n).reshape(-1))
    return {
        "state_size":           get_state_size(n),
        "input_size":           1,
        "n_horizon":            int(params["n_horizon"]),
        "t_step":               float(params["t_step"]),
        "max_simulation_steps": int(params["simulation_steps"]),
        "balance_hold_time_s":  float(params["balance_hold_time_s"]),
        "torque_limit":         float(params["torque_limit"]),
        "arm_vel_limit":        float(params["arm_vel_limit"]),
        "link_vel_limit":       float(params["link_vel_limit"]),
        "system_label":         str(params["system_label"]),
        "gif_filename":         str(params["gif_filename"]),
        "output_folder_name":   "Furuta",
        "initial_state":        initial_state,
        "reset_full_guess_on_failure": False,
    }


def template_mpc(params: Dict[str, Any] = None):
    """Configure and compile an acados OCP solver for the Furuta pendulum.

    Returns a ready-to-call AcadosOcpSolver instance.
    """
    if AcadosOcp is None or AcadosOcpSolver is None:
        raise ImportError("acados_template is not installed. Install acados first.")

    p = get_default_parameters()
    if params is not None:
        p.update(params)

    n = int(p["n_links"])
    model   = template_model(p)
    profile = _solver_profile(n)
    nx = get_state_size(n)
    nu = 1
    N  = int(p["n_horizon"])

    # Stage residual: 1 energy + n angles + n velocities + 1 arm_vel + 1 input = 2n+3
    # Terminal residual: same minus input = 2n+2
    ny   = 2 * n + 3
    ny_e = 2 * n + 2

    ocp = AcadosOcp()
    ocp.model = model
    ocp.solver_options.N_horizon = N
    ocp.solver_options.tf = N * float(p["t_step"])
    ocp.code_gen_opts.acados_lib_path = str(p["acados_lib_path"])

    export_dir = Path(p["code_export_directory"]).resolve()
    export_dir.mkdir(parents=True, exist_ok=True)
    ocp.code_gen_opts.code_export_directory = str(export_dir)

    # Cost: NONLINEAR_LS
    ocp.cost.cost_type   = "NONLINEAR_LS"
    ocp.cost.cost_type_e = "NONLINEAR_LS"
    ocp.cost.W   = np.eye(ny)
    ocp.cost.W_e = np.eye(ny_e)
    ocp.cost.yref   = np.zeros(ny)
    ocp.cost.yref_e = np.zeros(ny_e)

    # Input constraint: torque
    ocp.constraints.lbu   = np.array([-float(p["torque_limit"])], dtype=float)
    ocp.constraints.ubu   = np.array([ float(p["torque_limit"])], dtype=float)
    ocp.constraints.idxbu = np.array([0], dtype=int)

    # State constraints: dphi at index n+1, dtheta_k at indices n+2..2n+1.
    # phi (0) and theta_k (1..n) are unconstrained — tracked via cost only.
    dphi_idx   = n + 1
    dtheta_idx = [n + 2 + k for k in range(n)]
    vel_indices = np.array([dphi_idx] + dtheta_idx, dtype=int)
    vel_lb = np.array(
        [-float(p["arm_vel_limit"])] + [-float(p["link_vel_limit"])] * n, dtype=float
    )
    vel_ub = np.array(
        [float(p["arm_vel_limit"])] + [float(p["link_vel_limit"])] * n, dtype=float
    )
    ocp.constraints.idxbx = vel_indices
    ocp.constraints.lbx   = vel_lb
    ocp.constraints.ubx   = vel_ub
    ocp.constraints.idxbx_e = vel_indices.copy()
    ocp.constraints.lbx_e   = vel_lb.copy()
    ocp.constraints.ubx_e   = vel_ub.copy()

    ocp.constraints.x0 = np.zeros(nx)

    # Solver options
    ocp.solver_options.qp_solver       = profile["qp_solver"]
    ocp.solver_options.hessian_approx  = profile["hessian_approx"]
    ocp.solver_options.integrator_type = "IRK"
    ocp.solver_options.nlp_solver_type = profile["nlp_solver_type"]
    ocp.solver_options.nlp_solver_max_iter = profile["nlp_solver_max_iter"]
    ocp.solver_options.globalization   = profile["globalization"]
    ocp.solver_options.globalization_line_search_use_sufficient_descent = profile[
        "globalization_line_search_use_sufficient_descent"
    ]
    ocp.solver_options.regularize_method    = profile["regularize_method"]
    ocp.solver_options.levenberg_marquardt  = profile["levenberg_marquardt"]
    ocp.solver_options.qp_solver_iter_max   = profile["qp_solver_iter_max"]
    ocp.solver_options.qp_solver_cond_N     = min(int(profile["qp_solver_cond_N"]), N)
    ocp.solver_options.tol                  = profile["tol"]
    ocp.solver_options.print_level          = 0
    ocp.solver_options.sim_method_num_stages = int(p["sim_method_num_stages"])
    ocp.solver_options.sim_method_num_steps  = int(p["sim_method_num_steps"])

    signature = _solver_signature(p)
    rebuild   = _should_rebuild(export_dir, signature)
    json_file = str(_cache_paths(export_dir, n)["json"])

    if rebuild:
        AcadosOcpSolver.generate(ocp, json_file=json_file, verbose=True)
        _sanitize_generated_makefile(export_dir)
        AcadosOcpSolver.build(str(export_dir), verbose=True)

    solver = AcadosOcpSolver(
        None,
        json_file=json_file,
        build=False,
        generate=False,
        verbose=True,
    )

    # Write runtime config for the C++ loop
    runtime_cfg = export_dir / "runtime_config.json"
    runtime_cfg.write_text(json.dumps(_build_runtime_config(p), indent=2, sort_keys=True))

    if rebuild:
        _write_signature(export_dir, signature)

    # Seed the trajectory by open-loop simulating with moderate torque so the
    # first SQP_RTI linearisation is around a moving state, not dead rest.
    # At hanging rest all gradients through the ODE are zero — this breaks
    # SQP_RTI's single-iteration convergence from cold start.
    # Clamp states to constraint bounds so the seed stays feasible.
    from simulator import template_simulator as _make_sim
    _sim = _make_sim(p)
    # Offset each link by a small amount to break symmetry (symmetric starts cause
    # Coriolis forces to cancel, preventing energy transfer to any single link)
    thetas0 = [float(np.pi - 0.10 - 0.05 * k) for k in range(n)]
    x_seed = pack_state(0.0, thetas0, 0.0, [0.0] * n).reshape(-1)
    torque_limit  = float(p["torque_limit"])
    arm_vel_limit = float(p["arm_vel_limit"])
    link_vel_limit = float(p["link_vel_limit"])
    # For multi-link, use gentler seed torque to avoid runaway in the open-loop sim
    seed_torque_fraction = 0.3 / n
    u_seed = np.array([seed_torque_fraction * torque_limit])
    _sim.set_initial_state(x_seed)
    for stage in range(N + 1):
        solver.set(stage, "x", x_seed)
        if stage < N:
            solver.set(stage, "u", u_seed)
            x_next = _sim.make_step(u_seed).reshape(-1)
            # Clamp velocities to constraint bounds to keep seed feasible
            x_next[n + 1] = np.clip(x_next[n + 1], -arm_vel_limit, arm_vel_limit)
            for k in range(n):
                x_next[n + 2 + k] = np.clip(x_next[n + 2 + k], -link_vel_limit, link_vel_limit)
            x_seed = x_next

    solver._reset_full_guess_on_failure = False
    return solver
