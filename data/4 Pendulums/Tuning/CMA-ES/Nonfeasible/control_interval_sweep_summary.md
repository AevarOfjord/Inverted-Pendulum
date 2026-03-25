# Control-Interval Sweep Summary for 4 Pendulums (unbounded mode)

## Executive Summary

- Search space: 5 intervals × 8 horizons = 10 rows
- Successful / converged / feasible rows: 10 / 10 / 10
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 40 ms / H=25
- Feasibility context: feasible
- Control interval: 40 ms, Horizon: 25 (1 s)
- Score: 0.178
- Convergence time: 1.840 s
- Avg / P95 / Max solve: 6.778 / 20.231 / 30.878 ms
- Cart max displacement: 1.085 m
- Max force: 80.0 N

## Why This Won

- Ranked from 10 scoreable candidates after `strict` filtering.
- It offers the best conservative tradeoff between convergence speed and P95 solve time.

## Landscape Insights

- Best latency headroom row: 40 ms / H=25 with max solve time 30.878 ms.
- Smallest cart displacement among converged rows: 20 ms / H=50 with cart max 0.700 m.
- Feasible coverage is 1 of the explored grid; relaxed-feasible coverage is 1.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 40 ms / H=25 | feasible | 0.178 | 1.840 | 6.778 | 20.231 | 30.878 | 1.085 | 80.0 |
| 2 | 20 ms / H=45 | feasible | 0.200 | 1.800 | 5.890 | 22.438 | 55.697 | 0.808 | 80.0 |
| 3 | 50 ms / H=20 | feasible | 0.344 | 2.300 | 5.501 | 17.174 | 39.788 | 1.049 | 80.0 |
| 4 | 30 ms / H=35 | feasible | 0.367 | 2.010 | 4.628 | 16.388 | 39.850 | 0.902 | 80.0 |
| 5 | 20 ms / H=50 | feasible | 0.389 | 1.900 | 6.916 | 26.977 | 79.632 | 0.700 | 80.0 |
| 6 | 60 ms / H=20 | feasible | 0.467 | 2.580 | 6.194 | 18.420 | 68.161 | 1.400 | 46.9 |
| 7 | 50 ms / H=25 | feasible | 0.650 | 2.600 | 6.326 | 20.939 | 54.681 | 1.400 | 62.1 |
| 8 | 20 ms / H=60 | feasible | 0.689 | 2.420 | 6.900 | 32.516 | 69.427 | 1.122 | 80.0 |

## Failure / Exclusion Breakdown

- `failed_run`: 0
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 10

## Best By Specialty

- Fastest convergence: 20 ms / H=45 (1.800 s)
- Lowest P95 solve time: 30 ms / H=35 (16.388 ms)
- Smallest cart displacement: 20 ms / H=50 (0.700 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=45 | feasible | 0.200 | 1.800 | 22.438 | 0.808 |
| 30 | 30 ms / H=35 | feasible | 0.367 | 2.010 | 16.388 | 0.902 |
| 40 | 40 ms / H=25 | feasible | 0.178 | 1.840 | 20.231 | 1.085 |
| 50 | 50 ms / H=20 | feasible | 0.344 | 2.300 | 17.174 | 1.049 |
| 60 | 60 ms / H=20 | feasible | 0.467 | 2.580 | 18.420 | 1.400 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 50 ms / H=20 | feasible | 0.344 | 2.300 | 17.174 | 1.049 |
| 25 | 40 ms / H=25 | feasible | 0.178 | 1.840 | 20.231 | 1.085 |
| 30 | 40 ms / H=30 | feasible | 0.750 | 2.600 | 33.273 | 1.400 |
| 35 | 30 ms / H=35 | feasible | 0.367 | 2.010 | 16.388 | 0.902 |
| 45 | 20 ms / H=45 | feasible | 0.200 | 1.800 | 22.438 | 0.808 |
| 50 | 20 ms / H=50 | feasible | 0.389 | 1.900 | 26.977 | 0.700 |
| 55 | 20 ms / H=55 | feasible | 0.967 | 2.900 | 27.991 | 1.072 |
| 60 | 20 ms / H=60 | feasible | 0.689 | 2.420 | 32.516 | 1.122 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 20 | 45 | 0.90 | success | feasible | 0.200 | 1.800 | 5.890 | 22.438 | 55.697 | 0.808 | 80.0 | none | - |
| 20 | 50 | 1 | success | feasible | 0.389 | 1.900 | 6.916 | 26.977 | 79.632 | 0.700 | 80.0 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.967 | 2.900 | 7.800 | 27.991 | 74.202 | 1.072 | 80.0 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.689 | 2.420 | 6.900 | 32.516 | 69.427 | 1.122 | 80.0 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.367 | 2.010 | 4.628 | 16.388 | 39.850 | 0.902 | 80.0 | none | - |
| 40 | 25 | 1 | success | feasible | 0.178 | 1.840 | 6.778 | 20.231 | 30.878 | 1.085 | 80.0 | none | - |
| 40 | 30 | 1.20 | success | feasible | 0.750 | 2.600 | 8.465 | 33.273 | 81.495 | 1.400 | 75.1 | none | - |
| 50 | 20 | 1 | success | feasible | 0.344 | 2.300 | 5.501 | 17.174 | 39.788 | 1.049 | 80.0 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.650 | 2.600 | 6.326 | 20.939 | 54.681 | 1.400 | 62.1 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.467 | 2.580 | 6.194 | 18.420 | 68.161 | 1.400 | 46.9 | none | - |
