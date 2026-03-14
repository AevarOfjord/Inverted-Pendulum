from __future__ import annotations

import ctypes
import os
from pathlib import Path
from typing import Any, Dict, List, Tuple

import casadi as ca
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parent
PARENT_ROOT = PROJECT_ROOT.parent
LOCAL_ACADOS_ROOT = PARENT_ROOT / "acados"
LOCAL_ACADOS_LIB = LOCAL_ACADOS_ROOT / "lib"
LOCAL_ACADOS_INTERFACE = LOCAL_ACADOS_ROOT / "interfaces" / "acados_template" / "acados_template"


def _prepend_env_path(name: str, value: Path) -> None:
    if not value.exists():
        return
    current = [e for e in os.environ.get(name, "").split(os.pathsep) if e]
    s = str(value)
    if s not in current:
        os.environ[name] = os.pathsep.join([s, *current]) if current else s


def _configure_acados_environment() -> None:
    if not LOCAL_ACADOS_ROOT.exists():
        return
    os.environ["ACADOS_SOURCE_DIR"] = str(LOCAL_ACADOS_ROOT)
    os.environ.setdefault("ACADOS_PYTHON_INTERFACE_PATH", str(LOCAL_ACADOS_INTERFACE))
    _prepend_env_path("DYLD_LIBRARY_PATH", LOCAL_ACADOS_LIB)
    _prepend_env_path("LD_LIBRARY_PATH", LOCAL_ACADOS_LIB)
    for lib in ("libblasfeo.dylib", "libhpipm.dylib", "libqpOASES_e.dylib", "libacados.dylib"):
        p = LOCAL_ACADOS_LIB / lib
        if p.exists():
            try:
                ctypes.CDLL(str(p))
            except OSError:
                pass


_configure_acados_environment()

try:
    from acados_template import AcadosModel
except ImportError:
    AcadosModel = None

# ---------------------------------------------------------------------------
# Physical parameters
# ---------------------------------------------------------------------------
ARM_LENGTH   = 0.15    # m   — rotating arm length (pivot to pendulum pivot)
ARM_MASS     = 0.10    # kg  — arm mass (uniform rod)
LINK_LENGTH  = 0.30    # m   — pendulum link length (each link)
LINK_MASS    = 0.10    # kg  — pendulum link mass (each link)
ARM_INERTIA  = ARM_MASS  * ARM_LENGTH  ** 2 / 3.0   # thin rod, pivot at one end
LINK_INERTIA = LINK_MASS * LINK_LENGTH ** 2 / 12.0  # thin rod, pivot at CoM
GRAVITY      = 9.81    # m/s²
ARM_DAMPING  = 0.005   # N·m·s/rad — viscous friction at arm pivot
LINK_DAMPING = 0.002   # N·m·s/rad — viscous friction at each pendulum joint
TORQUE_LIMIT = 3.0     # N·m
ARM_VEL_LIMIT  = 20.0  # rad/s
LINK_VEL_LIMIT = 30.0  # rad/s
MASS_REG = 1.0e-9      # mass matrix regularisation


def get_state_size(n_links: int = 1) -> int:
    """State dimension: [phi, theta_1..theta_n, dphi, dtheta_1..dtheta_n]."""
    return 2 * (1 + n_links)


def get_default_parameters(n_links: int = 1) -> Dict[str, Any]:
    label = f"Furuta {n_links}-Link Rotary Inverted Pendulum"
    gif   = f"furuta_{n_links}link.gif"
    ocp_dir = str(PROJECT_ROOT / "c_generated_code" / f"furuta_{n_links}link_ocp")

    # Scale parameters with number of links.
    # More links → more total energy to inject, needs larger arm velocity budget.
    energy_scale = float(n_links)
    # Allow arm to spin faster for multi-link so Coriolis energy transfer can occur
    arm_vel_limit = ARM_VEL_LIMIT * (1.5 if n_links > 1 else 1.0)
    # Longer horizon for multi-link: need more preview to coordinate swing-up
    n_horizon = 40 if n_links > 1 else 30

    return {
        "n_links":      n_links,
        "arm_length":   ARM_LENGTH,
        "arm_mass":     ARM_MASS,
        "arm_inertia":  ARM_INERTIA,
        "link_length":  LINK_LENGTH,
        "link_mass":    LINK_MASS,
        "link_inertia": LINK_INERTIA,
        "g":            GRAVITY,
        "arm_damping":  ARM_DAMPING,
        "link_damping": LINK_DAMPING,
        "torque_limit": TORQUE_LIMIT,
        "arm_vel_limit":  arm_vel_limit,
        "link_vel_limit": LINK_VEL_LIMIT,
        "mass_matrix_regularization": MASS_REG,
        "t_step":                0.05,
        "n_horizon":             n_horizon,
        "simulation_steps":      600,
        "balance_hold_time_s":   5.0,
        "input_regularization":  1.0e-3,
        "sim_method_num_stages": 4,
        "sim_method_num_steps":  4,
        # Cost weights — stage
        "w_energy_stage":           50.0 * energy_scale,
        "w_upright_stage":           5.0,
        "w_angular_velocity_stage":  0.1,
        "w_arm_velocity_stage":      0.05,
        # Cost weights — terminal
        "w_energy_terminal":          20.0 * energy_scale,
        "w_upright_terminal":        100.0,
        "w_angular_velocity_terminal": 2.0,
        "w_arm_velocity_terminal":     1.0,
        # Labels
        "system_label": label,
        "gif_filename": gif,
        # Derived
        "state_size":            get_state_size(n_links),
        "code_export_directory": ocp_dir,
        "acados_source_dir":     str(LOCAL_ACADOS_ROOT),
        "acados_lib_path":       str(LOCAL_ACADOS_LIB),
        "acados_include_path":   str(LOCAL_ACADOS_ROOT / "include"),
    }


def _total_upright_potential_energy(params: Dict[str, Any]) -> float:
    """Potential energy with all links fully upright."""
    n  = int(params["n_links"])
    m1 = float(params["link_mass"])
    g  = float(params["g"])
    L1 = float(params["link_length"])
    # Link k CoM z-height when all upright: L1/2 + (k-1)*L1  (1-indexed)
    return sum(m1 * g * (L1 / 2.0 + k * L1) for k in range(n))


def _total_hanging_potential_energy(params: Dict[str, Any]) -> float:
    """Potential energy with all links hanging straight down."""
    n  = int(params["n_links"])
    m1 = float(params["link_mass"])
    g  = float(params["g"])
    L1 = float(params["link_length"])
    return sum(-m1 * g * (L1 / 2.0 + k * L1) for k in range(n))


def build_symbolic_model(params: Dict[str, Any] = None) -> Dict[str, Any]:
    """Build N-link Furuta pendulum dynamics using CasADi symbolic differentiation.

    State:  x = [phi, theta_1, ..., theta_n, dphi, dtheta_1, ..., dtheta_n]
      phi      — arm angle in the horizontal plane (rad, unbounded)
      theta_k  — k-th link angle from upright vertical (rad, 0=upright, pi=hanging)
                 All theta_k are ABSOLUTE angles (measured from world vertical),
                 not relative to the previous link.
      dphi, dtheta_k — velocities

    Input:  u = [tau]  — motor torque applied to arm (N·m)

    All pendulum joints share the same axis (aligned with the arm), so every
    link swings in the same plane: spanned by the arm-perpendicular horizontal
    [-sin(phi), cos(phi), 0] and the vertical [0, 0, 1].
    """
    p = get_default_parameters()
    if params is not None:
        p.update(params)

    n = int(p["n_links"])
    nx = get_state_size(n)

    # Symbolic state
    phi    = ca.SX.sym("phi")
    thetas = [ca.SX.sym(f"theta{k+1}") for k in range(n)]
    dphi   = ca.SX.sym("dphi")
    dthetas = [ca.SX.sym(f"dtheta{k+1}") for k in range(n)]

    x    = ca.vertcat(phi, *thetas, dphi, *dthetas)
    xdot = ca.SX.sym("xdot", nx, 1)
    tau  = ca.SX.sym("tau")
    u    = ca.vertcat(tau)

    # Generalised coordinates and velocities
    q  = ca.vertcat(phi, *thetas)
    dq = ca.vertcat(dphi, *dthetas)

    L0 = float(p["arm_length"])
    L1 = float(p["link_length"])
    m0 = float(p["arm_mass"])
    m1 = float(p["link_mass"])
    I0 = float(p["arm_inertia"])
    I1 = float(p["link_inertia"])
    g  = float(p["g"])
    b0 = float(p["arm_damping"])
    b1 = float(p["link_damping"])
    eps = float(p["mass_matrix_regularization"])

    # Arm CoM position (horizontal plane)
    arm_com = ca.vertcat(
        (L0 / 2.0) * ca.cos(phi),
        (L0 / 2.0) * ca.sin(phi),
        0.0,
    )

    # Arm tip (where first pendulum link attaches)
    arm_tip = ca.vertcat(
        L0 * ca.cos(phi),
        L0 * ca.sin(phi),
        0.0,
    )

    # Pendulum joint axis is aligned with the arm (radial direction).
    # All links swing in the plane spanned by:
    #   arm-perpendicular horizontal: e_perp = [-sin(phi), cos(phi), 0]
    #   vertical:                     e_z    = [0, 0, 1]
    #
    # For absolute angle theta_k from vertical:
    #   link_k_offset_direction = sin(theta_k)*e_perp + cos(theta_k)*e_z
    def _swing_offset(theta_sym, scale):
        return scale * ca.vertcat(
            ca.sin(theta_sym) * (-ca.sin(phi)),
            ca.sin(theta_sym) * ( ca.cos(phi)),
            ca.cos(theta_sym),
        )

    # Build CoM positions for each link
    # link_com[k] = arm_tip + (k * L1)*swing_dir(theta_k) + (L1/2)*swing_dir(theta_k)
    #             = arm_tip + (k + 0.5) * L1 * swing_dir_unit(theta_k)
    link_coms = []
    for k, tk in enumerate(thetas):
        link_coms.append(arm_tip + _swing_offset(tk, (k + 0.5) * L1))

    # Velocities via Jacobian
    v_arm_com   = ca.jacobian(arm_com, q) @ dq
    v_link_coms = [ca.jacobian(lc, q) @ dq for lc in link_coms]

    # Kinetic energy
    T = 0.5 * m0 * ca.dot(v_arm_com, v_arm_com) + 0.5 * I0 * dphi ** 2
    for k, (vc, dtk) in enumerate(zip(v_link_coms, dthetas)):
        T = T + 0.5 * m1 * ca.dot(vc, vc) + 0.5 * I1 * dtk ** 2

    # Potential energy (only link CoM z-heights matter; arm stays at z=0)
    V = sum(m1 * g * lc[2] for lc in link_coms)

    # Lagrangian
    Lag = T - V

    # Euler-Lagrange: mass matrix and bias forces
    dL_ddq = ca.gradient(Lag, dq)
    dL_dq  = ca.gradient(Lag, q)
    M = ca.jacobian(dL_ddq, dq)
    C = ca.jacobian(dL_ddq, q) @ dq - dL_dq

    # Generalised forces: motor torque on arm, damping on all joints
    Q = ca.vertcat(
        tau - b0 * dphi,
        *[-b1 * dtk for dtk in dthetas],
    )

    # Solve M·ddq = Q − C with regularisation
    M_reg = M + eps * ca.SX.eye(n + 1)
    ddq = ca.solve(M_reg, Q - C)

    # Explicit ODE: ẋ = [dq, ddq]
    f_expl = ca.vertcat(dq, ddq)
    f_impl = xdot - f_expl

    # Energy-based cost
    E_up   = _total_upright_potential_energy(p)
    E_hang = _total_hanging_potential_energy(p)
    energy_scale = abs(E_up - E_hang)

    total_energy = T + V
    energy_deficit = ca.fmax(0.0, E_up - total_energy)

    # NLS residuals
    # Stage: 1 energy + n angles + n velocities + 1 arm_vel + 1 input = 2n+3
    # Terminal: same minus input = 2n+2
    w_e  = float(p["w_energy_stage"])
    w_u  = float(p["w_upright_stage"])
    w_av = float(p["w_angular_velocity_stage"])
    w_pv = float(p["w_arm_velocity_stage"])
    w_in = float(p["input_regularization"])

    angle_residuals   = [ca.sqrt(2.0 * w_u)  * ca.sin(tk / 2.0) for tk in thetas]
    vel_residuals     = [ca.sqrt(w_av) * dtk for dtk in dthetas]

    stage_residual = ca.vertcat(
        ca.sqrt(w_e) * energy_deficit / energy_scale,
        *angle_residuals,
        *vel_residuals,
        ca.sqrt(w_pv) * dphi,
        ca.sqrt(w_in) * tau,
    )

    w_et  = float(p["w_energy_terminal"])
    w_ut  = float(p["w_upright_terminal"])
    w_avt = float(p["w_angular_velocity_terminal"])
    w_pvt = float(p["w_arm_velocity_terminal"])

    angle_residuals_e = [ca.sqrt(2.0 * w_ut)  * ca.sin(tk / 2.0) for tk in thetas]
    vel_residuals_e   = [ca.sqrt(w_avt) * dtk for dtk in dthetas]

    terminal_residual = ca.vertcat(
        ca.sqrt(w_et) * energy_deficit / energy_scale,
        *angle_residuals_e,
        *vel_residuals_e,
        ca.sqrt(w_pvt) * dphi,
    )

    return {
        "params":            p,
        "n_links":           n,
        "x":                 x,
        "u":                 u,
        "xdot":              xdot,
        "f_expl":            f_expl,
        "f_impl":            f_impl,
        "stage_residual":    stage_residual,
        "terminal_residual": terminal_residual,
        "energy_deficit":    energy_deficit,
        "total_energy":      total_energy,
        "energy_scale":      energy_scale,
        "E_up":              E_up,
        "E_hang":            E_hang,
        "link_coms":         link_coms,
    }


def template_model(params: Dict[str, Any] = None):
    """Build an acados AcadosModel for the Furuta pendulum."""
    if AcadosModel is None:
        raise ImportError("acados_template is not installed. Install acados first.")
    n = int((params or {}).get("n_links", 1))
    sym = build_symbolic_model(params)
    model = AcadosModel()
    model.name          = f"furuta_{n}link"
    model.x             = sym["x"]
    model.xdot          = sym["xdot"]
    model.u             = sym["u"]
    model.f_expl_expr   = sym["f_expl"]
    model.f_impl_expr   = sym["f_impl"]
    model.cost_y_expr   = sym["stage_residual"]
    model.cost_y_expr_e = sym["terminal_residual"]
    return model


def pack_state(phi: float, thetas: List[float], dphi: float,
               dthetas: List[float]) -> np.ndarray:
    """Pack scalars into the column-vector state convention."""
    return np.array([phi, *thetas, dphi, *dthetas], dtype=float).reshape(-1, 1)


def unpack_state(state: np.ndarray, n_links: int = 1) -> Tuple:
    """Unpack state vector into (phi, [theta_1..n], dphi, [dtheta_1..n])."""
    s = np.asarray(state, dtype=float).reshape(-1)
    phi    = float(s[0])
    thetas = [float(s[1 + k]) for k in range(n_links)]
    dphi   = float(s[1 + n_links])
    dthetas = [float(s[2 + n_links + k]) for k in range(n_links)]
    return phi, thetas, dphi, dthetas


def compute_arm_tip(phi: float, params: Dict[str, Any]) -> np.ndarray:
    """Return the [x, y, z] position of the arm tip for animation."""
    L0 = float(params["arm_length"])
    return np.array([L0 * np.cos(phi), L0 * np.sin(phi), 0.0])


def compute_link_joints(phi: float, thetas: List[float],
                        params: Dict[str, Any]) -> List[np.ndarray]:
    """Return list of [x,y,z] positions: [arm_tip, link1_tip, ..., linkN_tip]."""
    L1 = float(params["link_length"])
    arm_tip = compute_arm_tip(phi, params)
    points = [arm_tip]
    for k, theta in enumerate(thetas):
        prev = points[-1]
        tip = prev + L1 * np.array([
            np.sin(theta) * (-np.sin(phi)),
            np.sin(theta) * ( np.cos(phi)),
            np.cos(theta),
        ])
        points.append(tip)
    return points
