# Control-Interval Sweep Summary for 3 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 4 intervals × 7 horizons = 10 rows
- Successful / converged / feasible rows: 10 / 9 / 9
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 30 ms / H=30
- Feasibility context: feasible
- Control interval: 30 ms, Horizon: 30 (0.90 s)
- Score: 0.162
- Convergence time: 1.680 s
- Avg / P95 / Max solve: 0.798 / 0.938 / 1.311 ms
- Cart max displacement: 0.705 m
- Max force: 80.0 N

## Why This Won

- Ranked from 9 scoreable candidates after `strict` filtering.
- It offers the best conservative tradeoff between convergence speed and P95 solve time.

## Landscape Insights

- Best latency headroom row: 30 ms / H=40 with max solve time 1.222 ms.
- Smallest cart displacement among converged rows: 30 ms / H=30 with cart max 0.705 m.
- Feasible coverage is 0.900 of the explored grid; relaxed-feasible coverage is 0.900.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 30 ms / H=30 | feasible | 0.162 | 1.680 | 0.798 | 0.938 | 1.311 | 0.705 | 80.0 |
| 2 | 20 ms / H=45 | feasible | 0.188 | 1.660 | 1.137 | 1.325 | 1.606 | 0.753 | 80 |
| 3 | 40 ms / H=25 | feasible | 0.262 | 1.840 | 0.676 | 0.730 | 35.109 | 0.985 | 44.6 |
| 4 | 50 ms / H=25 | feasible | 0.387 | 2 | 1.030 | 1.112 | 1.372 | 0.930 | 37.8 |
| 5 | 20 ms / H=55 | feasible | 0.438 | 1.780 | 1.348 | 1.457 | 1.885 | 0.931 | 38.1 |
| 6 | 30 ms / H=40 | feasible | 0.594 | 2.040 | 1.038 | 1.107 | 1.222 | 1.006 | 36.8 |
| 7 | 30 ms / H=60 | feasible | 0.762 | 2.400 | 1.564 | 1.768 | 2.130 | 0.748 | 49.8 |
| 8 | 20 ms / H=65 | feasible | 0.781 | 2.040 | 1.685 | 1.914 | 2.437 | 0.939 | 55.6 |

## Failure / Exclusion Breakdown

- `failed_run`: 0
- `nonfinite_convergence`: 1
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 9

## Best By Specialty

- Fastest convergence: 20 ms / H=45 (1.660 s)
- Lowest P95 solve time: 40 ms / H=25 (0.730 ms)
- Smallest cart displacement: 30 ms / H=30 (0.705 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=45 | feasible | 0.188 | 1.660 | 1.325 | 0.753 |
| 30 | 30 ms / H=30 | feasible | 0.162 | 1.680 | 0.938 | 0.705 |
| 40 | 40 ms / H=25 | feasible | 0.262 | 1.840 | 0.730 | 0.985 |
| 50 | 50 ms / H=25 | feasible | 0.387 | 2 | 1.112 | 0.930 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 25 | 40 ms / H=25 | feasible | 0.262 | 1.840 | 0.730 | 0.985 |
| 30 | 30 ms / H=30 | feasible | 0.162 | 1.680 | 0.938 | 0.705 |
| 40 | 30 ms / H=40 | feasible | 0.594 | 2.040 | 1.107 | 1.006 |
| 45 | 20 ms / H=45 | feasible | 0.188 | 1.660 | 1.325 | 0.753 |
| 55 | 20 ms / H=55 | feasible | 0.438 | 1.780 | 1.457 | 0.931 |
| 60 | 30 ms / H=60 | feasible | 0.762 | 2.400 | 1.768 | 0.748 |
| 65 | 20 ms / H=65 | feasible | 0.781 | 2.040 | 1.914 | 0.939 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 20 | 45 | 0.90 | success | feasible | 0.188 | 1.660 | 1.137 | 1.325 | 1.606 | 0.753 | 80 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.438 | 1.780 | 1.348 | 1.457 | 1.885 | 0.931 | 38.1 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.781 | 2.040 | 1.685 | 1.914 | 2.437 | 0.939 | 55.6 | none | - |
| 30 | 30 | 0.90 | success | feasible | 0.162 | 1.680 | 0.798 | 0.938 | 1.311 | 0.705 | 80.0 | none | - |
| 30 | 40 | 1.20 | success | feasible | 0.594 | 2.040 | 1.038 | 1.107 | 1.222 | 1.006 | 36.8 | none | - |
| 30 | 60 | 1.80 | success | feasible | 0.762 | 2.400 | 1.564 | 1.768 | 2.130 | 0.748 | 49.8 | none | - |
| 30 | 65 | 1.95 | success | feasible | 0.925 | 2.700 | 1.807 | 2.093 | 6.873 | 1.051 | 39.7 | none | - |
| 40 | 25 | 1 | success | feasible | 0.262 | 1.840 | 0.676 | 0.730 | 35.109 | 0.985 | 44.6 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.387 | 2 | 1.030 | 1.112 | 1.372 | 0.930 | 37.8 | none | - |
| 50 | 30 | 1.50 | success | nonfinite_convergence | - | - | 2.046 | 2.823 | 3.336 | 2.684 | 80 | none | - |
