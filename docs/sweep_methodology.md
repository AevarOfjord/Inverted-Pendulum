# Sweep Methodology

## Overview

Each link count is evaluated over a 2D matrix of:

- control interval
- prediction horizon

The goal is to find the best tradeoff between swing-up time and solver latency while respecting the real-time deadline and the `±1.5 m` track limit when possible.

## Matrix Size

The default sweep covers:

| Dimension | Range | Step | Count |
| --- | --- | --- | ---: |
| Control interval | `10 ms` to `100 ms` | `10 ms` | 10 |
| Horizon | `5` to `75` | `5` | 15 |

That is `10 × 15 = 150` combinations per link count.

There is no tolerance-multiplier sweep in the current workflow.

## Two-Step Workflow

### 1. Run the simulations

```bash
make test3
```

Equivalent CLI:

```bash
./.venv/bin/python main.py --links 3 --sweep-control-intervals \
  --control-interval-start-ms 10 \
  --control-interval-stop-ms 100 \
  --control-interval-step-ms 10 \
  --sweep-start 5 \
  --sweep-stop 75 \
  --sweep-step 5
```

This writes:

- `data/3 Pendulums/Tuning/Sweep/control_interval_sweep_summary.csv`
- per-run trajectory data under directories like `data/3 Pendulums/Tuning/Sweep/050ms/horizon_030/`

### 2. Score and regenerate reports

```bash
make results3
```

Equivalent CLI:

```bash
./.venv/bin/python main.py --links 3 --analyze-sweep-results
```

This does not rerun simulations. It only re-reads the CSV, reapplies ranking, and regenerates the markdown report, full-grid landscape plots, shortlist views, and top-3 GIF.

## Feasibility Stages

The scoring pipeline is implemented in [`scoring.py`](../scoring.py).

### `strict`

Keep rows that satisfy all of the following:

- `status == success`
- `convergence_time_s` is finite
- `max_cart_excursion_m <= 1.5`
- `max_solve_ms < control_interval_ms`

This is the preferred mode because it means the candidate both stays on track and meets the control deadline.

### `relaxed_max_solve`

If `strict` yields no candidates, drop only the deadline filter and keep:

- successful rows
- finite convergence
- in-track rows

This is used for 5 and 6 links in the current dataset.

### `relaxed_max_solve_and_track`

If that still yields no candidates, drop the track filter too and keep:

- successful rows
- finite convergence

This is used for the current 7-link winner because no row survives the stricter stages.

## Score

For the final scored subset:

```text
score = norm(convergence_time_s) + norm(p95_solve_ms)
```

Both terms are min-max normalized over the final scored subset only.

Lower score is better.

### Why these terms?

- `convergence_time_s` captures control quality.
- `p95_solve_ms` captures practical latency margin better than the average alone.

`max_solve_ms` is still critical, but it is used as a hard filter in strict mode rather than as a soft score term.

## Generated Outputs

After `make resultsN`, the repo writes:

| File | Purpose |
| --- | --- |
| `control_interval_sweep_summary.csv` | Full raw + scored sweep table |
| `control_interval_sweep_summary.md` | Human-readable recommendation report |
| `control_interval_sweep_landscape.png` | 2×2 full-grid heatmap dashboard |
| `control_interval_sweep_tradeoffs.png` | Full-sweep convergence vs latency tradeoff scatter |
| `control_interval_sweep_top3_metrics.png` | Ranked top-candidate engineering metrics comparison |
| `control_interval_sweep_top3_summary.png` | Winner card, shortlist table, and delta-to-winner panel |
| `control_interval_sweep_top3.gif` | Top-3 animation montage |

All files are written under `data/<N Pendulum(s)>/Tuning/Sweep/`.

## Convergence Criteria

A run is considered converged when all of the following stay satisfied through the end of the run:

| Metric | Threshold |
| --- | ---: |
| angle error | `<= 0.05 rad` |
| angular-rate magnitude | `<= 0.25 rad/s` |
| cart position magnitude | `<= 0.10 m` |

These thresholds come from [`constants.py`](../constants.py).

## Related Docs

- [Current sweep results](sweep_results.md)
- [Solver design](solver_design.md)
- [Hardware deployment](hardware_deployment.md)
