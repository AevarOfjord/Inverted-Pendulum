# Architecture

This document describes how the codebase is structured, how a simulation run flows through the system, and why the key design decisions were made.

## Layers

The project has two execution layers:

```
┌──────────────────────────────────────────────────────┐
│  Python layer                                        │
│  main.py → simulation.py / sweep.py                  │
│  template_model.py → CasADi symbolic dynamics        │
│  template_mpc.py   → acados OCP solver               │
│  template_simulator.py → acados IRK plant sim        │
└───────────────────┬──────────────────────────────────┘
                    │ generates shared libraries
                    ▼
┌──────────────────────────────────────────────────────┐
│  C++ layer                                           │
│  cpp_runtime/src/pendulum_runtime.cpp                │
│  Loads solver + sim .so/.dylib directly              │
│  Zero Python overhead, timing-accurate               │
└──────────────────────────────────────────────────────┘
```

Both layers share the same acados-generated solver artifacts in `c_generated_code/`.

## Module Responsibilities

| File | Role |
| --- | --- |
| `main.py` | CLI entry point — thin dispatch layer, no business logic |
| `simulation.py` | One closed-loop run: warm-start, step plant, log, postprocess |
| `sweep.py` | 2D control-interval × horizon parameter sweep + analysis |
| `template_model.py` | Symbolic N-link Lagrangian dynamics via CasADi; per-link defaults |
| `template_mpc.py` | acados OCP solver construction; solver profile selection and cache |
| `template_simulator.py` | 1 kHz physics simulator (acados IRK with CasADi fallback) |
| `scoring.py` | Sweep ranking: strict → relaxed_max_solve → relaxed_max_solve_and_track |
| `params_schema.py` | Typed `SimulationConfig` / `SimulationParams` dataclasses |
| `constants.py` | Physics constants, convergence thresholds, track limits |
| `metrics.py` | Timing, trajectory, convergence, acceleration, and derived-force metrics |
| `io_csv.py` | CSV read/write for time-series and sweep summaries |
| `defaults_updater.py` | Patches `template_model.py` defaults when a sweep winner changes |
| `runtime_env.py` | acados path setup; called before any acados import |
| `utils.py` | Shared small helpers |
| `scripts/update_readme.py` | Regenerates winners tables in README and docs/sweep_results.md |
| `visualization/` | Plots, GIF layouts, sweep heatmaps, and markdown report generation |

## Data Flow: Single Run

```
CLI: make run3
  └─ main.py --run-best-from-sweep
       └─ sweep.py: run_best_from_sweep()
            └─ reads data/tests/3 Pendulums/control_interval_sweep_summary.csv
                 └─ scoring.py: compute_control_interval_score() → winner row
                      └─ simulation.py: execute_closed_loop()
                           ├─ template_model.py: build symbolic model
                           ├─ template_mpc.py: build + cache acados OCP solver
                           ├─ template_simulator.py: build 1 kHz physics sim
                           └─ control loop (MPC step → physics substeps → log)
                                └─ visualization/: save GIF, PNGs, JSON, CSV, MD
```

## Data Flow: Sweep

```
CLI: make test3
  └─ main.py --sweep-control-intervals
       └─ sweep.py: sweep_control_intervals()
            ├─ builds 150-cell grid (10 intervals × 15 horizons)
            ├─ for 4-7 links: 300 cells (dual-mode: deadline-enforced + unbounded)
            ├─ runs cells in parallel via ProcessPoolExecutor
            │    └─ each cell → execute_closed_loop() → per-cell time_series.csv
            └─ writes control_interval_sweep_summary.csv

CLI: make results3
  └─ main.py --analyze-sweep-results
       └─ sweep.py: analyze_control_interval_sweep()
            ├─ scoring.py: compute_control_interval_score()
            ├─ visualization/sweep_plots.py: landscape, tradeoffs, top3 metrics, top3 GIF
            └─ visualization/reports.py: markdown summary
```

## Physics Simulation: Decoupled 1 kHz Tick

The plant simulator runs at **1 kHz (1 ms physics timestep)**, completely independent of the MPC control interval. Between MPC solves the last commanded cart acceleration is held constant (zero-order hold).

This decoupling matters: a 50 ms control interval means 50 physics substeps per MPC step. The controller only sees the state at the end of those 50 steps, but the dynamics are physically accurate throughout.

`PHYSICS_DT_S = 0.001` in `constants.py` controls the tick rate. Both the Python simulator (`template_simulator.py`) and the C++ runtime (`cpp_runtime/src/pendulum_runtime.cpp`) implement the identical substep loop.

## MPC Solver Architecture

The solver is built by `template_mpc.py` using acados. Two profiles are active:

**SQP_RTI (1-3 links)** — single-iteration real-time:

- `nlp_solver_type = SQP_RTI`, one iteration per step
- Solves in < 2 ms, well within 50-100 ms control intervals
- Safe for hardware deployment

**Full SQP (4-7 links)** — robustness-first:

- `nlp_solver_type = SQP` with `MERIT_BACKTRACKING` line search
- Iteration count, tolerances, and QP budget scale with link count
- Needed because 4-7 link swing-up creates harder nonlinear transients

Both profiles share `PARTIAL_CONDENSING_HPIPM` as the QP solver, `NONLINEAR_LS` cost, `GAUSS_NEWTON` Hessian approximation, and `IRK` integration.

The solver cache signature is computed in `template_mpc.py: _solver_signature()`. Changing solver options requires bumping the cache version to invalidate stale compiled artifacts.

See [docs/solver_design.md](docs/solver_design.md) for parameter tables and rationale.

## Sweep Scoring

`scoring.py: compute_control_interval_score()` applies three feasibility stages in order:

1. **`strict`** — keep rows where `status == success`, convergence is finite, cart stays within ±1.0 m, and `max_solve_ms < control_interval_ms`
2. **`relaxed_max_solve`** — drop the deadline filter; used for 5-6 links
3. **`relaxed_max_solve_and_track`** — also drop the track filter; used for 7 links

The final score within the feasible subset is:

```text
score = 0.7 × percentile_rank(convergence_time_s)
      + 0.3 × percentile_rank(p95_deadline_ratio)
```

`p95_deadline_ratio = p95_solve_ms / control_interval_ms` — normalizes solver
speed by the available budget so short and long control intervals are judged
fairly. Both terms use average-rank percentile normalization (immune to
outliers). Lower score is better.

## C++ Runtime

`cpp_runtime/src/pendulum_runtime.cpp` provides a timing-accurate closed-loop path:

- Loads the acados solver and simulator shared libraries directly
- Uses `#ifdef HAS_PENDULUM_NLINK` conditional compilation so one binary supports all 7 link counts
- Implements the identical 1 kHz physics substep loop as the Python simulator
- Writes `time_series.csv` in the same format as the Python path, so the same postprocessing pipeline works on both outputs

Build with `make build-native`. Run with `make run-native3`.

## Config and Profiles

| File | Purpose |
| --- | --- |
| `configs/profiles.json` | Per-link-count solver parameters; updated by `make updateN` |
| `configs/default.toml` | Sweep grid defaults (horizon range, interval range) |

`main.py` loads `default.toml` at startup. Command-line flags override it. `profiles.json` is read by `template_model.py` and `template_mpc.py` at solver-build time.

## Output Layout

```
data/
  <N> Pendulum(s)/              ← best-run outputs (committed)
    *.gif, *.png                 ← animations and plots
    run_metrics.json             ← timing and control metrics
    run_summary.md               ← human-readable summary
    time_series.csv              ← full trajectory log

  tests/
    <N> Pendulum(s)/             ← sweep outputs (committed)
      control_interval_sweep_summary.csv
      control_interval_sweep_summary.md
      control_interval_sweep_landscape.png
      control_interval_sweep_top3.gif
      <interval>ms/horizon_<H>/time_series.csv

  cross_system_comparison.png
  scaling_analysis.png
```

## Key Design Decisions

**Why CasADi for dynamics?** Symbolic derivation of the Lagrangian lets the same code generate exact Jacobians and Hessians for any link count N. No manual derivation needed when adding a new link.

**Why acados?** acados code-generates the OCP solver and plant simulator into C, giving near-native performance for the NMPC loop without writing the solver from scratch.

**Why decouple physics from MPC at 1 kHz?** Real hardware will have a physics rate much faster than any practical MPC interval. Decoupling makes the simulation physically faithful and the timing results meaningful — the controller sees what hardware would see.

**Why sweep 150-300 configurations per link count?** The optimal control interval and prediction horizon change significantly with link count. Automated sweeping removes human guesswork and produces defensible, reproducible tuning.

**Why two sweep modes for 4-7 links?** The "deadline-enforced" pass shows what a real-time deployment would achieve; the "unbounded" pass shows the best achievable control quality. Comparing them reveals the real-time feasibility cost.
