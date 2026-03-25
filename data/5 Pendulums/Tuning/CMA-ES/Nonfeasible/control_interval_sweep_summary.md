# Control-Interval Sweep Summary for 5 Pendulums (unbounded mode)

## Executive Summary

- Search space: 6 intervals × 7 horizons = 10 rows
- Successful / converged / feasible rows: 10 / 5 / 5
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 50 ms / H=40
- Feasibility context: feasible
- Control interval: 50 ms, Horizon: 40 (2 s)
- Score: 0.250
- Convergence time: 2.850 s
- Avg / P95 / Max solve: 52.587 / 120.126 / 252.239 ms
- Cart max displacement: 0.803 m
- Max force: 64.7 N

## Why This Won

- Ranked from 5 scoreable candidates after `strict` filtering.
- It offers the best conservative tradeoff between convergence speed and P95 solve time.

## Landscape Insights

- Best latency headroom row: 20 ms / H=65 with max solve time 141.840 ms.
- Smallest cart displacement among converged rows: 50 ms / H=40 with cart max 0.803 m.
- Feasible coverage is 0.500 of the explored grid; relaxed-feasible coverage is 0.500.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 ms / H=40 | feasible | 0.250 | 2.850 | 52.587 | 120.126 | 252.239 | 0.803 | 64.7 |
| 2 | 20 ms / H=65 | feasible | 0.300 | 2.200 | 26.315 | 77.239 | 141.840 | 1.097 | 80.0 |
| 3 | 70 ms / H=25 | feasible | 0.350 | 2.940 | 41.884 | 89.070 | 150.030 | 1.134 | 64.3 |
| 4 | 50 ms / H=45 | feasible | 0.750 | 4.250 | 71.449 | 173.309 | 301.633 | 1.517 | 74.5 |
| 5 | 70 ms / H=30 | feasible | 0.850 | 4.830 | 65.417 | 193.097 | 263.066 | 1.596 | 51.6 |

## Failure / Exclusion Breakdown

- `failed_run`: 0
- `nonfinite_convergence`: 5
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 5

## Best By Specialty

- Fastest convergence: 20 ms / H=65 (2.200 s)
- Lowest P95 solve time: 20 ms / H=65 (77.239 ms)
- Smallest cart displacement: 50 ms / H=40 (0.803 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=65 | feasible | 0.300 | 2.200 | 77.239 | 1.097 |
| 30 | 30 ms / H=65 | nonfinite_convergence | - | - | 12.690 | 0.017 |
| 50 | 50 ms / H=40 | feasible | 0.250 | 2.850 | 120.126 | 0.803 |
| 60 | 60 ms / H=40 | nonfinite_convergence | - | - | 110.978 | 1.542 |
| 70 | 70 ms / H=25 | feasible | 0.350 | 2.940 | 89.070 | 1.134 |
| 90 | 90 ms / H=25 | nonfinite_convergence | - | - | 247.065 | 9.602 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 25 | 70 ms / H=25 | feasible | 0.350 | 2.940 | 89.070 | 1.134 |
| 30 | 70 ms / H=30 | feasible | 0.850 | 4.830 | 193.097 | 1.596 |
| 35 | 70 ms / H=35 | nonfinite_convergence | - | - | 114.357 | 1.488 |
| 40 | 50 ms / H=40 | feasible | 0.250 | 2.850 | 120.126 | 0.803 |
| 45 | 50 ms / H=45 | feasible | 0.750 | 4.250 | 173.309 | 1.517 |
| 60 | 20 ms / H=60 | nonfinite_convergence | - | - | 11.636 | 0.017 |
| 65 | 20 ms / H=65 | feasible | 0.300 | 2.200 | 77.239 | 1.097 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 20 | 60 | 1.20 | success | nonfinite_convergence | - | - | 10.387 | 11.636 | 90.029 | 0.017 | 0 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.300 | 2.200 | 26.315 | 77.239 | 141.840 | 1.097 | 80.0 | none | - |
| 30 | 65 | 1.95 | success | nonfinite_convergence | - | - | 11.523 | 12.690 | 121.631 | 0.017 | 0 | none | - |
| 50 | 40 | 2 | success | feasible | 0.250 | 2.850 | 52.587 | 120.126 | 252.239 | 0.803 | 64.7 | none | - |
| 50 | 45 | 2.25 | success | feasible | 0.750 | 4.250 | 71.449 | 173.309 | 301.633 | 1.517 | 74.5 | none | - |
| 60 | 40 | 2.40 | success | nonfinite_convergence | - | - | 81.234 | 110.978 | 168.622 | 1.542 | 24.1 | none | - |
| 70 | 25 | 1.75 | success | feasible | 0.350 | 2.940 | 41.884 | 89.070 | 150.030 | 1.134 | 64.3 | none | - |
| 70 | 30 | 2.10 | success | feasible | 0.850 | 4.830 | 65.417 | 193.097 | 263.066 | 1.596 | 51.6 | none | - |
| 70 | 35 | 2.45 | success | nonfinite_convergence | - | - | 94.217 | 114.357 | 166.178 | 1.488 | 26.6 | none | - |
| 90 | 25 | 2.25 | success | nonfinite_convergence | - | - | 78.182 | 247.065 | 479.308 | 9.602 | 59.6 | none | - |
