# Control-Interval Sweep Summary for 1 Pendulum (unbounded mode)

## Executive Summary

- Search space: 4 intervals × 8 horizons = 10 rows
- Successful / converged / feasible rows: 10 / 10 / 10
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 10 ms / H=35
- Feasibility context: feasible
- Control interval: 10 ms, Horizon: 35 (0.35 s)
- Score: 0.267
- Convergence time: 0.940 s
- Avg / P95 / Max solve: 0.473 / 0.846 / 8.004 ms
- Cart max displacement: 0.606 m
- Max force: 80 N

## Why This Won

- Ranked from 10 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 40 ms / H=10 with max solve time 0.418 ms.
- Smallest cart displacement among converged rows: 40 ms / H=15 with cart max 0.484 m.
- Feasible coverage is 1 of the explored grid; relaxed-feasible coverage is 1.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 10 ms / H=35 | feasible | 0.267 | 0.940 | 0.473 | 0.846 | 8.004 | 0.606 | 80 |
| 2 | 10 ms / H=40 | feasible | 0.278 | 0.970 | 0.380 | 0.511 | 1.500 | 0.615 | 80 |
| 3 | 40 ms / H=10 | feasible | 0.311 | 1.120 | 0.183 | 0.230 | 0.418 | 0.504 | 80 |
| 4 | 20 ms / H=20 | feasible | 0.367 | 1.060 | 0.229 | 0.290 | 0.798 | 0.594 | 80 |
| 5 | 10 ms / H=45 | feasible | 0.389 | 1.020 | 0.444 | 0.542 | 1.726 | 0.624 | 80 |
| 6 | 30 ms / H=15 | feasible | 0.533 | 1.230 | 0.182 | 0.249 | 0.432 | 0.656 | 80 |
| 7 | 40 ms / H=15 | feasible | 0.656 | 1.440 | 0.240 | 0.305 | 0.452 | 0.484 | 80 |
| 8 | 10 ms / H=55 | feasible | 0.689 | 1.160 | 0.649 | 1.159 | 5.161 | 0.702 | 80 |

## Failure / Exclusion Breakdown

- `failed_run`: 0
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 10

## Best By Specialty

- Fastest convergence: 10 ms / H=35 (0.940 s)
- Lowest P95 solve time: 40 ms / H=10 (0.230 ms)
- Smallest cart displacement: 40 ms / H=15 (0.484 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=35 | feasible | 0.267 | 0.940 | 0.846 | 0.606 |
| 20 | 20 ms / H=20 | feasible | 0.367 | 1.060 | 0.290 | 0.594 |
| 30 | 30 ms / H=15 | feasible | 0.533 | 1.230 | 0.249 | 0.656 |
| 40 | 40 ms / H=10 | feasible | 0.311 | 1.120 | 0.230 | 0.504 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 40 ms / H=10 | feasible | 0.311 | 1.120 | 0.230 | 0.504 |
| 15 | 30 ms / H=15 | feasible | 0.533 | 1.230 | 0.249 | 0.656 |
| 20 | 20 ms / H=20 | feasible | 0.367 | 1.060 | 0.290 | 0.594 |
| 30 | 20 ms / H=30 | feasible | 0.789 | 1.440 | 0.416 | 0.604 |
| 35 | 10 ms / H=35 | feasible | 0.267 | 0.940 | 0.846 | 0.606 |
| 40 | 10 ms / H=40 | feasible | 0.278 | 0.970 | 0.511 | 0.615 |
| 45 | 10 ms / H=45 | feasible | 0.389 | 1.020 | 0.542 | 0.624 |
| 55 | 10 ms / H=55 | feasible | 0.689 | 1.160 | 1.159 | 0.702 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 35 | 0.35 | success | feasible | 0.267 | 0.940 | 0.473 | 0.846 | 8.004 | 0.606 | 80 | none | - |
| 10 | 40 | 0.40 | success | feasible | 0.278 | 0.970 | 0.380 | 0.511 | 1.500 | 0.615 | 80 | none | - |
| 10 | 45 | 0.45 | success | feasible | 0.389 | 1.020 | 0.444 | 0.542 | 1.726 | 0.624 | 80 | none | - |
| 10 | 55 | 0.55 | success | feasible | 0.689 | 1.160 | 0.649 | 1.159 | 5.161 | 0.702 | 80 | none | - |
| 20 | 20 | 0.40 | success | feasible | 0.367 | 1.060 | 0.229 | 0.290 | 0.798 | 0.594 | 80 | none | - |
| 20 | 30 | 0.60 | success | feasible | 0.789 | 1.440 | 0.307 | 0.416 | 0.882 | 0.604 | 80 | none | - |
| 30 | 15 | 0.45 | success | feasible | 0.533 | 1.230 | 0.182 | 0.249 | 0.432 | 0.656 | 80 | none | - |
| 30 | 20 | 0.60 | success | feasible | 0.722 | 1.440 | 0.237 | 0.315 | 0.544 | 0.522 | 80 | none | - |
| 40 | 10 | 0.40 | success | feasible | 0.311 | 1.120 | 0.183 | 0.230 | 0.418 | 0.504 | 80 | none | - |
| 40 | 15 | 0.60 | success | feasible | 0.656 | 1.440 | 0.240 | 0.305 | 0.452 | 0.484 | 80 | none | - |
