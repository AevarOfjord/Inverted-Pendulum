# Sweep Methodology

## Overview

For each link count, the controller is evaluated across a full matrix of **control intervals** (how often the MPC runs) and **prediction horizons** (how many steps into the future the MPC plans). The goal is to find the combination that swings up and balances fastest while remaining feasible on hardware.

---

## Two-Step Workflow

The sweep is split into two separate phases to avoid re-running expensive simulations just to change scoring parameters or output formats.

### Step 1 — Run Simulations

```bash
make test3         # runs all simulations for 3 links
```

Equivalent to:
```bash
python3 main.py --links 3 --sweep-control-intervals \
  --control-interval-start-ms 10 --control-interval-stop-ms 100 --control-interval-step-ms 10 \
  --sweep-start 5 --sweep-stop 75 --sweep-step 5
```

This runs every `(control_interval, horizon, tol_multiplier)` combination as an independent job with a fresh solver and saves:
- `data/tests/3 Pendulums/control_interval_sweep_summary.csv` — one row per simulation
- `data/tests/3 Pendulums/010ms/horizon_005_tol0.1/time_series.csv` — trajectory data for each run

### Step 2 — Score and Report

```bash
make test-results3    # loads CSV, applies filters, ranks results, generates reports
```

Equivalent to:
```bash
python3 main.py --links 3 --analyze-sweep-results
```

This reads the existing CSV, applies hard filters, computes scores, and writes all reports without running any simulations.

---

## The Matrix

The default sweep covers a 3D grid:

| Dimension | Range | Step | Total values |
|---|---|---|---|
| Control interval | 10–100 ms | 10 ms | 10 |
| Prediction horizon | 5–75 | 5 | 15 |
| KKT tolerance multiplier | 0.1, 1.0, 10.0 | — | 3 |

This gives **450 simulation runs per link count** (10 × 15 × 3).

The tolerance multiplier scales all four HPIPM KKT tolerances together relative to the solver profile's default. A multiplier of 0.1 means 10× tighter tolerances; 10.0 means 10× looser. The default multipliers are configured in `configs/default.toml` under `[sweep.solver_params]`.

---

## Hard Filters

Before scoring, two binary filters are applied. Any configuration that fails either filter is excluded entirely from ranking.

### Filter 1 — Hardware feasibility

```
max_solve_ms >= control_interval_ms  →  excluded
```

If the MPC solver's worst-case solve time equals or exceeds the control interval, the system cannot run in real time on hardware — the next control step would start before the previous solve finished. This is a hard constraint, not a penalty.

### Filter 2 — Track bounds

```
max_cart_excursion_m > 1.0 m  →  excluded
```

The simulated track is 2 metres total (±1 m from centre). Any run where the cart exceeds this limit is physically invalid — the cart would hit the end stop. The threshold is 1.0 m, stored as `TRACK_HALF_LENGTH_M` in `main.py`.

### Fallback when strict filtering removes everything

If the hardware-feasibility filter would leave **zero** scoreable rows for a given link count, the analysis re-runs candidate selection in two fallback stages:

1. Relax only the max-solve hard filter:
   - keep `status == success`
   - keep finite `convergence_time_s`
   - keep `max_cart_excursion_m <= 1.0 m`
2. If that still yields zero rows, also relax the track-excursion hard filter:
   - keep `status == success`
   - keep finite `convergence_time_s`

This lets high-link cases such as 7 links produce a ranked comparison set even when no run satisfies the original hardware and track assumptions.

---

## Scoring

After candidate filtering, the remaining configurations are scored. Lower score = better.

```
score = norm(convergence_time_s) + norm(p95_solve_ms)
```

Both metrics are **min-max normalised** across the final scored subset only:

```
norm(x) = (x − min) / (max − min)
```

This gives both terms a range of [0, 1] and equal implicit weight in the final score.

### Why these two metrics?

**Convergence time** — the primary goal. How quickly does the system swing up and stabilise? This is the most direct measure of controller quality.

**P95 solve time** — a practical safety margin beyond the hard filter. Max solve time is used for the binary hardware filter when strict-feasible rows exist, but a configuration where 95% of solves are already close to the deadline is fragile. P95 in the score rewards configurations that have comfortable solve time headroom.

### Why not include cart excursion in the score?

Cart excursion already has a hard threshold: runs that leave the track are excluded before scoring. Including a soft penalty for cart position on top of the hard filter would double-penalise runs near the boundary without adding meaningful information.

### Min-max normalisation vs. fixed weights

Using min-max normalisation means the score is relative to the other feasible runs in the same sweep, not absolute. This is intentional: the goal is to rank configurations relative to each other, and the scale of convergence time (seconds) vs. P95 solve time (milliseconds) would otherwise require arbitrary unit-mixing with fixed weights.

---

## Output Files

After `make test-results<N>`, exactly 5 files are generated:

| File | Description |
|---|---|
| `control_interval_sweep_top10.gif` | Animated GIF of the 10 best-scored runs |
| `control_interval_sweep_summary.csv` | Full results with scores (one row per simulation) |
| `control_interval_sweep_summary.md` | Markdown report with recommendation and top-10 table |
| `control_interval_sweep_top10_metrics.png` | 4-panel scatter: convergence time, max cart pos, max/avg solve time vs horizon for top 10 |
| `control_interval_sweep_top10_summary.png` | 2-panel scatter (convergence time, P95 solve vs horizon) + ranking table |

All files are written to `data/tests/N Pendulum(s)/`.

---

## Convergence Criteria

A simulation is considered converged (balanced) when all of the following hold simultaneously for a sustained period:

| Condition | Threshold |
|---|---|
| All angles within threshold of upright | ≤ 0.05 rad |
| All angular velocities below threshold | ≤ 0.25 rad/s |
| Cart position within threshold of centre | ≤ 0.10 m |

The `convergence_time_s` recorded in the CSV is the simulation time at which these conditions are first all satisfied and then remain satisfied until the end of the run.

---

## Source

Scoring: [`main.py`](../main.py) — function `compute_control_interval_score()`.

Sweep execution: [`main.py`](../main.py) — function `sweep_control_intervals()`.

Result analysis: [`main.py`](../main.py) — function `analyze_control_interval_sweep()`.
