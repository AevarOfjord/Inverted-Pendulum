# N-Link Inverted Pendulum on a Cart

Nonlinear Model Predictive Control (NMPC) for swing-up and balance of 1 to 8 linked inverted pendulums on a cart. Built with CasADi for symbolic Lagrangian dynamics, acados for real-time NMPC solvers, and a native C++ runtime for the closed-loop control path.

<p align="center">
  <img src="data/6%20Pendulums/Results/Nonfeasible/sextuple_inverted_pendulum.gif" alt="6-link inverted pendulum swing-up" width="700">
</p>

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
<td align="center"><strong>Feasible vs Non-RT</strong><br><img src="data/4%20Pendulums/Results/control_interval_comparison.gif" alt="4-link real-time comparison" width="200"></td>
</tr>
</table>

## Quick Start

### Prerequisites

- Python 3.9+
- CMake 3.16+
- C/C++ compiler
- Git with submodule support
- On macOS: `brew install libomp`

### Installation

```bash
git clone --recurse-submodules https://github.com/AevarOfjord/Inverted-Pendulum.git
cd Inverted-Pendulum

make install
source .venv/bin/activate
make build-native
```

### Run It

```bash
make run3              # run the best-tuned 3-link controller
make run-native3       # same thing, but through the C++ runtime
make test3             # run the full 150-config parameter sweep
make full3             # sweep + score + update defaults + run
```

## How It Works

### Dynamics

Full nonlinear Lagrangian mechanics for an N-link pendulum on a cart. The equations of motion are derived symbolically with CasADi and compiled into efficient C code by acados. Joint and cart damping are included. The plant simulator runs at a **1 kHz physics rate** (1 ms timestep), decoupled from the MPC control interval, with zero-order hold on the commanded force between updates.

### Physical Setup

| Parameter | Value |
| --- | --- |
| Cart mass | 1.0 kg |
| Cart width | 0.24 m |
| Gravity | 9.81 m/s² |
| Cart damping | 0.15 N·s/m |
| Physics tick rate | 1 kHz (1 ms) |

**Link properties** (uniform: all links share the same length and mass):

| Link | Length [m] | Mass [kg] |
| ---: | ---: | ---: |
| 1 | 0.25 | 0.25 |
| 2 | 0.25 | 0.25 |
| 3 | 0.25 | 0.25 |
| 4 | 0.25 | 0.25 |
| 5 | 0.25 | 0.25 |
| 6 | 0.25 | 0.25 |
| 7 | 0.25 | 0.25 |
| 8 | 0.25 | 0.25 |

Each system uses links 1 through N. For example, the 3-link pendulum has a total chain length of 0.75 m and total link mass of 0.75 kg. All link counts use a ±1.5 m track (3 m total).

### Control

The MPC controller solves a nonlinear optimal control problem at each timestep, minimizing a cost that balances swing-up energy shaping with upright stabilization:

- **1-3 links**: SQP_RTI (single-iteration real-time) — solves in < 2 ms
- **4-8 links**: Full SQP with multiple iterations — trades latency for convergence on harder problems

### Parameter Tuning

Each link count is tuned via an automated 2D sweep over the same **150 interval/horizon configurations**:

| Axis | Range |
| --- | --- |
| Control interval | 10 ms to 100 ms in 10 ms steps |
| Prediction horizon | 5 to 75 in 5 step increments |

For **1-3 links**, that grid is run once because they are already real-time capable. For **4-8 links**, each grid cell is run twice:

- **Real Time Feasible**: solve budget is capped by the control interval, reflecting hardware deployment constraints
- **Non Real Time Feasible**: solve budget is unconstrained, showing best achievable control quality

If the Non Real Time Feasible run already satisfies the real-time deadline (zero missed deadlines, max solve time below the control interval), its artifacts are promoted to the Real Time Feasible result — no duplicate simulation needed.

That means 1-3 links still sweep **150 jobs**, while 4-8 links sweep **300 jobs**.

Winners are ranked by hard feasibility gates (successful run, convergence, at least 2 s of continuous hold, track limits, zero missed deadlines) and then scored from convergence time.

## Results

### Sweep Winners: Real Time Feasible

Links 1–5 converge from a hanging start to sustained upright balance within the real-time deadline:

<!-- WINNERS_TABLE_FEASIBLE_START -->
| Links | Solver | Interval | Horizon | Horizon [s] | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Score |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | SQP_RTI | 60 ms | 5 | 0.30 | 1.200 | 0.307 | 0.672 | 1.221 | 0.579 | 80.0 | 0.112 |
| 2 | SQP_RTI | 90 ms | 10 | 0.90 | 1.530 | 0.738 | 0.910 | 1.196 | 0.676 | 30.8 | 0.087 |
| 3 | SQP_RTI | 60 ms | 15 | 0.90 | 2.100 | 1.077 | 1.406 | 15.234 | 0.642 | 40.4 | 0.078 |
<!-- WINNERS_TABLE_FEASIBLE_END -->

### Sweep Winners: Non Real Time Feasible

These winners run the solver unconstrained and show the best control quality when the deadline is not enforced. For 6-7 links this is the only category with results, since those systems cannot meet the real-time deadline.

<!-- WINNERS_TABLE_QUALITY_START -->
| Links | Solver | Interval | Horizon | Horizon [s] | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Score |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | SQP_RTI | 70 ms | 5 | 0.35 | 0.980 | 0.395 | 0.553 | 6.939 | 0.587 | 74.7 | 0.000 |
| 2 | SQP_RTI | 60 ms | 15 | 0.90 | 1.440 | 0.696 | 1.013 | 10.415 | 0.609 | 29.2 | 0.064 |
| 3 | SQP_RTI | 30 ms | 30 | 0.90 | 1.740 | 1.342 | 1.560 | 48.050 | 0.762 | 80.0 | 0.031 |
| 4 | SQP | 60 ms | 15 | 0.90 | 1.680 | 8.813 | 26.394 | 70.603 | 0.590 | 53.9 | 0.068 |
| 5 | SQP | 60 ms | 25 | 1.50 | 2.400 | 33.683 | 82.153 | 134.459 | 1.225 | 49.3 | 0.081 |
| 6 | SQP | 50 ms | 35 | 1.75 | 2.400 | 84.207 | 184.635 | 301.908 | 1.253 | 51.2 | 0.162 |
| 7 | SQP | 30 ms | 40 | 1.20 | 2.340 | 26.516 | 57.367 | 151.809 | 1.245 | 80.0 | 0.000 |
<!-- WINNERS_TABLE_QUALITY_END -->

**Real-time budget**: the key metric for hardware deployment is the solve/CI ratio — solver time as a fraction of the control interval. A ratio below 1.0 on every step means zero missed deadlines. P95 and Max solve times are diagnostic context; the hard gate is zero missed deadlines across the full run.

### Cross-System Comparison

<p align="center">
  <img src="data/cross_system_comparison.png" alt="Cross-system comparison across all link counts" width="800">
</p>

### Scaling Analysis

<p align="center">
  <img src="data/scaling_analysis.png" alt="Solver scaling across link counts" width="800">
</p>

### Phase Portrait (3-Link Swing-Up)

<p align="center">
  <img src="data/3%20Pendulums/phase_portrait.png" alt="3-link phase portrait" width="700">
</p>

### Energy Landscape (3-Link Swing-Up)

<p align="center">
  <img src="data/3%20Pendulums/energy_landscape.png" alt="3-link energy decomposition" width="700">
</p>

### Sweep Landscape (3-Link Example)

<p align="center">
  <img src="data/3%20Pendulums/sweep_landscape.png" alt="3-link sweep heatmap" width="700">
</p>

## Limitations

- **6-7 link systems are not real-time feasible.** Solver times for 6-7 links routinely exceed the control interval. These configurations demonstrate scalability of the approach and produce visually stable swing-up results, but are not deployable controllers under the deadline constraint.
- **8-link system is beyond current solver capacity.** Even with a 200 N force limit and an extended per-step budget, the 8-link SQP solver does not generate useful swing-up trajectories within the simulation. It is included in the codebase as an aspirational upper bound.
- **Simulation only.** No hardware interface is implemented. The C++ runtime is structured for hardware deployment but has not been validated on physical hardware.
- **acados dependency.** The build requires compiling acados from source as a git submodule. This takes a few minutes and requires CMake + a C compiler.

## Architecture

```text
main.py                  CLI entry point: runs, sweeps, scoring, report generation
template_model.py        Symbolic N-link Lagrangian dynamics (CasADi)
template_mpc.py          acados OCP solver setup and solver profiles
template_simulator.py    1 kHz decoupled plant simulator (acados IRK + CVODES fallback)
scoring.py               Strict/relaxed sweep ranking pipeline
params_schema.py         Typed SimulationConfig dataclass
constants.py             Shared thresholds and physics constants
visualization/           Plots, GIF layouts, markdown report generation
cpp_runtime/             Native C++ closed-loop runtime (no Python overhead)
configs/profiles.json    Per-link-count tuned solver parameters
```

## Make Targets

| Target | Description |
| --- | --- |
| `install` | Create `.venv`, install Python deps, build acados |
| `build-native` | Generate runtime assets + build C++ runtime |
| `run1` ... `run8` | Run both Real Time Feasible and Non Real Time Feasible results for N links |
| `run-native1` ... `run-native8` | Run via the C++ runtime |
| `test1` ... `test8` | Run the parameter sweep (`150` jobs for 1-3, `300` jobs for 4-8) |
| `results1` ... `results8` | Re-score and regenerate reports from existing CSVs |
| `update1` ... `update8` | Update `configs/profiles.json` if the winner changed |
| `full1` ... `full8` | Sweep + score + update + rebuild + run |
| `test-all` / `results-all` / `update-all` / `full-all` | Batch versions across all link counts |

## Tech Stack

- **[CasADi](https://web.casadi.org/)** — symbolic framework for automatic differentiation and nonlinear optimization
- **[acados](https://docs.acados.org/)** — fast embedded optimal control solvers with code generation
- **C++ runtime** — zero-overhead closed-loop execution via generated shared libraries
- **Python** — orchestration, parameter sweeps, visualization, scoring

## Docs

- [Pendulum model derivation](docs/pendulum_model.md)
- [Cost function design](docs/cost_function.md)
- [Solver design and profiles](docs/solver_design.md)
- [Sweep methodology](docs/sweep_methodology.md)
- [Current sweep results](docs/sweep_results.md)
- [MPC speed optimization](docs/mpc_speed_optimization_report.md)
- [Hardware deployment notes](docs/hardware_deployment.md)
- [Extending to more links](docs/extending.md)

## License

MIT
