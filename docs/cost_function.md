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

## Why The Energy Term Matters

The controller does not track a hand-authored swing-up trajectory. Instead it penalizes:

```text
total_mechanical_energy - upright_energy
```

That gives one continuous objective:

- when the chain is hanging, inject energy
- when it approaches upright, stop pumping and stabilize

This is one of the main reasons the same controller structure scales across link counts without an explicit mode switch.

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
