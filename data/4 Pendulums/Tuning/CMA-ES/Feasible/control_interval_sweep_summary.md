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
| 60 | 60 ms / H=65 | nonfinite_convergence | - | - | 98.467 | 32.990 |
| 70 | 70 ms / H=50 | nonfinite_convergence | - | - | 122.101 | 37.784 |
| 80 | 80 ms / H=55 | nonfinite_convergence | - | - | 120.112 | 36.655 |
| 90 | 90 ms / H=70 | nonfinite_convergence | - | - | 169.160 | 0.014 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 50 | 70 ms / H=50 | nonfinite_convergence | - | - | 122.101 | 37.784 |
| 55 | 80 ms / H=55 | nonfinite_convergence | - | - | 120.112 | 36.655 |
| 60 | 80 ms / H=60 | nonfinite_convergence | - | - | 265.430 | 77.604 |
| 65 | 60 ms / H=65 | nonfinite_convergence | - | - | 98.467 | 32.990 |
| 70 | 90 ms / H=70 | nonfinite_convergence | - | - | 169.160 | 0.014 |
| 75 | 80 ms / H=75 | nonfinite_convergence | - | - | 149.984 | 69.350 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 60 | 65 | 3.90 | success | nonfinite_convergence | - | - | 66.019 | 98.467 | 167.579 | 32.990 | 38.2 | none | - |
| 70 | 50 | 3.50 | success | nonfinite_convergence | - | - | 76.332 | 122.101 | 139.026 | 37.784 | 45.8 | none | - |
| 70 | 55 | 3.85 | success | nonfinite_convergence | - | - | 85.339 | 144.756 | 185.978 | 29.242 | 8.6 | none | - |
| 70 | 75 | 5.25 | success | nonfinite_convergence | - | - | 173.016 | 397.029 | 463.215 | 0.014 | 0 | none | - |
| 80 | 55 | 4.40 | success | nonfinite_convergence | - | - | 78.087 | 120.112 | 166.579 | 36.655 | 41.8 | none | - |
| 80 | 60 | 4.80 | success | nonfinite_convergence | - | - | 127.169 | 265.430 | 325.135 | 77.604 | 34.3 | none | - |
| 80 | 70 | 5.60 | success | nonfinite_convergence | - | - | 141.950 | 347.141 | 405.926 | 0.014 | 0 | none | - |
| 80 | 75 | 6 | success | nonfinite_convergence | - | - | 116.538 | 149.984 | 231.602 | 69.350 | 7.5 | none | - |
| 90 | 55 | 4.95 | success | nonfinite_convergence | - | - | 72.379 | 171.326 | 235.336 | 3.318 | 35.2 | none | - |
| 90 | 70 | 6.30 | success | nonfinite_convergence | - | - | 123.449 | 169.160 | 347.838 | 0.014 | 0 | none | - |
