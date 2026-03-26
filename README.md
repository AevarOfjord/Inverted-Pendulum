# N-Link Inverted Pendulum on a Cart

Nonlinear Model Predictive Control for swing-up and balance of `1..8` linked inverted pendulums on a cart. The stack combines CasADi-based symbolic dynamics, acados-generated nonlinear MPC solvers, a native C++ runtime for closed-loop execution, and an automated sweep plus CMA-ES tuning pipeline.

<p align="center">
  <img src="data/6%20Pendulums/Results/Nonfeasible/sextuple_inverted_pendulum.gif" alt="6-link inverted pendulum swing-up" width="700">
</p>

## What This Repo Covers

- symbolic N-link cart-pendulum dynamics built once and reused across link counts
- real-time-oriented NMPC runs under a fixed control-interval deadline
- quality-oriented NMPC runs with the deadline removed
- grid sweeps over control interval and horizon, followed by serial revalidation
- CMA-ES tuning of stage and terminal weights at the selected timing
- a native C++ runtime that reuses the same generated acados artifacts as the Python path

## Launch Status

- **1 to 3 links**: comfortably real-time safe in simulation and the strongest candidates for future hardware deployment.
- **4 to 5 links**: some tuned profiles can be real-time safe in simulation, but they still need careful transient analysis and should be described as promising rather than proven hardware controllers.
- **6 to 7 links**: useful quality-only results exist, but current winners are not real-time safe under the enforced deadline.
- **8 links**: the code path exists, but it should be treated as an aspirational upper bound rather than a solved control problem.

## Terminology

- **Real Time Feasible**: the solver must finish inside the control interval with zero missed deadlines.
- **Non Real Time Feasible**: the solver is allowed to run unconstrained, so the result shows best achievable control quality rather than deployability.
- **Real-time deployable**: stronger than real-time safe in simulation. It implies real hardware validation, which this repo does **not** claim yet.

## Quick Start

### Prerequisites

- Python 3.9+
- CMake 3.16+
- C/C++ compiler
- Git with submodule support
- on macOS: `brew install libomp`

### Installation

```bash
git clone --recurse-submodules https://github.com/AevarOfjord/Inverted-Pendulum.git
cd Inverted-Pendulum

make install
source .venv/bin/activate
make build-native
```

### Main Workflows

```bash
make run-3         # prepare runtime and run both modes for 3 links
make run-native-3  # run the compiled C++ runtime, then postprocess
make sweep-3       # raw sweep + scoring + serial revalidation + reports
make full-3        # purge -> pre-sweep -> cmaes -> post-sweep -> showdown -> results -> update
make compare-3     # compare current tuned profile against restored defaults
```

## Gallery

<table>
<tr>
<td align="center"><strong>1 Link</strong><br><img src="data/1%20Pendulum/Results/Feasible/single_inverted_pendulum.gif" alt="1-link swing-up" width="200"></td>
<td align="center"><strong>2 Links</strong><br><img src="data/2%20Pendulums/Results/Feasible/double_inverted_pendulum.gif" alt="2-link swing-up" width="200"></td>
<td align="center"><strong>3 Links</strong><br><img src="data/3%20Pendulums/Results/Feasible/triple_inverted_pendulum.gif" alt="3-link swing-up" width="200"></td>
<td align="center"><strong>4 Links</strong><br><img src="data/4%20Pendulums/Results/Feasible/quadruple_inverted_pendulum.gif" alt="4-link swing-up" width="200"></td>
</tr>
<tr>
<td align="center"><strong>5 Links</strong><br><img src="data/5%20Pendulums/Results/Feasible/quintuple_inverted_pendulum.gif" alt="5-link swing-up" width="200"></td>
<td align="center"><strong>6 Links</strong><br><img src="data/6%20Pendulums/Results/Nonfeasible/sextuple_inverted_pendulum.gif" alt="6-link swing-up" width="200"></td>
<td align="center"><strong>3D View</strong><br><img src="data/3%20Pendulums/Results/Feasible/triple_inverted_pendulum_3d.gif" alt="3-link 3D perspective" width="200"></td>
<td align="center"><strong>Mode Comparison</strong><br><img src="data/4%20Pendulums/Results/control_interval_comparison.gif" alt="4-link real-time comparison" width="200"></td>
</tr>
</table>

## Current Winners

### Real Time Feasible

These rows summarize the current canonical winners published under `data/<N> Pendulum(s)/Results/`.

<!-- WINNERS_TABLE_FEASIBLE_START -->
| Links | Solver | Interval | Horizon | Horizon [s] | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Score |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | SQP_RTI | 50 ms | 10 | 0.50 | 3.650 | 0.317 | 0.456 | 0.683 | 1.473 | 80.0 | 0.050 |
| 2 | SQP_RTI | 70 ms | 10 | 0.70 | 1.820 | 0.748 | 0.988 | 2.295 | 0.532 | 50.3 | 0.017 |
| 3 | SQP_RTI | 30 ms | 30 | 0.90 | 1.920 | 2.222 | 3.580 | 12.901 | 1.034 | 80.0 | 0.000 |
| 4 | SQP | 60 ms | 15 | 0.90 | 4.380 | 3.852 | 9.461 | 13.458 | 1.242 | 79.9 | 0.000 |
| 5 | SQP | 30 ms | 35 | 1.05 | 2.370 | 4.613 | 14.237 | 24.832 | 1.027 | 76.2 | 0.088 |
<!-- WINNERS_TABLE_FEASIBLE_END -->

### Non Real Time Feasible

These rows show the best quality result from the unconstrained sweep mode. They are useful for controller-quality comparisons even when the same setup is not deadline-safe.

<!-- WINNERS_TABLE_QUALITY_START -->
| Links | Solver | Interval | Horizon | Horizon [s] | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Score |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | SQP_RTI | 50 ms | 10 | 0.50 | 3.650 | 0.325 | 0.483 | 0.716 | 1.473 | 80.0 | 0.054 |
| 2 | SQP_RTI | 70 ms | 10 | 0.70 | 1.820 | 0.908 | 1.623 | 2.192 | 0.532 | 50.3 | 0.000 |
| 3 | SQP_RTI | 30 ms | 30 | 0.90 | 1.920 | 2.314 | 3.773 | 6.546 | 1.034 | 80.0 | 0.000 |
| 4 | SQP | 50 ms | 20 | 1.00 | 1.800 | 12.130 | 37.560 | 55.551 | 0.779 | 60.1 | 0.053 |
| 5 | SQP | 30 ms | 35 | 1.05 | 2.370 | 15.562 | 49.152 | 106.158 | 1.027 | 76.2 | 0.087 |
| 6 | SQP | 50 ms | 35 | 1.75 | 2.400 | 84.207 | 184.635 | 301.908 | 1.253 | 51.2 | 0.162 |
| 7 | SQP | 30 ms | 40 | 1.20 | 2.340 | 26.516 | 57.367 | 151.809 | 1.245 | 80.0 | 0.000 |
<!-- WINNERS_TABLE_QUALITY_END -->

## Core Architecture

```text
main.py                  CLI entry point
simulation.py            Closed-loop runs and result publication
sweep.py                 Sweep execution, scoring, revalidation, showdown logic
template_model.py        Symbolic N-link dynamics and per-link defaults
template_mpc.py          acados OCP construction and solver cache/signature
template_simulator.py    1 kHz plant simulator
scoring.py               Feasibility gating and ranking
cpp_runtime/             Native runtime using generated acados artifacts
configs/profiles.json    Current per-link tuned profiles
```

The plant simulator runs at a fixed **1 kHz physics rate** and the MPC holds the commanded force between control updates. That lets the repo compare different control intervals while keeping the underlying physics resolution fixed.

## Make Targets

| Target | Description |
| --- | --- |
| `make install` | create `.venv`, install Python deps, install `t_renderer`, and build acados |
| `make build-native` | build the C++ runtime from existing generated runtime assets |
| `make build-native-fresh` | regenerate all runtime assets and then build the C++ runtime |
| `make run-N` | prepare runtime from the current profile and run both modes |
| `make run-native-N` | execute the compiled runtime and then regenerate Python-side artifacts |
| `make sweep-N` | run the timing sweep, analyze it, and serially revalidate top candidates |
| `make cmaes-N` | tune weights at the current timing and write the best result into `profiles.json` |
| `make full-N` | run the full tuning pipeline for one link count |
| `make results-N` | re-render plots, GIFs, and sweep analysis from existing outputs |
| `make compare-N` | compare current tuned settings against restored defaults, then restore the original profile |
| `make update` | refresh docs tables and cross-system plots |
| `make restore-N` | reset one profile entry to code defaults |

Run `make help` for the maintained command list.

## Docs

- [Launch overview](docs/launch_overview.md)
- [Architecture](ARCHITECTURE.md)
- [Full pipeline guide](docs/full_pipeline.md)
- [Sweep methodology](docs/sweep_methodology.md)
- [Current sweep results](docs/sweep_results.md)
- [Hardware deployment notes](docs/hardware_deployment.md)
- [Solver design](docs/solver_design.md)
- [Pendulum model derivation](docs/pendulum_model.md)
- [Cost function design](docs/cost_function.md)
- [Extending to more links](docs/extending.md)
- [Contributing](CONTRIBUTING.md)

## License

MIT
