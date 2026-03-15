# Sweep Results: Current Best Parameters

## Overview

Each link count was evaluated across a 10 x 15 matrix of control intervals (10-100 ms) and prediction horizons (N=5-75). The ranking flow now has three stages:

1. `strict`:
   keep only successful runs with finite convergence, `max_solve_ms < control_interval_ms`, and `max_cart_excursion_m <= 1.0 m`
2. `relaxed_max_solve`:
   if `strict` yields no candidates, drop only the max-solve hard filter
3. `relaxed_max_solve_and_track`:
   if `relaxed_max_solve` still yields no candidates, also drop the track-excursion hard filter and rank all successful runs with finite convergence

Scores are still computed as:

```text
score = norm(convergence_time_s) + norm(p95_solve_ms)
```

Lower score is better.

See [sweep_methodology.md](sweep_methodology.md) for the scoring details and [README.md](../README.md) for the high-level project summary.

## Results Summary

| Links | Best interval | Best horizon | Score | Ranking mode | Conv. time | Avg solve | P95 solve | Max solve | Strict-feasible runs | Relaxed-feasible runs |
|:-----:|:-------------:|:------------:|:-----:|:------------:|:----------:|:---------:|:---------:|:---------:|:--------------------:|:---------------------:|
| 1 | 100 ms | 5 | 0.059 | strict | 3.30 s | 0.18 ms | 0.21 ms | 0.29 ms | 123 | 124 |
| 2 | 80 ms | 10 | 0.090 | strict | 2.88 s | 0.48 ms | 0.59 ms | 0.96 ms | 85 | 85 |
| 3 | 50 ms | 30 | 0.000 | strict | 2.35 s | 2.53 ms | 2.67 ms | 3.14 ms | 7 | 8 |
| 4 | 80 ms | 20 | 0.554 | strict | 2.88 s | 23.54 ms | 29.95 ms | 55.88 ms | 4 | 10 |
| 5 | 70 ms | 25 | 0.093 | relaxed_max_solve | 3.15 s | 48.56 ms | 65.09 ms | 89.89 ms | 0 | 6 |
| 6 | 100 ms | 20 | 0.000 | relaxed_max_solve | 2.90 s | 84.52 ms | 170.90 ms | 173.15 ms | 0 | 2 |
| 7 | 50 ms | 40 | 0.781 | relaxed_max_solve_and_track | 3.65 s | 344.32 ms | 508.48 ms | 520.11 ms | 0 | 0 |

## What Changed In Practice

### 1-4 links still win under strict scoring

The lower-link cases still have at least some runs that satisfy both hard filters, so the ranking result is a conventional recommendation:

- 1 link: `100 ms`, `N=5`
- 2 links: `80 ms`, `N=10`
- 3 links: `50 ms`, `N=30`
- 4 links: `80 ms`, `N=20`

These winners remain the most useful defaults for normal closed-loop runs because they satisfy the original hardware and track assumptions.

### 5-6 links now rank under `relaxed_max_solve`

For 5 and 6 links, no runs satisfy the real-time hard filter, but some successful in-track runs remain once the max-solve threshold is relaxed:

- 5 links: `70 ms`, `N=25`
- 6 links: `100 ms`, `N=20`

These winners are not real-time safe under the original deadline test, but they are still the best in-track tradeoff between convergence and p95 solve time among successful runs.

### 7 links now requires the third fallback

For 7 links, relaxing the max-solve filter alone is still not enough because the successful converged runs also exceed the 1.0 m track-excursion limit. The current best-ranked comparison therefore comes from `relaxed_max_solve_and_track`:

- 7 links: `50 ms`, `N=40`

This gives the 7-link case a real ranked top-10 list, plots, and GIF, but it should be interpreted as a best available comparison among successful runs rather than a configuration that satisfies the original physical constraints.

## General Patterns

### Horizon length still grows with problem complexity

The winning horizon increases with link count overall:

- 1: `5`
- 2: `10`
- 3: `30`
- 4: `20`
- 5: `25`
- 6: `20`
- 7: `40`

The exact winners now depend not only on dynamics complexity, but also on which fallback stage is needed to produce a scoreable set.

### Control interval is now partly a scoring-mode story

For 1-4 links, the best interval remains a direct strict recommendation. For 5-7 links, the winning interval is now partly influenced by which runs remain after each fallback stage:

- 5 links prefers `70 ms` once max-solve is relaxed
- 6 links prefers `100 ms` once max-solve is relaxed
- 7 links prefers `50 ms` only after both max-solve and track-excursion filters are relaxed

That means the interval should be read together with the ranking mode, not in isolation.

## How to Rebuild These Results

```bash
# Re-score and regenerate all reports from existing sweep CSVs
make test-results-all
```

Or for a single link count:

```bash
./.venv/bin/python main.py --links 7 --analyze-sweep-results
```

Generated outputs live under `data/tests/<N Pendulum(s)>/` and include:

- `control_interval_sweep_summary.csv`
- `control_interval_sweep_summary.md`
- `control_interval_sweep_heatmaps.png`
- `control_interval_sweep_top10_overlay.png`
- `control_interval_sweep_top10_score.png`
- `control_interval_sweep_top10.gif`

## Source

Scoring and ranking: [`main.py`](../main.py) — `compute_control_interval_score()`, `analyze_control_interval_sweep()`

Generated summaries: `data/tests/<N> Pendulum(s)/control_interval_sweep_summary.csv`

Methodology: [sweep_methodology.md](sweep_methodology.md)
