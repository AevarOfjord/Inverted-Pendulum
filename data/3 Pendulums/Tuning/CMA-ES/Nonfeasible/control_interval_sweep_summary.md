# Control-Interval Sweep Summary for 3 Pendulums (unbounded mode)

## Executive Summary

- Search space: 4 intervals × 8 horizons = 10 rows
- Successful / converged / feasible rows: 10 / 9 / 9
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 30 ms / H=30
- Feasibility context: feasible
- Control interval: 30 ms, Horizon: 30 (0.90 s)
- Score: 0.162
- Convergence time: 1.680 s
- Avg / P95 / Max solve: 0.838 / 1.030 / 1.350 ms
- Cart max displacement: 0.705 m
- Max force: 80.0 N

## Why This Won

- Ranked from 9 scoreable candidates after `strict` filtering.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 30 ms / H=30 with max solve time 1.350 ms.
- Smallest cart displacement among converged rows: 30 ms / H=30 with cart max 0.705 m.
- Feasible coverage is 0.900 of the explored grid; relaxed-feasible coverage is 0.900.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 30 ms / H=30 | feasible | 0.162 | 1.680 | 0.838 | 1.030 | 1.350 | 0.705 | 80.0 |
| 2 | 20 ms / H=45 | feasible | 0.188 | 1.660 | 1.203 | 1.417 | 1.755 | 0.753 | 80 |
| 3 | 40 ms / H=25 | feasible | 0.262 | 1.840 | 1.238 | 1.275 | 47.846 | 0.985 | 44.6 |
| 4 | 50 ms / H=25 | feasible | 0.387 | 2 | 1.260 | 1.597 | 14.606 | 0.930 | 37.8 |
| 5 | 20 ms / H=55 | feasible | 0.400 | 1.780 | 1.577 | 1.982 | 3.629 | 0.931 | 38.1 |
| 6 | 30 ms / H=40 | feasible | 0.594 | 2.040 | 1.127 | 1.354 | 1.915 | 1.006 | 36.8 |
| 7 | 20 ms / H=65 | feasible | 0.744 | 2.040 | 1.757 | 2.102 | 3.073 | 0.939 | 55.6 |
| 8 | 30 ms / H=60 | feasible | 0.850 | 2.400 | 1.578 | 1.766 | 4.259 | 0.748 | 49.8 |

## Failure / Exclusion Breakdown

- `failed_run`: 0
- `nonfinite_convergence`: 1
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 9

## Best By Specialty

- Fastest convergence: 20 ms / H=45 (1.660 s)
- Lowest P95 solve time: 30 ms / H=30 (1.030 ms)
- Smallest cart displacement: 30 ms / H=30 (0.705 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=45 | feasible | 0.188 | 1.660 | 1.417 | 0.753 |
| 30 | 30 ms / H=30 | feasible | 0.162 | 1.680 | 1.030 | 0.705 |
| 40 | 40 ms / H=25 | feasible | 0.262 | 1.840 | 1.275 | 0.985 |
| 50 | 50 ms / H=25 | feasible | 0.387 | 2 | 1.597 | 0.930 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 25 | 40 ms / H=25 | feasible | 0.262 | 1.840 | 1.275 | 0.985 |
| 30 | 30 ms / H=30 | feasible | 0.162 | 1.680 | 1.030 | 0.705 |
| 40 | 30 ms / H=40 | feasible | 0.594 | 2.040 | 1.354 | 1.006 |
| 45 | 20 ms / H=45 | feasible | 0.188 | 1.660 | 1.417 | 0.753 |
| 55 | 20 ms / H=55 | feasible | 0.400 | 1.780 | 1.982 | 0.931 |
| 60 | 30 ms / H=60 | feasible | 0.850 | 2.400 | 1.766 | 0.748 |
| 65 | 20 ms / H=65 | feasible | 0.744 | 2.040 | 2.102 | 0.939 |
| 75 | 20 ms / H=75 | feasible | 0.912 | 2.360 | 2.309 | 0.760 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 20 | 45 | 0.90 | success | feasible | 0.188 | 1.660 | 1.203 | 1.417 | 1.755 | 0.753 | 80 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.400 | 1.780 | 1.577 | 1.982 | 3.629 | 0.931 | 38.1 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.744 | 2.040 | 1.757 | 2.102 | 3.073 | 0.939 | 55.6 | none | - |
| 20 | 75 | 1.50 | success | feasible | 0.912 | 2.360 | 1.999 | 2.309 | 11.720 | 0.760 | 62.7 | none | - |
| 30 | 30 | 0.90 | success | feasible | 0.162 | 1.680 | 0.838 | 1.030 | 1.350 | 0.705 | 80.0 | none | - |
| 30 | 40 | 1.20 | success | feasible | 0.594 | 2.040 | 1.127 | 1.354 | 1.915 | 1.006 | 36.8 | none | - |
| 30 | 60 | 1.80 | success | feasible | 0.850 | 2.400 | 1.578 | 1.766 | 4.259 | 0.748 | 49.8 | none | - |
| 40 | 25 | 1 | success | feasible | 0.262 | 1.840 | 1.238 | 1.275 | 47.846 | 0.985 | 44.6 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.387 | 2 | 1.260 | 1.597 | 14.606 | 0.930 | 37.8 | none | - |
| 50 | 30 | 1.50 | success | nonfinite_convergence | - | - | 2.158 | 3.040 | 4.539 | 2.684 | 80 | none | - |
