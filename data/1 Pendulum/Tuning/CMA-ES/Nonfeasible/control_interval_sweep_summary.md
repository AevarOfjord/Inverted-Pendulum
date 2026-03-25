# Control-Interval Sweep Summary for 1 Pendulum (unbounded mode)

## Executive Summary

- Search space: 6 intervals × 6 horizons = 10 rows
- Successful / converged / feasible rows: 10 / 10 / 10
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 50 ms / H=20
- Feasibility context: feasible
- Control interval: 50 ms, Horizon: 20 (1 s)
- Score: 0.222
- Convergence time: 2.500 s
- Avg / P95 / Max solve: 0.330 / 0.455 / 3.713 ms
- Cart max displacement: 0.430 m
- Max force: 63.5 N

## Why This Won

- Ranked from 10 scoreable candidates after `strict` filtering.
- It offers the best conservative tradeoff between convergence speed and P95 solve time.

## Landscape Insights

- Best latency headroom row: 70 ms / H=15 with max solve time 0.563 ms.
- Smallest cart displacement among converged rows: 70 ms / H=15 with cart max 0.351 m.
- Feasible coverage is 1 of the explored grid; relaxed-feasible coverage is 1.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 ms / H=20 | feasible | 0.222 | 2.500 | 0.330 | 0.455 | 3.713 | 0.430 | 63.5 |
| 2 | 60 ms / H=15 | feasible | 0.244 | 2.340 | 0.424 | 0.778 | 4.048 | 0.469 | 56.5 |
| 3 | 10 ms / H=75 | feasible | 0.300 | 2.180 | 0.662 | 1.126 | 2.842 | 0.636 | 80.0 |
| 4 | 70 ms / H=15 | feasible | 0.311 | 2.590 | 0.277 | 0.370 | 0.563 | 0.351 | 53.2 |
| 5 | 30 ms / H=35 | feasible | 0.489 | 2.610 | 0.277 | 0.351 | 0.578 | 0.433 | 80.0 |
| 6 | 60 ms / H=20 | feasible | 0.500 | 2.820 | 0.333 | 0.496 | 1.153 | 0.450 | 58.7 |
| 7 | 20 ms / H=50 | feasible | 0.500 | 2.560 | 0.769 | 1.424 | 13.441 | 0.522 | 80.0 |
| 8 | 50 ms / H=25 | feasible | 0.678 | 2.850 | 0.366 | 0.602 | 1.004 | 0.542 | 65.3 |

## Failure / Exclusion Breakdown

- `failed_run`: 0
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 10

## Best By Specialty

- Fastest convergence: 10 ms / H=75 (2.180 s)
- Lowest P95 solve time: 30 ms / H=35 (0.351 ms)
- Smallest cart displacement: 70 ms / H=15 (0.351 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=75 | feasible | 0.300 | 2.180 | 1.126 | 0.636 |
| 20 | 20 ms / H=50 | feasible | 0.500 | 2.560 | 1.424 | 0.522 |
| 30 | 30 ms / H=35 | feasible | 0.489 | 2.610 | 0.351 | 0.433 |
| 50 | 50 ms / H=20 | feasible | 0.222 | 2.500 | 0.455 | 0.430 |
| 60 | 60 ms / H=15 | feasible | 0.244 | 2.340 | 0.778 | 0.469 |
| 70 | 70 ms / H=15 | feasible | 0.311 | 2.590 | 0.370 | 0.351 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 15 | 60 ms / H=15 | feasible | 0.244 | 2.340 | 0.778 | 0.469 |
| 20 | 50 ms / H=20 | feasible | 0.222 | 2.500 | 0.455 | 0.430 |
| 25 | 50 ms / H=25 | feasible | 0.678 | 2.850 | 0.602 | 0.542 |
| 35 | 30 ms / H=35 | feasible | 0.489 | 2.610 | 0.351 | 0.433 |
| 50 | 20 ms / H=50 | feasible | 0.500 | 2.560 | 1.424 | 0.522 |
| 75 | 10 ms / H=75 | feasible | 0.300 | 2.180 | 1.126 | 0.636 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 75 | 0.75 | success | feasible | 0.300 | 2.180 | 0.662 | 1.126 | 2.842 | 0.636 | 80.0 | none | - |
| 20 | 50 | 1 | success | feasible | 0.500 | 2.560 | 0.769 | 1.424 | 13.441 | 0.522 | 80.0 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.489 | 2.610 | 0.277 | 0.351 | 0.578 | 0.433 | 80.0 | none | - |
| 50 | 20 | 1 | success | feasible | 0.222 | 2.500 | 0.330 | 0.455 | 3.713 | 0.430 | 63.5 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.678 | 2.850 | 0.366 | 0.602 | 1.004 | 0.542 | 65.3 | none | - |
| 60 | 15 | 0.90 | success | feasible | 0.244 | 2.340 | 0.424 | 0.778 | 4.048 | 0.469 | 56.5 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.500 | 2.820 | 0.333 | 0.496 | 1.153 | 0.450 | 58.7 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0.933 | 3.300 | 0.764 | 1.273 | 12.492 | 0.601 | 58.6 | none | - |
| 70 | 15 | 1.05 | success | feasible | 0.311 | 2.590 | 0.277 | 0.370 | 0.563 | 0.351 | 53.2 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.822 | 3.080 | 0.509 | 1.039 | 1.706 | 0.657 | 53.4 | none | - |
