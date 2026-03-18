# CLAUDE.md

This file gives repo-specific guidance for coding agents working in this project.

## Current Commands

```bash
# Full setup
make install

# Build the native C++ runtime and generate runtime assets for all 7 link counts
make build-native

# Run the scored sweep winner for a specific link count
make run3

# Run the native C++ default-runtime path explicitly
make run-native3

# Run the current 150-combination control-interval × horizon sweep
make test3

# Re-score an existing sweep and regenerate markdown/plots/GIFs
make results3

# Update configs/profiles.json defaults only if the sweep winner changed
make update3

# Batch targets
make test-all
make results-all
make update-all
make full3
```

`runN` and `run-nativeN` are intentionally different:

- `runN` calls `main.py --run-best-from-sweep` and uses the scored sweep winner when a sweep summary exists.
- `run-nativeN` runs the compiled C++ runtime with the prepared default runtime assets, then postprocesses the result.

## Architecture

This repo is a Python + C++ pipeline.

### Python layer

- `template_model.py`
  Builds the symbolic N-link dynamics and defines per-link default profiles.
- `template_mpc.py`
  Builds the acados OCP solver and selects the solver profile.
- `template_simulator.py`
  Python-side integrator wrapper used outside the native runtime.
- `main.py`
  CLI entry point for single runs, sweeps, scoring, report generation, runtime preparation, and postprocessing.
- `scoring.py`
  Shared ranking logic for control-interval sweeps:
  `strict` → `relaxed_max_solve` → `relaxed_max_solve_and_track`.
- `visualization/`
  Plots, GIF layouts, and markdown report generation.

### C++ layer

`cpp_runtime/src/pendulum_runtime.cpp` loads the generated acados solver shared libraries and runs the closed-loop loop without Python overhead.

## Current Sweep Model

The active sweep is 2D, not 3D:

- control interval: `10 ms` to `100 ms` in `10 ms` steps
- horizon: `5` to `75` in `5` step steps
- total combinations per link count: `150`

`make testN` runs those simulations and writes raw outputs under `data/tests/<N Pendulum(s)>/`.

`make resultsN` reads the existing CSV, recomputes scores, and regenerates:

- `control_interval_sweep_summary.md`
- `control_interval_sweep_top10_metrics.png`
- `control_interval_sweep_top10_summary.png`
- `control_interval_sweep_top10.gif`

The generated markdown summaries under `data/tests/*/control_interval_sweep_summary.md` should be treated as artifacts from `visualization/reports.py`, not hand-edited docs.

## Physics Simulation Fidelity

The plant simulator runs at a fixed 1 kHz (1 ms) physics tick, decoupled from the MPC control interval. Between MPC updates the last commanded force is held constant (zero-order hold). The constant `PHYSICS_DT_S` in `constants.py` sets the tick rate; `PhysicsSimulator` in `template_simulator.py` wraps the acados sim solver with a substep loop. The C++ runtime mirrors this via a `sim_in_set("T", physics_dt)` override and an identical substep loop.

## Solver Split

- `1–3` links use `SQP_RTI`
- `4–7` links use full `SQP`

For 4 to 7 links, `template_mpc.py` scales `nlp_solver_max_iter`, `tol`, and `qp_solver_iter_max` by link count instead of using a single fixed profile.

## Important Source Of Truth Files

- Thresholds and track limits: `constants.py`
- Per-link default horizon / `t_step`: `template_model.py`
- Solver profile and cache signature: `template_mpc.py`
- Sweep scoring and fallback rules: `scoring.py`
- Make targets: `Makefile`

## Output Locations

- Best-run outputs: `data/<N Pendulum(s)>/`
- Sweep outputs: `data/tests/<N Pendulum(s)>/`
- Generated acados solver exports: `c_generated_code/`
- C++ runtime build: `cpp_runtime/build/`
