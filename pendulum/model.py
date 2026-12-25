from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Mapping, Optional, Tuple

import casadi as ca
import numpy as np

from pendulum.parameters import SimulationConfig, SimulationParams
from pendulum.runtime_env import configure_project_environment

configure_project_environment()

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROFILES_PATH = PROJECT_ROOT / "configs" / "profiles.json"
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


def _load_profile(n_links: int) -> Dict[str, Any]:
    """Return the stored chain, limits, weights and timing for one link count."""
    profiles = json.loads(PROFILES_PATH.read_text(encoding="utf-8"))
    if str(n_links) not in profiles:
        raise ValueError(f"Unsupported pendulum count: {n_links}. {PROFILES_PATH} has {', '.join(profiles)}.")
    profile: Dict[str, Any] = profiles[str(n_links)]
    return profile


def _compute_configuration_potential(theta: np.ndarray, params: Mapping[str, Any]) -> float:
    """Potential energy for a static angle configuration."""
    _, com_positions = _compute_numpy_kinematics(0.0, theta, params)
    gravity = float(_param_value(params, "g"))
    link_masses = np.asarray(_param_value(params, "link_masses"), dtype=float)
    return float(sum(mass * gravity * position[1] for mass, position in zip(link_masses, com_positions)))


def _finalize_parameters(user_params: Dict[str, Any]) -> SimulationParams:
    """Normalize array-valued parameters and compute derived quantities."""
    raw = dict(user_params)
    n_links = int(raw["n_links"])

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
        m_cart=float(raw["m_cart"]),
        cart_damping=float(raw["cart_damping"]),
        cart_position_limit=float(raw["cart_position_limit"]),
        cart_velocity_limit=float(raw["cart_velocity_limit"]),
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
        state_size=get_state_size(n_links),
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
    }
    common_params.update(_load_profile(n_links))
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
        "kinetic_energy": kinetic_energy,
        "potential_energy": potential_energy,
        "q": q,
        "dq": dq,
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

    # Steadies the symbolic factorization.  Far below the link inertias, so the motion is unchanged.
    regularized_mass = mass_matrix + params.mass_matrix_regularization * ca.SX.eye(n_links + 1)
    net_forces = generalized_forces - bias_forces
    ddq = ca.solve(regularized_mass, net_forces)

    total_energy = kinetic_energy + potential_energy
    upright_potential_energy = ca.substitute(potential_energy, theta, ca.SX.zeros(n_links))
    energy_error = total_energy - upright_potential_energy

    # Least-squares residuals, as the solver uses them.  sin(theta / 2) squared is
    # (1 - cos(theta)) / 2, so the angle term is smooth and largest when hanging.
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
        "f_expl": f_expl,
        "mass_matrix": mass_matrix,
        "bias_forces": bias_forces,
        "regularized_mass": regularized_mass,
        "net_forces": net_forces,
        "stage_residual": stage_residual,
        "terminal_residual": terminal_residual,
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
