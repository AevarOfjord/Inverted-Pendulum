# Control-Interval Sweep Summary for 2 Pendulums (unbounded mode)

## Executive Summary

- Search space: 6 intervals × 9 horizons = 10 rows
- Successful / converged / feasible rows: 10 / 9 / 9
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 70 ms / H=10
- Feasibility context: feasible
- Control interval: 70 ms, Horizon: 10 (0.70 s)
- Score: 0.087
- Convergence time: 1.610 s
- Avg / P95 / Max solve: 0.401 / 0.516 / 2.343 ms
- Cart max displacement: 0.462 m
- Max force: 42.2 N

## Why This Won

- Ranked from 9 scoreable candidates after `strict` filtering.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 60 ms / H=25 with max solve time 0.920 ms.
- Smallest cart displacement among converged rows: 70 ms / H=10 with cart max 0.462 m.
- Feasible coverage is 0.900 of the explored grid; relaxed-feasible coverage is 0.900.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms / H=10 | feasible | 0.087 | 1.610 | 0.401 | 0.516 | 2.343 | 0.462 | 42.2 |
| 2 | 30 ms / H=30 | feasible | 0.188 | 1.470 | 0.522 | 0.641 | 1.012 | 0.733 | 37.8 |
| 3 | 60 ms / H=15 | feasible | 0.300 | 1.860 | 0.441 | 0.535 | 2.365 | 0.769 | 32.9 |
| 4 | 20 ms / H=60 | feasible | 0.438 | 1.840 | 1.000 | 1.124 | 34.272 | 0.687 | 34.8 |
| 5 | 70 ms / H=20 | feasible | 0.600 | 1.960 | 0.694 | 0.813 | 3.137 | 0.489 | 28.7 |
| 6 | 20 ms / H=75 | feasible | 0.650 | 1.860 | 1.209 | 1.462 | 4.589 | 0.479 | 32.3 |
| 7 | 40 ms / H=35 | feasible | 0.662 | 1.960 | 0.805 | 0.951 | 1.253 | 0.470 | 30.5 |
| 8 | 50 ms / H=30 | feasible | 0.762 | 2 | 0.726 | 0.854 | 1.240 | 0.573 | 29.9 |

## Failure / Exclusion Breakdown

- `failed_run`: 0
- `nonfinite_convergence`: 1
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 9

## Best By Specialty

- Fastest convergence: 30 ms / H=30 (1.470 s)
- Lowest P95 solve time: 70 ms / H=10 (0.516 ms)
- Smallest cart displacement: 70 ms / H=10 (0.462 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=60 | feasible | 0.438 | 1.840 | 1.124 | 0.687 |
| 30 | 30 ms / H=30 | feasible | 0.188 | 1.470 | 0.641 | 0.733 |
| 40 | 40 ms / H=35 | feasible | 0.662 | 1.960 | 0.951 | 0.470 |
| 50 | 50 ms / H=30 | feasible | 0.762 | 2 | 0.854 | 0.573 |
| 60 | 60 ms / H=15 | feasible | 0.300 | 1.860 | 0.535 | 0.769 |
| 70 | 70 ms / H=10 | feasible | 0.087 | 1.610 | 0.516 | 0.462 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 70 ms / H=10 | feasible | 0.087 | 1.610 | 0.516 | 0.462 |
| 15 | 60 ms / H=15 | feasible | 0.300 | 1.860 | 0.535 | 0.769 |
| 20 | 70 ms / H=20 | feasible | 0.600 | 1.960 | 0.813 | 0.489 |
| 25 | 60 ms / H=25 | feasible | 0.812 | 2.040 | 0.766 | 0.599 |
| 30 | 30 ms / H=30 | feasible | 0.188 | 1.470 | 0.641 | 0.733 |
| 35 | 40 ms / H=35 | feasible | 0.662 | 1.960 | 0.951 | 0.470 |
| 45 | 20 ms / H=45 | nonfinite_convergence | - | - | 1.902 | 124.224 |
| 60 | 20 ms / H=60 | feasible | 0.438 | 1.840 | 1.124 | 0.687 |
| 75 | 20 ms / H=75 | feasible | 0.650 | 1.860 | 1.462 | 0.479 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 20 | 45 | 0.90 | success | nonfinite_convergence | - | - | 1.257 | 1.902 | 4.260 | 124.224 | 80.0 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.438 | 1.840 | 1.000 | 1.124 | 34.272 | 0.687 | 34.8 | none | - |
| 20 | 75 | 1.50 | success | feasible | 0.650 | 1.860 | 1.209 | 1.462 | 4.589 | 0.479 | 32.3 | none | - |
| 30 | 30 | 0.90 | success | feasible | 0.188 | 1.470 | 0.522 | 0.641 | 1.012 | 0.733 | 37.8 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.662 | 1.960 | 0.805 | 0.951 | 1.253 | 0.470 | 30.5 | none | - |
| 50 | 30 | 1.50 | success | feasible | 0.762 | 2 | 0.726 | 0.854 | 1.240 | 0.573 | 29.9 | none | - |
| 60 | 15 | 0.90 | success | feasible | 0.300 | 1.860 | 0.441 | 0.535 | 2.365 | 0.769 | 32.9 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0.812 | 2.040 | 0.654 | 0.766 | 0.920 | 0.599 | 29.7 | none | - |
| 70 | 10 | 0.70 | success | feasible | 0.087 | 1.610 | 0.401 | 0.516 | 2.343 | 0.462 | 42.2 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.600 | 1.960 | 0.694 | 0.813 | 3.137 | 0.489 | 28.7 | none | - |
