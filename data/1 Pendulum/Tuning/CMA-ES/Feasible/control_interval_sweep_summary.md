# Control-Interval Sweep Summary for 1 Pendulum (deadline_enforced mode)

## Executive Summary

- Search space: 5 intervals × 6 horizons = 10 rows
- Successful / converged / feasible rows: 10 / 10 / 10
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 70 ms / H=10
- Feasibility context: feasible
- Control interval: 70 ms, Horizon: 10 (0.70 s)
- Score: 0
- Convergence time: 3.010 s
- Avg / P95 / Max solve: 0.393 / 0.558 / 2.109 ms
- Cart max displacement: 0.827 m
- Max force: 50.0 N

## Why This Won

- Ranked from 10 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 60 ms / H=25 with max solve time 1.197 ms.
- Smallest cart displacement among converged rows: 50 ms / H=25 with cart max 0.501 m.
- Feasible coverage is 1 of the explored grid; relaxed-feasible coverage is 1.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms / H=10 | feasible | 0 | 3.010 | 0.393 | 0.558 | 2.109 | 0.827 | 50.0 |
| 2 | 60 ms / H=15 | feasible | 0.250 | 3.120 | 0.599 | 1.124 | 4.143 | 0.870 | 50 |
| 3 | 30 ms / H=30 | feasible | 0.350 | 3.120 | 0.483 | 0.761 | 2.108 | 0.901 | 50 |
| 4 | 50 ms / H=20 | feasible | 0.472 | 3.150 | 0.665 | 1.253 | 4.559 | 0.775 | 50.0 |
| 5 | 60 ms / H=20 | feasible | 0.500 | 3.360 | 0.536 | 0.723 | 7.585 | 0.560 | 50 |
| 6 | 70 ms / H=15 | feasible | 0.572 | 3.150 | 1.294 | 4.623 | 38.511 | 0.618 | 50.0 |
| 7 | 20 ms / H=50 | feasible | 0.656 | 3.180 | 0.763 | 1.164 | 11.332 | 0.822 | 50 |
| 8 | 70 ms / H=20 | feasible | 0.689 | 3.570 | 0.842 | 0.940 | 36.788 | 0.616 | 50.0 |

## Failure / Exclusion Breakdown

- `failed_run`: 0
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 10

## Best By Specialty

- Fastest convergence: 70 ms / H=10 (3.010 s)
- Lowest P95 solve time: 70 ms / H=10 (0.558 ms)
- Smallest cart displacement: 50 ms / H=25 (0.501 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=50 | feasible | 0.656 | 3.180 | 1.164 | 0.822 |
| 30 | 30 ms / H=30 | feasible | 0.350 | 3.120 | 0.761 | 0.901 |
| 50 | 50 ms / H=20 | feasible | 0.472 | 3.150 | 1.253 | 0.775 |
| 60 | 60 ms / H=15 | feasible | 0.250 | 3.120 | 1.124 | 0.870 |
| 70 | 70 ms / H=10 | feasible | 0 | 3.010 | 0.558 | 0.827 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 70 ms / H=10 | feasible | 0 | 3.010 | 0.558 | 0.827 |
| 15 | 60 ms / H=15 | feasible | 0.250 | 3.120 | 1.124 | 0.870 |
| 20 | 50 ms / H=20 | feasible | 0.472 | 3.150 | 1.253 | 0.775 |
| 25 | 50 ms / H=25 | feasible | 0.711 | 3.400 | 0.942 | 0.501 |
| 30 | 30 ms / H=30 | feasible | 0.350 | 3.120 | 0.761 | 0.901 |
| 50 | 20 ms / H=50 | feasible | 0.656 | 3.180 | 1.164 | 0.822 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 20 | 50 | 1 | success | feasible | 0.656 | 3.180 | 0.763 | 1.164 | 11.332 | 0.822 | 50 | none | - |
| 30 | 30 | 0.90 | success | feasible | 0.350 | 3.120 | 0.483 | 0.761 | 2.108 | 0.901 | 50 | none | - |
| 50 | 20 | 1 | success | feasible | 0.472 | 3.150 | 0.665 | 1.253 | 4.559 | 0.775 | 50.0 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.711 | 3.400 | 0.855 | 0.942 | 41.364 | 0.501 | 50.0 | none | - |
| 60 | 15 | 0.90 | success | feasible | 0.250 | 3.120 | 0.599 | 1.124 | 4.143 | 0.870 | 50 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.500 | 3.360 | 0.536 | 0.723 | 7.585 | 0.560 | 50 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0.800 | 3.840 | 0.583 | 0.898 | 1.197 | 0.663 | 50 | none | - |
| 70 | 10 | 0.70 | success | feasible | 0 | 3.010 | 0.393 | 0.558 | 2.109 | 0.827 | 50.0 | none | - |
| 70 | 15 | 1.05 | success | feasible | 0.572 | 3.150 | 1.294 | 4.623 | 38.511 | 0.618 | 50.0 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.689 | 3.570 | 0.842 | 0.940 | 36.788 | 0.616 | 50.0 | none | - |
