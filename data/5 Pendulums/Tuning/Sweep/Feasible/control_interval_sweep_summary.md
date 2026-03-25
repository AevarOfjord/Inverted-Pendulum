# Control-Interval Sweep Summary for 5 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 52 / 0 / 0
- Sweep mode: `deadline_enforced`
- Recommendation mode: `no_viable_config`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- No viable config found: 98 failed, 52 never converged.

## Why This Won

- No row remained scoreable after feasibility filtering.

## Landscape Insights

- Feasible coverage is 0 of the explored grid; relaxed-feasible coverage is 0.

## Failure / Exclusion Breakdown

- `failed_run`: 98
- `nonfinite_convergence`: 52
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 0

## Best By Specialty


## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=40 | nonfinite_convergence | - | - | 27.699 | 0.017 |
| 20 | 20 ms / H=35 | nonfinite_convergence | - | - | 38.440 | 0.017 |
| 30 | 30 ms / H=15 | nonfinite_convergence | - | - | 4.380 | 0.017 |
| 40 | 40 ms / H=45 | nonfinite_convergence | - | - | 61.007 | 0.017 |
| 50 | 50 ms / H=75 | nonfinite_convergence | - | - | 97.672 | 0.017 |
| 60 | 60 ms / H=70 | nonfinite_convergence | - | - | 206.486 | 0.017 |
| 70 | 70 ms / H=50 | nonfinite_convergence | - | - | 128.872 | 0.017 |
| 80 | 80 ms / H=45 | nonfinite_convergence | - | - | 126.379 | 0.017 |
| 90 | 90 ms / H=45 | nonfinite_convergence | - | - | 133.388 | 50.175 |
| 100 | 100 ms / H=25 | nonfinite_convergence | - | - | 105.931 | 118.217 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 15 | 30 ms / H=15 | nonfinite_convergence | - | - | 4.380 | 0.017 |
| 25 | 100 ms / H=25 | nonfinite_convergence | - | - | 105.931 | 118.217 |
| 35 | 20 ms / H=35 | nonfinite_convergence | - | - | 38.440 | 0.017 |
| 40 | 10 ms / H=40 | nonfinite_convergence | - | - | 27.699 | 0.017 |
| 45 | 10 ms / H=45 | nonfinite_convergence | - | - | 29.212 | 0.017 |
| 50 | 10 ms / H=50 | nonfinite_convergence | - | - | 33.017 | 0.017 |
| 55 | 10 ms / H=55 | nonfinite_convergence | - | - | 40.620 | 0.017 |
| 60 | 10 ms / H=60 | nonfinite_convergence | - | - | 41.148 | 0.017 |
| 65 | 10 ms / H=65 | nonfinite_convergence | - | - | 32.008 | 0.017 |
| 70 | 10 ms / H=70 | nonfinite_convergence | - | - | 34.170 | 0.017 |
| 75 | 10 ms / H=75 | nonfinite_convergence | - | - | 44.759 | 0.017 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 8.269 | 13.899 | 32.793 | 1.601 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.601m exceeded limit=1.600m |
| 10 | 10 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 10.760 | 15.792 | 22.126 | 1.617 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.617m exceeded limit=1.600m |
| 10 | 15 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 11.508 | 17.696 | 24.050 | 1.625 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.625m exceeded limit=1.600m |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 12.940 | 19.252 | 40.785 | 1.673 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.673m exceeded limit=1.600m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 14.725 | 21.489 | 24.103 | 1.648 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.648m exceeded limit=1.600m |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 17.670 | 35.260 | 48.728 | 1.677 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.677m exceeded limit=1.600m |
| 10 | 35 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 17.418 | 26.298 | 75.502 | 1.609 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.609m exceeded limit=1.600m |
| 10 | 40 | 0.40 | success | nonfinite_convergence | - | - | 18.626 | 27.699 | 47.823 | 0.017 | 0 | none | - |
| 10 | 45 | 0.45 | success | nonfinite_convergence | - | - | 20.133 | 29.212 | 91.173 | 0.017 | 0 | none | - |
| 10 | 50 | 0.50 | success | nonfinite_convergence | - | - | 21.746 | 33.017 | 92.461 | 0.017 | 0 | none | - |
| 10 | 55 | 0.55 | success | nonfinite_convergence | - | - | 24.302 | 40.620 | 85.044 | 0.017 | 0 | none | - |
| 10 | 60 | 0.60 | success | nonfinite_convergence | - | - | 24.299 | 41.148 | 132.133 | 0.017 | 0 | none | - |
| 10 | 65 | 0.65 | success | nonfinite_convergence | - | - | 18.442 | 32.008 | 89.445 | 0.017 | 0 | none | - |
| 10 | 70 | 0.70 | success | nonfinite_convergence | - | - | 24.198 | 34.170 | 85.545 | 0.017 | 0 | none | - |
| 10 | 75 | 0.75 | success | nonfinite_convergence | - | - | 27.583 | 44.759 | 118.265 | 0.017 | 0 | none | - |
| 20 | 5 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 10.465 | 19.902 | 47.892 | 1.629 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.629m exceeded limit=1.600m |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 18.674 | 27.719 | 31.551 | 1.868 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.868m exceeded limit=1.600m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 18.346 | 24.451 | 29.476 | 1.819 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.819m exceeded limit=1.600m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 22.224 | 31.212 | 36.395 | 1.680 | 77.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.680m exceeded limit=1.600m |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 24.830 | 33.057 | 37.150 | 1.651 | 22.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.651m exceeded limit=1.600m |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 27.035 | 35.068 | 37.776 | 1.639 | 18.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.639m exceeded limit=1.600m |
| 20 | 35 | 0.70 | success | nonfinite_convergence | - | - | 28.574 | 38.440 | 78.011 | 0.017 | 0 | none | - |
| 20 | 40 | 0.80 | success | nonfinite_convergence | - | - | 29.559 | 38.814 | 97.502 | 0.017 | 0 | none | - |
| 20 | 45 | 0.90 | success | nonfinite_convergence | - | - | 30.912 | 40.252 | 104.230 | 0.017 | 0 | none | - |
| 20 | 50 | 1 | aborted | failed:track_limit_exceeded | - | - | 33.164 | 49.677 | 51.270 | 1.727 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.727m exceeded limit=1.600m |
| 20 | 55 | 1.10 | aborted | failed:track_limit_exceeded | - | - | 24.821 | 33.266 | 34.185 | 1.715 | 71.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.715m exceeded limit=1.600m |
| 20 | 60 | 1.20 | success | nonfinite_convergence | - | - | 37.738 | 64.993 | 124.343 | 0.017 | 0 | none | - |
| 20 | 65 | 1.30 | success | nonfinite_convergence | - | - | 37.871 | 56.690 | 149.737 | 0.017 | 0 | none | - |
| 20 | 70 | 1.40 | success | nonfinite_convergence | - | - | 36.762 | 50.613 | 111.930 | 0.017 | 0 | none | - |
| 20 | 75 | 1.50 | success | nonfinite_convergence | - | - | 38.238 | 54.041 | 86.081 | 0.017 | 0 | none | - |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 7.910 | 11.999 | 17.084 | 1.600 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.600m |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 18.922 | 30.424 | 36.285 | 1.681 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.681m exceeded limit=1.600m |
| 30 | 15 | 0.45 | success | nonfinite_convergence | - | - | 3.789 | 4.380 | 14.493 | 0.017 | 0 | none | - |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 28.924 | 45.039 | 49.742 | 1.678 | 77.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.678m exceeded limit=1.600m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 26.028 | 35.876 | 37.041 | 1.616 | 68.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.616m exceeded limit=1.600m |
| 30 | 30 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 29.216 | 45.852 | 56.885 | 1.669 | 9.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.669m exceeded limit=1.600m |
| 30 | 35 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 38.982 | 49.472 | 53.147 | 1.634 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.634m exceeded limit=1.600m |
| 30 | 40 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 34.083 | 45.322 | 46.311 | 1.720 | 24.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.720m exceeded limit=1.600m |
| 30 | 45 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 35.667 | 42.114 | 48.565 | 1.737 | 29.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.737m exceeded limit=1.600m |
| 30 | 50 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 38.945 | 48.457 | 61.983 | 1.640 | 7.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.640m exceeded limit=1.600m |
| 30 | 55 | 1.65 | success | nonfinite_convergence | - | - | 43.505 | 57.903 | 103.884 | 0.017 | 0 | none | - |
| 30 | 60 | 1.80 | success | nonfinite_convergence | - | - | 45.270 | 62.987 | 107.638 | 0.017 | 0 | none | - |
| 30 | 65 | 1.95 | success | nonfinite_convergence | - | - | 49.196 | 78.437 | 127.400 | 0.017 | 0 | none | - |
| 30 | 70 | 2.10 | success | nonfinite_convergence | - | - | 47.137 | 60.737 | 79.724 | 0.017 | 0 | none | - |
| 30 | 75 | 2.25 | success | nonfinite_convergence | - | - | 49.098 | 64.191 | 114.264 | 0.017 | 0 | none | - |
| 40 | 5 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 22.270 | 32.878 | 33.603 | 1.600 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.600m |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 25.685 | 40.907 | 42.877 | 1.677 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.677m exceeded limit=1.600m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 38.055 | 53.056 | 54.260 | 1.659 | 77.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.659m exceeded limit=1.600m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 44.731 | 61.461 | 119.729 | 2.013 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.013m exceeded limit=1.600m |
| 40 | 25 | 1 | aborted | failed:track_limit_exceeded | - | - | 41.546 | 54.952 | 56.582 | 1.731 | 20.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.731m exceeded limit=1.600m |
| 40 | 30 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 51.611 | 64.842 | 77.803 | 1.619 | 3.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.619m exceeded limit=1.600m |
| 40 | 35 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 50.443 | 57.169 | 71.829 | 1.636 | 4.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.636m exceeded limit=1.600m |
| 40 | 40 | 1.60 | success | nonfinite_convergence | - | - | 58.495 | 69.923 | 118.757 | 0.017 | 0 | none | - |
| 40 | 45 | 1.80 | success | nonfinite_convergence | - | - | 43.329 | 61.007 | 82.371 | 0.017 | 0 | none | - |
| 40 | 50 | 2 | aborted | failed:track_limit_exceeded | - | - | 63.583 | 87.064 | 113.368 | 1.683 | 20.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.683m exceeded limit=1.600m |
| 40 | 55 | 2.20 | aborted | failed:track_limit_exceeded | - | - | 63.508 | 94.172 | 128.260 | 1.692 | 7.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.692m exceeded limit=1.600m |
| 40 | 60 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 70.568 | 102.802 | 117.700 | 1.822 | 52.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.822m exceeded limit=1.600m |
| 40 | 65 | 2.60 | success | nonfinite_convergence | - | - | 69.257 | 88.712 | 124.576 | 0.017 | 0 | none | - |
| 40 | 70 | 2.80 | success | nonfinite_convergence | - | - | 73.530 | 96.114 | 165.705 | 0.017 | 0 | none | - |
| 40 | 75 | 3 | success | nonfinite_convergence | - | - | 73.290 | 107.140 | 188.723 | 0.017 | 0 | none | - |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 19.735 | 34.567 | 40.373 | 1.600 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.600m exceeded limit=1.600m |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 29.518 | 51.191 | 52.627 | 1.620 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.620m exceeded limit=1.600m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 49.430 | 68.534 | 81.797 | 1.688 | 33.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.688m exceeded limit=1.600m |
| 50 | 20 | 1 | aborted | failed:track_limit_exceeded | - | - | 51.258 | 71.746 | 74.149 | 1.770 | 45.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.770m exceeded limit=1.600m |
| 50 | 25 | 1.25 | aborted | failed:track_limit_exceeded | - | - | 59.272 | 77.382 | 88.022 | 1.765 | 32.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.765m exceeded limit=1.600m |
| 50 | 30 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 67.781 | 92.358 | 147.130 | 1.772 | 26.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.772m exceeded limit=1.600m |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 65.535 | 79.208 | 81.308 | 1.694 | 13.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.694m exceeded limit=1.600m |
| 50 | 40 | 2 | aborted | failed:track_limit_exceeded | - | - | 58.757 | 75.452 | 79.995 | 1.665 | 28.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.665m exceeded limit=1.600m |
| 50 | 45 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 71.342 | 108.495 | 129.827 | 1.724 | 31.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.724m exceeded limit=1.600m |
| 50 | 50 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 69.364 | 100.834 | 129.626 | 1.790 | 22.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.790m exceeded limit=1.600m |
| 50 | 55 | 2.75 | aborted | failed:track_limit_exceeded | - | - | 75.461 | 115.513 | 141.530 | 1.628 | 19.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.628m exceeded limit=1.600m |
| 50 | 60 | 3 | aborted | failed:track_limit_exceeded | - | - | 84.012 | 135.210 | 190.865 | 1.610 | 2.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.610m exceeded limit=1.600m |
| 50 | 65 | 3.25 | aborted | failed:track_limit_exceeded | - | - | 65.289 | 88.331 | 97.996 | 1.781 | 18.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.781m exceeded limit=1.600m |
| 50 | 70 | 3.50 | success | nonfinite_convergence | - | - | 83.162 | 112.261 | 191.364 | 0.017 | 0 | none | - |
| 50 | 75 | 3.75 | success | nonfinite_convergence | - | - | 77.386 | 97.672 | 220.389 | 0.017 | 0 | none | - |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 14.852 | 20.200 | 28.897 | 1.600 | 18.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.600m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 35.447 | 59.646 | 63.790 | 1.767 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.767m exceeded limit=1.600m |
| 60 | 15 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 42.611 | 72.776 | 96.896 | 2.116 | 54.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.116m exceeded limit=1.600m |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 51.027 | 71.360 | 73.732 | 1.808 | 11.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.808m exceeded limit=1.600m |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 56.662 | 70.480 | 80.812 | 2.276 | 72.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.276m exceeded limit=1.600m |
| 60 | 30 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 65.916 | 92.727 | 93.949 | 1.754 | 46.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.754m exceeded limit=1.600m |
| 60 | 35 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 77.486 | 88.396 | 117.273 | 1.749 | 49.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.749m exceeded limit=1.600m |
| 60 | 40 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 78.579 | 104.082 | 265.798 | 1.611 | 3.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.611m exceeded limit=1.600m |
| 60 | 45 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 97.128 | 236.546 | 317.166 | 1.811 | 10.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.811m exceeded limit=1.600m |
| 60 | 50 | 3 | aborted | failed:track_limit_exceeded | - | - | 81.087 | 121.276 | 150.659 | 1.713 | 18.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.713m exceeded limit=1.600m |
| 60 | 55 | 3.30 | aborted | failed:track_limit_exceeded | - | - | 81.660 | 108.851 | 116.528 | 1.603 | 32.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.603m exceeded limit=1.600m |
| 60 | 60 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 68.938 | 82.296 | 87.650 | 1.618 | 20.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.618m exceeded limit=1.600m |
| 60 | 65 | 3.90 | aborted | failed:track_limit_exceeded | - | - | 80.444 | 106.530 | 108.023 | 1.834 | 23.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.834m exceeded limit=1.600m |
| 60 | 70 | 4.20 | success | nonfinite_convergence | - | - | 109.538 | 206.486 | 546.593 | 0.017 | 0 | none | - |
| 60 | 75 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 148.357 | 376.794 | 396.829 | 1.749 | 15.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.749m exceeded limit=1.600m |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 32.599 | 57.766 | 83.200 | 1.654 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.654m exceeded limit=1.600m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 42.781 | 74.338 | 74.580 | 2.368 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.368m exceeded limit=1.600m |
| 70 | 15 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 63.954 | 93.997 | 94.062 | 1.754 | 26.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.754m exceeded limit=1.600m |
| 70 | 20 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 80.761 | 111.380 | 117.920 | 1.827 | 40.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.827m exceeded limit=1.600m |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 95.832 | 138.063 | 140.747 | 1.901 | 23.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.901m exceeded limit=1.600m |
| 70 | 30 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 67.240 | 104.264 | 108.565 | 1.822 | 36.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.822m exceeded limit=1.600m |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 96.368 | 117.393 | 118.324 | 1.702 | 16.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.702m exceeded limit=1.600m |
| 70 | 40 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 121.556 | 282.468 | 322.163 | 1.649 | 3.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.649m exceeded limit=1.600m |
| 70 | 45 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 117.434 | 157.421 | 179.530 | 1.783 | 16.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.783m exceeded limit=1.600m |
| 70 | 50 | 3.50 | success | nonfinite_convergence | - | - | 103.880 | 128.872 | 229.418 | 0.017 | 0 | none | - |
| 70 | 55 | 3.85 | aborted | failed:track_limit_exceeded | - | - | 96.281 | 123.717 | 131.833 | 1.713 | 20.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.713m exceeded limit=1.600m |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 97.879 | 158.006 | 221.360 | 1.707 | 2.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.707m exceeded limit=1.600m |
| 70 | 65 | 4.55 | success | nonfinite_convergence | - | - | 122.740 | 184.100 | 450.593 | 0.017 | 0 | none | - |
| 70 | 70 | 4.90 | success | nonfinite_convergence | - | - | 122.695 | 160.715 | 245.852 | 0.017 | 0 | none | - |
| 70 | 75 | 5.25 | success | nonfinite_convergence | - | - | 159.264 | 399.206 | 671.403 | 0.017 | 0 | none | - |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 30.058 | 52.006 | 55.361 | 2.349 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.349m exceeded limit=1.600m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 56.395 | 100.394 | 110.271 | 2.057 | 61.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.057m exceeded limit=1.600m |
| 80 | 15 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 81.471 | 102.142 | 103.925 | 1.749 | 39.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.749m exceeded limit=1.600m |
| 80 | 20 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 76.543 | 109.023 | 110.870 | 2.134 | 35.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.134m exceeded limit=1.600m |
| 80 | 25 | 2 | aborted | failed:track_limit_exceeded | - | - | 86.506 | 119.480 | 130.379 | 1.827 | 11.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.827m exceeded limit=1.600m |
| 80 | 30 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 113.041 | 166.027 | 285.043 | 1.623 | 7.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.623m exceeded limit=1.600m |
| 80 | 35 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 72.514 | 108.397 | 115.082 | 1.799 | 8.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.799m exceeded limit=1.600m |
| 80 | 40 | 3.20 | aborted | failed:track_limit_exceeded | - | - | 100.405 | 125.980 | 136.604 | 1.650 | 26.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.650m exceeded limit=1.600m |
| 80 | 45 | 3.60 | success | nonfinite_convergence | - | - | 105.717 | 126.379 | 147.253 | 0.017 | 0 | none | - |
| 80 | 50 | 4 | aborted | failed:track_limit_exceeded | - | - | 107.973 | 145.453 | 158.503 | 1.719 | 27.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.719m exceeded limit=1.600m |
| 80 | 55 | 4.40 | aborted | failed:track_limit_exceeded | - | - | 134.003 | 224.219 | 260.815 | 1.745 | 20.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.745m exceeded limit=1.600m |
| 80 | 60 | 4.80 | success | nonfinite_convergence | - | - | 130.505 | 194.235 | 234.719 | 0.017 | 0 | none | - |
| 80 | 65 | 5.20 | success | nonfinite_convergence | - | - | 123.598 | 146.768 | 234.963 | 0.017 | 0 | none | - |
| 80 | 70 | 5.60 | success | nonfinite_convergence | - | - | 131.016 | 178.273 | 264.985 | 0.017 | 0 | none | - |
| 80 | 75 | 6 | success | nonfinite_convergence | - | - | 135.643 | 179.540 | 469.910 | 0.017 | 0 | none | - |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 29.107 | 68.849 | 73.287 | 2.375 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.375m exceeded limit=1.600m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 62.893 | 99.543 | 120.806 | 2.070 | 27.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.070m exceeded limit=1.600m |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 86.347 | 120.498 | 123.329 | 1.746 | 22.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.746m exceeded limit=1.600m |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 74.750 | 114.491 | 117.660 | 1.713 | 6.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.713m exceeded limit=1.600m |
| 90 | 25 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 123.441 | 163.303 | 163.634 | 2.037 | 26.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.037m exceeded limit=1.600m |
| 90 | 30 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 130.067 | 184.500 | 194.365 | 1.725 | 5.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.725m exceeded limit=1.600m |
| 90 | 35 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 160.947 | 307.230 | 426.453 | 1.630 | 5.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.630m exceeded limit=1.600m |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 140.788 | 224.594 | 362.471 | 1.702 | 12.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.702m exceeded limit=1.600m |
| 90 | 45 | 4.05 | success | nonfinite_convergence | - | - | 87.558 | 133.388 | 165.830 | 50.175 | 9.0 | none | - |
| 90 | 50 | 4.50 | success | nonfinite_convergence | - | - | 94.530 | 143.235 | 187.647 | 34.244 | 5.3 | none | - |
| 90 | 55 | 4.95 | success | nonfinite_convergence | - | - | 138.122 | 166.659 | 214.638 | 0.017 | 0 | none | - |
| 90 | 60 | 5.40 | success | nonfinite_convergence | - | - | 148.049 | 181.191 | 193.212 | 0.017 | 0 | none | - |
| 90 | 65 | 5.85 | success | nonfinite_convergence | - | - | 165.123 | 251.646 | 371.684 | 0.017 | 0 | none | - |
| 90 | 70 | 6.30 | success | nonfinite_convergence | - | - | 161.516 | 247.474 | 562.941 | 0.017 | 0 | none | - |
| 90 | 75 | 6.75 | success | nonfinite_convergence | - | - | 160.464 | 208.047 | 264.675 | 0.017 | 0 | none | - |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 26.945 | 50.483 | 57.116 | 1.806 | 58.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.806m exceeded limit=1.600m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 76.140 | 132.684 | 159.223 | 1.674 | 34.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.674m exceeded limit=1.600m |
| 100 | 15 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 74.697 | 122.275 | 129.902 | 1.830 | 8.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.830m exceeded limit=1.600m |
| 100 | 20 | 2 | aborted | failed:track_limit_exceeded | - | - | 110.147 | 196.376 | 201.141 | 1.928 | 11.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.928m exceeded limit=1.600m |
| 100 | 25 | 2.50 | success | nonfinite_convergence | - | - | 51.166 | 105.931 | 138.006 | 118.217 | 32.9 | none | - |
| 100 | 30 | 3 | aborted | failed:track_limit_exceeded | - | - | 144.612 | 197.975 | 204.988 | 1.647 | 10.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.647m exceeded limit=1.600m |
| 100 | 35 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 120.297 | 142.230 | 182.907 | 1.787 | 18.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.787m exceeded limit=1.600m |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 137.921 | 183.748 | 195.224 | 2.020 | 21.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.020m exceeded limit=1.600m |
| 100 | 45 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 136.720 | 163.659 | 182.234 | 1.905 | 8.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.905m exceeded limit=1.600m |
| 100 | 50 | 5 | success | nonfinite_convergence | - | - | 88.990 | 131.929 | 152.820 | 113.342 | 17.7 | none | - |
| 100 | 55 | 5.50 | success | nonfinite_convergence | - | - | 102.829 | 174.756 | 225.292 | 41.018 | 7.4 | none | - |
| 100 | 60 | 6 | success | nonfinite_convergence | - | - | 101.484 | 124.203 | 134.393 | 45.069 | 5.7 | none | - |
| 100 | 65 | 6.50 | success | nonfinite_convergence | - | - | 117.443 | 164.856 | 261.127 | 6.891 | 1.5 | none | - |
| 100 | 70 | 7 | success | nonfinite_convergence | - | - | 136.939 | 273.247 | 349.476 | 0.017 | 0 | none | - |
| 100 | 75 | 7.50 | success | nonfinite_convergence | - | - | 140.147 | 215.227 | 278.532 | 55.917 | 13.4 | none | - |
