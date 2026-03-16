# Furuta Pendulum MPC

This subproject implements a Furuta (rotary inverted) pendulum controller with the same broad toolchain as the cart-pendulum project:

- CasADi for symbolic dynamics
- acados for NMPC
- optional native C++ runtime for the fast closed-loop loop

## Project Layout

| File | Purpose |
| --- | --- |
| `model.py` | Symbolic Furuta dynamics and nonlinear least-squares residuals |
| `mpc.py` | acados OCP setup, solver profile, cache handling |
| `simulator.py` | Python-side integrator wrapper |
| `main.py` | CLI, sweeps, simulation loop, CSV/logging, visualization |
| `cpp_runtime/src/furuta_runtime.cpp` | Native runtime loop |
| `Makefile` | Setup, run, sweep, and report commands |

## Quick Start

```bash
make install
make build-acados-openmp    # macOS with Homebrew libomp
make build-native

make run-python             # pure Python simulation path
make run                    # prepare runtime -> build native -> run -> postprocess
```

## Current Workflow

```bash
make run-python      # full Python simulation
make run             # full native workflow
make run-native      # alias of make run
make build-native    # compile native runtime
make test            # 150-point control-interval × horizon sweep
make test-results    # re-score an existing sweep and regenerate visuals
```

The active sweep is 2D:

- control interval: `10 ms` to `100 ms`
- horizon: `5` to `75`
- total combinations: `150`

## Model Summary

State:

```text
[phi, theta, dphi, dtheta]
```

- `phi`: arm angle in the horizontal plane
- `theta`: pendulum angle from upright
- `dphi`: arm angular velocity
- `dtheta`: pendulum angular velocity

Input:

```text
tau
```

motor torque applied to the arm.

## Cost Structure

The Furuta controller also uses `NONLINEAR_LS` with Gauss-Newton.

Stage terms include:

- energy error
- upright angle error
- pendulum angular velocity
- arm angular velocity
- input effort

The same general idea applies as in the cart-pendulum system:

- energy terms handle swing-up
- upright terms dominate near the top

## Output Files

The Furuta workflow writes:

- best-run outputs under `rotary_pendulum/data/`
- sweep reports and plots under `rotary_pendulum/data/tests/`

## Dependencies

- Python 3.9+
- CMake 3.16+
- acados from the shared `../acados` checkout
- `casadi`, `numpy`, `matplotlib`, `pillow`

## Note

This README is Furuta-specific. For the cart-pendulum sweep workflow, command naming, ranking modes, and current per-link winners, use the top-level [README](../README.md) and [docs](../docs/sweep_results.md).
