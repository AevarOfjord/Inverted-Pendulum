"""Regression tests for the manual multibody dynamics assembly."""

from __future__ import annotations

import casadi as ca
import numpy as np
import pytest

from template_model import build_symbolic_model, get_default_parameters


def _reference_lagrangian_terms(params):
    """Rebuild the pre-R14 dynamics path for numerical equivalence checks."""
    n_links = params.n_links
    pos = ca.SX.sym("pos")
    theta = ca.SX.sym("theta", n_links, 1)
    dpos = ca.SX.sym("dpos")
    dtheta = ca.SX.sym("dtheta", n_links, 1)
    x = ca.vertcat(pos, theta, dpos, dtheta)
    cart_acceleration = ca.SX.sym("cart_acceleration", 1, 1)
    u = ca.vertcat(cart_acceleration)

    q = ca.vertcat(pos, theta)
    dq = ca.vertcat(dpos, dtheta)

    current_joint = ca.vertcat(pos, 0.0)
    kinetic_energy = 0.5 * params.m_cart * dpos ** 2
    potential_energy = 0.0

    for idx in range(n_links):
        direction = ca.vertcat(ca.sin(theta[idx]), ca.cos(theta[idx]))
        com_position = current_joint + float(params.com_positions[idx]) * direction
        current_joint = current_joint + float(params.link_lengths[idx]) * direction

        velocity = ca.jacobian(com_position, q) @ dq
        kinetic_energy += 0.5 * float(params.link_masses[idx]) * ca.dot(velocity, velocity)
        kinetic_energy += 0.5 * float(params.link_inertias[idx]) * dtheta[idx] ** 2
        potential_energy += float(params.link_masses[idx] * params.g) * com_position[1]

    lagrangian = kinetic_energy - potential_energy
    dL_ddq = ca.gradient(lagrangian, dq)
    dL_dq = ca.gradient(lagrangian, q)
    mass_matrix = ca.jacobian(dL_ddq, dq)
    bias_forces = ca.jacobian(dL_ddq, q) @ dq - dL_dq

    damping_forces = ca.diag(ca.DM(params.joint_damping)) @ dtheta
    regularized_lower_mass = mass_matrix[1:, 1:] + params.mass_matrix_regularization * ca.SX.eye(n_links)
    lower_rhs = -damping_forces - bias_forces[1:] - mass_matrix[1:, 0] * cart_acceleration
    ddtheta = ca.solve(regularized_lower_mass, lower_rhs)
    ddq = ca.vertcat(cart_acceleration, ddtheta)
    derived_force = (
        mass_matrix[0, 0] * cart_acceleration
        + mass_matrix[0, 1:] @ ddtheta
        + bias_forces[0]
        + params.cart_damping * dpos
    )
    f_expl = ca.vertcat(dpos, dtheta, ddq[0], ddq[1:])

    return ca.Function(
        f"reference_terms_{n_links}",
        [x, u],
        [f_expl, mass_matrix, bias_forces, kinetic_energy + potential_energy, derived_force],
    )


@pytest.mark.parametrize("n_links", [1, 3, 5, 7])
def test_manual_multibody_matches_lagrangian_reference(n_links):
    params = get_default_parameters(n_links)
    symbolic = build_symbolic_model(params)
    candidate = ca.Function(
        f"candidate_terms_{n_links}",
        [symbolic["x"], symbolic["u"]],
        [symbolic["f_expl"], symbolic["mass_matrix"], symbolic["bias_forces"], symbolic["total_energy"], symbolic["derived_force"]],
    )
    reference = _reference_lagrangian_terms(params)

    rng = np.random.default_rng(100 + n_links)
    for _ in range(5):
        state = rng.normal(size=(params.state_size, 1))
        state[0, 0] *= 0.2
        state[1 : 1 + n_links, 0] *= 0.5
        state[1 + n_links, 0] *= 0.5
        state[2 + n_links :, 0] *= 0.5
        control = np.array([[rng.normal(scale=0.5 * params.cart_acceleration_limit)]], dtype=float)

        candidate_values = candidate(state, control)
        reference_values = reference(state, control)

        for lhs, rhs in zip(candidate_values, reference_values):
            np.testing.assert_allclose(
                np.asarray(lhs, dtype=float),
                np.asarray(rhs, dtype=float),
                rtol=1.0e-9,
                atol=1.0e-9,
            )


def test_zero_state_zero_acceleration_is_equilibrium():
    params = get_default_parameters(3)
    symbolic = build_symbolic_model(params)
    candidate = ca.Function("candidate_zero_eq", [symbolic["x"], symbolic["u"]], [symbolic["f_expl"], symbolic["derived_force"]])

    state = np.zeros((params.state_size, 1), dtype=float)
    control = np.zeros((1, 1), dtype=float)
    f_expl, derived_force = candidate(state, control)

    np.testing.assert_allclose(np.asarray(f_expl, dtype=float), 0.0, atol=1.0e-10)
    np.testing.assert_allclose(np.asarray(derived_force, dtype=float), 0.0, atol=1.0e-10)
