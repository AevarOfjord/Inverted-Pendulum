# Control-Interval Sweep Summary for 2 Pendulums (unbounded mode)

## Executive Summary

- Search space: 6 intervals × 9 horizons = 10 rows
- Successful / converged / feasible rows: 10 / 8 / 8
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 40 ms / H=35
- Feasibility context: feasible
- Control interval: 40 ms, Horizon: 35 (1.40 s)
- Score: 0.171
- Convergence time: 2 s
- Avg / P95 / Max solve: 1.290 / 1.475 / 49.238 ms
- Cart max displacement: 0.596 m
- Max force: 30.7 N

## Why This Won

- Ranked from 8 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 60 ms / H=25 with max solve time 3.736 ms.
- Smallest cart displacement among converged rows: 20 ms / H=60 with cart max 0.468 m.
- Feasible coverage is 0.800 of the explored grid; relaxed-feasible coverage is 0.800.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 40 ms / H=35 | feasible | 0.171 | 2 | 1.290 | 1.475 | 49.238 | 0.596 | 30.7 |
| 2 | 60 ms / H=25 | feasible | 0.236 | 2.100 | 0.986 | 1.861 | 3.736 | 0.745 | 32.1 |
| 3 | 50 ms / H=30 | feasible | 0.364 | 2.100 | 1.328 | 1.892 | 23.223 | 0.747 | 32.3 |
| 4 | 60 ms / H=15 | feasible | 0.593 | 2.700 | 0.779 | 0.858 | 36.964 | 0.890 | 33.0 |
| 5 | 20 ms / H=60 | feasible | 0.600 | 2.520 | 1.497 | 2.314 | 35.417 | 0.468 | 37.1 |
| 6 | 20 ms / H=45 | feasible | 0.657 | 2.680 | 1.245 | 1.678 | 71.804 | 0.902 | 80.0 |
| 7 | 30 ms / H=30 | feasible | 0.679 | 2.700 | 0.725 | 0.977 | 16.110 | 0.913 | 58.9 |
| 8 | 70 ms / H=10 | feasible | 0.700 | 3.850 | 0.701 | 0.827 | 30.739 | 0.655 | 46.4 |

## Failure / Exclusion Breakdown

- `failed_run`: 0
- `nonfinite_convergence`: 2
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 8

## Best By Specialty

- Fastest convergence: 40 ms / H=35 (2 s)
- Lowest P95 solve time: 70 ms / H=10 (0.827 ms)
- Smallest cart displacement: 20 ms / H=60 (0.468 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=60 | feasible | 0.600 | 2.520 | 2.314 | 0.468 |
| 30 | 30 ms / H=30 | feasible | 0.679 | 2.700 | 0.977 | 0.913 |
| 40 | 40 ms / H=35 | feasible | 0.171 | 2 | 1.475 | 0.596 |
| 50 | 50 ms / H=30 | feasible | 0.364 | 2.100 | 1.892 | 0.747 |
| 60 | 60 ms / H=25 | feasible | 0.236 | 2.100 | 1.861 | 0.745 |
| 70 | 70 ms / H=10 | feasible | 0.700 | 3.850 | 0.827 | 0.655 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 70 ms / H=10 | feasible | 0.700 | 3.850 | 0.827 | 0.655 |
| 15 | 60 ms / H=15 | feasible | 0.593 | 2.700 | 0.858 | 0.890 |
| 20 | 70 ms / H=20 | nonfinite_convergence | - | - | 2.714 | 118.190 |
| 25 | 60 ms / H=25 | feasible | 0.236 | 2.100 | 1.861 | 0.745 |
| 30 | 50 ms / H=30 | feasible | 0.364 | 2.100 | 1.892 | 0.747 |
| 35 | 40 ms / H=35 | feasible | 0.171 | 2 | 1.475 | 0.596 |
| 45 | 20 ms / H=45 | feasible | 0.657 | 2.680 | 1.678 | 0.902 |
| 60 | 20 ms / H=60 | feasible | 0.600 | 2.520 | 2.314 | 0.468 |
| 75 | 20 ms / H=75 | nonfinite_convergence | - | - | 3.685 | 0.869 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 20 | 45 | 0.90 | success | feasible | 0.657 | 2.680 | 1.245 | 1.678 | 71.804 | 0.902 | 80.0 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.600 | 2.520 | 1.497 | 2.314 | 35.417 | 0.468 | 37.1 | none | - |
| 20 | 75 | 1.50 | success | nonfinite_convergence | - | - | 2.657 | 3.685 | 62.188 | 0.869 | 47.7 | none | - |
| 30 | 30 | 0.90 | success | feasible | 0.679 | 2.700 | 0.725 | 0.977 | 16.110 | 0.913 | 58.9 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.171 | 2 | 1.290 | 1.475 | 49.238 | 0.596 | 30.7 | none | - |
| 50 | 30 | 1.50 | success | feasible | 0.364 | 2.100 | 1.328 | 1.892 | 23.223 | 0.747 | 32.3 | none | - |
| 60 | 15 | 0.90 | success | feasible | 0.593 | 2.700 | 0.779 | 0.858 | 36.964 | 0.890 | 33.0 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0.236 | 2.100 | 0.986 | 1.861 | 3.736 | 0.745 | 32.1 | none | - |
| 70 | 10 | 0.70 | success | feasible | 0.700 | 3.850 | 0.701 | 0.827 | 30.739 | 0.655 | 46.4 | none | - |
| 70 | 20 | 1.40 | success | nonfinite_convergence | - | - | 1.676 | 2.714 | 5.502 | 118.190 | 80 | none | - |
