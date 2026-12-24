# N-Link Inverted Pendulum on a Cart

Nonlinear Model Predictive Control for swing-up and balance of `1..8` linked inverted pendulums on a cart. The repo combines CasADi-based symbolic dynamics, a purpose-built nonlinear MPC solver (with acados as the reference), Python-side orchestration and reporting, and a native C++ runtime that runs the whole controller without Python.

<p align="center">
  <img src="data/7%20Pendulums/Results/Nonfeasible/septuple_inverted_pendulum.gif" alt="7-link inverted pendulum swing-up" width="700">
</p>

## At A Glance

- one symbolic cart-pendulum stack reused across `1..8` link counts
- dual-mode evaluation: `Real Time Feasible` versus `Non Real Time Feasible`
- timing sweeps over control interval and horizon, followed by serial revalidation
- [its own solver](docs/chain_solver.md), written for this problem and checked against acados and IPOPT
- commands computed one interval ahead, so the solver has the whole interval to finish
- link masses estimated from the motion while the controller runs
- a state estimator that needs only encoder readings, and learns friction, encoder offsets and motor delay while the chain swings up
- a robustness benchmark over random starts, unknown mass errors, sensor noise, friction, motor delay and pushes
- CMA-ES tuning of stage and terminal weights at the selected timing pair
- [a native C++ controller](docs/hardware_deployment.md#native-runtime) with no dependencies, for timing-sensitive use
- canonical per-link outputs under `data/<N> Pendulum(s)/Results/` plus cross-system artifacts in `data/`

## Current Status

- **1 to 7 links**: reliable in simulation at 50 updates per second, from random starts and with link masses that are off by up to 5%.
- **8 links**: balances in 144 of 150 trials under the same conditions.
- **Hardware**: not built or tested yet. There is a [design for a first rig](docs/hardware/README.md) with one or two links, including parts, drawings, firmware and a simulation of the complete machine.
- **Sensors**: in simulation the controller also works from noisy encoder readings, but 5 links need encoders of about 16 bits or better (see [below](#with-sensor-noise)).
- **Real-world flaws**: 1 to 5 links cope with unknown friction, encoder offsets and a slightly late motor in at least 44 of 50 simulated trials. A push is harder. 1 and 2 links always recover from the one tested, 3 links in 34 of 50 trials, 4 links in 46 and 5 links in 26 (see [below](#with-the-flaws-of-a-real-machine)).

## How Often It Works

Each entry counts successful swing-ups from random starts up to 0.2 rad (11 degrees) per link away from hanging. A success must balance for 3 unbroken seconds and stay on the track. The controller is charged for its solve time and is not told that the masses are wrong. The starts were not used for tuning.

<!-- ROBUSTNESS_TABLE_START -->
| Links | exact masses | masses off by up to 2% | masses off by up to 5% | Median solve [ms] | Late solves |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50/50 | 50/50 | 50/50 | 0.3 | 3 of 39390 |
| 2 | 50/50 | 50/50 | 50/50 | 0.5 | 3 of 39529 |
| 3 | 50/50 | 50/50 | 50/50 | 0.5 | 4 of 38880 |
| 4 | 50/50 | 50/50 | 50/50 | 0.5 | 5 of 40542 |
| 5 | 50/50 | 50/50 | 50/50 | 0.8 | 5 of 41033 |
| 6 | 50/50 | 50/50 | 50/50 | 2.1 | 4 of 40905 |
| 7 | 50/50 | 50/50 | 50/50 | 3.7 | 3 of 40493 |
| 8 | 49/50 | 47/50 | 48/50 | 9.2 | 47 of 42848 |
<!-- ROBUSTNESS_TABLE_END -->

### With Sensor Noise

Here the controller does not get the state. It reads the cart position and the joint angles 1000 times per second, each with random noise, and gets no rate measurements. The noise is the standard deviation of one reading, in radians for the angles and meters for the cart. For scale, the rounding error of a 16-bit encoder is about 3e-05 rad and that of a 14-bit encoder about 1e-04 rad. The masses are off by up to 5% as well.

"Swaying" counts runs that were upright at the end but moved too much for the strict balance band.

<!-- SENSOR_NOISE_TABLE_START -->
| Links | noise 1e-05 | noise 3e-05 | noise 1e-04 | noise 3e-04 | noise 1e-03 | Median solve [ms] | Late solves |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50/50 | 50/50 | 50/50 | 50/50 | 50/50 | 1.7 | 4 of 65821 |
| 2 | 50/50 | 50/50 | 50/50 | 50/50 | 50/50 | 2.2 | 4 of 65747 |
| 3 | 50/50 | 50/50 | 50/50 | 50/50 | 50/50 | 2.8 | 3 of 65337 |
| 4 | 49/50 (+1 swaying) | 49/50 (+1 swaying) | 49/50 (+1 swaying) | 50/50 | 0/50 (+50 swaying) | 3.7 | 3 of 75221 |
| 5 | 50/50 | 47/50 (+2 swaying) | 30/50 (+20 swaying) | 0/50 (+45 swaying) | 0/50 (+43 swaying) | 5.3 | 6 of 81591 |
<!-- SENSOR_NOISE_TABLE_END -->

### With The Flaws Of A Real Machine

Here the machine also differs from the model in ways the controller is not told about. Encoder noise is 3e-05 and masses are off by up to 5% in every column. Each trial draws the sizes at random up to these limits:

- **friction**: damping off by up to 30%, up to 3 N of dry friction on the cart and 0.5 mN m in every joint
- **encoder offsets**: joint zero points off by up to 3 mrad
- **late motor**: the force arrives 1 to 2 ms late
- **push**: 0.05 N s on a random link while balancing, after which the chain must settle again within 5 s

These sizes are engineering estimates, not measurements.

<!-- REALISM_TABLE_START -->
| Links | friction | encoder offsets | late motor | push | all but push | all | Median solve [ms] | Late solves |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50/50 | 50/50 | 50/50 | 50/50 | 50/50 | 50/50 | 1.6 | 3 of 89642 |
| 2 | 50/50 | 50/50 | 50/50 | 50/50 | 50/50 | 50/50 | 2.1 | 3 of 93498 |
| 3 | 50/50 | 50/50 | 49/50 (+1 swaying) | 34/50 | 50/50 | 43/50 | 2.9 | 8 of 89403 |
| 4 | 50/50 | 50/50 | 46/50 (+3 swaying) | 46/50 (+1 swaying) | 46/50 (+3 swaying) | 43/50 (+2 swaying) | 4.0 | 8 of 104919 |
| 5 | 49/50 (+1 swaying) | 48/50 (+2 swaying) | 44/50 (+1 swaying) | 26/50 (+9 swaying) | 46/50 (+2 swaying) | 12/50 (+10 swaying) | 5.3 | 15 of 106160 |
<!-- REALISM_TABLE_END -->

Run these yourself with `make robust-N`, `make robust-noise-N` and `make robust-real-N`. The method and its limits are in [docs/robustness.md](docs/robustness.md).

## Terminology

- **Real Time Feasible**: the solver deadline is enforced. If a solve is late, the force planned one step earlier is applied. A sweep winner must have no late solves.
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
- Linux: no extra packages. acados is built without OpenMP.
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
| `make robust-N` | measure the success rate over random starts and mass errors |
| `make robust-noise-N` | measure the success rate over a range of sensor noise levels |
| `make robust-real-N` | measure the success rate with friction, encoder offsets, a late motor and pushes |
| `make plan-N` | recompute the stored swing-up plan after changing the model or weights |
| `make sweep-N` | run the timing grid and analyze it with serial revalidation of top candidates |
| `make cmaes-N` | tune weights at the current profile timing and write the best result into `configs/profiles.json` |
| `make full-N` | run the maintained end-to-end pipeline: purge -> pre-sweep -> cmaes -> post-sweep -> showdown -> results -> update |
| `make results-N` | re-render plots, GIFs, metrics, and cross-system artifacts from existing result CSVs |
| `make compare-N` | compare the current tuned profile against restored defaults, then restore the original profile |
| `make update` | refresh README/docs result tables and regenerate cross-system plots |
| `make restore-N` | reset the selected link profile to the current code defaults |

For custom automation, the lower-level CLI lives behind `./.venv/bin/python main.py ...`, with the maintained flags exposed by `main.py --help`.

## Key Interfaces

| Path or command | Purpose |
| --- | --- |
| `Makefile` / `make help` | maintained high-level workflow entrypoints |
| `./.venv/bin/python main.py --help` | lower-level CLI for custom runs, sweeps, and reporting |
| `configs/profiles.json` | live per-link timing, weight, and solver settings |
| `configs/swingup_plans/` | stored swing-up plans used as the first solver guess |
| `data/robustness/` | robustness benchmark results, one file per link count, with the sensor noise results in `sensor_noise/` and the real-world flaws in `realism/` |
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

## Published Runs

One run per link count and mode, from the fixed start used by `make run-N`, with exact masses. These runs were made with the acados solver, before the project had its own, so 6 to 8 links do much better now than this table shows. The weights and stored plans of 1 and 2 links have changed since as well, and both now swing up sooner. These are the runs shown in the gallery. `Late solves` counts solves that took longer than the control interval. For how reliable each controller is, use the success-rate table above.

<!-- PUBLISHED_RUNS_TABLE_START -->
| Links | Mode | Interval | Horizon [s] | Balanced after [s] | P95 solve [ms] | Max solve [ms] | Late solves | Cart max [m] | Force max [N] |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Real Time Feasible | 20 ms | 1.00 | 3.70 | 3.4 | 4.9 | 0 of 685 | 0.64 | 80 |
| 1 | Non Real Time Feasible | 20 ms | 1.00 | 3.70 | 3.4 | 4.9 | 0 of 685 | 0.64 | 80 |
| 2 | Real Time Feasible | 20 ms | 1.00 | 3.28 | 3.9 | 7.0 | 0 of 664 | 1.28 | 44 |
| 2 | Non Real Time Feasible | 20 ms | 1.00 | 3.28 | 3.9 | 7.0 | 0 of 664 | 1.28 | 44 |
| 3 | Real Time Feasible | 20 ms | 1.00 | 2.20 | 5.5 | 7.6 | 0 of 610 | 1.07 | 80 |
| 3 | Non Real Time Feasible | 20 ms | 1.00 | 2.20 | 5.5 | 7.6 | 0 of 610 | 1.07 | 80 |
| 4 | Real Time Feasible | 20 ms | 1.00 | 2.26 | 12.2 | 18.2 | 0 of 613 | 1.29 | 80 |
| 4 | Non Real Time Feasible | 20 ms | 1.00 | 2.26 | 12.2 | 18.2 | 0 of 613 | 1.29 | 80 |
| 5 | Real Time Feasible | 20 ms | 1.20 | 2.22 | 14.9 | 18.9 | 0 of 611 | 1.28 | 80 |
| 5 | Non Real Time Feasible | 20 ms | 1.20 | 2.22 | 14.9 | 18.9 | 0 of 611 | 1.28 | 80 |
| 6 | Real Time Feasible | 20 ms | 1.50 | did not balance | 78.8 | 593.3 | 350 of 350 | 0.02 | 0 |
| 6 | Non Real Time Feasible | 20 ms | 1.50 | 2.38 | 200.3 | 282.7 | 619 of 619 | 1.22 | 80 |
| 7 | Real Time Feasible | 20 ms | 1.50 | did not balance | 136.1 | 484.3 | 350 of 350 | 0.02 | 0 |
| 7 | Non Real Time Feasible | 20 ms | 1.50 | 2.42 | 310.7 | 368.2 | 621 of 621 | 1.32 | 80 |
| 8 | Real Time Feasible | 20 ms | 1.50 | did not balance | 473.7 | 793.5 | 350 of 350 | 0.03 | 0 |
| 8 | Non Real Time Feasible | 20 ms | 1.50 | did not balance | 1002.4 | 1682.0 | 204 of 204 | 1.51 | 80 |
<!-- PUBLISHED_RUNS_TABLE_END -->

## Where Next

- [Launch overview](docs/launch_overview.md) for the high-level launch-facing summary
- [Architecture](ARCHITECTURE.md) for module responsibilities and artifact ownership
- [Full pipeline guide](docs/full_pipeline.md) for `make full-N`
- [Sweep methodology](docs/sweep_methodology.md) for the timing-grid workflow and ranking logic
- [Sweep results](docs/sweep_results.md) for the timing sweeps of the previous controller
- [Building a rig](docs/hardware/README.md) for the design, parts list, wiring and first swing-up of a physical pendulum
- [Hardware deployment notes](docs/hardware_deployment.md) for conservative wording around deployability
- [Solver design](docs/solver_design.md) for how the controller works, and why
- [Chain solver](docs/chain_solver.md) for the project's own solver and why it is fast
- [Robustness benchmark](docs/robustness.md) for how success rates are measured
- [MPC cost function](docs/cost_function.md) for the stage and terminal objective design
- [Extending the controller](docs/extending.md) for adding new link counts
- [Contributing](CONTRIBUTING.md) for local checks, maintained-doc expectations, and workflow guidance

## Contributing

This is primarily a personal engineering and research project, but focused issues and pull requests are welcome. If you touch workflows, command names, or output layout, update the maintained docs alongside the code, starting with `README.md`, `ARCHITECTURE.md`, and the workflow docs in `docs/`.

## License

MIT
