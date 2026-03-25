# Control-Interval Sweep Summary for 1 Pendulum (deadline_enforced mode)

## Executive Summary

- Search space: 6 intervals × 6 horizons = 10 rows
- Successful / converged / feasible rows: 10 / 10 / 10
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 40 ms / H=10
- Feasibility context: feasible
- Control interval: 40 ms, Horizon: 10 (0.40 s)
- Score: 0.178
- Convergence time: 1.120 s
- Avg / P95 / Max solve: 0.302 / 0.469 / 5.698 ms
- Cart max displacement: 0.504 m
- Max force: 80 N

## Why This Won

- Ranked from 10 scoreable candidates after `strict` filtering.
- It offers the best conservative tradeoff between convergence speed and P95 solve time.

## Landscape Insights

- Best latency headroom row: 50 ms / H=10 with max solve time 0.355 ms.
- Smallest cart displacement among converged rows: 20 ms / H=40 with cart max 0.286 m.
- Feasible coverage is 1 of the explored grid; relaxed-feasible coverage is 1.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 40 ms / H=10 | feasible | 0.178 | 1.120 | 0.302 | 0.469 | 5.698 | 0.504 | 80 |
| 2 | 50 ms / H=10 | feasible | 0.222 | 1.300 | 0.187 | 0.232 | 0.355 | 0.652 | 76.2 |
| 3 | 20 ms / H=20 | feasible | 0.267 | 1.060 | 0.348 | 0.544 | 1.292 | 0.594 | 80 |
| 4 | 20 ms / H=35 | feasible | 0.400 | 1.400 | 0.360 | 0.497 | 1.131 | 0.319 | 80 |
| 5 | 40 ms / H=15 | feasible | 0.589 | 1.440 | 0.568 | 1.053 | 5.209 | 0.484 | 80 |
| 6 | 70 ms / H=10 | feasible | 0.622 | 1.610 | 0.219 | 0.274 | 0.410 | 0.447 | 49.0 |
| 7 | 30 ms / H=20 | feasible | 0.622 | 1.440 | 0.374 | 0.792 | 1.347 | 0.522 | 80 |
| 8 | 20 ms / H=40 | feasible | 0.678 | 1.560 | 0.395 | 0.460 | 0.988 | 0.286 | 80 |

## Failure / Exclusion Breakdown

- `failed_run`: 0
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 10

## Best By Specialty

- Fastest convergence: 20 ms / H=20 (1.060 s)
- Lowest P95 solve time: 50 ms / H=10 (0.232 ms)
- Smallest cart displacement: 20 ms / H=40 (0.286 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=20 | feasible | 0.267 | 1.060 | 0.544 | 0.594 |
| 30 | 30 ms / H=20 | feasible | 0.622 | 1.440 | 0.792 | 0.522 |
| 40 | 40 ms / H=10 | feasible | 0.178 | 1.120 | 0.469 | 0.504 |
| 50 | 50 ms / H=10 | feasible | 0.222 | 1.300 | 0.232 | 0.652 |
| 60 | 60 ms / H=10 | feasible | 0.733 | 1.620 | 0.257 | 0.448 |
| 70 | 70 ms / H=10 | feasible | 0.622 | 1.610 | 0.274 | 0.447 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 40 ms / H=10 | feasible | 0.178 | 1.120 | 0.469 | 0.504 |
| 15 | 40 ms / H=15 | feasible | 0.589 | 1.440 | 1.053 | 0.484 |
| 20 | 20 ms / H=20 | feasible | 0.267 | 1.060 | 0.544 | 0.594 |
| 30 | 20 ms / H=30 | feasible | 0.689 | 1.440 | 0.967 | 0.604 |
| 35 | 20 ms / H=35 | feasible | 0.400 | 1.400 | 0.497 | 0.319 |
| 40 | 20 ms / H=40 | feasible | 0.678 | 1.560 | 0.460 | 0.286 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 20 | 20 | 0.40 | success | feasible | 0.267 | 1.060 | 0.348 | 0.544 | 1.292 | 0.594 | 80 | none | - |
| 20 | 30 | 0.60 | success | feasible | 0.689 | 1.440 | 0.540 | 0.967 | 2.901 | 0.604 | 80 | none | - |
| 20 | 35 | 0.70 | success | feasible | 0.400 | 1.400 | 0.360 | 0.497 | 1.131 | 0.319 | 80 | none | - |
| 20 | 40 | 0.80 | success | feasible | 0.678 | 1.560 | 0.395 | 0.460 | 0.988 | 0.286 | 80 | none | - |
| 30 | 20 | 0.60 | success | feasible | 0.622 | 1.440 | 0.374 | 0.792 | 1.347 | 0.522 | 80 | none | - |
| 40 | 10 | 0.40 | success | feasible | 0.178 | 1.120 | 0.302 | 0.469 | 5.698 | 0.504 | 80 | none | - |
| 40 | 15 | 0.60 | success | feasible | 0.589 | 1.440 | 0.568 | 1.053 | 5.209 | 0.484 | 80 | none | - |
| 50 | 10 | 0.50 | success | feasible | 0.222 | 1.300 | 0.187 | 0.232 | 0.355 | 0.652 | 76.2 | none | - |
| 60 | 10 | 0.60 | success | feasible | 0.733 | 1.620 | 0.200 | 0.257 | 0.389 | 0.448 | 74.2 | none | - |
| 70 | 10 | 0.70 | success | feasible | 0.622 | 1.610 | 0.219 | 0.274 | 0.410 | 0.447 | 49.0 | none | - |
