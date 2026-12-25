# Code Overview

The controller that produces every published result is written in C++. Python describes the pendulum, simulates it, runs the benchmarks and draws the videos. Python files named without a folder are in `pendulum/`.

```mermaid
flowchart TB
  P[configs/profiles.json] --> M[model.py<br>pendulum and cost]
  M --> N[native_controller.py]
  N --> C[cpp_solver/<br>controller, estimator, solver]
  C <--> R[robustness.py<br>one simulated trial]
  R --> D[data/robustness/<br>benchmark results]
  R --> V[recording.py, videos.py<br>runs and videos]
  C --> X[cpp_runtime/<br>program without Python]
  C --> G[rig/<br>physical or simulated rig]
```

## The Controller

| File | Role |
| --- | --- |
| `cpp_solver/controller.hpp`, `.cpp` | the complete control step: estimate, prediction, solve, recovery, deadline |
| `cpp_solver/state_estimator.hpp` | state, masses, friction, encoder offsets and motor delay from encoder readings |
| `cpp_solver/chain_solver.cpp`, `cpp_solver/chain_model.hpp`, `cpp_solver/simd.hpp` | the [solver](docs/chain_solver.md) and the equations of motion |
| `native_controller.py`, `chain_solver.py` | compile the C++ code on first use and call it from Python |
| `simulation.py`, `mass_estimator.py`, `state_estimator.py` | the same control step in Python, used as a reference by the tests |
| `swingup_plan.py`, `configs/swingup_plans/` | the first guess for a swing-up from rest |

## The Pendulum

| File | Role |
| --- | --- |
| `configs/profiles.json` | sizes, limits, weights and horizon for each link count |
| `model.py`, `parameters.py` | equations of motion and cost in symbolic form, and the settings |
| `simulator.py` | the ideal pendulum, simulated in 1 ms steps |
| `chain_friction.py`, `realistic_plant.py` | the pendulum with friction, encoder offsets, a late motor and pushes |

## Running And Showing It

| File | Role |
| --- | --- |
| `main.py`, `Makefile` in the top folder | the commands |
| `robustness.py`, `metrics.py` | the [benchmark](docs/robustness.md) and what counts as balanced |
| `recording.py`, `plots.py`, `drawing.py`, `videos.py` | record a run, then draw plots and videos |
| `scripts/update_tables.py` | copies benchmark results into the documentation |
| `scripts/sensor_noise_limit.py` | how much sensor noise each chain can take in theory |
| `cpp_runtime/` | a simulated swing-up in one C++ program |
| `rig/`, `hardware/`, `configs/rigs/` | the software, firmware and drawings of the [rig](docs/hardware/README.md) |

## Folders That Are Not In Git

`build/` holds the compiled controller and `results/` your own runs. `make clean` deletes both.
