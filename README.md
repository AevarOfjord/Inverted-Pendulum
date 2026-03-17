# N-Link Inverted Pendulum on a Cart

Nonlinear MPC swing-up and balance for 1 to 7 linked inverted pendulums on a cart, using CasADi for symbolic dynamics, acados for NMPC, and a native C++ runtime for the fast closed-loop path.

<p align="center">
  <img src="data/7 Pendulums/septuple_inverted_pendulum.gif" alt="7-link inverted pendulum swing-up" width="600">
</p>

## What The Repo Does

- Models the full nonlinear cart-pendulum dynamics for 1 to 7 links.
- Builds acados MPC solvers with a fast SQP_RTI profile for 1 to 3 links and a more conservative SQP profile for 4 to 7 links.
- Sweeps control interval and horizon over a 2D grid to find the best configuration for each link count.
- Exports plots, GIFs, CSV trajectories, and markdown sweep reports under `data/` and `data/tests/`.

The current sweep is a 2D matrix:

- Control interval: `10 ms` to `100 ms` in `10 ms` steps
- Horizon: `5` to `75` in `5` step increments
- Total combinations per link count: `150`

There is no tolerance-multiplier axis in the current workflow.

## Current Recommended Winners

These values come from the current `data/tests/*/control_interval_sweep_summary.csv` files.

<!-- WINNERS_TABLE_START -->
| Links | Solver | Winner | Mode | Conv. [s] | Avg [ms] | P95 [ms] | Max [ms] | Max \|cart\| [m] | Notes |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | SQP_RTI | `100 ms`, `H=5` | `strict` | 3.300 | 0.252 | 0.438 | 3.703 | 0.490 | Fully strict-feasible with wide real-time margin |
| 2 | SQP_RTI | `70 ms`, `H=20` | `strict` | 2.660 | 1.422 | 2.096 | 4.401 | 0.710 | Fully strict-feasible with wide real-time margin |
| 3 | SQP_RTI | `50 ms`, `H=30` | `strict` | 2.350 | 4.001 | 6.077 | 11.204 | 0.640 | Fully strict-feasible |
| 4 | SQP | `100 ms`, `H=10` | `strict` | 5.300 | 20.618 | 38.695 | 53.474 | 0.909 | Strict-feasible, but with much less solve-time headroom |
| 5 | SQP | `70 ms`, `H=25` | `relaxed_max_solve` | 3.010 | 186.404 | 260.522 | 389.223 | 0.888 | In-track and converged, but not real-time safe |
| 6 | SQP | `70 ms`, `H=25` | `relaxed_max_solve` | 2.940 | 533.864 | 970.962 | 1341.482 | 0.888 | In-track and converged, but far beyond the deadline |
| 7 | SQP | `80 ms`, `H=25` | `relaxed_max_solve_and_track` | 3.840 | 986.780 | 1654.000 | 1909.040 | 1.360 | Best available converged run, but neither real-time-safe nor in-track |
<!-- WINNERS_TABLE_END -->

## How Ranking Works

Each sweep row is scored only after feasibility filtering.

1. `strict`
   Keep successful runs with finite convergence, `max_solve_ms < control_interval_ms`, and `max_cart_excursion_m <= 1.0`.
2. `relaxed_max_solve`
   If `strict` yields no candidates, keep successful in-track rows with finite convergence and ignore the deadline filter.
3. `relaxed_max_solve_and_track`
   If that still yields no candidates, keep all successful rows with finite convergence and ignore both hard filters.

The final score is:

```text
score = norm(convergence_time_s) + norm(p95_solve_ms)
```

Lower is better. The normalization is min-max normalization over the final scored subset only.

This is why 5 to 7 links still get ranked outputs even though those winners are not deployable as strict real-time configurations.

## Workflow

### 1. Run a sweep

```bash
make test3
```

This runs the 150-combination control-interval × horizon matrix for 3 links and writes raw trajectories plus `control_interval_sweep_summary.csv` under `data/tests/3 Pendulums/`.

### 2. Score and generate reports

```bash
make results3
```

This re-reads the CSV, applies the current ranking pipeline, and writes:

- `control_interval_sweep_summary.md`
- `control_interval_sweep_top10_metrics.png`
- `control_interval_sweep_top10_summary.png`
- `control_interval_sweep_top10.gif`

### 3. Update code defaults if the winner changed

```bash
make update3
```

This only updates `configs/profiles.json` when the recommended sweep winner differs from the current default profile for that link count.

### 4. Run the current best scored configuration

```bash
make run3
```

`runN` now reads the scored sweep winner from `data/tests/<N Pendulum(s)>/control_interval_sweep_summary.csv` when available.

### 5. Run the native default-runtime path explicitly

```bash
make run-native3
```

Use this when you want the plain C++ runtime with the currently prepared default assets rather than the scored sweep winner path.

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

### Common Commands

```bash
make run1            # run the scored sweep winner for 1 link
make run-native1     # run the native default-runtime path for 1 link
make test1           # execute the 150-combination sweep
make results1        # regenerate sweep reports from existing CSVs
make update1         # patch template defaults if the winner changed

make test-all
make results-all
make update-all
```

## Make Targets

| Target | Description |
| --- | --- |
| `install` | Create `.venv`, install Python dependencies, build acados |
| `build-native` | Generate runtime assets for all link counts and build the C++ runtime |
| `run1` … `run7` | Run one scored sweep winner when available |
| `run-native1` … `run-native7` | Run the native C++ runtime with the prepared default runtime config |
| `test1` … `test7` | Run the 150-combination control-interval × horizon sweep |
| `results1` … `results7` | Re-score an existing sweep and regenerate markdown/plots/GIFs |
| `update1` … `update7` | Apply the recommended sweep winner to `configs/profiles.json` if it changed |
| `test-all` | Run every sweep, then run `results-all` |
| `results-all` | Re-score all existing sweep CSVs |
| `update-all` | Apply best sweep defaults for all supported link counts |
| `full1` … `full7` | Sweep → results → update → rebuild runtime → run |
| `help` | Print the target list |

## Project Layout

```text
main.py                  CLI, single-run execution, sweep orchestration
template_model.py        N-link dynamics and per-link default profiles
template_mpc.py          acados OCP setup and solver profiles
template_simulator.py    Python-side integrator wrapper
scoring.py               strict/relaxed sweep ranking logic
visualization/           plots, GIF layouts, markdown report generation
cpp_runtime/             native C++ closed-loop runtime
data/                    best-run outputs
data/tests/              sweep CSVs, plots, GIFs, markdown summaries
```

## Related Docs

- [Sweep methodology](docs/sweep_methodology.md)
- [Current sweep results](docs/sweep_results.md)
- [Solver design](docs/solver_design.md)
- [Hardware deployment notes](docs/hardware_deployment.md)
- [Extending to more links](docs/extending.md)

## License

MIT
