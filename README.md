# N-Link Inverted Pendulum — Nonlinear MPC Swing-Up & Balance

Swing-up and balance control for 1 to 7 linked inverted pendulums on a cart, using nonlinear Model Predictive Control (MPC).

<p align="center">
  <img src="data/7 Pendulums/septuple_inverted_pendulum.gif" alt="7-link inverted pendulum swing-up" width="600">
</p>

## What This Does

A cart on a track applies horizontal force to swing up and balance a chain of linked pendulums — from a single rod all the way to seven links. The controller uses **nonlinear MPC** to plan optimal force trajectories in real time, handling the full nonlinear dynamics (no linearization).

Every configuration (1–7 links) was systematically tested across **15 different prediction horizons** (N = 5 to 75) to find the best trade-off between convergence speed, solve time, and stability.

## Results

| Links | Solver | Best Horizon | Swing-Up Time | Avg Solve Time | Real-Time Safe* |
|:-----:|:------:|:-----------:|:-------------:|:--------------:|:---------------:|
| 1 | SQP_RTI | 30 | 3.30 s | 0.66 ms | Yes |
| 2 | SQP_RTI | 30 | 2.55 s | 1.18 ms | Yes |
| 3 | SQP_RTI | 30 | 2.35 s | 2.27 ms | Yes |
| 4 | SQP | 20 | 2.20 s | 16.6 ms | Yes |
| 5 | SQP | 25 | 2.60 s | 48.3 ms | No |
| 6 | SQP | 30 | 3.15 s | 112 ms | No |
| 7 | SQP | 40 | 3.65 s | 343 ms | No |

*\*Real-time safe = all MPC solves completed within the 50 ms control deadline.*

## How It Works

### Two Solver Configurations

- **1–3 links** use **SQP_RTI** (Real-Time Iteration) — a single QP iteration per control step. Fast enough for real-time at sub-millisecond solve times.
- **4–7 links** use **full SQP** with merit-function backtracking and up to 4 iterations per step. The swing-up dynamics become too nonlinear for a single iteration to handle reliably.

### Horizon Sweep Methodology

For each link count, a sweep tests horizons from 5 to 75 steps. The best horizon is selected by:
1. **Feasibility** — must converge to balance and (if possible) meet the real-time deadline
2. **Convergence speed** — fastest swing-up time
3. **Solve efficiency** — lowest average computation time
4. **Stability** — smallest residual angle at steady state

### Architecture

- **Python** — MPC setup, CasADi symbolic model building, simulation orchestration, plotting
- **C++17** — Compiled runtime for high-performance simulation using generated acados solvers
- **acados** — OCP solver framework with HPIPM as the QP backend
- **CasADi** — Symbolic differentiation and model formulation

## Gallery

<p align="center">
  <table>
    <tr>
      <td align="center"><img src="data/1 Pendulum/single_inverted_pendulum.gif" width="280"><br><b>1 Link</b></td>
      <td align="center"><img src="data/3 Pendulums/triple_inverted_pendulum.gif" width="280"><br><b>3 Links</b></td>
    </tr>
    <tr>
      <td align="center"><img src="data/5 Pendulums/quintuple_inverted_pendulum.gif" width="280"><br><b>5 Links</b></td>
      <td align="center"><img src="data/7 Pendulums/septuple_inverted_pendulum.gif" width="280"><br><b>7 Links</b></td>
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

# Generate solver code for the configuration you want to run
python3 main.py --prepare-runtime --links 3

# Build the native runtime
make build-native
```

### Run a Simulation

```bash
# Run the C++ runtime for 3 links (fast)
./cpp_runtime/build/pendulum_runtime --links 3

# Post-process results into plots and animation
python3 main.py --postprocess-only --links 3

# Or run everything from Python
python3 main.py --links 3
```

### Troubleshooting

- If CMake reports that `acados/build/CMakeCache.txt` or `cpp_runtime/build/CMakeCache.txt` was created from a different source directory, remove the stale build directory and reconfigure:

```bash
rm -rf acados/build
rm -rf cpp_runtime/build
make install
```

### Run Horizon Sweeps

```bash
# Test all horizons for a specific link count
make test3

# Or manually
python3 main.py --links 3 --sweep-horizons --sweep-start 5 --sweep-stop 75 --sweep-step 5
```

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
