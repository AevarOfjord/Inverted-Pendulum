# Pendulum Dynamics Model

## Overview

The system is an N-link inverted pendulum on a cart.

- The cart moves horizontally.
- Each link is a rigid rod with a revolute joint.
- One horizontal force drives the entire chain through the cart.

The model is built symbolically in CasADi so Jacobians and related derivatives can be generated automatically for acados.

## State Layout

The state dimension is:

```text
2 + 2 × n_links
```

with the layout:

```text
[pos, theta_1, ..., theta_n, dpos, dtheta_1, ..., dtheta_n]
```

Angles are measured from the upright vertical:

- `theta = 0` means upright
- `theta = pi` means hanging downward

## Dynamics

The equations are derived from the Euler-Lagrange formulation.

At a high level:

```text
M(q) ddq = Q - C(q, dq)
```

where:

- `M(q)` is the mass matrix
- `C(q, dq)` contains Coriolis and centrifugal terms
- `Q` contains the cart force and damping forces

The solver then converts this second-order system into the first-order state derivative needed by the integrator.

## Physical Structure

The default profiles use uniform links: all links share the same length (0.25 m) and mass (0.25 kg). The cart has a mass of 1.0 kg and travels on a ±1.5 m track (3 m total).

## Numerical Treatment

- The model is built symbolically in CasADi.
- acados integrates it with `IRK`.
- A tiny diagonal regularization is added before inverting the mass matrix to avoid pathological singular configurations.

## Per-Link Defaults

Per-link parameter sets in [template_model.py](../template_model.py) define:

- masses
- lengths
- damping
- default horizon and time step
- cost weights
- initial conditions
- labels and output filenames

## Source

- Dynamics model: [template_model.py](../template_model.py)
- Solver setup: [template_mpc.py](../template_mpc.py)
