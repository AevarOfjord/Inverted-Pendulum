# Control-Interval Sweep Summary for 6 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 92 / 0 / 0
- Sweep mode: `deadline_enforced`
- Recommendation mode: `no_viable_config`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- No viable config found: 58 failed, 92 never converged.

## Why This Won

- No row remained scoreable after feasibility filtering.

## Landscape Insights

- Feasible coverage is 0 of the explored grid; relaxed-feasible coverage is 0.

## Failure / Exclusion Breakdown

- `failed_run`: 58
- `nonfinite_convergence`: 92
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 0

## Best By Specialty


## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=35 | nonfinite_convergence | - | - | 31.121 | 0.021 |
| 20 | 20 ms / H=25 | nonfinite_convergence | - | - | 36.624 | 0.021 |
| 30 | 30 ms / H=25 | nonfinite_convergence | - | - | 42.202 | 0.021 |
| 40 | 40 ms / H=25 | nonfinite_convergence | - | - | 63.238 | 0.021 |
| 50 | 50 ms / H=25 | nonfinite_convergence | - | - | 76.638 | 0.021 |
| 60 | 60 ms / H=30 | nonfinite_convergence | - | - | 95.401 | 0.021 |
| 70 | 70 ms / H=25 | nonfinite_convergence | - | - | 114.726 | 0.021 |
| 80 | 80 ms / H=35 | nonfinite_convergence | - | - | 127.499 | 0.021 |
| 90 | 90 ms / H=30 | nonfinite_convergence | - | - | 156.870 | 0.021 |
| 100 | 100 ms / H=25 | nonfinite_convergence | - | - | 157.048 | 0.021 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 25 | 20 ms / H=25 | nonfinite_convergence | - | - | 36.624 | 0.021 |
| 30 | 20 ms / H=30 | nonfinite_convergence | - | - | 38.787 | 0.021 |
| 35 | 10 ms / H=35 | nonfinite_convergence | - | - | 31.121 | 0.021 |
| 40 | 20 ms / H=40 | nonfinite_convergence | - | - | 43.359 | 0.021 |
| 45 | 10 ms / H=45 | nonfinite_convergence | - | - | 45.552 | 0.021 |
| 50 | 10 ms / H=50 | nonfinite_convergence | - | - | 34.859 | 0.021 |
| 55 | 10 ms / H=55 | nonfinite_convergence | - | - | 37.934 | 0.021 |
| 60 | 10 ms / H=60 | nonfinite_convergence | - | - | 44.199 | 0.021 |
| 65 | 10 ms / H=65 | nonfinite_convergence | - | - | 39.589 | 0.021 |
| 70 | 10 ms / H=70 | nonfinite_convergence | - | - | 44.020 | 0.021 |
| 75 | 10 ms / H=75 | nonfinite_convergence | - | - | 47.251 | 0.021 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:unexpected_error | - | - | 10.505 | 16.725 | 36.042 | 1.800 | 78.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.800m exceeded limit=1.800m |
| 10 | 10 | 0.10 | aborted | failed:unexpected_error | - | - | 11.614 | 16.490 | 28.653 | 1.819 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.819m exceeded limit=1.800m |
| 10 | 15 | 0.15 | aborted | failed:unexpected_error | - | - | 14.653 | 23.087 | 30.800 | 1.812 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.812m exceeded limit=1.800m |
| 10 | 20 | 0.20 | aborted | failed:unexpected_error | - | - | 14.537 | 22.748 | 51.674 | 1.904 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.904m exceeded limit=1.800m |
| 10 | 25 | 0.25 | aborted | failed:unexpected_error | - | - | 19.055 | 33.463 | 57.451 | 1.922 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.922m exceeded limit=1.800m |
| 10 | 30 | 0.30 | aborted | failed:unexpected_error | - | - | 21.191 | 37.242 | 101.083 | 1.816 | 4.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.816m exceeded limit=1.800m |
| 10 | 35 | 0.35 | success | nonfinite_convergence | - | - | 21.477 | 31.121 | 76.463 | 0.021 | 0 | none | - |
| 10 | 40 | 0.40 | success | nonfinite_convergence | - | - | 32.245 | 52.169 | 157.192 | 0.021 | 0 | none | - |
| 10 | 45 | 0.45 | success | nonfinite_convergence | - | - | 25.186 | 45.552 | 88.419 | 0.021 | 0 | none | - |
| 10 | 50 | 0.50 | success | nonfinite_convergence | - | - | 23.992 | 34.859 | 78.985 | 0.021 | 0 | none | - |
| 10 | 55 | 0.55 | success | nonfinite_convergence | - | - | 26.047 | 37.934 | 88.877 | 0.021 | 0 | none | - |
| 10 | 60 | 0.60 | success | nonfinite_convergence | - | - | 29.049 | 44.199 | 120.195 | 0.021 | 0 | none | - |
| 10 | 65 | 0.65 | success | nonfinite_convergence | - | - | 29.547 | 39.589 | 94.526 | 0.021 | 0 | none | - |
| 10 | 70 | 0.70 | success | nonfinite_convergence | - | - | 33.045 | 44.020 | 119.308 | 0.021 | 0 | none | - |
| 10 | 75 | 0.75 | success | nonfinite_convergence | - | - | 34.402 | 47.251 | 114.605 | 0.021 | 0 | none | - |
| 20 | 5 | 0.10 | aborted | failed:unexpected_error | - | - | 14.940 | 21.586 | 32.009 | 1.817 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.817m exceeded limit=1.800m |
| 20 | 10 | 0.20 | aborted | failed:unexpected_error | - | - | 22.508 | 36.270 | 65.485 | 1.938 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.938m exceeded limit=1.800m |
| 20 | 15 | 0.30 | aborted | failed:unexpected_error | - | - | 23.651 | 28.635 | 30.541 | 1.840 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.840m exceeded limit=1.800m |
| 20 | 20 | 0.40 | aborted | failed:unexpected_error | - | - | 26.876 | 36.625 | 45.210 | 1.961 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.961m exceeded limit=1.800m |
| 20 | 25 | 0.50 | success | nonfinite_convergence | - | - | 27.599 | 36.624 | 61.044 | 0.021 | 0 | none | - |
| 20 | 30 | 0.60 | success | nonfinite_convergence | - | - | 29.762 | 38.787 | 58.758 | 0.021 | 0 | none | - |
| 20 | 35 | 0.70 | success | nonfinite_convergence | - | - | 31.052 | 39.927 | 72.204 | 0.021 | 0 | none | - |
| 20 | 40 | 0.80 | success | nonfinite_convergence | - | - | 33.718 | 43.359 | 64.475 | 0.021 | 0 | none | - |
| 20 | 45 | 0.90 | success | nonfinite_convergence | - | - | 35.902 | 48.472 | 89.176 | 0.021 | 0 | none | - |
| 20 | 50 | 1 | success | nonfinite_convergence | - | - | 35.285 | 45.213 | 73.420 | 0.021 | 0 | none | - |
| 20 | 55 | 1.10 | success | nonfinite_convergence | - | - | 37.652 | 51.307 | 85.345 | 0.021 | 0 | none | - |
| 20 | 60 | 1.20 | success | nonfinite_convergence | - | - | 41.233 | 55.512 | 81.643 | 0.021 | 0 | none | - |
| 20 | 65 | 1.30 | success | nonfinite_convergence | - | - | 43.165 | 59.463 | 131.253 | 0.021 | 0 | none | - |
| 20 | 70 | 1.40 | success | nonfinite_convergence | - | - | 46.370 | 64.793 | 135.333 | 0.021 | 0 | none | - |
| 20 | 75 | 1.50 | success | nonfinite_convergence | - | - | 37.809 | 56.887 | 124.078 | 0.021 | 0 | none | - |
| 30 | 5 | 0.15 | aborted | failed:unexpected_error | - | - | 15.851 | 24.693 | 33.182 | 1.800 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.800m exceeded limit=1.800m |
| 30 | 10 | 0.30 | aborted | failed:unexpected_error | - | - | 29.713 | 35.800 | 37.274 | 1.812 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.812m exceeded limit=1.800m |
| 30 | 15 | 0.45 | aborted | failed:unexpected_error | - | - | 28.124 | 37.070 | 42.927 | 1.959 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.959m exceeded limit=1.800m |
| 30 | 20 | 0.60 | aborted | failed:unexpected_error | - | - | 27.927 | 34.191 | 34.549 | 1.800 | 44.9 | unexpected_error | early_abort_cart_limit: cart_pos=1.800m exceeded limit=1.800m |
| 30 | 25 | 0.75 | success | nonfinite_convergence | - | - | 36.512 | 42.202 | 48.013 | 0.021 | 0 | none | - |
| 30 | 30 | 0.90 | success | nonfinite_convergence | - | - | 39.256 | 47.738 | 74.579 | 0.021 | 0 | none | - |
| 30 | 35 | 1.05 | aborted | failed:unexpected_error | - | - | 42.138 | 51.974 | 54.952 | 1.821 | 64.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.821m exceeded limit=1.800m |
| 30 | 40 | 1.20 | success | nonfinite_convergence | - | - | 42.724 | 51.460 | 88.113 | 0.021 | 0 | none | - |
| 30 | 45 | 1.35 | success | nonfinite_convergence | - | - | 44.096 | 53.300 | 61.380 | 0.021 | 0 | none | - |
| 30 | 50 | 1.50 | success | nonfinite_convergence | - | - | 46.525 | 58.447 | 67.504 | 0.021 | 0 | none | - |
| 30 | 55 | 1.65 | success | nonfinite_convergence | - | - | 48.052 | 60.125 | 85.070 | 0.021 | 0 | none | - |
| 30 | 60 | 1.80 | success | nonfinite_convergence | - | - | 47.954 | 60.209 | 89.073 | 0.021 | 0 | none | - |
| 30 | 65 | 1.95 | success | nonfinite_convergence | - | - | 46.056 | 59.879 | 84.144 | 0.021 | 0 | none | - |
| 30 | 70 | 2.10 | success | nonfinite_convergence | - | - | 55.866 | 76.738 | 109.808 | 0.021 | 0 | none | - |
| 30 | 75 | 2.25 | success | nonfinite_convergence | - | - | 56.629 | 73.601 | 111.511 | 0.021 | 0 | none | - |
| 40 | 5 | 0.20 | aborted | failed:unexpected_error | - | - | 19.262 | 31.591 | 33.378 | 1.883 | 70.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.883m exceeded limit=1.800m |
| 40 | 10 | 0.40 | aborted | failed:unexpected_error | - | - | 49.031 | 60.250 | 60.532 | 1.976 | 34.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.976m exceeded limit=1.800m |
| 40 | 15 | 0.60 | aborted | failed:unexpected_error | - | - | 45.260 | 54.028 | 73.817 | 1.833 | 0.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.833m exceeded limit=1.800m |
| 40 | 20 | 0.80 | aborted | failed:unexpected_error | - | - | 51.163 | 65.206 | 75.557 | 1.807 | 72.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.807m exceeded limit=1.800m |
| 40 | 25 | 1 | success | nonfinite_convergence | - | - | 55.065 | 63.238 | 86.275 | 0.021 | 0 | none | - |
| 40 | 30 | 1.20 | success | nonfinite_convergence | - | - | 58.904 | 72.448 | 79.316 | 0.021 | 0 | none | - |
| 40 | 35 | 1.40 | success | nonfinite_convergence | - | - | 61.708 | 74.718 | 87.326 | 0.021 | 0 | none | - |
| 40 | 40 | 1.60 | success | nonfinite_convergence | - | - | 65.499 | 80.163 | 119.876 | 0.021 | 0 | none | - |
| 40 | 45 | 1.80 | success | nonfinite_convergence | - | - | 69.412 | 82.782 | 214.367 | 0.021 | 0 | none | - |
| 40 | 50 | 2 | success | nonfinite_convergence | - | - | 68.717 | 82.781 | 124.618 | 0.021 | 0 | none | - |
| 40 | 55 | 2.20 | success | nonfinite_convergence | - | - | 74.596 | 91.432 | 135.944 | 0.021 | 0 | none | - |
| 40 | 60 | 2.40 | success | nonfinite_convergence | - | - | 78.432 | 95.234 | 125.053 | 0.021 | 0 | none | - |
| 40 | 65 | 2.60 | success | nonfinite_convergence | - | - | 83.233 | 102.876 | 149.599 | 0.021 | 0 | none | - |
| 40 | 70 | 2.80 | success | nonfinite_convergence | - | - | 87.473 | 107.148 | 154.891 | 0.021 | 0 | none | - |
| 40 | 75 | 3 | success | nonfinite_convergence | - | - | 91.424 | 114.416 | 173.389 | 0.021 | 0 | none | - |
| 50 | 5 | 0.25 | aborted | failed:unexpected_error | - | - | 38.352 | 53.543 | 54.903 | 1.800 | 60.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.800m exceeded limit=1.800m |
| 50 | 10 | 0.50 | aborted | failed:unexpected_error | - | - | 42.518 | 59.084 | 60.240 | 2.025 | 50.8 | unexpected_error | early_abort_cart_limit: cart_pos=-2.025m exceeded limit=1.800m |
| 50 | 15 | 0.75 | aborted | failed:unexpected_error | - | - | 50.994 | 71.392 | 82.170 | 1.965 | 45.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.965m exceeded limit=1.800m |
| 50 | 20 | 1 | aborted | failed:unexpected_error | - | - | 55.999 | 65.244 | 66.852 | 1.931 | 18.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.931m exceeded limit=1.800m |
| 50 | 25 | 1.25 | success | nonfinite_convergence | - | - | 66.397 | 76.638 | 88.751 | 0.021 | 0 | none | - |
| 50 | 30 | 1.50 | aborted | failed:unexpected_error | - | - | 72.445 | 117.322 | 122.449 | 1.929 | 62.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.929m exceeded limit=1.800m |
| 50 | 35 | 1.75 | success | nonfinite_convergence | - | - | 72.850 | 85.034 | 135.815 | 0.021 | 0 | none | - |
| 50 | 40 | 2 | success | nonfinite_convergence | - | - | 76.267 | 92.546 | 137.688 | 0.021 | 0 | none | - |
| 50 | 45 | 2.25 | aborted | failed:unexpected_error | - | - | 76.931 | 97.142 | 139.559 | 1.827 | 17.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.827m exceeded limit=1.800m |
| 50 | 50 | 2.50 | success | nonfinite_convergence | - | - | 68.608 | 83.213 | 87.612 | 0.021 | 0 | none | - |
| 50 | 55 | 2.75 | success | nonfinite_convergence | - | - | 85.208 | 100.602 | 127.619 | 0.021 | 0 | none | - |
| 50 | 60 | 3 | success | nonfinite_convergence | - | - | 89.602 | 112.472 | 193.648 | 0.021 | 0 | none | - |
| 50 | 65 | 3.25 | success | nonfinite_convergence | - | - | 90.294 | 115.964 | 191.311 | 0.021 | 0 | none | - |
| 50 | 70 | 3.50 | success | nonfinite_convergence | - | - | 95.375 | 118.554 | 171.801 | 0.021 | 0 | none | - |
| 50 | 75 | 3.75 | success | nonfinite_convergence | - | - | 100.491 | 126.111 | 252.539 | 0.021 | 0 | none | - |
| 60 | 5 | 0.30 | aborted | failed:unexpected_error | - | - | 32.475 | 46.518 | 67.592 | 1.868 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.868m exceeded limit=1.800m |
| 60 | 10 | 0.60 | aborted | failed:unexpected_error | - | - | 60.276 | 87.342 | 104.372 | 2.249 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-2.249m exceeded limit=1.800m |
| 60 | 15 | 0.90 | aborted | failed:unexpected_error | - | - | 60.615 | 76.929 | 81.265 | 1.889 | 46.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.889m exceeded limit=1.800m |
| 60 | 20 | 1.20 | aborted | failed:unexpected_error | - | - | 66.195 | 95.094 | 102.634 | 1.854 | 7.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.854m exceeded limit=1.800m |
| 60 | 25 | 1.50 | aborted | failed:unexpected_error | - | - | 66.178 | 90.196 | 102.460 | 1.910 | 4.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.910m exceeded limit=1.800m |
| 60 | 30 | 1.80 | success | nonfinite_convergence | - | - | 79.629 | 95.401 | 107.871 | 0.021 | 0 | none | - |
| 60 | 35 | 2.10 | aborted | failed:unexpected_error | - | - | 81.733 | 99.586 | 116.692 | 1.859 | 1.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.859m exceeded limit=1.800m |
| 60 | 40 | 2.40 | success | nonfinite_convergence | - | - | 86.084 | 98.770 | 114.929 | 0.021 | 0 | none | - |
| 60 | 45 | 2.70 | aborted | failed:unexpected_error | - | - | 91.409 | 124.385 | 126.153 | 1.905 | 42.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.905m exceeded limit=1.800m |
| 60 | 50 | 3 | aborted | failed:unexpected_error | - | - | 86.215 | 114.532 | 143.163 | 1.883 | 13.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.883m exceeded limit=1.800m |
| 60 | 55 | 3.30 | success | nonfinite_convergence | - | - | 97.046 | 126.581 | 158.754 | 0.021 | 0 | none | - |
| 60 | 60 | 3.60 | success | nonfinite_convergence | - | - | 100.251 | 118.479 | 177.782 | 0.021 | 0 | none | - |
| 60 | 65 | 3.90 | aborted | failed:unexpected_error | - | - | 100.117 | 151.843 | 204.626 | 2.057 | 16.7 | unexpected_error | early_abort_cart_limit: cart_pos=-2.057m exceeded limit=1.800m |
| 60 | 70 | 4.20 | success | nonfinite_convergence | - | - | 106.707 | 133.403 | 230.312 | 1.193 | 0.1 | none | - |
| 60 | 75 | 4.50 | success | nonfinite_convergence | - | - | 107.454 | 130.297 | 203.552 | 0.021 | 0 | none | - |
| 70 | 5 | 0.35 | aborted | failed:unexpected_error | - | - | 44.754 | 77.849 | 89.790 | 1.893 | 70.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.893m exceeded limit=1.800m |
| 70 | 10 | 0.70 | aborted | failed:unexpected_error | - | - | 76.401 | 104.331 | 120.555 | 2.038 | 66.9 | unexpected_error | early_abort_cart_limit: cart_pos=-2.038m exceeded limit=1.800m |
| 70 | 15 | 1.05 | aborted | failed:unexpected_error | - | - | 84.920 | 107.918 | 108.483 | 1.801 | 23.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.801m exceeded limit=1.800m |
| 70 | 20 | 1.40 | aborted | failed:unexpected_error | - | - | 94.836 | 120.360 | 128.447 | 1.913 | 13.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.913m exceeded limit=1.800m |
| 70 | 25 | 1.75 | success | nonfinite_convergence | - | - | 93.242 | 114.726 | 124.935 | 0.021 | 0 | none | - |
| 70 | 30 | 2.10 | success | nonfinite_convergence | - | - | 98.853 | 114.971 | 173.852 | 0.021 | 0 | none | - |
| 70 | 35 | 2.45 | aborted | failed:unexpected_error | - | - | 82.061 | 89.785 | 90.121 | 2.269 | 53.2 | unexpected_error | early_abort_cart_limit: cart_pos=-2.269m exceeded limit=1.800m |
| 70 | 40 | 2.80 | success | nonfinite_convergence | - | - | 106.916 | 136.157 | 192.175 | 0.021 | 0 | none | - |
| 70 | 45 | 3.15 | success | nonfinite_convergence | - | - | 110.537 | 132.837 | 206.601 | 0.021 | 0 | none | - |
| 70 | 50 | 3.50 | success | nonfinite_convergence | - | - | 118.781 | 139.397 | 211.115 | 0.021 | 0 | none | - |
| 70 | 55 | 3.85 | aborted | failed:unexpected_error | - | - | 107.849 | 142.929 | 146.982 | 1.833 | 11.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.833m exceeded limit=1.800m |
| 70 | 60 | 4.20 | success | nonfinite_convergence | - | - | 122.957 | 148.203 | 279.524 | 0.021 | 0 | none | - |
| 70 | 65 | 4.55 | success | nonfinite_convergence | - | - | 123.977 | 147.019 | 283.936 | 0.021 | 0 | none | - |
| 70 | 70 | 4.90 | success | nonfinite_convergence | - | - | 134.672 | 158.422 | 309.323 | 0.021 | 0 | none | - |
| 70 | 75 | 5.25 | success | nonfinite_convergence | - | - | 118.081 | 139.551 | 275.936 | 0.021 | 0 | none | - |
| 80 | 5 | 0.40 | aborted | failed:unexpected_error | - | - | 47.861 | 79.162 | 92.375 | 2.086 | 58.4 | unexpected_error | early_abort_cart_limit: cart_pos=2.086m exceeded limit=1.800m |
| 80 | 10 | 0.80 | aborted | failed:unexpected_error | - | - | 71.012 | 100.438 | 107.404 | 1.947 | 56.9 | unexpected_error | early_abort_cart_limit: cart_pos=1.947m exceeded limit=1.800m |
| 80 | 15 | 1.20 | aborted | failed:unexpected_error | - | - | 72.903 | 92.466 | 103.470 | 1.821 | 1.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.821m exceeded limit=1.800m |
| 80 | 20 | 1.60 | aborted | failed:unexpected_error | - | - | 94.357 | 121.594 | 149.843 | 1.807 | 6.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.807m exceeded limit=1.800m |
| 80 | 25 | 2 | aborted | failed:unexpected_error | - | - | 109.353 | 155.924 | 159.724 | 1.823 | 10.1 | unexpected_error | early_abort_cart_limit: cart_pos=1.823m exceeded limit=1.800m |
| 80 | 30 | 2.40 | aborted | failed:unexpected_error | - | - | 115.025 | 160.602 | 176.230 | 1.961 | 5.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.961m exceeded limit=1.800m |
| 80 | 35 | 2.80 | success | nonfinite_convergence | - | - | 110.360 | 127.499 | 143.029 | 0.021 | 0 | none | - |
| 80 | 40 | 3.20 | aborted | failed:unexpected_error | - | - | 99.734 | 115.587 | 161.858 | 2.061 | 16.7 | unexpected_error | early_abort_cart_limit: cart_pos=-2.061m exceeded limit=1.800m |
| 80 | 45 | 3.60 | success | nonfinite_convergence | - | - | 122.475 | 141.006 | 268.592 | 0.021 | 0 | none | - |
| 80 | 50 | 4 | success | nonfinite_convergence | - | - | 129.352 | 163.914 | 239.677 | 0.021 | 0 | none | - |
| 80 | 55 | 4.40 | success | nonfinite_convergence | - | - | 131.611 | 151.324 | 223.660 | 0.021 | 0 | none | - |
| 80 | 60 | 4.80 | success | nonfinite_convergence | - | - | 139.932 | 178.480 | 267.605 | 0.021 | 0 | none | - |
| 80 | 65 | 5.20 | success | nonfinite_convergence | - | - | 107.070 | 132.887 | 199.215 | 0.021 | 0 | none | - |
| 80 | 70 | 5.60 | aborted | failed:unexpected_error | - | - | 107.031 | 153.554 | 166.229 | 2.371 | 43.0 | unexpected_error | early_abort_cart_limit: cart_pos=-2.371m exceeded limit=1.800m |
| 80 | 75 | 6 | success | nonfinite_convergence | - | - | 148.601 | 193.596 | 326.751 | 0.021 | 0 | none | - |
| 90 | 5 | 0.45 | aborted | failed:unexpected_error | - | - | 65.909 | 112.112 | 136.120 | 1.872 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.872m exceeded limit=1.800m |
| 90 | 10 | 0.90 | aborted | failed:unexpected_error | - | - | 85.537 | 117.510 | 122.360 | 2.036 | 27.8 | unexpected_error | early_abort_cart_limit: cart_pos=2.036m exceeded limit=1.800m |
| 90 | 15 | 1.35 | aborted | failed:unexpected_error | - | - | 103.366 | 132.428 | 142.852 | 1.844 | 24.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.844m exceeded limit=1.800m |
| 90 | 20 | 1.80 | aborted | failed:unexpected_error | - | - | 120.975 | 175.603 | 199.729 | 2.125 | 13.8 | unexpected_error | early_abort_cart_limit: cart_pos=2.125m exceeded limit=1.800m |
| 90 | 25 | 2.25 | aborted | failed:unexpected_error | - | - | 112.867 | 147.660 | 149.171 | 2.243 | 31.8 | unexpected_error | early_abort_cart_limit: cart_pos=-2.243m exceeded limit=1.800m |
| 90 | 30 | 2.70 | success | nonfinite_convergence | - | - | 127.494 | 156.870 | 173.732 | 0.021 | 0 | none | - |
| 90 | 35 | 3.15 | success | nonfinite_convergence | - | - | 134.052 | 167.032 | 197.255 | 0.021 | 0 | none | - |
| 90 | 40 | 3.60 | success | nonfinite_convergence | - | - | 135.901 | 166.547 | 228.908 | 0.021 | 0 | none | - |
| 90 | 45 | 4.05 | success | nonfinite_convergence | - | - | 148.677 | 186.896 | 279.327 | 0.021 | 0 | none | - |
| 90 | 50 | 4.50 | success | nonfinite_convergence | - | - | 158.131 | 180.945 | 316.741 | 0.021 | 0 | none | - |
| 90 | 55 | 4.95 | success | nonfinite_convergence | - | - | 161.313 | 229.603 | 287.456 | 0.021 | 0 | none | - |
| 90 | 60 | 5.40 | success | nonfinite_convergence | - | - | 158.896 | 195.031 | 321.842 | 0.021 | 0 | none | - |
| 90 | 65 | 5.85 | aborted | failed:unexpected_error | - | - | 187.554 | 279.402 | 308.511 | 2.043 | 7.2 | unexpected_error | early_abort_cart_limit: cart_pos=-2.043m exceeded limit=1.800m |
| 90 | 70 | 6.30 | success | nonfinite_convergence | - | - | 196.068 | 286.900 | 432.951 | 0.021 | 0 | none | - |
| 90 | 75 | 6.75 | success | nonfinite_convergence | - | - | 197.314 | 305.995 | 456.958 | 0.021 | 0 | none | - |
| 100 | 5 | 0.50 | aborted | failed:unexpected_error | - | - | 65.607 | 94.051 | 104.456 | 2.053 | 66.9 | unexpected_error | early_abort_cart_limit: cart_pos=-2.053m exceeded limit=1.800m |
| 100 | 10 | 1 | aborted | failed:unexpected_error | - | - | 87.387 | 127.506 | 136.374 | 2.095 | 53.1 | unexpected_error | early_abort_cart_limit: cart_pos=-2.095m exceeded limit=1.800m |
| 100 | 15 | 1.50 | aborted | failed:unexpected_error | - | - | 96.651 | 122.766 | 138.687 | 2.073 | 8.1 | unexpected_error | early_abort_cart_limit: cart_pos=-2.073m exceeded limit=1.800m |
| 100 | 20 | 2 | aborted | failed:unexpected_error | - | - | 125.909 | 160.160 | 164.361 | 1.989 | 9.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.989m exceeded limit=1.800m |
| 100 | 25 | 2.50 | success | nonfinite_convergence | - | - | 131.674 | 157.048 | 168.740 | 0.021 | 0 | none | - |
| 100 | 30 | 3 | success | nonfinite_convergence | - | - | 137.548 | 171.972 | 237.792 | 0.021 | 0 | none | - |
| 100 | 35 | 3.50 | success | nonfinite_convergence | - | - | 141.058 | 157.562 | 224.045 | 0.021 | 0 | none | - |
| 100 | 40 | 4 | success | nonfinite_convergence | - | - | 153.375 | 199.672 | 270.894 | 0.021 | 0 | none | - |
| 100 | 45 | 4.50 | success | nonfinite_convergence | - | - | 159.419 | 189.002 | 243.830 | 0.021 | 0 | none | - |
| 100 | 50 | 5 | success | nonfinite_convergence | - | - | 164.453 | 198.938 | 270.673 | 0.021 | 0 | none | - |
| 100 | 55 | 5.50 | success | nonfinite_convergence | - | - | 177.466 | 212.287 | 337.535 | 0.021 | 0 | none | - |
| 100 | 60 | 6 | success | nonfinite_convergence | - | - | 178.276 | 212.380 | 454.155 | 0.021 | 0 | none | - |
| 100 | 65 | 6.50 | success | nonfinite_convergence | - | - | 201.593 | 328.731 | 508.056 | 0.021 | 0 | none | - |
| 100 | 70 | 7 | success | nonfinite_convergence | - | - | 180.582 | 221.138 | 503.973 | 0.021 | 0 | none | - |
| 100 | 75 | 7.50 | success | nonfinite_convergence | - | - | 195.282 | 272.166 | 403.098 | 0.021 | 0 | none | - |
