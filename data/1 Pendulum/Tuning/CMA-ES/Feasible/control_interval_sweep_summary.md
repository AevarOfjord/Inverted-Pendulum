# Control-Interval Sweep Summary for 1 Pendulum (deadline_enforced mode)

## Executive Summary

- Search space: 5 intervals × 5 horizons = 10 rows
- Successful / converged / feasible rows: 10 / 10 / 10
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 30 ms / H=35
- Feasibility context: feasible
- Control interval: 30 ms, Horizon: 35 (1.05 s)
- Score: 0.267
- Convergence time: 2.610 s
- Avg / P95 / Max solve: 0.312 / 0.397 / 1.000 ms
- Cart max displacement: 0.433 m
- Max force: 80.0 N

## Why This Won

- Ranked from 10 scoreable candidates after `strict` filtering.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 40 ms / H=30 with max solve time 0.830 ms.
- Smallest cart displacement among converged rows: 70 ms / H=15 with cart max 0.351 m.
- Feasible coverage is 1 of the explored grid; relaxed-feasible coverage is 1.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 30 ms / H=35 | feasible | 0.267 | 2.610 | 0.312 | 0.397 | 1.000 | 0.433 | 80.0 |
| 2 | 70 ms / H=15 | feasible | 0.289 | 2.590 | 0.700 | 1.169 | 1.817 | 0.351 | 53.2 |
| 3 | 60 ms / H=15 | feasible | 0.300 | 2.340 | 1.226 | 3.807 | 7.857 | 0.469 | 56.5 |
| 4 | 40 ms / H=30 | feasible | 0.311 | 2.800 | 0.404 | 0.485 | 0.830 | 0.474 | 72.9 |
| 5 | 50 ms / H=20 | feasible | 0.344 | 2.500 | 0.720 | 1.309 | 3.288 | 0.430 | 63.5 |
| 6 | 50 ms / H=25 | feasible | 0.533 | 2.850 | 0.416 | 0.724 | 1.091 | 0.542 | 65.3 |
| 7 | 60 ms / H=20 | feasible | 0.589 | 2.820 | 0.533 | 1.034 | 1.994 | 0.450 | 58.7 |
| 8 | 60 ms / H=25 | feasible | 0.722 | 3.300 | 0.507 | 0.895 | 1.742 | 0.601 | 58.6 |

## Failure / Exclusion Breakdown

- `failed_run`: 0
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 10

## Best By Specialty

- Fastest convergence: 60 ms / H=15 (2.340 s)
- Lowest P95 solve time: 30 ms / H=35 (0.397 ms)
- Smallest cart displacement: 70 ms / H=15 (0.351 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 30 | 30 ms / H=35 | feasible | 0.267 | 2.610 | 0.397 | 0.433 |
| 40 | 40 ms / H=30 | feasible | 0.311 | 2.800 | 0.485 | 0.474 |
| 50 | 50 ms / H=20 | feasible | 0.344 | 2.500 | 1.309 | 0.430 |
| 60 | 60 ms / H=15 | feasible | 0.300 | 2.340 | 3.807 | 0.469 |
| 70 | 70 ms / H=15 | feasible | 0.289 | 2.590 | 1.169 | 0.351 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 15 | 70 ms / H=15 | feasible | 0.289 | 2.590 | 1.169 | 0.351 |
| 20 | 50 ms / H=20 | feasible | 0.344 | 2.500 | 1.309 | 0.430 |
| 25 | 50 ms / H=25 | feasible | 0.533 | 2.850 | 0.724 | 0.542 |
| 30 | 40 ms / H=30 | feasible | 0.311 | 2.800 | 0.485 | 0.474 |
| 35 | 30 ms / H=35 | feasible | 0.267 | 2.610 | 0.397 | 0.433 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 30 | 35 | 1.05 | success | feasible | 0.267 | 2.610 | 0.312 | 0.397 | 1.000 | 0.433 | 80.0 | none | - |
| 40 | 30 | 1.20 | success | feasible | 0.311 | 2.800 | 0.404 | 0.485 | 0.830 | 0.474 | 72.9 | none | - |
| 50 | 20 | 1 | success | feasible | 0.344 | 2.500 | 0.720 | 1.309 | 3.288 | 0.430 | 63.5 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.533 | 2.850 | 0.416 | 0.724 | 1.091 | 0.542 | 65.3 | none | - |
| 60 | 15 | 0.90 | success | feasible | 0.300 | 2.340 | 1.226 | 3.807 | 7.857 | 0.469 | 56.5 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.589 | 2.820 | 0.533 | 1.034 | 1.994 | 0.450 | 58.7 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0.722 | 3.300 | 0.507 | 0.895 | 1.742 | 0.601 | 58.6 | none | - |
| 60 | 35 | 2.10 | success | feasible | 0.867 | 4.440 | 0.575 | 1.016 | 3.992 | 0.437 | 58.7 | none | - |
| 70 | 15 | 1.05 | success | feasible | 0.289 | 2.590 | 0.700 | 1.169 | 1.817 | 0.351 | 53.2 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.778 | 3.080 | 0.946 | 1.421 | 24.736 | 0.657 | 53.4 | none | - |
