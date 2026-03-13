# MPC Solver Design

## Overview

The controller uses [acados](https://docs.acados.org/) to solve a Nonlinear Model Predictive Control (NMPC) problem at every control step. The solver must plan an optimal force trajectory over a prediction horizon in real time — before the next control step arrives.

Two solver configurations are used depending on the number of pendulum links. The boundary is at **4 links**, driven by numerical stability requirements during swing-up.

---

## The Two Profiles

### Profile A — SQP_RTI (1–3 links)

**Priority: speed**

Real-Time Iteration (RTI) takes exactly **one NLP solver step** per control interval and moves on immediately, regardless of whether the solution has fully converged. This is fast enough for sub-millisecond solve times but only works when the optimization landscape is well-behaved enough that a single step produces a good control action.

| Parameter | Value | Purpose |
|---|---|---|
| `nlp_solver_type` | `SQP_RTI` | Single-step RTI scheme |
| `nlp_solver_max_iter` | 1 | Hard limit of 1 NLP iteration |
| `globalization` | `FIXED_STEP` | Full step taken unconditionally — no line search |
| `globalization_line_search_use_sufficient_descent` | 0 | Off |
| `levenberg_marquardt` | 1e-3 | Light Hessian regularization |
| `qp_solver_iter_max` | 200 | Max inner QP iterations |
| `qp_solver_cond_N` | 10 | Partial condensing block size |
| `tol` | 1e-4 | NLP optimality tolerance |

### Profile B — Full SQP (4–7 links)

**Priority: robustness**

Full Sequential Quadratic Programming runs **up to 4 NLP iterations** per control step, with a merit-function line search that backtracks when a step would violate constraints or worsen the objective. This is slower but handles the highly nonlinear dynamics of longer chains without numerical failure.

| Parameter | Value | Purpose |
|---|---|---|
| `nlp_solver_type` | `SQP` | Full iterative SQP scheme |
| `nlp_solver_max_iter` | 4 | Up to 4 NLP iterations per step |
| `globalization` | `MERIT_BACKTRACKING` | Line search — step size reduced if necessary |
| `globalization_line_search_use_sufficient_descent` | 1 | Enforces Armijo condition |
| `levenberg_marquardt` | 1e-2 | 10× stronger Hessian regularization |
| `qp_solver_iter_max` | 400 | More headroom for harder QP subproblems |
| `qp_solver_cond_N` | 8 | Partial condensing block size |
| `tol` | 1e-4 | NLP optimality tolerance |
| `reset_full_guess_on_failure` | `True` | Fallback: reset warm-start if solve fails |

---

## Shared Settings (Both Profiles)

| Parameter | Value | Purpose |
|---|---|---|
| `qp_solver` | `PARTIAL_CONDENSING_HPIPM` | QP backend — condensing reduces problem size before passing to HPIPM |
| `hessian_approx` | `GAUSS_NEWTON` | Positive-semidefinite Hessian approximation — faster and stabler than exact Hessian |
| `cost_type` | `NONLINEAR_LS` | Nonlinear least-squares cost formulation |
| `regularize_method` | `CONVEXIFY` | Projects indefinite Hessian blocks to positive semidefinite |
| `integrator_type` | `IRK` | Implicit Runge-Kutta integrator for stiff dynamics |

---

## Why the Split at 4 Links?

### State dimension grows with link count

The state vector has dimension `2 + 2 × n_links`:

| Links | State dim | Variables |
|---|---|---|
| 1 | 4 | cart pos/vel + 1 angle + 1 angular vel |
| 2 | 6 | cart pos/vel + 2 angles + 2 angular vels |
| 3 | 8 | cart pos/vel + 3 angles + 3 angular vels |
| 4 | 10 | cart pos/vel + 4 angles + 4 angular vels |
| 7 | 16 | cart pos/vel + 7 angles + 7 angular vels |

### Coupling grows nonlinearly

Each additional link couples into all downstream links through kinematics. The Jacobian and Hessian of the dynamics become increasingly dense and nonlinear. For a single-link pendulum, the dynamics near the unstable equilibrium are mildly nonlinear. For a 7-link chain during swing-up, they are highly nonlinear — each link is at an arbitrary angle while being driven by the cart and pulled by gravity and the links above and below it.

### The failure mode: HPIPM MINSTEP

With RTI and a fixed step, the inner QP solver (HPIPM) occasionally cannot find a step small enough to maintain feasibility during the most nonlinear part of swing-up. This causes an **HPIPM MINSTEP error** — the solver reports failure and returns a potentially poor control action.

For 1–3 links, this never happens in practice. For 4+ links, it happens reliably during swing-up without the SQP profile's safeguards:

- **Merit backtracking** reduces the step size until constraints are satisfied
- **Higher regularization** keeps the Hessian positive definite even when the dynamics Jacobian is poorly conditioned
- **Higher QP iteration limit** gives HPIPM enough headroom to solve the harder QP subproblems
- **`reset_full_guess_on_failure`** provides a last-resort recovery: if a solve still fails, the warm-start guess is discarded and the next step starts fresh

### Why not use SQP for all link counts?

The multiple-iteration SQP takes 10–100× longer per step than RTI. For 1–3 links, the robustness is unnecessary and the speed cost is significant — RTI at sub-millisecond solve times is what makes these configurations hardware-feasible at short control intervals.

---

## Effect on Real-Time Feasibility

The solve time difference is substantial:

| Links | Solver | Typical avg solve | Typical max solve |
|---|---|---|---|
| 1 | SQP_RTI | ~0.7 ms | ~2 ms |
| 2 | SQP_RTI | ~1.2 ms | ~4 ms |
| 3 | SQP_RTI | ~2.3 ms | ~8 ms |
| 4 | SQP | ~17 ms | ~60 ms |
| 5 | SQP | ~48 ms | ~150 ms |
| 6 | SQP | ~112 ms | ~300 ms |
| 7 | SQP | ~343 ms | ~600 ms |

For 5–7 links, max solve times exceed typical hardware control intervals, making real-time deployment challenging without dedicated hardware or longer control intervals.

---

## Source

Solver profile selection: [`template_mpc.py`](../template_mpc.py) — function `_solver_profile()`, lines 27–66.
