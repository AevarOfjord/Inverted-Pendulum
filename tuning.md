# Tuning Pipeline

This project now uses one canonical tuning pipeline for every link count `1..8`.

The controller is still a **force-input** MPC:

- MPC output is bounded cart force
- cart acceleration is an outcome of the plant dynamics
- sweep chooses timing
- CMA-ES tunes all cost weights

## Overview

For each link count, the pipeline is:

1. run a dual-mode sweep over `control interval × horizon`
2. rerun the top `10` rows from each mode serially
3. pick the best **Feasible** timing pair if one exists
4. otherwise fall back to the best **Nonfeasible** timing pair
5. run CMA-ES once on that fixed timing pair
6. apply the tuned weights to `configs/profiles.json`
7. run a second dual-mode sweep using those tuned weights
8. rerun the top `10` rows from that second sweep serially
9. write final run artifacts under `Results/`
10. update `profiles.json` from the final **Feasible** winner when available, otherwise from the final **Nonfeasible** winner

## Modes

The whole pipeline uses two canonical mode names:

- `Feasible`
  - internal mode: `deadline_enforced`
  - deployable interpretation
  - deadline misses are treated as infeasible

- `Nonfeasible`
  - internal mode: `unbounded`
  - quality-only interpretation
  - solver may exceed the real-time deadline

`auto` mode always means:

- try **Feasible** first
- fall back to **Nonfeasible** only if no feasible winner exists

## Directory Layout

All artifacts now live under:

```text
data/<N> Pendulum(s)/
  Results/
    Feasible/
    Nonfeasible/
    control_interval_comparison.gif
  Tuning/
    Sweep/
      Feasible/
      Nonfeasible/
    CMA-ES/
      best_result.json
      best_result.md
      study_config.json
      trial_history.csv
      objective_history.png
      parameter_trace.png
      Feasible/
      Nonfeasible/
```

### Results

`Results/Feasible/` and `Results/Nonfeasible/` contain the **final** best runs after the full sweep + CMA-ES pipeline, not the pre-CMA-ES sweep winners.

Typical files in each final result directory:

- `run_summary.md`
- `run_metrics.json`
- `time_series.csv`
- `summary_plots.png`
- `solver_timing.png`
- 2D GIF
- 3D GIF

### Sweep Tuning Artifacts

`Tuning/Sweep/Feasible/` and `Tuning/Sweep/Nonfeasible/` contain:

- analyzed sweep CSV
- generated markdown summary
- sweep landscape and tradeoff plots
- top-row summary plots
- comparison GIFs for the top rows

These are the canonical sweep artifacts used by docs and downstream tuning.

### CMA-ES Artifacts

`Tuning/CMA-ES/` contains the study-level tuner outputs:

- `study_config.json`
- `trial_history.csv`
- `best_result.json`
- `best_result.md`
- `objective_history.png`
- `parameter_trace.png`

When `make cmaes` is run standalone, `Tuning/CMA-ES/Feasible/` and `Tuning/CMA-ES/Nonfeasible/` contain the post-CMA-ES reruns of the original sweep top `10` timing candidates for each mode.

## Stage 1: Dual-Mode Sweep

The sweep searches:

- control interval in milliseconds
- horizon length in stages

By default:

- control interval: `10 ms` to `100 ms`
- step: `10 ms`
- horizon: `5` to `75`
- step: `5`

That is `10 × 15 = 150` timing cells per mode.

Every link count now runs both modes, except that the deadline-enforced pass for `7+` links may still be skipped by the existing high-link safeguard unless explicitly re-enabled.

## Serial Top-10 Revalidation

The parallel sweep is good for throughput but noisy for solve-time measurement.

So after loading each sweep CSV, the analyzer:

1. selects the top `10` candidates for that mode
2. reruns those `10` rows one at a time
3. overwrites the noisy parallel metrics with the serial rerun metrics
4. rescoring happens from the corrected rows

This is done separately for:

- `Tuning/Sweep/Feasible/`
- `Tuning/Sweep/Nonfeasible/`

### Feasible Top-10 Selection Order

For `deadline_enforced`, the top-10 order is explicit:

1. rows that already converge and pass all gates with `0` missed deadlines
2. converged rows excluded only by `deadline_missed`, ordered by fewest misses
3. converged rows excluded by `incomplete_hold`
4. other converged rows
5. failures only if needed to fill the `10`

This ordering is deterministic.

## Winner Selection After Sweep

After serial revalidation:

- the best **Feasible** row is the first choice for downstream tuning
- if no feasible winner exists, the best **Nonfeasible** row is used instead

That chosen row freezes:

- `t_step`
- `n_horizon`

for the entire CMA-ES study.

## Stage 2: CMA-ES

CMA-ES tunes the full cost-weight set:

- `input_regularization`
- `w_energy_stage`
- `w_upright_stage`
- `w_angular_velocity_stage`
- `w_cart_position_stage`
- `w_cart_velocity_stage`
- `w_energy_terminal`
- `w_upright_terminal`
- `w_angular_velocity_terminal`
- `w_cart_position_terminal`
- `w_cart_velocity_terminal`

The following remain fixed during one study:

- `t_step`
- `n_horizon`
- hardware caps
- `angular_velocity_limit`
- physical masses and lengths

### Evaluation Set

Each CMA-ES candidate is evaluated on `5` deterministic initial-angle variants:

- the default initial condition
- four fixed nearby perturbations

The same `5` variants are used for every candidate so scores are directly comparable.

### Objective

The current objective is fast feasible balance:

- lower convergence time is better
- hard penalties apply for:
  - failed run
  - incomplete hold
  - track-limit violation
  - non-finite metrics
- deadline penalties are applied only when the chosen sweep winner came from `Feasible`

Lower score is better.

## Post-CMA-ES Second Sweep

For the full pipeline, CMA-ES is followed by a brand new sweep, not just a rerun of the original top `10`.

That second sweep:

1. uses the tuned weights written by CMA-ES
2. searches the full `control interval × horizon` grid again
3. serially revalidates the top `10` candidates for each mode
4. selects the final timing winners under the tuned controller

This is the important distinction:

- the first sweep is used to choose a timing anchor for CMA-ES
- the second sweep is used to choose the final timing pair after the weights have changed

## Final Default Update

After the post-CMA-ES second sweep:

- if a final **Feasible** winner exists, it is written into `configs/profiles.json`
- otherwise the final **Nonfeasible** winner is written

The persisted profile includes:

- `n_horizon`
- `t_step`
- all tuned cost weights

Then runtime assets are regenerated from that final profile.

## Make Targets

### `make sweep LINKS=N`

Runs:

1. dual-mode sweep
2. sweep analysis
3. top-10 serial revalidation for both modes

Outputs go to:

- `data/<N> Pendulum(s)/Tuning/Sweep/...`

### `make cmaes LINKS=N`

Requires existing sweep artifacts.

Runs:

1. choose best **Feasible** sweep winner if present, else best **Nonfeasible**
2. run CMA-ES once on that timing pair
3. rerun the original sweep top `10` candidates for both modes using tuned weights
4. write final winners to `Results/...`
5. update `profiles.json` from the final winner selection
6. refresh docs and cross-system plots

CMA-ES candidate evaluations can run in parallel inside each generation.

- CLI: `--parallel-cmaes N`
- Make: `CMAES_WORKERS=N`

Each candidate writes to its own generation/candidate subdirectory, so parallel runs do not overwrite one another.

### `make full LINKS=N`

Runs the whole pipeline:

1. `make sweep`
2. run CMA-ES in study-only mode
3. apply the tuned weights
4. clear intermediate `Tuning/Sweep` and `Results` data
5. `make sweep` again using the tuned weights
6. run final sweep winners into `Results/...`
7. update default timing from the second sweep winner
8. refresh docs and cross-system plots

### `make refine LINKS=N`

Runs two complete full passes back-to-back:

1. `make full`
2. `make full` again, now starting from the improved defaults written by pass 1

This is useful when the first sweep was performed with rough weights and you want
to re-sweep timing after CMA-ES has improved the controller.

### Aliases

- `make sweep1` … `make sweep8`
- `make cmaes1` … `make cmaes8`
- `make cmaes-all`
- `make full1` … `make full8`
- `make full-all`
- `make refine1` … `make refine8`
- `make refine-all`

## Documentation Refresh

`make update` now refreshes documentation and cross-system plots from the canonical outputs:

- sweep tables are read from `data/<N> Pendulum(s)/Tuning/Sweep/...`
- cross-system plots are read from `data/<N> Pendulum(s)/Results/...`

## Practical Interpretation

The pipeline now deliberately separates three questions:

1. which timing cells are promising under the baseline weights
2. which weight vector is best on the best feasible timing cell
3. which timing cell is best once those tuned weights are applied and re-swept

That is why there are two timing selections:

- one before CMA-ES
- one after CMA-ES

The final artifacts under `Results/` are the only canonical outputs for the tuned controller.
