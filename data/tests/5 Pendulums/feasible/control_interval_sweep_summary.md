# Control-Interval Sweep Summary for 5 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 48 / 0 / 0
- Sweep mode: `deadline_enforced`
- Recommendation mode: `no_viable_config`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- No viable config found: 102 failed, 48 never converged.

## Why This Won

- No row remained scoreable after feasibility filtering.

## Landscape Insights

- Feasible coverage is 0 of the explored grid; relaxed-feasible coverage is 0.

## Failure / Exclusion Breakdown

- `failed_run`: 102
- `nonfinite_convergence`: 48
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 0

## Best By Specialty


## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=50 | nonfinite_convergence | - | - | 19.475 | 0.017 |
| 20 | 20 ms / H=40 | nonfinite_convergence | - | - | 39.877 | 0.017 |
| 30 | 30 ms / H=15 | nonfinite_convergence | - | - | 25.394 | 0.017 |
| 40 | 40 ms / H=45 | nonfinite_convergence | - | - | 72.456 | 0.017 |
| 50 | 50 ms / H=60 | nonfinite_convergence | - | - | 108.002 | 0.017 |
| 60 | 60 ms / H=60 | nonfinite_convergence | - | - | 101.516 | 0.017 |
| 70 | 70 ms / H=40 | nonfinite_convergence | - | - | 118.329 | 0.017 |
| 80 | 80 ms / H=45 | nonfinite_convergence | - | - | 138.442 | 0.017 |
| 90 | 90 ms / H=35 | nonfinite_convergence | - | - | 151.205 | 0.017 |
| 100 | 100 ms / H=65 | nonfinite_convergence | - | - | 196.318 | 0.017 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 15 | 30 ms / H=15 | nonfinite_convergence | - | - | 25.394 | 0.017 |
| 35 | 10 ms / H=35 | nonfinite_convergence | - | - | 24.483 | 0.017 |
| 40 | 10 ms / H=40 | nonfinite_convergence | - | - | 26.484 | 0.017 |
| 45 | 10 ms / H=45 | nonfinite_convergence | - | - | 29.643 | 0.017 |
| 50 | 10 ms / H=50 | nonfinite_convergence | - | - | 19.475 | 0.017 |
| 55 | 10 ms / H=55 | nonfinite_convergence | - | - | 37.166 | 0.017 |
| 60 | 10 ms / H=60 | nonfinite_convergence | - | - | 30.069 | 0.017 |
| 65 | 10 ms / H=65 | nonfinite_convergence | - | - | 33.412 | 0.017 |
| 70 | 10 ms / H=70 | nonfinite_convergence | - | - | 38.918 | 0.017 |
| 75 | 10 ms / H=75 | nonfinite_convergence | - | - | 39.581 | 0.017 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:unexpected_error | - | - | 8.209 | 11.404 | 20.720 | 1.600 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.600m exceeded limit=1.600m |
| 10 | 10 | 0.10 | aborted | failed:unexpected_error | - | - | 10.685 | 16.205 | 29.927 | 1.621 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.621m exceeded limit=1.600m |
| 10 | 15 | 0.15 | aborted | failed:unexpected_error | - | - | 11.481 | 16.666 | 31.948 | 1.603 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.603m exceeded limit=1.600m |
| 10 | 20 | 0.20 | aborted | failed:unexpected_error | - | - | 13.808 | 24.270 | 62.331 | 1.633 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.633m exceeded limit=1.600m |
| 10 | 25 | 0.25 | aborted | failed:unexpected_error | - | - | 15.367 | 28.814 | 36.286 | 1.658 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.658m exceeded limit=1.600m |
| 10 | 30 | 0.30 | aborted | failed:unexpected_error | - | - | 17.038 | 28.105 | 54.248 | 1.668 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.668m exceeded limit=1.600m |
| 10 | 35 | 0.35 | success | nonfinite_convergence | - | - | 17.604 | 24.483 | 36.679 | 0.017 | 0 | none | - |
| 10 | 40 | 0.40 | success | nonfinite_convergence | - | - | 18.186 | 26.484 | 53.334 | 0.017 | 0 | none | - |
| 10 | 45 | 0.45 | success | nonfinite_convergence | - | - | 20.660 | 29.643 | 83.064 | 0.017 | 0 | none | - |
| 10 | 50 | 0.50 | success | nonfinite_convergence | - | - | 15.446 | 19.475 | 39.574 | 0.017 | 0 | none | - |
| 10 | 55 | 0.55 | success | nonfinite_convergence | - | - | 23.152 | 37.166 | 73.196 | 0.017 | 0 | none | - |
| 10 | 60 | 0.60 | success | nonfinite_convergence | - | - | 20.631 | 30.069 | 69.007 | 0.017 | 0 | none | - |
| 10 | 65 | 0.65 | success | nonfinite_convergence | - | - | 23.439 | 33.412 | 69.198 | 0.017 | 0 | none | - |
| 10 | 70 | 0.70 | success | nonfinite_convergence | - | - | 24.729 | 38.918 | 70.255 | 0.017 | 0 | none | - |
| 10 | 75 | 0.75 | success | nonfinite_convergence | - | - | 25.858 | 39.581 | 87.032 | 0.017 | 0 | none | - |
| 20 | 5 | 0.10 | aborted | failed:unexpected_error | - | - | 7.998 | 13.495 | 15.479 | 1.600 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.600m exceeded limit=1.600m |
| 20 | 10 | 0.20 | aborted | failed:unexpected_error | - | - | 15.938 | 23.501 | 30.395 | 1.602 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.602m exceeded limit=1.600m |
| 20 | 15 | 0.30 | aborted | failed:unexpected_error | - | - | 19.075 | 30.973 | 50.357 | 1.659 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.659m exceeded limit=1.600m |
| 20 | 20 | 0.40 | aborted | failed:unexpected_error | - | - | 17.324 | 25.319 | 26.560 | 1.737 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.737m exceeded limit=1.600m |
| 20 | 25 | 0.50 | aborted | failed:unexpected_error | - | - | 22.885 | 31.186 | 34.902 | 1.651 | 22.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.651m exceeded limit=1.600m |
| 20 | 30 | 0.60 | aborted | failed:unexpected_error | - | - | 25.717 | 30.936 | 40.135 | 1.634 | 18.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.634m exceeded limit=1.600m |
| 20 | 35 | 0.70 | success | nonfinite_convergence | - | - | 29.205 | 45.215 | 78.278 | 0.017 | 0 | none | - |
| 20 | 40 | 0.80 | success | nonfinite_convergence | - | - | 29.899 | 39.877 | 61.003 | 0.017 | 0 | none | - |
| 20 | 45 | 0.90 | success | nonfinite_convergence | - | - | 30.495 | 41.153 | 77.863 | 0.017 | 0 | none | - |
| 20 | 50 | 1 | aborted | failed:unexpected_error | - | - | 31.985 | 46.441 | 49.326 | 1.704 | 78.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.704m exceeded limit=1.600m |
| 20 | 55 | 1.10 | aborted | failed:unexpected_error | - | - | 35.174 | 56.169 | 62.090 | 1.710 | 68.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.710m exceeded limit=1.600m |
| 20 | 60 | 1.20 | success | nonfinite_convergence | - | - | 34.632 | 46.984 | 73.465 | 0.017 | 0 | none | - |
| 20 | 65 | 1.30 | aborted | failed:unexpected_error | - | - | 42.532 | 67.365 | 71.621 | 1.635 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.635m exceeded limit=1.600m |
| 20 | 70 | 1.40 | success | nonfinite_convergence | - | - | 37.220 | 47.669 | 74.460 | 0.017 | 0 | none | - |
| 20 | 75 | 1.50 | aborted | failed:unexpected_error | - | - | 68.619 | 143.799 | 194.368 | 1.681 | 22.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.681m exceeded limit=1.600m |
| 30 | 5 | 0.15 | aborted | failed:unexpected_error | - | - | 8.810 | 15.351 | 20.255 | 1.600 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.600m |
| 30 | 10 | 0.30 | aborted | failed:unexpected_error | - | - | 17.585 | 29.474 | 31.945 | 1.748 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.748m exceeded limit=1.600m |
| 30 | 15 | 0.45 | success | nonfinite_convergence | - | - | 15.589 | 25.394 | 43.368 | 0.017 | 0 | none | - |
| 30 | 20 | 0.60 | aborted | failed:unexpected_error | - | - | 22.433 | 38.026 | 38.572 | 1.732 | 70.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.732m exceeded limit=1.600m |
| 30 | 25 | 0.75 | aborted | failed:unexpected_error | - | - | 31.945 | 47.286 | 54.126 | 1.673 | 19.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.673m exceeded limit=1.600m |
| 30 | 30 | 0.90 | aborted | failed:unexpected_error | - | - | 28.098 | 38.462 | 53.092 | 1.669 | 9.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.669m exceeded limit=1.600m |
| 30 | 35 | 1.05 | aborted | failed:unexpected_error | - | - | 34.871 | 50.134 | 54.043 | 1.775 | 76.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.775m exceeded limit=1.600m |
| 30 | 40 | 1.20 | aborted | failed:unexpected_error | - | - | 36.113 | 47.046 | 47.747 | 1.720 | 24.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.720m exceeded limit=1.600m |
| 30 | 45 | 1.35 | aborted | failed:unexpected_error | - | - | 34.840 | 39.179 | 39.981 | 1.650 | 29.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.650m exceeded limit=1.600m |
| 30 | 50 | 1.50 | aborted | failed:unexpected_error | - | - | 37.391 | 44.069 | 49.494 | 1.637 | 7.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.637m exceeded limit=1.600m |
| 30 | 55 | 1.65 | success | nonfinite_convergence | - | - | 41.143 | 51.844 | 76.826 | 0.017 | 0 | none | - |
| 30 | 60 | 1.80 | success | nonfinite_convergence | - | - | 43.941 | 54.267 | 102.291 | 0.017 | 0 | none | - |
| 30 | 65 | 1.95 | success | nonfinite_convergence | - | - | 48.539 | 65.383 | 129.592 | 0.017 | 0 | none | - |
| 30 | 70 | 2.10 | success | nonfinite_convergence | - | - | 46.485 | 57.139 | 94.341 | 0.017 | 0 | none | - |
| 30 | 75 | 2.25 | success | nonfinite_convergence | - | - | 47.836 | 60.340 | 94.325 | 0.017 | 0 | none | - |
| 40 | 5 | 0.20 | aborted | failed:unexpected_error | - | - | 25.243 | 38.628 | 42.455 | 1.678 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.678m exceeded limit=1.600m |
| 40 | 10 | 0.40 | aborted | failed:unexpected_error | - | - | 37.611 | 52.059 | 54.423 | 1.699 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.699m exceeded limit=1.600m |
| 40 | 15 | 0.60 | aborted | failed:unexpected_error | - | - | 37.319 | 50.791 | 53.360 | 1.666 | 59.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.666m exceeded limit=1.600m |
| 40 | 20 | 0.80 | aborted | failed:unexpected_error | - | - | 43.899 | 67.398 | 69.833 | 1.623 | 12.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.623m exceeded limit=1.600m |
| 40 | 25 | 1 | aborted | failed:unexpected_error | - | - | 43.158 | 57.679 | 65.294 | 1.731 | 20.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.731m exceeded limit=1.600m |
| 40 | 30 | 1.20 | aborted | failed:unexpected_error | - | - | 49.723 | 56.792 | 57.602 | 1.823 | 29.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.823m exceeded limit=1.600m |
| 40 | 35 | 1.40 | aborted | failed:unexpected_error | - | - | 56.431 | 67.740 | 71.915 | 1.711 | 60.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.711m exceeded limit=1.600m |
| 40 | 40 | 1.60 | aborted | failed:unexpected_error | - | - | 54.830 | 84.695 | 86.708 | 1.773 | 50.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.773m exceeded limit=1.600m |
| 40 | 45 | 1.80 | success | nonfinite_convergence | - | - | 59.805 | 72.456 | 131.270 | 0.017 | 0 | none | - |
| 40 | 50 | 2 | success | nonfinite_convergence | - | - | 60.512 | 74.857 | 95.239 | 0.017 | 0 | none | - |
| 40 | 55 | 2.20 | success | nonfinite_convergence | - | - | 63.951 | 77.552 | 133.044 | 0.017 | 0 | none | - |
| 40 | 60 | 2.40 | success | nonfinite_convergence | - | - | 64.702 | 80.115 | 109.810 | 0.017 | 0 | none | - |
| 40 | 65 | 2.60 | success | nonfinite_convergence | - | - | 73.000 | 105.269 | 156.524 | 0.017 | 0 | none | - |
| 40 | 70 | 2.80 | success | nonfinite_convergence | - | - | 71.034 | 99.201 | 137.510 | 0.017 | 0 | none | - |
| 40 | 75 | 3 | success | nonfinite_convergence | - | - | 74.404 | 91.823 | 151.092 | 0.017 | 0 | none | - |
| 50 | 5 | 0.25 | aborted | failed:unexpected_error | - | - | 29.833 | 54.058 | 66.659 | 1.600 | 27.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.600m |
| 50 | 10 | 0.50 | aborted | failed:unexpected_error | - | - | 31.249 | 53.880 | 61.846 | 1.738 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.738m exceeded limit=1.600m |
| 50 | 15 | 0.75 | aborted | failed:unexpected_error | - | - | 41.941 | 75.114 | 103.683 | 1.670 | 59.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.670m exceeded limit=1.600m |
| 50 | 20 | 1 | aborted | failed:unexpected_error | - | - | 48.675 | 66.100 | 71.579 | 1.665 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.665m exceeded limit=1.600m |
| 50 | 25 | 1.25 | aborted | failed:unexpected_error | - | - | 56.760 | 67.190 | 68.694 | 1.822 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.822m exceeded limit=1.600m |
| 50 | 30 | 1.50 | aborted | failed:unexpected_error | - | - | 57.855 | 72.430 | 79.191 | 1.687 | 58.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.687m exceeded limit=1.600m |
| 50 | 35 | 1.75 | aborted | failed:unexpected_error | - | - | 66.432 | 82.038 | 112.204 | 1.790 | 18.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.790m exceeded limit=1.600m |
| 50 | 40 | 2 | aborted | failed:unexpected_error | - | - | 68.439 | 99.067 | 101.380 | 1.713 | 8.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.713m exceeded limit=1.600m |
| 50 | 45 | 2.25 | aborted | failed:unexpected_error | - | - | 75.052 | 110.394 | 118.473 | 1.704 | 17.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.704m exceeded limit=1.600m |
| 50 | 50 | 2.50 | aborted | failed:unexpected_error | - | - | 73.175 | 93.102 | 128.778 | 1.625 | 2.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.625m exceeded limit=1.600m |
| 50 | 55 | 2.75 | success | nonfinite_convergence | - | - | 82.671 | 124.505 | 329.044 | 0.017 | 0 | none | - |
| 50 | 60 | 3 | success | nonfinite_convergence | - | - | 77.756 | 108.002 | 320.440 | 0.017 | 0 | none | - |
| 50 | 65 | 3.25 | aborted | failed:unexpected_error | - | - | 77.787 | 107.253 | 120.798 | 1.735 | 15.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.735m exceeded limit=1.600m |
| 50 | 70 | 3.50 | aborted | failed:unexpected_error | - | - | 110.098 | 220.126 | 250.963 | 1.773 | 40.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.773m exceeded limit=1.600m |
| 50 | 75 | 3.75 | aborted | failed:unexpected_error | - | - | 65.813 | 102.475 | 111.488 | 1.613 | 8.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.613m exceeded limit=1.600m |
| 60 | 5 | 0.30 | aborted | failed:unexpected_error | - | - | 16.108 | 22.450 | 24.095 | 1.600 | 18.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.600m |
| 60 | 10 | 0.60 | aborted | failed:unexpected_error | - | - | 35.097 | 62.952 | 67.330 | 1.887 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.887m exceeded limit=1.600m |
| 60 | 15 | 0.90 | aborted | failed:unexpected_error | - | - | 28.862 | 62.313 | 79.970 | 1.714 | 31.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.714m exceeded limit=1.600m |
| 60 | 20 | 1.20 | aborted | failed:unexpected_error | - | - | 45.648 | 75.370 | 78.857 | 1.651 | 8.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.651m exceeded limit=1.600m |
| 60 | 25 | 1.50 | aborted | failed:unexpected_error | - | - | 66.113 | 87.166 | 93.019 | 1.691 | 32.9 | unexpected_error | early_abort_cart_limit: cart_pos=1.691m exceeded limit=1.600m |
| 60 | 30 | 1.80 | aborted | failed:unexpected_error | - | - | 64.209 | 84.835 | 112.545 | 1.663 | 7.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.663m exceeded limit=1.600m |
| 60 | 35 | 2.10 | aborted | failed:unexpected_error | - | - | 74.860 | 87.259 | 223.771 | 1.680 | 12.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.680m exceeded limit=1.600m |
| 60 | 40 | 2.40 | aborted | failed:unexpected_error | - | - | 66.394 | 78.791 | 82.464 | 2.019 | 59.9 | unexpected_error | early_abort_cart_limit: cart_pos=-2.019m exceeded limit=1.600m |
| 60 | 45 | 2.70 | aborted | failed:unexpected_error | - | - | 85.622 | 119.648 | 135.006 | 1.753 | 18.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.753m exceeded limit=1.600m |
| 60 | 50 | 3 | aborted | failed:unexpected_error | - | - | 79.506 | 97.074 | 105.750 | 1.880 | 26.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.880m exceeded limit=1.600m |
| 60 | 55 | 3.30 | success | nonfinite_convergence | - | - | 136.048 | 348.934 | 401.227 | 0.017 | 0 | none | - |
| 60 | 60 | 3.60 | success | nonfinite_convergence | - | - | 87.524 | 101.516 | 141.889 | 0.017 | 0 | none | - |
| 60 | 65 | 3.90 | success | nonfinite_convergence | - | - | 144.811 | 364.628 | 482.880 | 0.017 | 0 | none | - |
| 60 | 70 | 4.20 | aborted | failed:unexpected_error | - | - | 129.372 | 309.876 | 334.716 | 1.671 | 27.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.671m exceeded limit=1.600m |
| 60 | 75 | 4.50 | success | nonfinite_convergence | - | - | 115.509 | 328.195 | 477.689 | 0.017 | 0 | none | - |
| 70 | 5 | 0.35 | aborted | failed:unexpected_error | - | - | 27.960 | 61.078 | 70.182 | 1.847 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.847m exceeded limit=1.600m |
| 70 | 10 | 0.70 | aborted | failed:unexpected_error | - | - | 47.956 | 78.808 | 93.831 | 1.827 | 77.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.827m exceeded limit=1.600m |
| 70 | 15 | 1.05 | aborted | failed:unexpected_error | - | - | 69.884 | 109.767 | 114.759 | 1.636 | 47.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.636m exceeded limit=1.600m |
| 70 | 20 | 1.40 | aborted | failed:unexpected_error | - | - | 78.434 | 113.354 | 126.651 | 1.813 | 12.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.813m exceeded limit=1.600m |
| 70 | 25 | 1.75 | aborted | failed:unexpected_error | - | - | 73.842 | 113.234 | 119.706 | 1.845 | 13.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.845m exceeded limit=1.600m |
| 70 | 30 | 2.10 | aborted | failed:unexpected_error | - | - | 92.530 | 121.016 | 167.390 | 1.755 | 4.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.755m exceeded limit=1.600m |
| 70 | 35 | 2.45 | aborted | failed:unexpected_error | - | - | 88.496 | 120.973 | 125.620 | 1.663 | 16.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.663m exceeded limit=1.600m |
| 70 | 40 | 2.80 | success | nonfinite_convergence | - | - | 94.518 | 118.329 | 142.674 | 0.017 | 0 | none | - |
| 70 | 45 | 3.15 | success | nonfinite_convergence | - | - | 119.572 | 275.685 | 339.386 | 0.017 | 0 | none | - |
| 70 | 50 | 3.50 | aborted | failed:unexpected_error | - | - | 103.292 | 199.900 | 281.027 | 1.767 | 27.1 | unexpected_error | early_abort_cart_limit: cart_pos=1.767m exceeded limit=1.600m |
| 70 | 55 | 3.85 | success | nonfinite_convergence | - | - | 101.858 | 120.803 | 194.289 | 0.017 | 0 | none | - |
| 70 | 60 | 4.20 | success | nonfinite_convergence | - | - | 113.799 | 147.725 | 452.406 | 0.017 | 0 | none | - |
| 70 | 65 | 4.55 | aborted | failed:unexpected_error | - | - | 110.220 | 192.298 | 289.285 | 1.631 | 9.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.631m exceeded limit=1.600m |
| 70 | 70 | 4.90 | success | nonfinite_convergence | - | - | 116.132 | 145.695 | 195.088 | 0.017 | 0 | none | - |
| 70 | 75 | 5.25 | aborted | failed:unexpected_error | - | - | 110.997 | 168.977 | 380.087 | 1.718 | 20.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.718m exceeded limit=1.600m |
| 80 | 5 | 0.40 | aborted | failed:unexpected_error | - | - | 28.015 | 53.892 | 57.335 | 2.349 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-2.349m exceeded limit=1.600m |
| 80 | 10 | 0.80 | aborted | failed:unexpected_error | - | - | 55.589 | 81.558 | 81.924 | 2.084 | 61.4 | unexpected_error | early_abort_cart_limit: cart_pos=-2.084m exceeded limit=1.600m |
| 80 | 15 | 1.20 | aborted | failed:unexpected_error | - | - | 74.234 | 97.141 | 98.851 | 1.606 | 39.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.606m exceeded limit=1.600m |
| 80 | 20 | 1.60 | aborted | failed:unexpected_error | - | - | 62.864 | 91.972 | 107.538 | 1.757 | 46.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.757m exceeded limit=1.600m |
| 80 | 25 | 2 | aborted | failed:unexpected_error | - | - | 76.384 | 106.108 | 111.068 | 1.767 | 7.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.767m exceeded limit=1.600m |
| 80 | 30 | 2.40 | aborted | failed:unexpected_error | - | - | 81.419 | 111.528 | 135.868 | 1.601 | 0.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.601m exceeded limit=1.600m |
| 80 | 35 | 2.80 | aborted | failed:unexpected_error | - | - | 107.003 | 151.978 | 204.482 | 1.671 | 3.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.671m exceeded limit=1.600m |
| 80 | 40 | 3.20 | aborted | failed:unexpected_error | - | - | 128.558 | 183.762 | 186.335 | 1.681 | 12.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.681m exceeded limit=1.600m |
| 80 | 45 | 3.60 | success | nonfinite_convergence | - | - | 108.714 | 138.442 | 173.895 | 0.017 | 0 | none | - |
| 80 | 50 | 4 | aborted | failed:unexpected_error | - | - | 97.065 | 121.714 | 123.031 | 1.821 | 13.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.821m exceeded limit=1.600m |
| 80 | 55 | 4.40 | aborted | failed:unexpected_error | - | - | 95.498 | 118.254 | 121.102 | 1.820 | 45.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.820m exceeded limit=1.600m |
| 80 | 60 | 4.80 | aborted | failed:unexpected_error | - | - | 90.259 | 109.424 | 115.834 | 1.745 | 28.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.745m exceeded limit=1.600m |
| 80 | 65 | 5.20 | success | nonfinite_convergence | - | - | 125.404 | 155.660 | 197.700 | 0.017 | 0 | none | - |
| 80 | 70 | 5.60 | aborted | failed:unexpected_error | - | - | 108.904 | 175.024 | 461.241 | 1.745 | 3.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.745m exceeded limit=1.600m |
| 80 | 75 | 6 | aborted | failed:unexpected_error | - | - | 119.206 | 167.146 | 207.868 | 2.093 | 35.1 | unexpected_error | early_abort_cart_limit: cart_pos=-2.093m exceeded limit=1.600m |
| 90 | 5 | 0.45 | aborted | failed:unexpected_error | - | - | 28.379 | 52.639 | 61.757 | 2.375 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=2.375m exceeded limit=1.600m |
| 90 | 10 | 0.90 | aborted | failed:unexpected_error | - | - | 72.700 | 110.287 | 110.361 | 2.452 | 69.0 | unexpected_error | early_abort_cart_limit: cart_pos=-2.452m exceeded limit=1.600m |
| 90 | 15 | 1.35 | aborted | failed:unexpected_error | - | - | 96.070 | 108.058 | 108.337 | 1.616 | 35.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.616m exceeded limit=1.600m |
| 90 | 20 | 1.80 | aborted | failed:unexpected_error | - | - | 73.683 | 130.278 | 131.762 | 1.661 | 22.1 | unexpected_error | early_abort_cart_limit: cart_pos=1.661m exceeded limit=1.600m |
| 90 | 25 | 2.25 | aborted | failed:unexpected_error | - | - | 90.768 | 100.835 | 101.497 | 1.887 | 39.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.887m exceeded limit=1.600m |
| 90 | 30 | 2.70 | aborted | failed:unexpected_error | - | - | 131.092 | 177.932 | 179.516 | 1.671 | 29.9 | unexpected_error | early_abort_cart_limit: cart_pos=1.671m exceeded limit=1.600m |
| 90 | 35 | 3.15 | success | nonfinite_convergence | - | - | 120.228 | 151.205 | 187.164 | 0.017 | 0 | none | - |
| 90 | 40 | 3.60 | aborted | failed:unexpected_error | - | - | 134.929 | 191.534 | 209.928 | 1.802 | 10.9 | unexpected_error | early_abort_cart_limit: cart_pos=1.802m exceeded limit=1.600m |
| 90 | 45 | 4.05 | aborted | failed:unexpected_error | - | - | 124.429 | 179.919 | 186.693 | 1.908 | 18.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.908m exceeded limit=1.600m |
| 90 | 50 | 4.50 | success | nonfinite_convergence | - | - | 135.623 | 168.087 | 230.491 | 0.017 | 0 | none | - |
| 90 | 55 | 4.95 | success | nonfinite_convergence | - | - | 140.940 | 173.595 | 325.184 | 0.017 | 0 | none | - |
| 90 | 60 | 5.40 | aborted | failed:unexpected_error | - | - | 125.778 | 167.971 | 172.693 | 1.756 | 32.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.756m exceeded limit=1.600m |
| 90 | 65 | 5.85 | success | nonfinite_convergence | - | - | 147.596 | 177.706 | 279.433 | 0.017 | 0 | none | - |
| 90 | 70 | 6.30 | success | nonfinite_convergence | - | - | 157.526 | 188.800 | 265.935 | 0.017 | 0 | none | - |
| 90 | 75 | 6.75 | success | nonfinite_convergence | - | - | 160.663 | 215.139 | 345.760 | 0.017 | 0 | none | - |
| 100 | 5 | 0.50 | aborted | failed:unexpected_error | - | - | 26.132 | 43.498 | 48.063 | 1.806 | 58.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.806m exceeded limit=1.600m |
| 100 | 10 | 1 | aborted | failed:unexpected_error | - | - | 74.398 | 120.106 | 128.167 | 2.502 | 37.5 | unexpected_error | early_abort_cart_limit: cart_pos=-2.502m exceeded limit=1.600m |
| 100 | 15 | 1.50 | aborted | failed:unexpected_error | - | - | 77.933 | 116.691 | 117.751 | 1.825 | 16.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.825m exceeded limit=1.600m |
| 100 | 20 | 2 | aborted | failed:unexpected_error | - | - | 115.006 | 196.925 | 211.384 | 2.140 | 22.9 | unexpected_error | early_abort_cart_limit: cart_pos=2.140m exceeded limit=1.600m |
| 100 | 25 | 2.50 | aborted | failed:unexpected_error | - | - | 112.995 | 177.518 | 188.572 | 1.929 | 9.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.929m exceeded limit=1.600m |
| 100 | 30 | 3 | aborted | failed:unexpected_error | - | - | 112.580 | 155.646 | 165.260 | 1.709 | 18.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.709m exceeded limit=1.600m |
| 100 | 35 | 3.50 | aborted | failed:unexpected_error | - | - | 151.814 | 215.181 | 229.344 | 1.991 | 21.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.991m exceeded limit=1.600m |
| 100 | 40 | 4 | aborted | failed:unexpected_error | - | - | 131.843 | 157.520 | 218.384 | 1.721 | 13.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.721m exceeded limit=1.600m |
| 100 | 45 | 4.50 | aborted | failed:unexpected_error | - | - | 117.498 | 150.137 | 220.528 | 1.900 | 11.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.900m exceeded limit=1.600m |
| 100 | 50 | 5 | aborted | failed:unexpected_error | - | - | 139.847 | 195.784 | 205.992 | 1.789 | 26.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.789m exceeded limit=1.600m |
| 100 | 55 | 5.50 | aborted | failed:unexpected_error | - | - | 139.624 | 188.803 | 219.763 | 1.791 | 14.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.791m exceeded limit=1.600m |
| 100 | 60 | 6 | aborted | failed:unexpected_error | - | - | 199.194 | 430.861 | 481.715 | 1.682 | 10.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.682m exceeded limit=1.600m |
| 100 | 65 | 6.50 | success | nonfinite_convergence | - | - | 157.433 | 196.318 | 242.084 | 0.017 | 0 | none | - |
| 100 | 70 | 7 | aborted | failed:unexpected_error | - | - | 165.582 | 247.626 | 273.202 | 1.643 | 17.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.643m exceeded limit=1.600m |
| 100 | 75 | 7.50 | success | nonfinite_convergence | - | - | 167.568 | 205.298 | 292.481 | 0.017 | 0 | none | - |
