# MPC Cost Function

## Overview

The controller uses a nonlinear least-squares cost with:

- stage terms applied at every prediction step
- heavier terminal terms applied at the end of the horizon

The result is an energy-based swing-up objective that naturally transitions into an upright-balance objective without an explicit mode switch.

## Cost Terms

| Term | Stage weight | Terminal weight | Purpose |
| --- | --- | --- | --- |
| Energy error | `w_energy_stage` | `w_energy_terminal` | Pump the system toward the upright energy level |
| Upright angle error | `w_upright_stage` | `w_upright_terminal` | Pull links toward vertical |
| Angular velocity | `w_angular_velocity_stage` | `w_angular_velocity_terminal` | Dampen oscillation |
| Cart position | `w_cart_position_stage` | `w_cart_position_terminal` | Keep the cart near center |
| Cart velocity | `w_cart_velocity_stage` | `w_cart_velocity_terminal` | Dampen cart motion |
| Force input | `input_regularization` | — | Penalize actuator effort |

## Why The Energy Term Matters

The controller does not track a hand-authored swing-up trajectory.

Instead it penalizes:

```text
total_mechanical_energy - upright_energy
```

That gives the optimizer a continuous objective:

- when the chain is hanging, inject energy
- when it approaches upright, stop pumping and stabilize

This is the core reason the same controller structure works from 1 to 7 links.

## Why `NONLINEAR_LS`

acados is configured with `NONLINEAR_LS` and `GAUSS_NEWTON`, so the cost is expressed as squared residuals rather than as one arbitrary scalar expression.

That keeps the Hessian approximation positive semidefinite and is much more stable than an exact second-order Hessian for this class of problem.

## Weight Scaling

The per-link defaults live in [template_model.py](../template_model.py). The general pattern is:

- heavier / longer chains get stronger energy terms
- terminal upright weights are much larger than stage upright weights
- higher-link systems need enough terminal pull to arrive near balance by the end of the horizon

## Source

- Cost construction: [template_model.py](../template_model.py)
- Per-link default weights: [template_model.py](../template_model.py)
