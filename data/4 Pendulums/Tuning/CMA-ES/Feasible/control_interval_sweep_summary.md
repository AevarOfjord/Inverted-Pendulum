# Control-Interval Sweep Summary for 4 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 6 intervals × 5 horizons = 10 rows
- Successful / converged / feasible rows: 10 / 7 / 5
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 50 ms / H=20
- Feasibility context: feasible
- Control interval: 50 ms, Horizon: 20 (1 s)
- Score: 0
- Convergence time: 2.300 s
- Avg / P95 / Max solve: 2.476 / 7.541 / 35.955 ms
- Cart max displacement: 1.049 m
- Max force: 80.0 N

## Why This Won

- Ranked from 5 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 90 ms / H=10 with max solve time 24.163 ms.
- Smallest cart displacement among converged rows: 90 ms / H=10 with cart max 0.796 m.
- Feasible coverage is 0.500 of the explored grid; relaxed-feasible coverage is 0.500.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 ms / H=20 | feasible | 0 | 2.300 | 2.476 | 7.541 | 35.955 | 1.049 | 80.0 |
| 2 | 80 ms / H=15 | feasible | 0.325 | 2.560 | 6.929 | 19.992 | 26.563 | 1.400 | 52.0 |
| 3 | 70 ms / H=15 | feasible | 0.575 | 2.590 | 6.651 | 18.602 | 28.016 | 1.130 | 68.6 |
| 4 | 90 ms / H=10 | feasible | 0.775 | 3.330 | 6.559 | 15.422 | 24.163 | 0.796 | 67.4 |
| 5 | 50 ms / H=25 | feasible | 0.825 | 2.600 | 6.246 | 20.592 | 36.739 | 1.400 | 62.1 |

## Failure / Exclusion Breakdown

- `failed_run`: 0
- `nonfinite_convergence`: 3
- `incomplete_hold`: 2
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 5

## Best By Specialty

- Fastest convergence: 50 ms / H=20 (2.300 s)
- Lowest P95 solve time: 50 ms / H=20 (7.541 ms)
- Smallest cart displacement: 90 ms / H=10 (0.796 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 40 | 40 ms / H=5 | nonfinite_convergence | - | - | 7.045 | 1.396 |
| 50 | 50 ms / H=20 | feasible | 0 | 2.300 | 7.541 | 1.049 |
| 70 | 70 ms / H=15 | feasible | 0.575 | 2.590 | 18.602 | 1.130 |
| 80 | 80 ms / H=15 | feasible | 0.325 | 2.560 | 19.992 | 1.400 |
| 90 | 90 ms / H=10 | feasible | 0.775 | 3.330 | 15.422 | 0.796 |
| 100 | 100 ms / H=15 | incomplete_hold | - | 3.100 | 38.906 | 32.276 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 50 ms / H=5 | nonfinite_convergence | - | - | 6.895 | 32.720 |
| 10 | 90 ms / H=10 | feasible | 0.775 | 3.330 | 15.422 | 0.796 |
| 15 | 80 ms / H=15 | feasible | 0.325 | 2.560 | 19.992 | 1.400 |
| 20 | 50 ms / H=20 | feasible | 0 | 2.300 | 7.541 | 1.049 |
| 25 | 50 ms / H=25 | feasible | 0.825 | 2.600 | 20.592 | 1.400 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 40 | 5 | 0.20 | success | nonfinite_convergence | - | - | 5.222 | 7.045 | 34.305 | 1.396 | 80 | none | - |
| 50 | 5 | 0.25 | success | nonfinite_convergence | - | - | 4.787 | 6.895 | 38.149 | 32.720 | 80 | none | - |
| 50 | 20 | 1 | success | feasible | 0 | 2.300 | 2.476 | 7.541 | 35.955 | 1.049 | 80.0 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.825 | 2.600 | 6.246 | 20.592 | 36.739 | 1.400 | 62.1 | none | - |
| 70 | 5 | 0.35 | success | nonfinite_convergence | - | - | 7.698 | 12.365 | 30.718 | 14.602 | 80.0 | none | - |
| 70 | 15 | 1.05 | success | feasible | 0.575 | 2.590 | 6.651 | 18.602 | 28.016 | 1.130 | 68.6 | none | - |
| 80 | 15 | 1.20 | success | feasible | 0.325 | 2.560 | 6.929 | 19.992 | 26.563 | 1.400 | 52.0 | none | - |
| 90 | 10 | 0.90 | success | feasible | 0.775 | 3.330 | 6.559 | 15.422 | 24.163 | 0.796 | 67.4 | none | - |
| 90 | 15 | 1.35 | success | incomplete_hold | - | 2.700 | 15.335 | 26.010 | 77.821 | 8.164 | 41.2 | none | - |
| 100 | 15 | 1.50 | success | incomplete_hold | - | 3.100 | 17.894 | 38.906 | 73.787 | 32.276 | 51.3 | none | - |
