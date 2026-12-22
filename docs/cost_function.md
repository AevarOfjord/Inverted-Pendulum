# MPC Cost Function

The controller uses a nonlinear least-squares objective with stage and terminal residuals. The same objective structure is reused across link counts; only the per-link weights change.

## Objective Shape

| Term | Stage weight | Terminal weight | Purpose |
| --- | --- | --- | --- |
| Energy error | `w_energy_stage` | `w_energy_terminal` | drive the chain toward upright total energy |
| Upright angle error | `w_upright_stage` | `w_upright_terminal` | pull links toward vertical |
| Angular velocity | `w_angular_velocity_stage` | `w_angular_velocity_terminal` | damp oscillation |
| Cart position | `w_cart_position_stage` | `w_cart_position_terminal` | keep the cart near center |
| Cart velocity | `w_cart_velocity_stage` | `w_cart_velocity_terminal` | damp cart motion |
| Force input | `input_regularization` | — | penalize actuator effort |
| LQR cost-to-go | — | `terminal_lqr_scale` | account for what happens after the horizon ends |

## LQR Terminal Cost

`compute_upright_lqr_cost()` linearizes the dynamics at the upright position and solves the discrete-time Riccati equation with the same stage weights the MPC uses. The resulting matrix is the exact cost of balancing forever for the linearized system without limits. It is added to the terminal cost, scaled by `terminal_lqr_scale`, and follows the estimated link masses to first order, with each angle error expressed as a sine so it stays bounded when a link is far from upright.

## Why The Energy Term Matters

The controller does not track a hand-authored swing-up trajectory. Instead it penalizes:

```text
total_mechanical_energy - upright_energy
```

That gives one continuous objective:

- when the chain is hanging, inject energy
- when it approaches upright, stop pumping and stabilize

This is one of the main reasons the same controller structure scales across link counts without an explicit mode switch.

Pumping energy is not enough on its own from a perfectly still start, because doing nothing is also a local solution. A stored swing-up plan provides the first guess, as described in [solver_design.md](solver_design.md).

## Why `NONLINEAR_LS`

acados is configured with `NONLINEAR_LS` and `GAUSS_NEWTON`, so the objective is expressed as squared residuals rather than one arbitrary scalar expression.

That keeps the Hessian approximation well-behaved and is materially more stable for this problem class than a more aggressive exact second-order setup.

## Weight Tuning

The weight values live in [`template_model.py`](../template_model.py) and are tuned by the maintained pipeline:

- timing is searched by `make sweep-N`
- weights are tuned by `make cmaes-N` or inside `make full-N`

The general pattern is:

- heavier and longer chains need stronger terminal pull
- higher-link systems rely more on the terminal terms to arrive near balance by the end of the horizon
- the weight schedule is an important part of the `1..8` scaling story

## Source

- Cost construction and defaults: [`template_model.py`](../template_model.py)
- Full tuning flow: [docs/full_pipeline.md](full_pipeline.md)
