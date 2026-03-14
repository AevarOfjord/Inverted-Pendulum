# Furuta (Rotary Inverted) Pendulum — MPC Controller

Model Predictive Control for a Furuta pendulum using [acados](https://github.com/acados/acados) and a C++ real-time runtime.

The arm rotates freely in the horizontal plane; the pendulum swings in the vertical plane that rotates with the arm. The controller swings the pendulum up from rest and balances it upright using energy-based stage costs.

## What's inside

| File | Purpose |
|------|---------|
| `model.py` | 3D Lagrangian dynamics (CasADi symbolic), energy cost terms, NLS residuals |
| `mpc.py` | acados OCP solver build, cache/signature management, solver configuration |
| `simulator.py` | CasADi CVODES integrator wrapper for Python-side simulation |
| `main.py` | Simulation loop, sweep infrastructure, CSV logging, 3D animation |
| `cpp_runtime/src/furuta_runtime.cpp` | C++ real-time loop using the compiled acados solver |
| `cpp_runtime/CMakeLists.txt` | CMake build for the C++ binary |
| `Makefile` | Convenience targets for the full workflow |

## Quick start

```bash
# 1. Create virtual environment and install Python dependencies
make install

# 2. Build acados (shared libs) — requires libomp via Homebrew on macOS
make build-acados-openmp       # macOS
# make build-acados-no-openmp  # Linux / macOS without libomp

# 3. Run Python simulation (generates code, runs simulation, saves GIF + CSV)
make run-python

# 4. Or run the C++ real-time loop
make run
```

## Workflow

```
make run-python              # full Python simulation
make run                     # prepare solver → build C++ → run native → postprocess
make build-native            # compile C++ binary only (runs --prepare-runtime first)
make test                    # parameter sweep (control interval × horizon)
make test-results            # analyse sweep results, generate plots
```

## Physics

State vector: **[φ, θ, φ̇, θ̇]**
- φ — arm angle in the horizontal plane (rad, unbounded)
- θ — pendulum angle from upright (rad; 0 = upright, π = hanging)
- φ̇ — arm angular velocity (rad/s)
- θ̇ — pendulum angular velocity (rad/s)

Input: **τ** — motor torque on the arm (N·m)

The 3D Lagrangian is derived symbolically by CasADi. The pendulum CoM is:

```
p_pend = arm_tip + (L₁/2) · [sin(θ)cos(φ),  sin(θ)sin(φ),  cos(θ)]
```

The cos(θ) z-component means θ = 0 is upright (+z), θ = π is hanging (−z). Coriolis and centrifugal coupling between the arm and pendulum arise naturally from the velocity Jacobian.

## Cost function

NONLINEAR_LS with Gauss-Newton Hessian approximation.

**Stage residuals (5):**
```
√w_energy  · (E_total − E_upright) / E_scale
√(2·w_angle) · sin(θ/2)          ← equivalent to 1−cos(θ)
√w_ω       · θ̇
√w_φ̇      · φ̇
√w_input   · τ
```

**Terminal residuals (4):** same minus the input term.

The energy term drives swing-up; once near the top the angle term dominates for balance. `E_upright = m₁ g L₁/2 ≈ 0.147 J`.

## Physical parameters

| Parameter | Value |
|-----------|-------|
| Arm length L₀ | 0.15 m |
| Pendulum length L₁ | 0.30 m |
| Arm mass m₀ | 0.10 kg |
| Pendulum mass m₁ | 0.10 kg |
| Torque limit | ±3.0 N·m |
| Arm velocity limit | 20 rad/s |
| Pendulum velocity limit | 30 rad/s |

## Solver settings

| Setting | Value |
|---------|-------|
| Solver type | SQP_RTI |
| QP solver | PARTIAL_CONDENSING_HPIPM |
| Integrator | IRK (4 stages, 4 steps) |
| Globalization | FIXED_STEP |
| NLP iterations per step | 1 |

## Sweep

`make test` runs a grid over control interval (10–100 ms, step 10 ms) × prediction horizon (5–75, step 5) — 150 combinations. Each combination is scored by:

```
score = norm(convergence_time_s) + norm(p95_solve_ms)
```

Combinations that miss their deadline or exceed 1.5× the arm velocity limit are filtered out. `make test-results` generates heatmaps and top-10 overlay plots.

## Dependencies

- Python ≥ 3.9
- [acados](https://github.com/acados/acados) (built from `../acados` submodule)
- `casadi`, `numpy`, `matplotlib`, `pillow`
- CMake ≥ 3.16, C++17 compiler

The acados submodule is shared with the parent cart-pendulum project at `../acados`.
