# Control-Interval Sweep Summary for 5 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 4 intervals × 7 horizons = 10 rows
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
| 30 | 30 ms / H=15 | nonfinite_convergence | - | - | 4.887 | 0.017 |
| 80 | 80 ms / H=45 | nonfinite_convergence | - | - | 100.798 | 101.526 |
| 90 | 90 ms / H=60 | nonfinite_convergence | - | - | 141.563 | 173.718 |
| 100 | 100 ms / H=70 | nonfinite_convergence | - | - | 171.383 | 0.017 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 15 | 30 ms / H=15 | nonfinite_convergence | - | - | 4.887 | 0.017 |
| 45 | 80 ms / H=45 | nonfinite_convergence | - | - | 100.798 | 101.526 |
| 55 | 90 ms / H=55 | nonfinite_convergence | - | - | 197.329 | 9.031 |
| 60 | 90 ms / H=60 | nonfinite_convergence | - | - | 141.563 | 173.718 |
| 65 | 80 ms / H=65 | nonfinite_convergence | - | - | 113.427 | 28.594 |
| 70 | 90 ms / H=70 | nonfinite_convergence | - | - | 150.627 | 27.761 |
| 75 | 90 ms / H=75 | nonfinite_convergence | - | - | 173.386 | 48.842 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 30 | 15 | 0.45 | success | nonfinite_convergence | - | - | 3.995 | 4.887 | 17.227 | 0.017 | 0 | none | - |
| 80 | 45 | 3.60 | success | nonfinite_convergence | - | - | 69.577 | 100.798 | 138.359 | 101.526 | 62.5 | none | - |
| 80 | 60 | 4.80 | success | nonfinite_convergence | - | - | 108.731 | 189.275 | 317.034 | 14.111 | 4.5 | none | - |
| 80 | 65 | 5.20 | success | nonfinite_convergence | - | - | 90.909 | 113.427 | 131.406 | 28.594 | 6.8 | none | - |
| 90 | 55 | 4.95 | success | nonfinite_convergence | - | - | 119.179 | 197.329 | 235.864 | 9.031 | 4.1 | none | - |
| 90 | 60 | 5.40 | success | nonfinite_convergence | - | - | 116.602 | 141.563 | 187.737 | 173.718 | 19.3 | none | - |
| 90 | 65 | 5.85 | success | nonfinite_convergence | - | - | 127.106 | 171.312 | 259.458 | 0.017 | 0 | none | - |
| 90 | 70 | 6.30 | success | nonfinite_convergence | - | - | 122.134 | 150.627 | 172.147 | 27.761 | 2.9 | none | - |
| 90 | 75 | 6.75 | success | nonfinite_convergence | - | - | 130.265 | 173.386 | 213.524 | 48.842 | 5.4 | none | - |
| 100 | 70 | 7 | success | nonfinite_convergence | - | - | 128.781 | 171.383 | 324.411 | 0.017 | 0 | none | - |
