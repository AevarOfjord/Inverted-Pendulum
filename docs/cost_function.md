# MPC Cost Function

## Overview

The controller minimizes a nonlinear least-squares cost over the prediction horizon. The cost is split into two parts:

- **Stage cost** — applied at every step `k = 0, 1, ..., N-1`
- **Terminal cost** — applied only at the final step `k = N`

The terminal cost has no input term (there is no force at the horizon end) and uses heavier upright weights to pull the trajectory toward a stable balance at the end of the planned window.

---

## Cost Terms

Five state-based penalties plus one input penalty:

| Term | Symbol | Stage weight | Terminal weight | Purpose |
|---|---|---|---|---|
| Energy error | `(E - E_up) / E_scale` | `w_energy_stage` | `w_energy_terminal` | Drives swing-up |
| Upright angle | `Σ (1 − cos θᵢ)` | `w_upright_stage` | `w_upright_terminal` | Penalizes deviation from vertical |
| Angular velocity | `Σ θ̇ᵢ²` | `w_angular_velocity_stage` | `w_angular_velocity_terminal` | Damps oscillations |
| Cart position | `x²` | `w_cart_position_stage` | `w_cart_position_terminal` | Keeps cart near centre |
| Cart velocity | `ẋ²` | `w_cart_velocity_stage` | `w_cart_velocity_terminal` | Damps cart motion |
| Force input | `F²` | `input_regularization` | — | Penalizes large actuator commands |

---

## The Energy Term: How Swing-Up Works

The energy term is the key to swing-up without knowing the target angle trajectory.

The controller does not plan a reference swing path. Instead, it penalizes the difference between the system's current total mechanical energy and the energy the system would have at the upright equilibrium:

```
energy_error = (kinetic + potential) − potential_energy_at_upright
```

When all pendulums hang down, `energy_error` is negative — the system has less energy than it needs to be upright. The MPC applies force to pump energy into the system. As the chain swings up and approaches the upright configuration, `energy_error → 0`, at which point the upright and angular velocity terms take over to stabilise the balance.

This two-regime behaviour (pump energy → stabilise) emerges naturally from a single continuous cost — there is no explicit mode switch.

### Energy normalisation

The energy error is divided by `energy_scale`:

```
energy_scale = |potential_energy_upright − potential_energy_hanging|
```

This removes the dependence of the weight magnitude on link count and link lengths. A heavier, longer chain has a larger energy gap, but dividing by `energy_scale` keeps the term unitless and the weight value comparable across configurations.

---

## Nonlinear Least-Squares Residuals

The acados `NONLINEAR_LS` cost type requires the cost to be expressed as a sum of squared **residuals**, not as an arbitrary scalar. This enables the Gauss-Newton Hessian approximation, which is faster and more numerically stable than an exact second-order Hessian.

The angle term is written as:

```
angle_residual = sqrt(2 · w_upright) · sin(θ / 2)
```

This is mathematically equivalent to `w_upright · (1 − cos θ)` because `2 sin²(θ/2) = 1 − cos θ`, but it is a residual that can be squared to recover the original penalty — which is what Gauss-Newton requires.

All other terms are already natural residuals (scaled square roots), so the stage and terminal residual vectors are just vertical concatenations of scaled expressions:

```
stage_residual = [
    sqrt(w_energy_stage) · energy_error / energy_scale,
    sqrt(2·w_upright_stage) · sin(θ/2),      ← one per link
    sqrt(w_angular_velocity_stage) · dθ,      ← one per link
    sqrt(w_cart_position_stage) · pos,
    sqrt(w_cart_velocity_stage) · dpos,
    sqrt(input_regularization) · F,
]
```

The terminal residual is identical except it omits the force term and uses terminal weights.

---

## Weight Values per Link Count

Weights increase with link count because longer, heavier chains require more energy and produce larger Jacobian magnitudes.

| Links | `w_energy_stage` | `w_upright_stage` | `w_upright_terminal` | `w_energy_terminal` |
|:-----:|:----------------:|:-----------------:|:--------------------:|:-------------------:|
| 1 | 12 | 2 | 20 | 6 |
| 2 | 16 | 2.5 | 30 | 8 |
| 3 | 20 | 3 | 40 | 10 |
| 4 | 24 | 3.5 | 46 | 12 |
| 5 | 28 | 4 | 52 | 14 |
| 6 | 32 | 4.5 | 58 | 16 |
| 7 | 36 | 5 | 64 | 18 |

The terminal upright weight is always substantially larger than the stage upright weight. This biases the planner to end the horizon close to vertical even when the early trajectory is still in the swing-up phase — which is what causes the chain to arc toward upright rather than just oscillate.

---

## Why No Reference Trajectory?

A classical approach would track a pre-planned swing-up trajectory (angle reference vs. time). This is unnecessary here because:

1. The energy term provides the correct gradient direction regardless of current angle
2. The physics-based energy normalisation makes the weights transferable across link counts
3. Removing the reference trajectory eliminates the need for a trajectory generation module and makes the controller self-contained

---

## Source

Cost construction: [`template_model.py`](../template_model.py) — function `build_symbolic_model()`, lines 490–525.

Per-link-count weight values: [`template_model.py`](../template_model.py) — function `_get_profile_overrides()`, lines 95–276.
