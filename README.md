# N-Link Inverted Pendulum on a Cart

Nonlinear Model Predictive Control (NMPC) for swing-up and balance of 1 to 7 linked inverted pendulums on a cart. Built with CasADi for symbolic Lagrangian dynamics, acados for real-time NMPC solvers, and a native C++ runtime for the closed-loop control path.

<p align="center">
  <img src="data/7%20Pendulums/septuple_inverted_pendulum.gif" alt="7-link inverted pendulum swing-up" width="700">
</p>

## Gallery

<table>
<tr>
<td align="center"><strong>1 Link</strong><br><img src="data/1%20Pendulum/single_inverted_pendulum.gif" alt="1-link swing-up" width="200"></td>
<td align="center"><strong>2 Links</strong><br><img src="data/2%20Pendulums/double_inverted_pendulum.gif" alt="2-link swing-up" width="200"></td>
<td align="center"><strong>3 Links</strong><br><img src="data/3%20Pendulums/triple_inverted_pendulum.gif" alt="3-link swing-up" width="200"></td>
<td align="center"><strong>4 Links</strong><br><img src="data/4%20Pendulums/quadruple_inverted_pendulum.gif" alt="4-link swing-up" width="200"></td>
</tr>
<tr>
<td align="center"><strong>5 Links</strong><br><img src="data/5%20Pendulums/quintuple_inverted_pendulum.gif" alt="5-link swing-up" width="200"></td>
<td align="center"><strong>6 Links</strong><br><img src="data/6%20Pendulums/sextuple_inverted_pendulum.gif" alt="6-link swing-up" width="200"></td>
<td align="center"><strong>7 Links</strong><br><img src="data/7%20Pendulums/septuple_inverted_pendulum.gif" alt="7-link swing-up" width="200"></td>
<td align="center"><strong>3D View</strong><br><img src="data/3%20Pendulums/triple_inverted_pendulum_3d.gif" alt="3-link 3D perspective" width="200"></td>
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

### Control

The MPC controller solves a nonlinear optimal control problem at each timestep, minimizing a cost that balances swing-up energy shaping with upright stabilization:

- **1-3 links**: SQP_RTI (single-iteration real-time) — solves in < 2 ms
- **4-7 links**: Full SQP with multiple iterations — trades latency for convergence on harder problems

### Parameter Tuning

Each link count is tuned via an automated 2D sweep over **150 configurations**:

| Axis | Range |
| --- | --- |
| Control interval | 10 ms to 100 ms in 10 ms steps |
| Prediction horizon | 5 to 75 in 5 step increments |

Winners are ranked by a strict feasibility pipeline (real-time safe, track limits, convergence) then scored by `norm(convergence_time) + norm(p95_solve_time)`.

## Results

### Sweep Winners

All 7 link counts converge from a hanging start to sustained upright balance:

<!-- WINNERS_TABLE_START -->
| Links | Solver | Winner | Mode | Conv. [s] | Avg [ms] | P95 Ratio | Cart Util. | Retry Rate | Notes |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | SQP_RTI | `100 ms`, `H=15` | `strict` | 2.700 | 0.332 | 0.006 | 1.000 | 0.000 | Converged with sustained balance and wide real-time margin |
| 2 | SQP_RTI | `50 ms`, `H=30` | `strict` | 2.550 | 1.074 | 0.038 | 0.645 | 0.000 | Converged with sustained balance and wide real-time margin |
| 3 | SQP_RTI | `50 ms`, `H=30` | `strict` | 2.350 | 2.010 | 0.070 | 0.533 | 0.000 | Converged with sustained balance |
| 4 | SQP | `20 ms`, `H=45` | `strict` | 2.220 | 14.471 | 2.670 | 0.865 | 0.000 | Converged with sustained balance |
| 5 | SQP | `30 ms`, `H=35` | `strict` | 2.370 | 17.834 | 2.246 | 0.830 | 0.000 | Converged with sustained balance, challenging solve times |
| 6 | SQP | `60 ms`, `H=40` | `strict` | 3.360 | 580.139 | 19.049 | 0.967 | 0.000 | Converged with sustained balance, challenging solve times |
| 7 | SQP | `60 ms`, `H=35` | `strict` | 3.660 | 577.823 | 21.279 | 0.904 | 0.000 | Converged with sustained balance, challenging solve times |
<!-- WINNERS_TABLE_END -->

**P95 Ratio** = p95 solve time / control interval. Values < 1.0 are real-time safe. 1-3 links run comfortably within deadline; 6-7 links converge but exceed real-time budgets.

### Sweep Landscape (3-Link Example)

<p align="center">
  <img src="data/tests/3%20Pendulums/control_interval_sweep_landscape.png" alt="3-link sweep heatmap" width="700">
</p>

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
| `test1` ... `test7` | Run the 150-config parameter sweep |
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
