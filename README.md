# N-Link Inverted Pendulum on a Cart

Nonlinear Model Predictive Control (NMPC) for swing-up and balance of 1 to 8 linked inverted pendulums on a cart. Built with CasADi for symbolic Lagrangian dynamics, acados for real-time NMPC solvers, and a native C++ runtime for the closed-loop control path.

<p align="center">
  <img src="data/7%20Pendulums/nonfeasible/septuple_inverted_pendulum.gif" alt="7-link inverted pendulum swing-up" width="700">
</p>

## Gallery

<table>
<tr>
<td align="center"><strong>1 Link</strong><br><img src="data/1%20Pendulum/feasible/single_inverted_pendulum.gif" alt="1-link swing-up" width="200"></td>
<td align="center"><strong>2 Links</strong><br><img src="data/2%20Pendulums/feasible/double_inverted_pendulum.gif" alt="2-link swing-up" width="200"></td>
<td align="center"><strong>3 Links</strong><br><img src="data/3%20Pendulums/feasible/triple_inverted_pendulum.gif" alt="3-link swing-up" width="200"></td>
<td align="center"><strong>4 Links</strong><br><img src="data/4%20Pendulums/feasible/quadruple_inverted_pendulum.gif" alt="4-link swing-up" width="200"></td>
</tr>
<tr>
<td align="center"><strong>5 Links</strong><br><img src="data/5%20Pendulums/nonfeasible/quintuple_inverted_pendulum.gif" alt="5-link swing-up" width="200"></td>
<td align="center"><strong>6 Links</strong><br><img src="data/6%20Pendulums/nonfeasible/sextuple_inverted_pendulum.gif" alt="6-link swing-up" width="200"></td>
<td align="center"><strong>7 Links</strong><br><img src="data/7%20Pendulums/nonfeasible/septuple_inverted_pendulum.gif" alt="7-link swing-up" width="200"></td>
<td align="center"><strong>3D View</strong><br><img src="data/3%20Pendulums/feasible/triple_inverted_pendulum_3d.gif" alt="3-link 3D perspective" width="200"></td>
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

Full nonlinear Lagrangian mechanics for an N-link pendulum on a cart. The equations of motion are derived symbolically with CasADi and compiled into efficient C code by acados. Joint and cart damping are included. The plant simulator runs at a **1 kHz physics rate** (1 ms timestep), decoupled from the MPC control interval, with zero-order hold on the commanded cart acceleration between updates.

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

Each system uses links 1 through N. For example, the 3-link pendulum has a total chain length of 0.75 m and total link mass of 0.75 kg. Track half-lengths scale with link count (±0.8 m for 1-link up to ±2.0 m for 7-link). The 8-link system uses a simulation-only track of ±20 m and a higher acceleration limit for stress testing.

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

- **Deadline-enforced mode**: solve budget is capped by the control interval, meant to reflect hardware deployment
- **Unbounded mode**: solve budget is not capped, meant to show best achievable control quality

That means 1-3 links still sweep **150 jobs**, while 4-8 links sweep **300 jobs**.

Winners are ranked by hard feasibility gates (successful run, convergence, at least 2 s of continuous hold, track limits, zero missed deadlines) and then scored from convergence time.

## Results

### Sweep Winners: Real-Time Feasible

Links 1–7 converge from a hanging start to sustained upright balance:

<!-- WINNERS_TABLE_FEASIBLE_START -->
| Links | Solver | Interval | Horizon | Horizon [s] | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Accel Max [m/s^2] | Score |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | SQP_RTI | 100 ms | 15 | 1.50 | 2.700 | 0.494 | 0.853 | 7.311 | 0.800 | 30.0 | 0.150 |
| 2 | SQP_RTI | 50 ms | 30 | 1.50 | 2.550 | 1.158 | 2.020 | 7.647 | 0.645 | 40.0 | 0.160 |
| 3 | SQP_RTI | 50 ms | 30 | 1.50 | 2.350 | 1.885 | 3.325 | 7.105 | 0.639 | 45.5 | 0.143 |
| 4 | SQP | 50 ms | 20 | 1.00 | 2.250 | 6.505 | 23.108 | 33.506 | 1.070 | 60.5 | 0.137 |
| 5 | SQP | 60 ms | 30 | 1.80 | 3.480 | 54.488 | 81.652 | 90.557 | 1.600 | 68.7 | 0.300 |
| 6 | SQP | 60 ms | 40 | 2.40 | 3.360 | 580.139 | 1142.913 | 1456.867 | 1.741 | 85.6 | 0.200 |
| 7 | SQP | 60 ms | 35 | 2.10 | 3.660 | 577.823 | 1276.732 | 3333.462 | 1.809 | 71.6 | 0.300 |
<!-- WINNERS_TABLE_FEASIBLE_END -->

### Sweep Winners: Best Quality

These winners ignore the real-time deadline for 4-8 links and show the best control-quality configuration when the solver is allowed to run to convergence.

<!-- WINNERS_TABLE_QUALITY_START -->
| Links | Solver | Interval | Horizon | Horizon [s] | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Accel Max [m/s^2] | Score |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | SQP_RTI | 100 ms | 15 | 1.50 | 2.700 | 0.494 | 0.853 | 7.311 | 0.800 | 30.0 | 0.150 |
| 2 | SQP_RTI | 50 ms | 30 | 1.50 | 2.550 | 1.158 | 2.020 | 7.647 | 0.645 | 40.0 | 0.160 |
| 3 | SQP_RTI | 50 ms | 30 | 1.50 | 2.350 | 1.885 | 3.325 | 7.105 | 0.639 | 45.5 | 0.143 |
| 4 | SQP | 50 ms | 20 | 1.00 | 2.250 | 6.505 | 23.108 | 33.506 | 1.070 | 60.5 | 0.137 |
| 5 | SQP | 60 ms | 30 | 1.80 | 3.480 | 54.488 | 81.652 | 90.557 | 1.600 | 68.7 | 0.300 |
| 6 | SQP | 60 ms | 40 | 2.40 | 3.360 | 580.139 | 1142.913 | 1456.867 | 1.741 | 85.6 | 0.200 |
| 7 | SQP | 60 ms | 35 | 2.10 | 3.660 | 577.823 | 1276.732 | 3333.462 | 1.809 | 71.6 | 0.300 |
<!-- WINNERS_TABLE_QUALITY_END -->

**Real-time budget**: deployable rows must have zero missed deadlines, which is equivalent to keeping every solve under the control interval. P95 Solve remains a diagnostic summary, not the feasibility gate.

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

- **6-7 link systems are not real-time feasible.** Solver times for 6-7 links routinely exceed the control interval (P95 of ~1.1-1.3 s against a 60 ms budget). These configurations demonstrate scalability of the approach, not deployable controllers. 1-5 link systems meet all real-time deadlines.
- **8-link system is beyond current solver capacity.** Even with generous track limits (±20 m), 200 N force, and an extended per-step budget, the 8-link SQP solver cannot generate useful swing-up trajectories within the simulation. It is included in the codebase as an aspirational upper bound, not a working result.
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
| `run1` ... `run7` | Run the sweep winner for N links |
| `run-native1` ... `run-native7` | Run via the C++ runtime |
| `test1` ... `test7` | Run the parameter sweep (`150` jobs for 1-3, `300` jobs for 4-7) |
| `results1` ... `results7` | Re-score and regenerate reports from existing CSVs |
| `update1` ... `update7` | Update `configs/profiles.json` if the winner changed |
| `full1` ... `full7` | Sweep + score + update + rebuild + run |
| `test-all` / `results-all` / `update-all` | Batch versions |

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
