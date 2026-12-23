# Pendulum Dynamics Model

The plant is an N-link inverted pendulum mounted on a cart and driven by a single horizontal force input.

## Scope

The code path supports `1..8` links. The same symbolic model structure is reused across link counts, with per-link defaults controlling masses, lengths, damping, timing, and weights.

## State Layout

The state dimension is:

```text
2 + 2 * n_links
```

with the layout:

```text
[pos, theta_1, ..., theta_n, dpos, dtheta_1, ..., dtheta_n]
```

Angles are measured from the upright vertical:

- `theta = 0` means upright
- `theta = pi` means hanging downward

## Dynamics Form

The equations are derived from an Euler-Lagrange formulation:

```text
M(q) ddq = Q - C(q, dq)
```

Where:

- `M(q)` is the mass matrix
- `C(q, dq)` contains Coriolis and centrifugal terms
- `Q` contains the cart force and damping terms

The second-order system is then converted into the first-order state derivative required by the acados integrator.

## Physical Defaults

The maintained default profiles assume:

- cart mass: `1.0 kg`
- uniform link length: `0.25 m`
- uniform link mass: `0.25 kg`
- track half-length: `1.5 m`

Per-link overrides in [`template_model.py`](../template_model.py) then define timing, damping, cost weights, and initial conditions for each supported link count.

## Numerical Treatment

- the model is built symbolically in CasADi
- acados integrates it with explicit RK4 up to 5 links and with `IRK` above that
- one mass scale per link is a runtime parameter, so the controller can follow its mass estimate
- a small diagonal regularization is added before mass-matrix inversion to avoid pathological singular configurations

## Why This Matters For Launch

The notable part of the project is not just that it solves one pendulum. It reuses one symbolic modeling path across the whole `1..8` link range while keeping the same controller structure and tuning pipeline.

## Source

- Dynamics model: [`template_model.py`](../template_model.py)
- Solver construction: [`template_mpc.py`](../template_mpc.py)
