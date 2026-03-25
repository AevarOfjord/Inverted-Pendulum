# Control-Interval Sweep Summary for 5 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 6 intervals × 5 horizons = 10 rows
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
| 30 | 30 ms / H=15 | nonfinite_convergence | - | - | 4.495 | 225.732 |
| 60 | 60 ms / H=50 | nonfinite_convergence | - | - | 83.040 | 26.970 |
| 70 | 70 ms / H=50 | nonfinite_convergence | - | - | 115.180 | 103.198 |
| 80 | 80 ms / H=65 | nonfinite_convergence | - | - | 128.907 | 258.649 |
| 90 | 90 ms / H=75 | nonfinite_convergence | - | - | 159.743 | 0.017 |
| 100 | 100 ms / H=75 | nonfinite_convergence | - | - | 182.957 | 150.210 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 15 | 30 ms / H=15 | nonfinite_convergence | - | - | 4.495 | 225.732 |
| 50 | 60 ms / H=50 | nonfinite_convergence | - | - | 83.040 | 26.970 |
| 65 | 80 ms / H=65 | nonfinite_convergence | - | - | 128.907 | 258.649 |
| 70 | 70 ms / H=70 | nonfinite_convergence | - | - | 122.906 | 0.017 |
| 75 | 80 ms / H=75 | nonfinite_convergence | - | - | 142.806 | 0.017 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 30 | 15 | 0.45 | success | nonfinite_convergence | - | - | 3.961 | 4.495 | 37.875 | 225.732 | 24.1 | none | - |
| 60 | 50 | 3 | success | nonfinite_convergence | - | - | 60.955 | 83.040 | 180.424 | 26.970 | 3.9 | none | - |
| 70 | 50 | 3.50 | success | nonfinite_convergence | - | - | 89.152 | 115.180 | 158.031 | 103.198 | 22.7 | none | - |
| 70 | 65 | 4.55 | success | nonfinite_convergence | - | - | 103.747 | 135.207 | 270.134 | 0.017 | 0 | none | - |
| 70 | 70 | 4.90 | success | nonfinite_convergence | - | - | 99.027 | 122.906 | 183.903 | 0.017 | 0 | none | - |
| 80 | 65 | 5.20 | success | nonfinite_convergence | - | - | 103.101 | 128.907 | 164.790 | 258.649 | 28.5 | none | - |
| 80 | 75 | 6 | success | nonfinite_convergence | - | - | 119.061 | 142.806 | 185.040 | 0.017 | 0 | none | - |
| 90 | 70 | 6.30 | success | nonfinite_convergence | - | - | 129.576 | 163.885 | 333.148 | 0.017 | 0 | none | - |
| 90 | 75 | 6.75 | success | nonfinite_convergence | - | - | 132.722 | 159.743 | 169.383 | 0.017 | 0 | none | - |
| 100 | 75 | 7.50 | success | nonfinite_convergence | - | - | 144.640 | 182.957 | 214.883 | 150.210 | 18.9 | none | - |
