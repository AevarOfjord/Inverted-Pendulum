# N-Link Inverted Pendulum on a Cart

Nonlinear Model Predictive Control for swing-up and balance of `1..8` linked inverted pendulums on a cart. The repo combines CasADi-based symbolic dynamics, acados-generated nonlinear MPC solvers, Python-side orchestration and reporting, and a native C++ runtime that reuses the same generated solver artifacts.

<p align="center">
  <img src="data/7%20Pendulums/Results/Nonfeasible/septuple_inverted_pendulum.gif" alt="7-link inverted pendulum swing-up" width="700">
</p>

## At A Glance

- one symbolic cart-pendulum stack reused across `1..8` link counts
- dual-mode evaluation: `Real Time Feasible` versus `Non Real Time Feasible`
- timing sweeps over control interval and horizon, followed by serial revalidation
- CMA-ES tuning of stage and terminal weights at the selected timing pair
- a native C++ runtime for timing-sensitive execution on the same generated acados assets
- canonical per-link outputs under `data/<N> Pendulum(s)/Results/` plus cross-system artifacts in `data/`

## Current Status

- **1 to 3 links**: strongest real-time-safe-in-simulation results and the best starting point for new runs.
- **4 to 5 links**: real-time-feasible winners exist, but solver margins are tighter and claims should stay conservative.
- **6 to 7 links**: published result folders exist, but the public winners are quality-only rather than deadline-safe.
- **8 links**: published result folders exist, but there is no converged public winner; treat it as a research upper bound, not a solved controller.
- **Hardware validation**: not claimed here. Real-time safe in simulation is not the same as real-time deployable.

## Terminology

- **Real Time Feasible**: the solver deadline is enforced and zero missed deadlines are allowed.
- **Non Real Time Feasible**: the deadline is removed, so the result reflects control quality rather than deployability.
- **Real-time deployable**: validated on the target hardware and runtime stack. This repo does **not** claim that yet.

## Setup

### Prerequisites

- Python 3.9+
- CMake 3.16+
- `make`
- `curl`
- Git with submodule support
- C/C++ compiler (`cc`, `clang`, or `gcc`)
- macOS: `brew install libomp` for the OpenMP-enabled acados build. Without `libomp`, `make install` falls back to a non-OpenMP acados build.

### Installation

```bash
git clone --recurse-submodules https://github.com/AevarOfjord/Inverted-Pendulum.git
cd Inverted-Pendulum

make install
source .venv/bin/activate
make build-native   # optional, needed for run-native-N and benchmark-native
```

`make install` creates `.venv`, installs the Python dependencies, initializes the `acados` submodule if needed, installs `acados_template`, downloads `acados/bin/t_renderer`, and builds acados.

For the maintained command surfaces:

```bash
make help
./.venv/bin/python main.py --help
```

## Main Workflows

`N` ranges from `1` to `8`. Use `make help` as the canonical command list.

| Command | Purpose |
| --- | --- |
| `make run-N` | regenerate runtime assets from the current profile and run both result modes |
| `make run-native-N` | execute the compiled C++ runtime, then regenerate Python-side result artifacts |
| `make sweep-N` | run the timing grid and analyze it with serial revalidation of top candidates |
| `make cmaes-N` | tune weights at the current profile timing and write the best result into `configs/profiles.json` |
| `make full-N` | run the maintained end-to-end pipeline: purge -> pre-sweep -> cmaes -> post-sweep -> showdown -> results -> update |
| `make results-N` | re-render plots, GIFs, metrics, and cross-system artifacts from existing result CSVs |
| `make compare-N` | compare the current tuned profile against restored defaults, then restore the original profile |
| `make update` | refresh README/docs winner tables and regenerate cross-system plots |
| `make restore-N` | reset the selected link profile to the current code defaults |

For custom automation, the lower-level CLI lives behind `./.venv/bin/python main.py ...`, with the maintained flags exposed by `main.py --help`.

## Key Interfaces

| Path or command | Purpose |
| --- | --- |
| `Makefile` / `make help` | maintained high-level workflow entrypoints |
| `./.venv/bin/python main.py --help` | lower-level CLI for custom runs, sweeps, and reporting |
| `configs/profiles.json` | live per-link timing, weight, and solver settings |
| `configs/default.toml` | fallback sweep grid defaults and related CLI defaults |
| `data/<N> Pendulum(s)/Results/` | canonical published outputs for each link count |
| `data/cross_system_comparison.png` | cross-system comparison plot built from current published outputs |
| `data/scaling_analysis.png` | scaling plot built from current published outputs |
| `data/all_pendulums_showcase.gif` | combined showcase animation across link counts |

## Gallery

This gallery shows the published `1..7` run animations plus the combined showcase/comparison GIF from the root `data/` directory. Published `Results/` folders still exist for all `1..8` link counts.

<table>
<tr>
<td align="center"><strong>1 Link</strong><br><img src="data/1%20Pendulum/Results/Feasible/single_inverted_pendulum.gif" alt="1-link swing-up" width="220"></td>
<td align="center"><strong>2 Links</strong><br><img src="data/2%20Pendulums/Results/Feasible/double_inverted_pendulum.gif" alt="2-link swing-up" width="220"></td>
<td align="center"><strong>3 Links</strong><br><img src="data/3%20Pendulums/Results/Feasible/triple_inverted_pendulum.gif" alt="3-link swing-up" width="220"></td>
<td align="center"><strong>4 Links</strong><br><img src="data/4%20Pendulums/Results/Feasible/quadruple_inverted_pendulum.gif" alt="4-link swing-up" width="220"></td>
</tr>
<tr>
<td align="center"><strong>5 Links</strong><br><img src="data/5%20Pendulums/Results/Feasible/quintuple_inverted_pendulum.gif" alt="5-link swing-up" width="220"></td>
<td align="center"><strong>6 Links</strong><br><img src="data/6%20Pendulums/Results/Nonfeasible/sextuple_inverted_pendulum.gif" alt="6-link quality-only result" width="220"></td>
<td align="center"><strong>7 Links</strong><br><img src="data/7%20Pendulums/Results/Nonfeasible/septuple_inverted_pendulum.gif" alt="7-link quality-only result" width="220"></td>
<td align="center"><strong>Comparison / Showcase</strong><br><img src="data/all_pendulums_showcase.gif" alt="All pendulum systems showcase and comparison" width="220"></td>
</tr>
</table>

## Current Winners

The tables below are auto-generated from the current analyzed sweep CSVs. Real-time-feasible winners currently exist for `1..5`, and non-real-time winners currently exist for `1..7`.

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

## Where Next

- [Launch overview](docs/launch_overview.md) for the high-level launch-facing summary
- [Architecture](ARCHITECTURE.md) for module responsibilities and artifact ownership
- [Full pipeline guide](docs/full_pipeline.md) for `make full-N`
- [Sweep methodology](docs/sweep_methodology.md) for the timing-grid workflow and ranking logic
- [Current sweep results](docs/sweep_results.md) for the maintained status page
- [Hardware deployment notes](docs/hardware_deployment.md) for conservative wording around deployability
- [Solver design](docs/solver_design.md) for the `SQP_RTI` versus `SQP` split
- [MPC cost function](docs/cost_function.md) for the stage and terminal objective design
- [Extending the controller](docs/extending.md) for adding new link counts
- [Contributing](CONTRIBUTING.md) for local checks, maintained-doc expectations, and workflow guidance

## Contributing

This is primarily a personal engineering and research project, but focused issues and pull requests are welcome. If you touch workflows, command names, or output layout, update the maintained docs alongside the code, starting with `README.md`, `ARCHITECTURE.md`, and the workflow docs in `docs/`.

## License

MIT
