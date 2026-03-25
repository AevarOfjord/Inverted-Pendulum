# Control-Interval Sweep Summary for 6 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 67 / 0 / 0
- Sweep mode: `deadline_enforced`
- Recommendation mode: `no_viable_config`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- No viable config found: 83 failed, 67 never converged.

## Why This Won

- No row remained scoreable after feasibility filtering.

## Landscape Insights

- Feasible coverage is 0 of the explored grid; relaxed-feasible coverage is 0.

## Failure / Exclusion Breakdown

- `failed_run`: 83
- `nonfinite_convergence`: 67
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 0

## Best By Specialty


## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=5 | nonfinite_convergence | - | - | 15.449 | 1.479 |
| 20 | 20 ms / H=25 | nonfinite_convergence | - | - | 35.312 | 0.021 |
| 30 | 30 ms / H=30 | nonfinite_convergence | - | - | 49.264 | 0.892 |
| 40 | 40 ms / H=30 | nonfinite_convergence | - | - | 68.793 | 0.021 |
| 50 | 50 ms / H=30 | nonfinite_convergence | - | - | 111.135 | 0.021 |
| 60 | 60 ms / H=50 | nonfinite_convergence | - | - | 118.536 | 0.021 |
| 70 | 70 ms / H=40 | nonfinite_convergence | - | - | 147.492 | 0.021 |
| 80 | 80 ms / H=35 | nonfinite_convergence | - | - | 120.443 | 0.021 |
| 90 | 90 ms / H=35 | nonfinite_convergence | - | - | 132.081 | 1.113 |
| 100 | 100 ms / H=55 | nonfinite_convergence | - | - | 163.084 | 0.021 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 10 ms / H=5 | nonfinite_convergence | - | - | 15.449 | 1.479 |
| 10 | 10 ms / H=10 | nonfinite_convergence | - | - | 17.182 | 1.066 |
| 25 | 20 ms / H=25 | nonfinite_convergence | - | - | 35.312 | 0.021 |
| 30 | 20 ms / H=30 | nonfinite_convergence | - | - | 39.617 | 0.021 |
| 35 | 10 ms / H=35 | nonfinite_convergence | - | - | 33.382 | 0.021 |
| 40 | 10 ms / H=40 | nonfinite_convergence | - | - | 32.922 | 0.021 |
| 45 | 10 ms / H=45 | nonfinite_convergence | - | - | 35.587 | 0.021 |
| 50 | 10 ms / H=50 | nonfinite_convergence | - | - | 37.246 | 0.021 |
| 55 | 10 ms / H=55 | nonfinite_convergence | - | - | 49.239 | 0.021 |
| 60 | 10 ms / H=60 | nonfinite_convergence | - | - | 24.492 | 0.021 |
| 65 | 10 ms / H=65 | nonfinite_convergence | - | - | 41.556 | 0.021 |
| 70 | 10 ms / H=70 | nonfinite_convergence | - | - | 46.279 | 0.021 |
| 75 | 10 ms / H=75 | nonfinite_convergence | - | - | 51.988 | 0.021 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | success | nonfinite_convergence | - | - | 10.241 | 15.449 | 52.159 | 1.479 | 80.0 | none | - |
| 10 | 10 | 0.10 | success | nonfinite_convergence | - | - | 11.503 | 17.182 | 60.264 | 1.066 | 80.0 | none | - |
| 10 | 15 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 13.011 | 19.992 | 39.107 | 1.573 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.573m exceeded limit=1.500m |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 15.044 | 26.595 | 62.524 | 1.530 | 77.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.530m exceeded limit=1.500m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 18.341 | 32.818 | 50.241 | 1.546 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.546m exceeded limit=1.500m |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 17.397 | 40.456 | 107.516 | 1.525 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.525m exceeded limit=1.500m |
| 10 | 35 | 0.35 | success | nonfinite_convergence | - | - | 19.839 | 33.382 | 96.215 | 0.021 | 0 | none | - |
| 10 | 40 | 0.40 | success | nonfinite_convergence | - | - | 21.125 | 32.922 | 79.194 | 0.021 | 0 | none | - |
| 10 | 45 | 0.45 | success | nonfinite_convergence | - | - | 23.725 | 35.587 | 89.318 | 0.021 | 0 | none | - |
| 10 | 50 | 0.50 | success | nonfinite_convergence | - | - | 25.607 | 37.246 | 106.803 | 0.021 | 0 | none | - |
| 10 | 55 | 0.55 | success | nonfinite_convergence | - | - | 30.202 | 49.239 | 126.345 | 0.021 | 0 | none | - |
| 10 | 60 | 0.60 | success | nonfinite_convergence | - | - | 19.091 | 24.492 | 74.444 | 0.021 | 0 | none | - |
| 10 | 65 | 0.65 | success | nonfinite_convergence | - | - | 29.111 | 41.556 | 84.769 | 0.021 | 0 | none | - |
| 10 | 70 | 0.70 | success | nonfinite_convergence | - | - | 31.842 | 46.279 | 112.417 | 0.021 | 0 | none | - |
| 10 | 75 | 0.75 | success | nonfinite_convergence | - | - | 35.409 | 51.988 | 122.124 | 0.021 | 0 | none | - |
| 20 | 5 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 5.611 | 7.826 | 36.203 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 21.604 | 28.460 | 52.673 | 1.533 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.533m exceeded limit=1.500m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 22.523 | 29.458 | 35.726 | 1.625 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.625m exceeded limit=1.500m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 26.318 | 38.548 | 47.516 | 1.613 | 67.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.613m exceeded limit=1.500m |
| 20 | 25 | 0.50 | success | nonfinite_convergence | - | - | 27.202 | 35.312 | 76.476 | 0.021 | 0 | none | - |
| 20 | 30 | 0.60 | success | nonfinite_convergence | - | - | 30.008 | 39.617 | 54.063 | 0.021 | 0 | none | - |
| 20 | 35 | 0.70 | success | nonfinite_convergence | - | - | 31.675 | 42.004 | 55.231 | 0.021 | 0 | none | - |
| 20 | 40 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 35.188 | 64.745 | 65.413 | 1.569 | 64.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.569m exceeded limit=1.500m |
| 20 | 45 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 47.791 | 96.617 | 98.932 | 1.539 | 71.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.539m exceeded limit=1.500m |
| 20 | 50 | 1 | aborted | failed:track_limit_exceeded | - | - | 35.493 | 47.667 | 52.457 | 1.611 | 76.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.611m exceeded limit=1.500m |
| 20 | 55 | 1.10 | aborted | failed:track_limit_exceeded | - | - | 45.030 | 101.820 | 124.136 | 1.588 | 78.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.588m exceeded limit=1.500m |
| 20 | 60 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 39.580 | 75.572 | 83.356 | 1.668 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.668m exceeded limit=1.500m |
| 20 | 65 | 1.30 | success | nonfinite_convergence | - | - | 34.176 | 48.577 | 84.087 | 0.021 | 0 | none | - |
| 20 | 70 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 30.067 | 51.494 | 80.923 | 1.563 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.563m exceeded limit=1.500m |
| 20 | 75 | 1.50 | success | nonfinite_convergence | - | - | 40.127 | 57.690 | 170.158 | 0.021 | 0 | none | - |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 17.629 | 30.682 | 35.598 | 1.516 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.516m exceeded limit=1.500m |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 28.054 | 35.399 | 40.043 | 1.609 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.609m exceeded limit=1.500m |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 28.863 | 38.077 | 58.101 | 1.560 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.560m exceeded limit=1.500m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 30.058 | 37.799 | 38.178 | 1.599 | 26.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.599m exceeded limit=1.500m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 37.315 | 49.586 | 88.920 | 1.559 | 9.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.559m exceeded limit=1.500m |
| 30 | 30 | 0.90 | success | nonfinite_convergence | - | - | 39.990 | 49.264 | 102.298 | 0.892 | 1.9 | none | - |
| 30 | 35 | 1.05 | success | nonfinite_convergence | - | - | 41.782 | 52.363 | 112.974 | 0.021 | 0 | none | - |
| 30 | 40 | 1.20 | success | nonfinite_convergence | - | - | 44.913 | 62.920 | 129.369 | 0.021 | 0 | none | - |
| 30 | 45 | 1.35 | success | nonfinite_convergence | - | - | 46.025 | 64.366 | 101.184 | 0.021 | 0 | none | - |
| 30 | 50 | 1.50 | success | nonfinite_convergence | - | - | 46.729 | 61.086 | 105.011 | 0.021 | 0 | none | - |
| 30 | 55 | 1.65 | success | nonfinite_convergence | - | - | 48.165 | 61.921 | 94.386 | 0.021 | 0 | none | - |
| 30 | 60 | 1.80 | success | nonfinite_convergence | - | - | 49.938 | 64.147 | 109.184 | 0.021 | 0 | none | - |
| 30 | 65 | 1.95 | success | nonfinite_convergence | - | - | 53.196 | 71.741 | 116.478 | 0.021 | 0 | none | - |
| 30 | 70 | 2.10 | success | nonfinite_convergence | - | - | 48.035 | 58.074 | 103.260 | 0.021 | 0 | none | - |
| 30 | 75 | 2.25 | success | nonfinite_convergence | - | - | 55.061 | 74.338 | 99.913 | 0.021 | 0 | none | - |
| 40 | 5 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 26.743 | 38.547 | 43.115 | 1.811 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.811m exceeded limit=1.500m |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 42.167 | 54.908 | 81.079 | 1.697 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.697m exceeded limit=1.500m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 44.838 | 53.542 | 57.025 | 1.544 | 57.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.544m exceeded limit=1.500m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 51.549 | 57.080 | 69.025 | 1.607 | 9.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.607m exceeded limit=1.500m |
| 40 | 25 | 1 | aborted | failed:track_limit_exceeded | - | - | 54.266 | 71.025 | 73.327 | 1.521 | 54.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.521m exceeded limit=1.500m |
| 40 | 30 | 1.20 | success | nonfinite_convergence | - | - | 56.806 | 68.793 | 78.034 | 0.021 | 0 | none | - |
| 40 | 35 | 1.40 | success | nonfinite_convergence | - | - | 62.510 | 80.950 | 119.901 | 0.021 | 0 | none | - |
| 40 | 40 | 1.60 | success | nonfinite_convergence | - | - | 65.561 | 85.748 | 146.110 | 0.021 | 0 | none | - |
| 40 | 45 | 1.80 | success | nonfinite_convergence | - | - | 70.335 | 87.917 | 134.568 | 0.021 | 0 | none | - |
| 40 | 50 | 2 | success | nonfinite_convergence | - | - | 72.346 | 97.314 | 120.194 | 0.021 | 0 | none | - |
| 40 | 55 | 2.20 | success | nonfinite_convergence | - | - | 71.595 | 90.071 | 127.841 | 0.021 | 0 | none | - |
| 40 | 60 | 2.40 | success | nonfinite_convergence | - | - | 77.955 | 102.480 | 152.643 | 0.021 | 0 | none | - |
| 40 | 65 | 2.60 | success | nonfinite_convergence | - | - | 85.545 | 117.253 | 191.369 | 0.021 | 0 | none | - |
| 40 | 70 | 2.80 | success | nonfinite_convergence | - | - | 86.765 | 113.080 | 191.596 | 0.021 | 0 | none | - |
| 40 | 75 | 3 | success | nonfinite_convergence | - | - | 91.261 | 117.872 | 234.682 | 0.021 | 0 | none | - |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 27.882 | 50.080 | 62.622 | 1.774 | 57.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.774m exceeded limit=1.500m |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 60.504 | 99.591 | 115.790 | 1.565 | 14.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.565m exceeded limit=1.500m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 55.142 | 71.281 | 88.354 | 1.930 | 67.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.930m exceeded limit=1.500m |
| 50 | 20 | 1 | aborted | failed:track_limit_exceeded | - | - | 58.805 | 76.258 | 87.586 | 1.587 | 41.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.587m exceeded limit=1.500m |
| 50 | 25 | 1.25 | aborted | failed:track_limit_exceeded | - | - | 64.038 | 77.161 | 88.708 | 1.640 | 17.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.640m exceeded limit=1.500m |
| 50 | 30 | 1.50 | success | nonfinite_convergence | - | - | 73.501 | 111.135 | 191.341 | 0.021 | 0 | none | - |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 68.636 | 79.073 | 80.951 | 1.517 | 45.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.517m exceeded limit=1.500m |
| 50 | 40 | 2 | aborted | failed:track_limit_exceeded | - | - | 72.312 | 111.018 | 117.535 | 1.667 | 49.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.667m exceeded limit=1.500m |
| 50 | 45 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 83.148 | 139.417 | 160.381 | 1.515 | 61.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.515m exceeded limit=1.500m |
| 50 | 50 | 2.50 | success | nonfinite_convergence | - | - | 103.105 | 191.165 | 586.754 | 0.021 | 0 | none | - |
| 50 | 55 | 2.75 | success | nonfinite_convergence | - | - | 105.403 | 315.396 | 412.645 | 0.021 | 0 | none | - |
| 50 | 60 | 3 | success | nonfinite_convergence | - | - | 109.435 | 180.794 | 598.859 | 0.021 | 0 | none | - |
| 50 | 65 | 3.25 | success | nonfinite_convergence | - | - | 94.538 | 133.026 | 215.836 | 0.021 | 0 | none | - |
| 50 | 70 | 3.50 | success | nonfinite_convergence | - | - | 95.136 | 122.022 | 175.841 | 0.021 | 0 | none | - |
| 50 | 75 | 3.75 | success | nonfinite_convergence | - | - | 92.023 | 115.712 | 206.221 | 0.021 | 0 | none | - |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 29.486 | 45.760 | 51.138 | 1.578 | 29.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.578m exceeded limit=1.500m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 60.604 | 69.539 | 75.063 | 1.737 | 65.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.737m exceeded limit=1.500m |
| 60 | 15 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 59.143 | 75.826 | 77.493 | 1.561 | 26.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.561m exceeded limit=1.500m |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 87.773 | 182.073 | 219.165 | 1.575 | 46.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.575m exceeded limit=1.500m |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 79.292 | 105.069 | 143.252 | 1.600 | 10.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.500m |
| 60 | 30 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 86.360 | 120.964 | 131.207 | 1.650 | 27.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.650m exceeded limit=1.500m |
| 60 | 35 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 85.464 | 107.772 | 201.809 | 1.685 | 22.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.685m exceeded limit=1.500m |
| 60 | 40 | 2.40 | success | nonfinite_convergence | - | - | 90.882 | 127.963 | 164.321 | 0.021 | 0 | none | - |
| 60 | 45 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 88.348 | 147.869 | 187.406 | 1.836 | 31.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.836m exceeded limit=1.500m |
| 60 | 50 | 3 | success | nonfinite_convergence | - | - | 96.799 | 118.536 | 429.215 | 0.021 | 0 | none | - |
| 60 | 55 | 3.30 | success | nonfinite_convergence | - | - | 100.404 | 136.217 | 168.625 | 0.021 | 0 | none | - |
| 60 | 60 | 3.60 | success | nonfinite_convergence | - | - | 99.026 | 127.161 | 186.086 | 0.021 | 0 | none | - |
| 60 | 65 | 3.90 | aborted | failed:track_limit_exceeded | - | - | 93.593 | 156.443 | 177.552 | 1.773 | 38.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.773m exceeded limit=1.500m |
| 60 | 70 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 226.850 | 777.279 | 894.668 | 1.502 | 19.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.502m exceeded limit=1.500m |
| 60 | 75 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 86.453 | 122.621 | 125.121 | 1.736 | 19.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.736m exceeded limit=1.500m |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 44.404 | 73.327 | 120.427 | 1.513 | 46.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.513m exceeded limit=1.500m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 63.575 | 87.534 | 107.140 | 1.547 | 74.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.547m exceeded limit=1.500m |
| 70 | 15 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 77.943 | 108.190 | 113.859 | 1.688 | 79.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.688m exceeded limit=1.500m |
| 70 | 20 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 92.456 | 129.082 | 149.681 | 1.597 | 6.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.597m exceeded limit=1.500m |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 98.319 | 117.387 | 121.250 | 1.584 | 5.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.584m exceeded limit=1.500m |
| 70 | 30 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 100.202 | 151.741 | 181.614 | 1.709 | 14.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.709m exceeded limit=1.500m |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 112.359 | 226.794 | 281.461 | 1.509 | 7.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.509m exceeded limit=1.500m |
| 70 | 40 | 2.80 | success | nonfinite_convergence | - | - | 112.196 | 147.492 | 285.455 | 0.021 | 0 | none | - |
| 70 | 45 | 3.15 | success | nonfinite_convergence | - | - | 117.294 | 163.646 | 241.776 | 0.021 | 0 | none | - |
| 70 | 50 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 118.383 | 160.361 | 191.774 | 1.522 | 10.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.522m exceeded limit=1.500m |
| 70 | 55 | 3.85 | success | nonfinite_convergence | - | - | 127.019 | 159.152 | 223.611 | 0.021 | 0 | none | - |
| 70 | 60 | 4.20 | success | nonfinite_convergence | - | - | 133.332 | 221.779 | 289.036 | 0.021 | 0 | none | - |
| 70 | 65 | 4.55 | success | nonfinite_convergence | - | - | 145.713 | 197.028 | 661.078 | 0.021 | 0 | none | - |
| 70 | 70 | 4.90 | success | nonfinite_convergence | - | - | 131.628 | 172.921 | 233.074 | 0.021 | 0 | none | - |
| 70 | 75 | 5.25 | aborted | failed:track_limit_exceeded | - | - | 117.746 | 223.555 | 232.566 | 1.712 | 21.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.712m exceeded limit=1.500m |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 42.503 | 65.811 | 82.283 | 1.791 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.791m exceeded limit=1.500m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 77.722 | 99.203 | 99.721 | 1.855 | 67.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.855m exceeded limit=1.500m |
| 80 | 15 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 90.565 | 125.728 | 135.458 | 1.536 | 39.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.536m exceeded limit=1.500m |
| 80 | 20 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 95.715 | 135.679 | 143.083 | 1.588 | 7.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.588m exceeded limit=1.500m |
| 80 | 25 | 2 | aborted | failed:track_limit_exceeded | - | - | 119.125 | 166.237 | 204.141 | 1.635 | 13.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.635m exceeded limit=1.500m |
| 80 | 30 | 2.40 | success | nonfinite_convergence | - | - | 117.728 | 144.009 | 360.040 | 0.021 | 0 | none | - |
| 80 | 35 | 2.80 | success | nonfinite_convergence | - | - | 108.103 | 120.443 | 142.140 | 0.021 | 0 | none | - |
| 80 | 40 | 3.20 | aborted | failed:track_limit_exceeded | - | - | 98.428 | 121.530 | 125.566 | 1.600 | 37.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.500m |
| 80 | 45 | 3.60 | success | nonfinite_convergence | - | - | 133.952 | 221.095 | 477.266 | 0.021 | 0 | none | - |
| 80 | 50 | 4 | success | nonfinite_convergence | - | - | 130.346 | 164.846 | 282.272 | 0.021 | 0 | none | - |
| 80 | 55 | 4.40 | aborted | failed:track_limit_exceeded | - | - | 131.855 | 187.878 | 210.285 | 1.666 | 8.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.666m exceeded limit=1.500m |
| 80 | 60 | 4.80 | success | nonfinite_convergence | - | - | 154.306 | 274.182 | 435.958 | 0.021 | 0 | none | - |
| 80 | 65 | 5.20 | success | nonfinite_convergence | - | - | 150.820 | 205.880 | 356.106 | 0.021 | 0 | none | - |
| 80 | 70 | 5.60 | success | nonfinite_convergence | - | - | 161.686 | 292.758 | 370.199 | 0.021 | 0 | none | - |
| 80 | 75 | 6 | success | nonfinite_convergence | - | - | 159.295 | 249.309 | 307.787 | 0.021 | 0 | none | - |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 51.002 | 61.881 | 101.047 | 1.727 | 43.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.727m exceeded limit=1.500m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 91.940 | 123.693 | 140.756 | 1.613 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.613m exceeded limit=1.500m |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 97.542 | 120.980 | 123.226 | 1.818 | 18.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.818m exceeded limit=1.500m |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 108.721 | 143.980 | 167.247 | 1.732 | 11.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.732m exceeded limit=1.500m |
| 90 | 25 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 121.684 | 165.698 | 168.349 | 1.584 | 8.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.584m exceeded limit=1.500m |
| 90 | 30 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 117.664 | 161.459 | 220.424 | 1.743 | 8.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.743m exceeded limit=1.500m |
| 90 | 35 | 3.15 | success | nonfinite_convergence | - | - | 95.884 | 132.081 | 155.257 | 1.113 | 0.2 | none | - |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 103.653 | 131.346 | 140.331 | 1.612 | 8.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.612m exceeded limit=1.500m |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 111.458 | 133.019 | 181.995 | 1.853 | 14.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.853m exceeded limit=1.500m |
| 90 | 50 | 4.50 | success | nonfinite_convergence | - | - | 124.607 | 175.717 | 278.915 | 0.021 | 0 | none | - |
| 90 | 55 | 4.95 | success | nonfinite_convergence | - | - | 121.649 | 146.618 | 184.254 | 0.021 | 0 | none | - |
| 90 | 60 | 5.40 | aborted | failed:track_limit_exceeded | - | - | 181.313 | 324.805 | 377.934 | 1.852 | 19.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.852m exceeded limit=1.500m |
| 90 | 65 | 5.85 | success | nonfinite_convergence | - | - | 123.336 | 153.575 | 161.148 | 0.021 | 0 | none | - |
| 90 | 70 | 6.30 | aborted | failed:track_limit_exceeded | - | - | 133.261 | 194.290 | 212.267 | 1.504 | 28.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.504m exceeded limit=1.500m |
| 90 | 75 | 6.75 | success | nonfinite_convergence | - | - | 203.086 | 287.227 | 476.006 | 0.021 | 0 | none | - |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 58.212 | 77.739 | 80.056 | 1.664 | 35.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.664m exceeded limit=1.500m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 76.953 | 121.748 | 136.544 | 1.514 | 29.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.514m exceeded limit=1.500m |
| 100 | 15 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 120.362 | 154.648 | 164.086 | 1.604 | 42.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.604m exceeded limit=1.500m |
| 100 | 20 | 2 | aborted | failed:track_limit_exceeded | - | - | 121.029 | 151.173 | 161.014 | 1.658 | 18.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.658m exceeded limit=1.500m |
| 100 | 25 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 111.519 | 127.864 | 130.514 | 1.719 | 26.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.719m exceeded limit=1.500m |
| 100 | 30 | 3 | aborted | failed:track_limit_exceeded | - | - | 97.004 | 138.534 | 227.341 | 1.608 | 3.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.608m exceeded limit=1.500m |
| 100 | 35 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 123.675 | 161.070 | 174.538 | 1.566 | 6.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.566m exceeded limit=1.500m |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 103.132 | 114.220 | 172.113 | 1.524 | 0.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.524m exceeded limit=1.500m |
| 100 | 45 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 160.248 | 209.412 | 235.496 | 1.893 | 21.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.893m exceeded limit=1.500m |
| 100 | 50 | 5 | aborted | failed:track_limit_exceeded | - | - | 100.387 | 124.929 | 128.120 | 1.868 | 31.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.868m exceeded limit=1.500m |
| 100 | 55 | 5.50 | success | nonfinite_convergence | - | - | 132.660 | 163.084 | 229.013 | 0.021 | 0 | none | - |
| 100 | 60 | 6 | aborted | failed:track_limit_exceeded | - | - | 131.618 | 196.022 | 216.382 | 1.715 | 12.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.715m exceeded limit=1.500m |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 133.479 | 177.926 | 194.617 | 1.849 | 20.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.849m exceeded limit=1.500m |
| 100 | 70 | 7 | aborted | failed:track_limit_exceeded | - | - | 138.106 | 187.173 | 192.307 | 1.693 | 14.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.693m exceeded limit=1.500m |
| 100 | 75 | 7.50 | aborted | failed:track_limit_exceeded | - | - | 142.332 | 225.087 | 351.068 | 1.635 | 6.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.635m exceeded limit=1.500m |
