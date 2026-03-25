# Control-Interval Sweep Summary for 2 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 7 intervals × 8 horizons = 10 rows
- Successful / converged / feasible rows: 10 / 9 / 9
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 70 ms / H=10
- Feasibility context: feasible
- Control interval: 70 ms, Horizon: 10 (0.70 s)
- Score: 0
- Convergence time: 1.610 s
- Avg / P95 / Max solve: 0.339 / 0.399 / 0.532 ms
- Cart max displacement: 0.462 m
- Max force: 42.2 N

## Why This Won

- Ranked from 9 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 70 ms / H=10 with max solve time 0.532 ms.
- Smallest cart displacement among converged rows: 70 ms / H=10 with cart max 0.462 m.
- Feasible coverage is 0.900 of the explored grid; relaxed-feasible coverage is 0.900.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms / H=10 | feasible | 0 | 1.610 | 0.339 | 0.399 | 0.532 | 0.462 | 42.2 |
| 2 | 60 ms / H=15 | feasible | 0.212 | 1.860 | 0.408 | 0.521 | 0.620 | 0.769 | 32.9 |
| 3 | 40 ms / H=30 | feasible | 0.275 | 1.760 | 0.766 | 0.897 | 2.105 | 0.620 | 31.4 |
| 4 | 70 ms / H=20 | feasible | 0.462 | 1.960 | 0.636 | 0.778 | 1.399 | 0.489 | 28.7 |
| 5 | 40 ms / H=35 | feasible | 0.487 | 1.960 | 0.870 | 1.044 | 1.982 | 0.470 | 30.5 |
| 6 | 60 ms / H=25 | feasible | 0.719 | 2.040 | 0.678 | 0.848 | 1.148 | 0.599 | 29.7 |
| 7 | 50 ms / H=30 | feasible | 0.738 | 2 | 0.845 | 1.376 | 3.932 | 0.573 | 29.9 |
| 8 | 80 ms / H=10 | feasible | 0.775 | 2.400 | 0.474 | 0.696 | 1.222 | 0.680 | 30.2 |

## Failure / Exclusion Breakdown

- `failed_run`: 0
- `nonfinite_convergence`: 1
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 9

## Best By Specialty

- Fastest convergence: 70 ms / H=10 (1.610 s)
- Lowest P95 solve time: 70 ms / H=10 (0.399 ms)
- Smallest cart displacement: 70 ms / H=10 (0.462 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=45 | nonfinite_convergence | - | - | 1.873 | 124.224 |
| 30 | 30 ms / H=40 | feasible | 0.831 | 2.040 | 0.809 | 0.553 |
| 40 | 40 ms / H=30 | feasible | 0.275 | 1.760 | 0.897 | 0.620 |
| 50 | 50 ms / H=30 | feasible | 0.738 | 2 | 1.376 | 0.573 |
| 60 | 60 ms / H=15 | feasible | 0.212 | 1.860 | 0.521 | 0.769 |
| 70 | 70 ms / H=10 | feasible | 0 | 1.610 | 0.399 | 0.462 |
| 80 | 80 ms / H=10 | feasible | 0.775 | 2.400 | 0.696 | 0.680 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 70 ms / H=10 | feasible | 0 | 1.610 | 0.399 | 0.462 |
| 15 | 60 ms / H=15 | feasible | 0.212 | 1.860 | 0.521 | 0.769 |
| 20 | 70 ms / H=20 | feasible | 0.462 | 1.960 | 0.778 | 0.489 |
| 25 | 60 ms / H=25 | feasible | 0.719 | 2.040 | 0.848 | 0.599 |
| 30 | 40 ms / H=30 | feasible | 0.275 | 1.760 | 0.897 | 0.620 |
| 35 | 40 ms / H=35 | feasible | 0.487 | 1.960 | 1.044 | 0.470 |
| 40 | 30 ms / H=40 | feasible | 0.831 | 2.040 | 0.809 | 0.553 |
| 45 | 20 ms / H=45 | nonfinite_convergence | - | - | 1.873 | 124.224 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 20 | 45 | 0.90 | success | nonfinite_convergence | - | - | 1.242 | 1.873 | 4.273 | 124.224 | 80.0 | none | - |
| 30 | 40 | 1.20 | success | feasible | 0.831 | 2.040 | 0.630 | 0.809 | 1.492 | 0.553 | 50.6 | none | - |
| 40 | 30 | 1.20 | success | feasible | 0.275 | 1.760 | 0.766 | 0.897 | 2.105 | 0.620 | 31.4 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.487 | 1.960 | 0.870 | 1.044 | 1.982 | 0.470 | 30.5 | none | - |
| 50 | 30 | 1.50 | success | feasible | 0.738 | 2 | 0.845 | 1.376 | 3.932 | 0.573 | 29.9 | none | - |
| 60 | 15 | 0.90 | success | feasible | 0.212 | 1.860 | 0.408 | 0.521 | 0.620 | 0.769 | 32.9 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0.719 | 2.040 | 0.678 | 0.848 | 1.148 | 0.599 | 29.7 | none | - |
| 70 | 10 | 0.70 | success | feasible | 0 | 1.610 | 0.339 | 0.399 | 0.532 | 0.462 | 42.2 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.462 | 1.960 | 0.636 | 0.778 | 1.399 | 0.489 | 28.7 | none | - |
| 80 | 10 | 0.80 | success | feasible | 0.775 | 2.400 | 0.474 | 0.696 | 1.222 | 0.680 | 30.2 | none | - |
