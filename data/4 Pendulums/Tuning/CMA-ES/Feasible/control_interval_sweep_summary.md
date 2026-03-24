# Control-Interval Sweep Summary for 4 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 4 intervals × 6 horizons = 10 rows
- Successful / converged / feasible rows: 10 / 0 / 0
- Sweep mode: `deadline_enforced`
- Recommendation mode: `no_viable_config`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- No viable config found: 10 never converged.

## Why This Won

- No row remained scoreable after feasibility filtering.

## Landscape Insights

- Feasible coverage is 0 of the explored grid; relaxed-feasible coverage is 0.

## Failure / Exclusion Breakdown

- `failed_run`: 0
- `nonfinite_convergence`: 10
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 0

## Best By Specialty


## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 60 | 60 ms / H=70 | nonfinite_convergence | - | - | 87.205 | 9.352 |
| 70 | 70 ms / H=55 | nonfinite_convergence | - | - | 114.715 | 73.648 |
| 80 | 80 ms / H=75 | nonfinite_convergence | - | - | 123.497 | 106.367 |
| 100 | 100 ms / H=40 | nonfinite_convergence | - | - | 119.925 | 17.178 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 40 | 100 ms / H=40 | nonfinite_convergence | - | - | 119.925 | 17.178 |
| 55 | 70 ms / H=55 | nonfinite_convergence | - | - | 114.715 | 73.648 |
| 60 | 60 ms / H=60 | nonfinite_convergence | - | - | 93.137 | 278.728 |
| 65 | 70 ms / H=65 | nonfinite_convergence | - | - | 311.562 | 36.357 |
| 70 | 60 ms / H=70 | nonfinite_convergence | - | - | 87.205 | 9.352 |
| 75 | 80 ms / H=75 | nonfinite_convergence | - | - | 123.497 | 106.367 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 60 | 60 | 3.60 | success | nonfinite_convergence | - | - | 56.944 | 93.137 | 163.193 | 278.728 | 41.0 | none | - |
| 60 | 70 | 4.20 | success | nonfinite_convergence | - | - | 60.600 | 87.205 | 120.423 | 9.352 | 26.1 | none | - |
| 70 | 55 | 3.85 | success | nonfinite_convergence | - | - | 82.718 | 114.715 | 139.042 | 73.648 | 71.3 | none | - |
| 70 | 65 | 4.55 | success | nonfinite_convergence | - | - | 146.833 | 311.562 | 459.768 | 36.357 | 33.1 | none | - |
| 70 | 70 | 4.90 | success | nonfinite_convergence | - | - | 111.318 | 187.670 | 308.402 | 10.111 | 26.2 | none | - |
| 80 | 60 | 4.80 | success | nonfinite_convergence | - | - | 88.065 | 133.502 | 211.698 | 23.219 | 25.3 | none | - |
| 80 | 70 | 5.60 | success | nonfinite_convergence | - | - | 83.982 | 133.368 | 177.529 | 102.300 | 37.7 | none | - |
| 80 | 75 | 6 | success | nonfinite_convergence | - | - | 88.875 | 123.497 | 165.294 | 106.367 | 13.3 | none | - |
| 100 | 40 | 4 | success | nonfinite_convergence | - | - | 56.547 | 119.925 | 174.823 | 17.178 | 45.4 | none | - |
| 100 | 75 | 7.50 | success | nonfinite_convergence | - | - | 185.962 | 360.957 | 391.734 | 0.014 | 0 | none | - |
