# Pendulum Dynamics Model

## Overview

The system is an N-link inverted pendulum on a cart. The cart slides along a horizontal track and is actuated by a single horizontal force. Each link is a rigid rod connected to the link below it (or to the cart pivot for the first link) by a revolute joint with viscous damping.

The model is built symbolically using [CasADi](https://web.casadi.org/) so that exact Jacobians and Hessians can be derived automatically for use by the acados solver.

---

## State Vector

The state has dimension `2 + 2 × n_links`:

```
x = [pos, θ₁, θ₂, ..., θₙ, dpos, dθ₁, dθ₂, ..., dθₙ]
```

| Symbol | Description |
|---|---|
| `pos` | Cart position (m) |
| `θᵢ` | Angle of link `i` from vertical (rad) — zero = upright |
| `dpos` | Cart velocity (m/s) |
| `dθᵢ` | Angular velocity of link `i` (rad/s) |

The angles are defined from the **upright vertical** — θ = 0 means the link points straight up, θ = π means the link hangs straight down. Initial conditions start near θ = π (hanging) with small perturbations to break symmetry.

### State layout by link count

| Links | State dim | Contents |
|:-----:|:---------:|---------|
| 1 | 4 | pos, θ₁, dpos, dθ₁ |
| 2 | 6 | pos, θ₁, θ₂, dpos, dθ₁, dθ₂ |
| 3 | 8 | pos, θ₁, θ₂, θ₃, dpos, dθ₁, dθ₂, dθ₃ |
| 4 | 10 | pos, θ₁–θ₄, dpos, dθ₁–dθ₄ |
| 7 | 16 | pos, θ₁–θ₇, dpos, dθ₁–dθ₇ |

---

## Equations of Motion

The dynamics are derived from the **Euler-Lagrange equations** using CasADi symbolic differentiation. This avoids manual derivation of the mass matrix and bias forces, which become extremely tedious for more than 2 links.

### Lagrangian

```
L = T − V
```

where `T` is the total kinetic energy and `V` is the total potential energy of all links and the cart.

For each link, the velocity of its center of mass is obtained via the Jacobian of its position with respect to the generalized coordinates `q = [pos, θ₁, ..., θₙ]`:

```
v_i = J_i(q) · dq
T_i = ½ mᵢ vᵢᵀ vᵢ + ½ Iᵢ dθᵢ²
V_i = mᵢ g yᵢ
```

where `yᵢ` is the vertical height of link `i`'s center of mass.

### Equations of Motion

From the Lagrangian, the equations of motion take the standard form:

```
M(q) · ddq = Q − C(q, dq)
```

| Symbol | Meaning |
|---|---|
| `M(q)` | Mass matrix (depends on configuration) |
| `ddq` | Generalized accelerations `[ddpos, ddθ₁, ..., ddθₙ]` |
| `Q` | Generalized forces (applied force + damping) |
| `C(q, dq)` | Coriolis and centrifugal bias forces |

The mass matrix is computed symbolically as:

```python
dL_ddq = gradient(L, dq)
M = jacobian(dL_ddq, dq)
C = jacobian(dL_ddq, q) @ dq − gradient(L, q)
```

### Generalized Forces

```
Q = [F − b_cart · dpos, −b₁ · dθ₁, ..., −bₙ · dθₙ]
```

where `F` is the horizontal cart force (the single control input), `b_cart` is cart viscous friction, and `bᵢ` are per-joint damping coefficients.

### Solving for Accelerations

```
ddq = M(q)⁻¹ · (Q − C(q, dq))
```

A small regularisation term `ε I` is added to `M(q)` before inversion to prevent numerical singularities when links are co-linear:

```
ddq = (M + ε I)⁻¹ · (Q − C)   where ε = 1e-9
```

### First-Order ODE Form

The state derivative is:

```
ẋ = [dpos, dθ₁, ..., dθₙ, ddpos, ddθ₁, ..., ddθₙ]
```

This is what acados integrates forward in time using the implicit Runge-Kutta (IRK) integrator.

---

## Physical Parameters

### Link geometry

Links get progressively shorter and lighter from bottom to top, mimicking a tapered physical chain:

| Link | Length (m) | Mass (kg) |
|:----:|:----------:|:---------:|
| 1 | 0.250 | 0.250 |
| 2 | 0.225 | 0.225 |
| 3 | 0.200 | 0.200 |
| 4 | 0.175 | 0.175 |
| 5 | 0.150 | 0.150 |
| 6 | 0.125 | 0.125 |
| 7 | 0.100 | 0.100 |

For configurations with fewer than 7 links, only the first N links are used.

Center-of-mass position is assumed to be at the midpoint of each link (`com = length / 2`). Moment of inertia uses the thin-rod approximation: `I = m l² / 12`.

### Cart

| Parameter | Value |
|---|---|
| Cart mass | 1.0 kg |
| Cart damping | 0.15 N·s/m |

### Joint damping (per configuration)

| Links | Joint damping (N·m·s/rad) |
|:-----:|--------------------------|
| 1 | [0.035] |
| 2 | [0.030, 0.025] |
| 3 | [0.030, 0.025, 0.020] |
| 4 | [0.030, 0.025, 0.020, 0.018] |
| 5–7 | Similar progression down to 0.012 |

Higher damping at the base joint reflects that the lower joints carry more load and need more stabilisation during swing-up.

---

## Why IRK as the Integrator?

The pendulum dynamics near the upright equilibrium are **stiff** — the system has both fast oscillatory modes (the upper, lighter links) and slower modes (the lower, heavier links). Explicit integrators (e.g., Runge-Kutta 4) require very small time steps to remain stable with stiff systems.

Implicit Runge-Kutta (IRK) handles stiffness by solving a nonlinear system at each integration step, which allows stable integration with the larger time steps required for real-time MPC (typically 20–50 ms).

The integrator uses 4 stages and 4 steps per control interval (`sim_method_num_stages = 4`, `sim_method_num_steps = 4`), providing 8th-order accuracy within each MPC time step.

---

## Source

Symbolic model construction: [`template_model.py`](../template_model.py) — function `build_symbolic_model()`.

Physical parameters and per-configuration defaults: [`template_model.py`](../template_model.py) — functions `_get_profile_overrides()` and `get_default_parameters()`.
