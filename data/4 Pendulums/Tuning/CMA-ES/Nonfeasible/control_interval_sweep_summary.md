# Control-Interval Sweep Summary for 4 Pendulums (unbounded mode)

## Executive Summary

- Search space: 5 intervals × 8 horizons = 10 rows
- Successful / converged / feasible rows: 10 / 10 / 10
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 50 ms / H=20
- Feasibility context: feasible
- Control interval: 50 ms, Horizon: 20 (1 s)
- Score: 0.100
- Convergence time: 1.800 s
- Avg / P95 / Max solve: 11.196 / 40.732 / 100.440 ms
- Cart max displacement: 0.723 m
- Max force: 69.9 N

## Why This Won

- Ranked from 10 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 30 ms / H=35 with max solve time 68.060 ms.
- Smallest cart displacement among converged rows: 30 ms / H=35 with cart max 0.627 m.
- Feasible coverage is 1 of the explored grid; relaxed-feasible coverage is 1.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 ms / H=20 | feasible | 0.100 | 1.800 | 11.196 | 40.732 | 100.440 | 0.723 | 69.9 |
| 2 | 40 ms / H=25 | feasible | 0.211 | 1.880 | 8.943 | 36.226 | 89.239 | 0.906 | 72.8 |
| 3 | 30 ms / H=35 | feasible | 0.222 | 1.920 | 7.107 | 22.756 | 68.060 | 0.627 | 80.0 |
| 4 | 50 ms / H=25 | feasible | 0.344 | 2.250 | 10.543 | 37.864 | 87.008 | 1.283 | 34.9 |
| 5 | 20 ms / H=60 | feasible | 0.433 | 2.180 | 10.644 | 36.199 | 94.257 | 1.227 | 79.6 |
| 6 | 60 ms / H=20 | feasible | 0.506 | 2.400 | 9.067 | 29.211 | 83.314 | 1.403 | 50.9 |
| 7 | 20 ms / H=50 | feasible | 0.656 | 2.360 | 12.101 | 47.798 | 127.792 | 1.479 | 70.2 |
| 8 | 40 ms / H=30 | feasible | 0.672 | 2.400 | 11.641 | 41.074 | 106.929 | 1.416 | 56.6 |

## Failure / Exclusion Breakdown

- `failed_run`: 0
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 10

## Best By Specialty

- Fastest convergence: 50 ms / H=20 (1.800 s)
- Lowest P95 solve time: 30 ms / H=35 (22.756 ms)
- Smallest cart displacement: 30 ms / H=35 (0.627 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=60 | feasible | 0.433 | 2.180 | 36.199 | 1.227 |
| 30 | 30 ms / H=35 | feasible | 0.222 | 1.920 | 22.756 | 0.627 |
| 40 | 40 ms / H=25 | feasible | 0.211 | 1.880 | 36.226 | 0.906 |
| 50 | 50 ms / H=20 | feasible | 0.100 | 1.800 | 40.732 | 0.723 |
| 60 | 60 ms / H=20 | feasible | 0.506 | 2.400 | 29.211 | 1.403 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 50 ms / H=20 | feasible | 0.100 | 1.800 | 40.732 | 0.723 |
| 25 | 40 ms / H=25 | feasible | 0.211 | 1.880 | 36.226 | 0.906 |
| 30 | 40 ms / H=30 | feasible | 0.672 | 2.400 | 41.074 | 1.416 |
| 35 | 30 ms / H=35 | feasible | 0.222 | 1.920 | 22.756 | 0.627 |
| 45 | 20 ms / H=45 | feasible | 0.933 | 4.140 | 36.665 | 1.182 |
| 50 | 20 ms / H=50 | feasible | 0.656 | 2.360 | 47.798 | 1.479 |
| 55 | 20 ms / H=55 | feasible | 0.922 | 2.540 | 49.123 | 0.872 |
| 60 | 20 ms / H=60 | feasible | 0.433 | 2.180 | 36.199 | 1.227 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 20 | 45 | 0.90 | success | feasible | 0.933 | 4.140 | 12.186 | 36.665 | 118.012 | 1.182 | 80.0 | none | - |
| 20 | 50 | 1 | success | feasible | 0.656 | 2.360 | 12.101 | 47.798 | 127.792 | 1.479 | 70.2 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.922 | 2.540 | 12.105 | 49.123 | 185.388 | 0.872 | 80.0 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.433 | 2.180 | 10.644 | 36.199 | 94.257 | 1.227 | 79.6 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.222 | 1.920 | 7.107 | 22.756 | 68.060 | 0.627 | 80.0 | none | - |
| 40 | 25 | 1 | success | feasible | 0.211 | 1.880 | 8.943 | 36.226 | 89.239 | 0.906 | 72.8 | none | - |
| 40 | 30 | 1.20 | success | feasible | 0.672 | 2.400 | 11.641 | 41.074 | 106.929 | 1.416 | 56.6 | none | - |
| 50 | 20 | 1 | success | feasible | 0.100 | 1.800 | 11.196 | 40.732 | 100.440 | 0.723 | 69.9 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.344 | 2.250 | 10.543 | 37.864 | 87.008 | 1.283 | 34.9 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.506 | 2.400 | 9.067 | 29.211 | 83.314 | 1.403 | 50.9 | none | - |
