# Architecture

This document describes the maintained execution paths, the ownership of the main modules, and the current artifact layout used by the launch-ready workflow.

## Layers

The repo has two execution layers. They share the generated acados artifacts when the Python side runs with `PENDULUM_SOLVER=acados`; by default it uses the project's own solver instead:

```text
┌────────────────────────────────────────────────────────────┐
│ Python orchestration                                      │
│ main.py -> simulation.py / sweep.py                       │
│ template_model.py -> symbolic CasADi dynamics             │
│ template_mpc.py   -> acados OCP construction and cache    │
│ template_simulator.py -> 1 kHz plant simulator            │
└───────────────────────────────┬────────────────────────────┘
                                │ generates and loads
                                ▼
┌────────────────────────────────────────────────────────────┐
│ Native runtime                                            │
│ cpp_runtime/src/pendulum_runtime.cpp                      │
│ Reads runtime_config.json, runs cpp_solver/controller.cpp │
│ Same closed-loop logic, without Python or acados          │
└────────────────────────────────────────────────────────────┘
```

## Module Responsibilities

| File | Role |
| --- | --- |
| `main.py` | CLI entry point and workflow dispatch |
| `simulation.py` | one closed-loop run plus canonical result publication |
| `sweep.py` | timing sweep execution, analysis, revalidation, showdown, compare flows |
| `template_model.py` | symbolic N-link dynamics and per-link default parameters |
| `template_mpc.py` | acados solver construction, cache signature, runtime overrides |
| `chain_solver.py`, `cpp_solver/` | the project's own MPC solver, used by default in Python-side runs |
| `template_simulator.py` | 1 kHz plant simulator used by Python-side execution |
| `mass_estimator.py` | online estimate of the link masses from the measured motion |
| `state_estimator.py` | estimate of the state, masses, friction, encoder offsets and motor delay from encoder readings |
| `chain_friction.py` | equations of motion with masses, damping, dry friction and pushes as inputs |
| `realistic_plant.py` | simulated chain with friction errors, encoder offsets, a late motor and pushes |
| `swingup_plan.py` | offline swing-up plans used as the first solver guess |
| `robustness.py` | success-rate benchmark over random starts and mass errors |
| `scoring.py` | feasibility gating and ranking for sweep rows |
| `metrics.py` | convergence, timing, and trajectory summary metrics |
| `defaults_updater.py` | writes selected timing and weight settings into `configs/profiles.json` |
| `scripts/update_readme.py` | refreshes the robustness, published-run and sweep tables in maintained docs |
| `cpp_solver/controller.hpp`, `native_controller.py` | the complete controller in C++, its settings file and its Python binding |
| `cpp_solver/state_estimator.hpp` | the state estimator in C++, the counterpart of `state_estimator.py` |
| `cpp_runtime/` | native closed-loop program around the C++ controller |
| `rig/` | swing-up on a physical or simulated rig: communication, controller, measurements, benchmark |
| `hardware/` | custom parts and microcontroller program of the [first rig](docs/hardware/README.md) |

## Execution Flows

### `make run-3`

```text
Makefile
  -> main.py --links 3 --prepare-runtime
  -> main.py --links 3 --run-all-modes
       -> simulation.py executes Non Real Time Feasible
       -> simulation.py executes Real Time Feasible
       -> sweep.py ranks the two results if both are scoreable
       -> canonical artifacts published under data/3 Pendulums/Results/
```

`run-N` is the safest high-level command for one link count because it regenerates runtime assets from the current profile before simulation.

### `make sweep-3`

```text
Makefile
  -> main.py --links 3 --sweep-control-intervals ...
       -> sweep.py runs the timing grid in parallel
       -> raw results written under data/3 Pendulums/Tuning/Sweep/
  -> main.py --links 3 --analyze-sweep-results
       -> scoring.py applies feasibility gates and ranking
       -> top candidates rerun serially for cleaner timing data
       -> reports, plots, and recommendation rows are regenerated
```

### `make full-3`

```text
purge
  -> PreSweep snapshot and sweep
  -> CMA-ES on the selected timing pair
  -> PostSweep snapshot and sweep
  -> showdown between top candidates from both passes
  -> final results publication
  -> make update
```

`full-N` is the maintained end-to-end tuning pipeline and the canonical path for producing new public results.

### `make compare-3`

```text
snapshot current profiles.json
  -> sweep current tuned profile into Compare/Updated
  -> restore code defaults for the selected link count
  -> sweep defaults into Compare/Restore
  -> generate comparison report
  -> restore the original profiles.json snapshot
```

The compare flow is intentionally state-restoring: it compares tuned settings against defaults, then returns the repo to the pre-command profile state.

## Configuration Ownership

| File | Purpose |
| --- | --- |
| `configs/profiles.json` | live per-link timing, weight, and solver settings used by `run-N`, `sweep-N`, and `full-N` |
| `configs/swingup_plans/` | one stored swing-up plan per link count, made by `make plan-N` |
| `configs/default.toml` | fallback CLI defaults for sweep ranges and related settings; not the main tuned-profile store |
| `c_generated_code/` | generated acados solver artifacts and per-run runtime configuration |

The main tuning state lives in `configs/profiles.json`. `update` does not edit that file; it regenerates docs tables and cross-system plots.

## Output Layout

```text
data/
  robustness/
    <N>_link.json
  rig/
    <N>_link.json
  <N> Pendulum(s)/
    Results/
      Feasible/
      Nonfeasible/
      control_interval_comparison.gif
    Tuning/
      Sweep/
        Feasible/
        Nonfeasible/
        PreSweep/
        PostSweep/
        Showdown/
      CMA-ES/
        best_result.json
        best_result.md

c_generated_code/
  pendulum_<N>link_ocp/
    runtime_config.json
```

`Results/` contains the public-facing canonical outputs. `Tuning/Sweep/` contains the detailed search and revalidation artifacts that produced those results.

## Design Choices

### 1 kHz Physics, Variable MPC Interval

The plant simulator runs at a fixed `1 ms` physics step while the controller can operate at larger control intervals. This keeps the physics resolution consistent while letting the sweep compare real-time pressure across different solver budgets.

### Commands Take Effect One Interval Later

A command computed during one control interval is applied in the next, and the controller predicts the state for that moment. This holds in `simulation.py`, `robustness.py` and the C++ runtime. See [solver design](docs/solver_design.md).

### Two Runtime Paths

- the Python path is the orchestration and reporting path
- the native C++ path is the timing-sensitive execution path

The Python path uses the [chain solver](docs/chain_solver.md) by default, and the native runtime always does. Set `PENDULUM_SOLVER=acados` to run the Python path on acados instead.

### Feasible-First Ranking

The repo keeps both `Real Time Feasible` and `Non Real Time Feasible` results because they answer different questions:

- can this controller meet the real-time budget?
- how good is the controller if the budget is removed?

When the unconstrained result is also deadline-safe and scores better, it can be promoted into the feasible winner. Otherwise the feasible result remains the public deployability-oriented winner.

## Related Docs

- [Solver design](docs/solver_design.md)
- [Robustness benchmark](docs/robustness.md)
- [Launch overview](docs/launch_overview.md)
- [Full pipeline guide](docs/full_pipeline.md)
- [Sweep methodology](docs/sweep_methodology.md)
- [Hardware deployment notes](docs/hardware_deployment.md)
- [Building a rig](docs/hardware/README.md)
