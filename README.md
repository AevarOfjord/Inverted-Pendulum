# N-Link Inverted Pendulum — Nonlinear MPC Swing-Up & Balance

Swing-up and balance control for 1 to 7 linked inverted pendulums on a cart, using nonlinear Model Predictive Control (MPC).

<p align="center">
  <img src="data/7 Pendulums/septuple_inverted_pendulum.gif" alt="7-link inverted pendulum swing-up" width="600">
</p>

## What This Does

A cart on a track applies horizontal force to swing up and balance a chain of linked pendulums — from a single rod all the way to seven links. The controller uses **nonlinear MPC** to plan optimal force trajectories in real time, handling the full nonlinear dynamics (no linearization).

Every configuration (1–7 links) was systematically tested across a **150-point matrix** — 15 prediction horizons (N = 5 to 75) × 10 control intervals (10 to 100 ms) — to find the best trade-off between convergence speed, solve time, and stability.

## Results

| Links | Solver | Best Interval | Best Horizon | Score Mode | Swing-Up Time | Avg Solve Time |
|:-----:|:------:|:-------------:|:------------:|:----------:|:-------------:|:--------------:|
| 1 | SQP_RTI | 100 ms | 5 | strict | 3.30 s | 0.18 ms |
| 2 | SQP_RTI | 80 ms | 10 | strict | 2.88 s | 0.48 ms |
| 3 | SQP_RTI | 50 ms | 30 | strict | 2.35 s | 2.53 ms |
| 4 | SQP | 80 ms | 20 | strict | 2.88 s | 23.54 ms |
| 5 | SQP | 70 ms | 25 | relaxed_max_solve | 3.15 s | 48.56 ms |
| 6 | SQP | 100 ms | 20 | relaxed_max_solve | 2.90 s | 84.52 ms |
| 7 | SQP | 50 ms | 40 | relaxed_max_solve_and_track | 3.65 s | 344.32 ms |

`strict` means the winner satisfied both hard filters. `relaxed_max_solve` means ranking only dropped the real-time hard filter. `relaxed_max_solve_and_track` means ranking had to drop both the real-time and track-excursion hard filters to produce a comparison set.

## How It Works

### Two Solver Configurations

- **1–3 links** use **SQP_RTI** (Real-Time Iteration) — a single QP iteration per control step. Fast enough for real-time at sub-millisecond solve times.
- **4–7 links** use **full SQP** with merit-function backtracking and up to 4 iterations per step. The swing-up dynamics become too nonlinear for a single iteration to handle reliably.

### Sweep Methodology

For each link count, a matrix sweep tests all combinations of control interval (10–100 ms) and prediction horizon (N = 5–75). Configs are first hard-filtered:

1. **Hardware feasibility** — max solver time must be less than the control interval
2. **Track bounds** — max cart excursion must stay within ±1 m (2 m track)

Feasible configs are then scored as `norm(convergence_time) + norm(p95_solve_time)` (lower is better). If the hardware-feasibility filter would eliminate every successful in-track run for a given link count, the ranking first falls back to the successful in-track set with the max-solve filter relaxed. If that still yields no candidates, it falls back once more to successful runs with finite convergence even if they exceed the track-excursion limit, and the report labels the result accordingly.

### Architecture

- **Python** — MPC setup, CasADi symbolic model building, simulation orchestration, plotting
- **C++17** — Compiled runtime for high-performance simulation using generated acados solvers
- **acados** — OCP solver framework with HPIPM as the QP backend
- **CasADi** — Symbolic differentiation and model formulation

## Gallery

<p align="center">
  <table>
    <tr>
      <td align="center"><img src="data/1 Pendulum/single_inverted_pendulum.gif" width="240"><br><b>1 Link</b></td>
      <td align="center"><img src="data/2 Pendulums/double_inverted_pendulum.gif" width="240"><br><b>2 Links</b></td>
    </tr>
    <tr>
      <td align="center"><img src="data/3 Pendulums/triple_inverted_pendulum.gif" width="240"><br><b>3 Links</b></td>
      <td align="center"><img src="data/4 Pendulums/quadruple_inverted_pendulum.gif" width="240"><br><b>4 Links</b></td>
    </tr>
    <tr>
      <td align="center"><img src="data/5 Pendulums/quintuple_inverted_pendulum.gif" width="240"><br><b>5 Links</b></td>
      <td align="center"><img src="data/6 Pendulums/sextuple_inverted_pendulum.gif" width="240"><br><b>6 Links</b></td>
    </tr>
    <tr>
      <td align="center" colspan="2"><img src="data/7 Pendulums/septuple_inverted_pendulum.gif" width="240"><br><b>7 Links</b></td>
    </tr>
  </table>
</p>

## Quick Start

### Prerequisites

- Python 3.9+
- CMake 3.16+
- A C compiler (gcc/clang)
- Git with submodule support

### Platform Notes

- macOS: install OpenMP first with `brew install libomp` before running `make install`.
- Linux: OpenMP is usually available through the system compiler toolchain; if not, install your distro's OpenMP runtime/development package.

### Installation

```bash
# Clone with submodules
git clone --recurse-submodules https://github.com/AevarOfjord/Inverted-Pendulum.git
cd Inverted-Pendulum

# Set up Python environment
make install

# Activate the virtual environment for direct Python commands
source .venv/bin/activate

# Build the native runtime (generates solver code for all link counts automatically)
make build-native
```

### Run a Simulation

```bash
# Run the C++ runtime for 3 links and post-process results
make run-3

# Or pick the link count interactively
make run

# Run all link counts sequentially
make run-all
```

### Troubleshooting

- If CMake reports that `acados/build/CMakeCache.txt` or `cpp_runtime/build/CMakeCache.txt` was created from a different source directory, remove the stale build directory and reconfigure:

```bash
make clean
make install
```

### Run Control-Interval Matrix Sweeps

```bash
# Step 1: run all simulations (saves raw data and per-interval plots)
make test3

# Step 2: score results and generate top-10 outputs
make test-results3

# Run sweep + analysis for all link counts at once
make test-all

# Or just re-analyze already-completed sweeps
make test-results-all

# Or run with custom ranges
python3 main.py --links 3 --sweep-control-intervals \
  --control-interval-start-ms 10 --control-interval-stop-ms 100 --control-interval-step-ms 10 \
  --sweep-start 5 --sweep-stop 75 --sweep-step 5
python3 main.py --links 3 --analyze-sweep-results
```

Matrix sweep outputs are written under `data/tests/<N Pendulum(s)>/` with interval folders such as `010ms/`, `020ms/`, ..., each containing `horizon_005/`, `horizon_010/`, ... plus an interval-level `horizon_sweep_comparison.png`. Root-level matrix artifacts include the overall CSV/Markdown summaries, heatmaps, and `control_interval_sweep_top10_overlay.png`.

## Make Targets

| Target | Description |
| ------ | ----------- |
| `install` | Set up venv and build acados |
| `build-acados-openmp` | Build acados with OpenMP (default) |
| `build-acados-no-openmp` | Build acados without OpenMP |
| `prepare-runtime-all` | Generate C++ solver code for all link counts |
| `build-native` | Build C++ runtime (runs `prepare-runtime-all` first) |
| `run` | Interactive: pick link count and run |
| `run-1` … `run-7` | Run specific link count |
| `run-all` | Run all link counts sequentially |
| `benchmark-native` | Time the C++ runtime (interactive) |
| `postprocess-native` | Re-run postprocessing only (interactive) |
| `test1` … `test7` | Run parameter sweep for specific link count |
| `test-all` | Run sweep for all link counts, then analyze |
| `test-results1` … `test-results7` | Analyze sweep results for specific link count |
| `test-results-all` | Analyze sweep results for all link counts |
| `clean` | Remove build artifacts |
| `help` | Print this target list in the terminal |

## Project Structure

```
├── main.py                  # Entry point: CLI, simulation, plotting, animation
├── template_model.py        # N-link pendulum dynamics model (CasADi)
├── template_mpc.py          # MPC controller setup (acados OCP)
├── template_simulator.py    # CasADi integrator wrapper
├── Makefile                 # Build and run targets
├── requirements.txt         # Python dependencies
├── cpp_runtime/
│   ├── src/pendulum_runtime.cpp  # High-performance C++ simulation
│   └── CMakeLists.txt
├── acados/                  # acados framework (git submodule)
└── data/
    └── {1..7} Pendulum(s)/  # Best-run GIFs, plots, and trajectory data
```

## License

MIT
