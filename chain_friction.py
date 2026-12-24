"""Equations of motion with everything about a real chain that a parts list does not tell.

``template_model`` describes the chain with nominal numbers.  Here the masses, the damping
and dry friction are inputs, so that a simulated plant can differ from the nominal model
and ``state_estimator.py`` can find out by how much.

Dry friction resists motion with its full strength above a threshold speed, and fades out
below it.  A long chain only balances if the controller knows that threshold well, so it is one
of the unknowns.  The controller and the simulated plant use different curves around it, because
nobody would know the exact one of a real chain.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable

import casadi as ca
import numpy as np

from params_schema import SimulationParams
from template_model import build_symbolic_model

# Threshold speeds assumed before any motion is seen.
NOMINAL_CART_FRICTION_SPEED_M_S = 0.015
NOMINAL_JOINT_FRICTION_SPEED_RAD_S = 0.07


def model_friction_curve(relative_speed: Any) -> Any:
    """Return the share of the full dry friction at this multiple of the threshold speed.

    The controller's model uses this curve, also in cpp_solver/chain_model.hpp.
    """
    return relative_speed / ca.sqrt(ca.sqrt(1.0 + relative_speed**4))


def joint_matrix(n_links: int) -> np.ndarray:
    """Return the matrix from absolute link angles to joint angles (each link relative to the one below)."""
    return np.eye(n_links) - np.eye(n_links, k=-1)


@dataclass(frozen=True)
class ChainUnknowns:
    """What differs between chains of the same design.  ``vector()`` is the order the dynamics take."""

    mass_scale: np.ndarray
    cart_damping_scale: float
    joint_damping_scale: np.ndarray
    cart_dry_friction_n: float
    joint_dry_friction_nm: np.ndarray
    cart_friction_speed_m_s: float = NOMINAL_CART_FRICTION_SPEED_M_S
    joint_friction_speed_rad_s: float = NOMINAL_JOINT_FRICTION_SPEED_RAD_S

    @classmethod
    def nominal(cls, n_links: int) -> ChainUnknowns:
        return cls(np.ones(n_links), 1.0, np.ones(n_links), 0.0, np.zeros(n_links))

    @classmethod
    def from_vector(cls, vector: np.ndarray) -> ChainUnknowns:
        n = (len(vector) - 4) // 3
        return cls(
            vector[:n], float(vector[n]), vector[n + 1 : 2 * n + 1], float(vector[2 * n + 1]), vector[2 * n + 2 : -2],
            float(np.exp(vector[-2])), float(np.exp(vector[-1])),
        )

    def vector(self) -> np.ndarray:
        return np.concatenate((
            self.mass_scale, [self.cart_damping_scale], self.joint_damping_scale,
            [self.cart_dry_friction_n], self.joint_dry_friction_nm,
            np.log([self.cart_friction_speed_m_s, self.joint_friction_speed_rad_s]),
        ))


def build_chain_dynamics(
    params: SimulationParams, curve: Callable[[Any], Any],
) -> tuple[ca.Function, ca.Function]:
    """Return two functions of (state, force, unknowns, horizontal push on the cart and on
    each link's far end).

    ``curve`` gives the share of the full dry friction at a multiple of the threshold speed.

    The first gives the state derivative, the second also its Jacobian by (state, unknowns, push).
    """
    n = params.n_links
    symbolic: dict[str, Any] = build_symbolic_model(params.with_overrides(estimate_link_masses=True, terminal_lqr_scale=0.0))
    x, u, masses = symbolic["x"], symbolic["u"], symbolic["p"]
    theta, cart_speed, rates = x[1 : 1 + n], x[1 + n], x[2 + n :]
    cart_damping, cart_dry = ca.SX.sym("cart_damping"), ca.SX.sym("cart_dry")
    joint_damping, joint_dry = ca.SX.sym("joint_damping", n), ca.SX.sym("joint_dry", n)
    log_cart_speed, log_joint_speed = ca.SX.sym("log_cart_speed"), ca.SX.sym("log_joint_speed")
    unknowns = ca.vertcat(masses, cart_damping, joint_damping, cart_dry, joint_dry, log_cart_speed, log_joint_speed)
    push = ca.SX.sym("push", n + 1)

    joints = ca.DM(joint_matrix(n))
    dry_torque = joints.T @ (joint_dry * curve((joints @ rates) / ca.exp(log_joint_speed)))
    push_torque = ca.vertcat(*[
        float(params.link_lengths[link]) * ca.cos(theta[link]) * ca.sum1(push[1 + link :]) for link in range(n)
    ])
    extra = ca.vertcat(
        ca.sum1(push) - (cart_damping - 1.0) * params.cart_damping * cart_speed
        - cart_dry * curve(cart_speed / ca.exp(log_cart_speed)),
        push_torque - dry_torque - (joint_damping - 1.0) * ca.DM(np.asarray(params.joint_damping, dtype=float)) * rates,
    )
    mass, forces = symbolic["regularized_mass"], symbolic["net_forces"] + extra
    diagonal, upper, permutation = ca.ldl(mass)
    acceleration = ca.ldl_solve(forces, diagonal, upper, permutation)
    velocity = x[n + 1 :]
    derivative = ca.vertcat(velocity, acceleration)

    # Differentiate M a = r itself, which reuses one factorization for every column.
    held = ca.SX.sym("acceleration", n + 1)
    variables = ca.vertcat(x, unknowns, push)
    right_side = ca.substitute(ca.jacobian(forces - mass @ held, variables), held, acceleration)
    jacobian = ca.vertcat(
        ca.densify(ca.jacobian(velocity, variables)), ca.ldl_solve(ca.densify(right_side), diagonal, upper, permutation),
    )
    arguments = [x, u, unknowns, push]
    return (
        ca.Function("chain_dynamics", arguments, [derivative], {"cse": True}),
        ca.Function("chain_dynamics_jacobian", arguments, [derivative, jacobian], {"cse": True}),
    )
