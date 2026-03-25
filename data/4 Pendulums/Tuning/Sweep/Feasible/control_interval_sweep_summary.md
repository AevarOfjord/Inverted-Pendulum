# Control-Interval Sweep Summary for 4 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 33 / 0 / 0
- Sweep mode: `deadline_enforced`
- Recommendation mode: `no_viable_config`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- No viable config found: 117 failed, 33 never converged.

## Why This Won

- No row remained scoreable after feasibility filtering.

## Landscape Insights

- Feasible coverage is 0 of the explored grid; relaxed-feasible coverage is 0.

## Failure / Exclusion Breakdown

- `failed_run`: 117
- `nonfinite_convergence`: 33
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 0

## Best By Specialty


## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=50 | nonfinite_convergence | - | - | 54.106 | 0.014 |
| 20 | 20 ms / H=60 | nonfinite_convergence | - | - | 63.435 | 0.014 |
| 30 | 30 ms / H=5 | nonfinite_convergence | - | - | 4.607 | 123.798 |
| 50 | 50 ms / H=55 | nonfinite_convergence | - | - | 139.514 | 0.014 |
| 60 | 60 ms / H=70 | nonfinite_convergence | - | - | 174.170 | 0.014 |
| 70 | 70 ms / H=75 | nonfinite_convergence | - | - | 180.182 | 0.014 |
| 80 | 80 ms / H=60 | nonfinite_convergence | - | - | 187.458 | 0.014 |
| 90 | 90 ms / H=50 | nonfinite_convergence | - | - | 149.662 | 19.687 |
| 100 | 100 ms / H=55 | nonfinite_convergence | - | - | 170.634 | 185.293 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 30 ms / H=5 | nonfinite_convergence | - | - | 4.607 | 123.798 |
| 50 | 10 ms / H=50 | nonfinite_convergence | - | - | 54.106 | 0.014 |
| 55 | 10 ms / H=55 | nonfinite_convergence | - | - | 61.527 | 0.014 |
| 60 | 10 ms / H=60 | nonfinite_convergence | - | - | 58.745 | 0.014 |
| 65 | 10 ms / H=65 | nonfinite_convergence | - | - | 85.835 | 0.014 |
| 70 | 10 ms / H=70 | nonfinite_convergence | - | - | 78.841 | 0.014 |
| 75 | 10 ms / H=75 | nonfinite_convergence | - | - | 82.312 | 0.014 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 8.080 | 14.317 | 75.189 | 1.400 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.400m exceeded limit=1.400m |
| 10 | 10 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 10.996 | 17.177 | 82.104 | 1.403 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.403m exceeded limit=1.400m |
| 10 | 15 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 19.018 | 32.717 | 110.736 | 1.424 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.424m exceeded limit=1.400m |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 23.604 | 56.652 | 186.538 | 1.424 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.424m exceeded limit=1.400m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 21.464 | 42.303 | 100.494 | 1.465 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.465m exceeded limit=1.400m |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 23.637 | 64.330 | 117.144 | 1.406 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.406m exceeded limit=1.400m |
| 10 | 35 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 17.647 | 32.030 | 40.659 | 1.465 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.465m exceeded limit=1.400m |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 26.938 | 69.926 | 124.707 | 1.499 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.499m exceeded limit=1.400m |
| 10 | 45 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 32.436 | 107.180 | 159.170 | 1.486 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.486m exceeded limit=1.400m |
| 10 | 50 | 0.50 | success | nonfinite_convergence | - | - | 24.534 | 54.106 | 210.173 | 0.014 | 0 | none | - |
| 10 | 55 | 0.55 | success | nonfinite_convergence | - | - | 28.212 | 61.527 | 125.692 | 0.014 | 0 | none | - |
| 10 | 60 | 0.60 | success | nonfinite_convergence | - | - | 28.956 | 58.745 | 140.796 | 0.014 | 0 | none | - |
| 10 | 65 | 0.65 | success | nonfinite_convergence | - | - | 35.910 | 85.835 | 181.572 | 0.014 | 0 | none | - |
| 10 | 70 | 0.70 | success | nonfinite_convergence | - | - | 32.959 | 78.841 | 188.092 | 0.014 | 0 | none | - |
| 10 | 75 | 0.75 | success | nonfinite_convergence | - | - | 33.909 | 82.312 | 185.050 | 0.014 | 0 | none | - |
| 20 | 5 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 14.134 | 31.237 | 85.503 | 1.402 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.402m exceeded limit=1.400m |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 14.830 | 28.750 | 46.403 | 1.561 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.561m exceeded limit=1.400m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 22.737 | 33.777 | 35.853 | 1.446 | 65.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.446m exceeded limit=1.400m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 32.019 | 65.062 | 68.499 | 1.409 | 33.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.409m exceeded limit=1.400m |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 24.130 | 45.160 | 111.504 | 1.561 | 70.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.561m exceeded limit=1.400m |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 31.956 | 64.054 | 107.762 | 1.539 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.539m exceeded limit=1.400m |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 34.322 | 64.005 | 111.528 | 1.563 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.563m exceeded limit=1.400m |
| 20 | 40 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 30.389 | 40.475 | 109.405 | 1.563 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.563m exceeded limit=1.400m |
| 20 | 45 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 37.439 | 49.965 | 112.150 | 1.423 | 37.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.423m exceeded limit=1.400m |
| 20 | 50 | 1 | aborted | failed:track_limit_exceeded | - | - | 40.481 | 90.927 | 180.321 | 1.571 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.571m exceeded limit=1.400m |
| 20 | 55 | 1.10 | aborted | failed:track_limit_exceeded | - | - | 42.934 | 79.177 | 161.704 | 1.468 | 62.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.468m exceeded limit=1.400m |
| 20 | 60 | 1.20 | success | nonfinite_convergence | - | - | 32.297 | 63.435 | 104.477 | 0.014 | 0 | none | - |
| 20 | 65 | 1.30 | aborted | failed:track_limit_exceeded | - | - | 44.748 | 69.764 | 152.282 | 1.403 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.403m exceeded limit=1.400m |
| 20 | 70 | 1.40 | success | nonfinite_convergence | - | - | 42.404 | 81.841 | 150.423 | 0.014 | 0 | none | - |
| 20 | 75 | 1.50 | success | nonfinite_convergence | - | - | 45.633 | 103.246 | 196.698 | 0.014 | 0 | none | - |
| 30 | 5 | 0.15 | success | nonfinite_convergence | - | - | 3.103 | 4.607 | 69.802 | 123.798 | 80.0 | none | - |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 18.639 | 30.457 | 40.915 | 1.400 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 20.626 | 44.082 | 73.063 | 1.614 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.614m exceeded limit=1.400m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 34.943 | 64.671 | 83.587 | 1.540 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.540m exceeded limit=1.400m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 37.637 | 65.967 | 92.378 | 1.411 | 78.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.411m exceeded limit=1.400m |
| 30 | 30 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 30.038 | 57.726 | 59.845 | 1.710 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.710m exceeded limit=1.400m |
| 30 | 35 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 46.359 | 83.690 | 105.476 | 1.524 | 41.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.524m exceeded limit=1.400m |
| 30 | 40 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 40.479 | 76.595 | 124.721 | 1.412 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.412m exceeded limit=1.400m |
| 30 | 45 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 45.256 | 78.935 | 125.178 | 1.470 | 33.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.470m exceeded limit=1.400m |
| 30 | 50 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 45.811 | 93.518 | 140.289 | 1.521 | 20.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.521m exceeded limit=1.400m |
| 30 | 55 | 1.65 | aborted | failed:track_limit_exceeded | - | - | 56.190 | 101.764 | 116.607 | 1.591 | 36.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.591m exceeded limit=1.400m |
| 30 | 60 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 53.897 | 115.346 | 135.015 | 1.503 | 22.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.503m exceeded limit=1.400m |
| 30 | 65 | 1.95 | aborted | failed:track_limit_exceeded | - | - | 53.194 | 90.961 | 113.840 | 1.589 | 36.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.589m exceeded limit=1.400m |
| 30 | 70 | 2.10 | success | nonfinite_convergence | - | - | 54.578 | 99.118 | 150.796 | 0.014 | 0 | none | - |
| 30 | 75 | 2.25 | success | nonfinite_convergence | - | - | 64.307 | 128.217 | 213.901 | 0.014 | 0 | none | - |
| 40 | 5 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 18.927 | 39.284 | 104.649 | 1.400 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.400m exceeded limit=1.400m |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 24.739 | 73.848 | 128.591 | 1.450 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.450m exceeded limit=1.400m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 48.597 | 75.478 | 81.919 | 1.434 | 50.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.434m exceeded limit=1.400m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 71.500 | 150.449 | 165.856 | 1.603 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.603m exceeded limit=1.400m |
| 40 | 25 | 1 | aborted | failed:track_limit_exceeded | - | - | 58.832 | 88.432 | 91.188 | 1.552 | 32.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.552m exceeded limit=1.400m |
| 40 | 30 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 46.566 | 74.065 | 89.507 | 1.672 | 61.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.672m exceeded limit=1.400m |
| 40 | 35 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 65.832 | 122.903 | 173.859 | 1.703 | 76.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.703m exceeded limit=1.400m |
| 40 | 40 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 76.599 | 147.437 | 160.771 | 1.513 | 49.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.513m exceeded limit=1.400m |
| 40 | 45 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 66.096 | 123.740 | 155.893 | 1.550 | 41.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.550m exceeded limit=1.400m |
| 40 | 50 | 2 | aborted | failed:track_limit_exceeded | - | - | 71.648 | 128.731 | 137.455 | 1.502 | 50.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.502m exceeded limit=1.400m |
| 40 | 55 | 2.20 | aborted | failed:track_limit_exceeded | - | - | 81.571 | 158.699 | 199.771 | 1.472 | 26.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.472m exceeded limit=1.400m |
| 40 | 60 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 68.912 | 107.058 | 162.118 | 1.427 | 46.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.427m exceeded limit=1.400m |
| 40 | 65 | 2.60 | aborted | failed:track_limit_exceeded | - | - | 82.296 | 149.582 | 179.867 | 1.510 | 50.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.510m exceeded limit=1.400m |
| 40 | 70 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 79.962 | 168.439 | 170.237 | 1.619 | 28.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.619m exceeded limit=1.400m |
| 40 | 75 | 3 | aborted | failed:track_limit_exceeded | - | - | 94.854 | 174.603 | 231.963 | 1.617 | 29.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.617m exceeded limit=1.400m |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 17.953 | 39.262 | 51.362 | 1.400 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.400m exceeded limit=1.400m |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 35.251 | 59.493 | 60.257 | 1.576 | 72.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.576m exceeded limit=1.400m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 52.854 | 80.520 | 108.333 | 1.459 | 56.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.459m exceeded limit=1.400m |
| 50 | 20 | 1 | aborted | failed:track_limit_exceeded | - | - | 52.401 | 69.988 | 135.085 | 1.820 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.820m exceeded limit=1.400m |
| 50 | 25 | 1.25 | aborted | failed:track_limit_exceeded | - | - | 47.993 | 67.489 | 68.505 | 1.442 | 30.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.442m exceeded limit=1.400m |
| 50 | 30 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 53.810 | 123.416 | 144.903 | 1.405 | 32.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.405m exceeded limit=1.400m |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 72.323 | 111.738 | 217.376 | 1.431 | 30.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.431m exceeded limit=1.400m |
| 50 | 40 | 2 | aborted | failed:track_limit_exceeded | - | - | 67.069 | 93.416 | 94.361 | 1.734 | 49.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.734m exceeded limit=1.400m |
| 50 | 45 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 85.403 | 132.477 | 151.862 | 1.627 | 16.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.627m exceeded limit=1.400m |
| 50 | 50 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 69.984 | 99.574 | 112.432 | 1.660 | 47.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.660m exceeded limit=1.400m |
| 50 | 55 | 2.75 | success | nonfinite_convergence | - | - | 85.051 | 139.514 | 242.891 | 0.014 | 0 | none | - |
| 50 | 60 | 3 | aborted | failed:track_limit_exceeded | - | - | 94.629 | 167.751 | 207.726 | 1.537 | 33.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.537m exceeded limit=1.400m |
| 50 | 65 | 3.25 | aborted | failed:track_limit_exceeded | - | - | 94.824 | 187.631 | 239.515 | 1.544 | 25.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.544m exceeded limit=1.400m |
| 50 | 70 | 3.50 | success | nonfinite_convergence | - | - | 95.735 | 165.344 | 223.740 | 0.014 | 0 | none | - |
| 50 | 75 | 3.75 | aborted | failed:track_limit_exceeded | - | - | 99.519 | 149.326 | 202.893 | 1.478 | 40.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.478m exceeded limit=1.400m |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 16.585 | 29.918 | 57.420 | 1.556 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.556m exceeded limit=1.400m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 35.144 | 61.331 | 82.793 | 2.285 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.285m exceeded limit=1.400m |
| 60 | 15 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 47.334 | 82.449 | 88.673 | 1.444 | 43.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.444m exceeded limit=1.400m |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 49.113 | 77.980 | 82.697 | 1.676 | 73.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.676m exceeded limit=1.400m |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 63.151 | 96.158 | 126.188 | 1.409 | 20.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.409m exceeded limit=1.400m |
| 60 | 30 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 76.269 | 130.430 | 150.521 | 1.420 | 28.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.420m exceeded limit=1.400m |
| 60 | 35 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 82.344 | 130.907 | 321.474 | 1.425 | 11.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.425m exceeded limit=1.400m |
| 60 | 40 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 88.420 | 143.879 | 165.380 | 1.819 | 65.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.819m exceeded limit=1.400m |
| 60 | 45 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 91.639 | 146.470 | 179.211 | 1.505 | 5.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.505m exceeded limit=1.400m |
| 60 | 50 | 3 | aborted | failed:track_limit_exceeded | - | - | 82.975 | 115.488 | 127.744 | 1.539 | 29.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.539m exceeded limit=1.400m |
| 60 | 55 | 3.30 | aborted | failed:track_limit_exceeded | - | - | 101.762 | 140.571 | 212.294 | 1.566 | 41.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.566m exceeded limit=1.400m |
| 60 | 60 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 128.550 | 253.202 | 355.932 | 1.414 | 36.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.414m exceeded limit=1.400m |
| 60 | 65 | 3.90 | success | nonfinite_convergence | - | - | 106.065 | 183.868 | 277.850 | 0.014 | 0 | none | - |
| 60 | 70 | 4.20 | success | nonfinite_convergence | - | - | 106.080 | 174.170 | 239.541 | 0.014 | 0 | none | - |
| 60 | 75 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 259.526 | 613.639 | 689.083 | 1.590 | 23.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.590m exceeded limit=1.400m |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 23.121 | 39.923 | 89.665 | 2.086 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.086m exceeded limit=1.400m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 49.537 | 82.975 | 84.923 | 1.424 | 78.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.424m exceeded limit=1.400m |
| 70 | 15 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 55.195 | 97.232 | 111.003 | 1.493 | 47.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.493m exceeded limit=1.400m |
| 70 | 20 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 67.610 | 86.790 | 94.703 | 1.583 | 40.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.583m exceeded limit=1.400m |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 62.415 | 114.192 | 147.089 | 1.550 | 31.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.550m exceeded limit=1.400m |
| 70 | 30 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 95.752 | 155.669 | 201.682 | 1.432 | 6.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.432m exceeded limit=1.400m |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 97.303 | 168.946 | 214.819 | 1.482 | 3.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.482m exceeded limit=1.400m |
| 70 | 40 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 121.365 | 168.145 | 181.882 | 1.535 | 21.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.535m exceeded limit=1.400m |
| 70 | 45 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 109.039 | 181.426 | 194.074 | 1.714 | 19.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.714m exceeded limit=1.400m |
| 70 | 50 | 3.50 | success | nonfinite_convergence | - | - | 117.228 | 192.423 | 247.646 | 0.014 | 0 | none | - |
| 70 | 55 | 3.85 | success | nonfinite_convergence | - | - | 154.825 | 348.739 | 506.566 | 0.014 | 0 | none | - |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 103.754 | 140.354 | 178.569 | 1.423 | 26.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.423m exceeded limit=1.400m |
| 70 | 65 | 4.55 | aborted | failed:track_limit_exceeded | - | - | 106.609 | 163.577 | 170.654 | 1.617 | 23.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.617m exceeded limit=1.400m |
| 70 | 70 | 4.90 | aborted | failed:track_limit_exceeded | - | - | 116.762 | 164.200 | 168.187 | 1.418 | 12.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.418m exceeded limit=1.400m |
| 70 | 75 | 5.25 | success | nonfinite_convergence | - | - | 121.512 | 180.182 | 469.418 | 0.014 | 0 | none | - |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 33.918 | 89.860 | 100.349 | 1.558 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.558m exceeded limit=1.400m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 55.738 | 119.920 | 223.568 | 1.567 | 45.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.567m exceeded limit=1.400m |
| 80 | 15 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 69.668 | 109.610 | 123.056 | 1.798 | 49.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.798m exceeded limit=1.400m |
| 80 | 20 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 89.760 | 132.112 | 134.553 | 1.427 | 25.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.427m exceeded limit=1.400m |
| 80 | 25 | 2 | aborted | failed:track_limit_exceeded | - | - | 83.490 | 98.468 | 101.020 | 1.670 | 36.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.670m exceeded limit=1.400m |
| 80 | 30 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 85.210 | 138.047 | 177.003 | 1.547 | 17.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.547m exceeded limit=1.400m |
| 80 | 35 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 114.841 | 180.261 | 205.559 | 1.445 | 21.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.445m exceeded limit=1.400m |
| 80 | 40 | 3.20 | aborted | failed:track_limit_exceeded | - | - | 96.005 | 117.797 | 123.635 | 1.717 | 37.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.717m exceeded limit=1.400m |
| 80 | 45 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 106.811 | 169.218 | 271.254 | 1.553 | 33.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.553m exceeded limit=1.400m |
| 80 | 50 | 4 | aborted | failed:track_limit_exceeded | - | - | 124.641 | 195.193 | 256.976 | 1.792 | 20.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.792m exceeded limit=1.400m |
| 80 | 55 | 4.40 | success | nonfinite_convergence | - | - | 128.520 | 205.434 | 227.025 | 0.547 | 0.6 | none | - |
| 80 | 60 | 4.80 | success | nonfinite_convergence | - | - | 128.562 | 187.458 | 328.265 | 0.014 | 0 | none | - |
| 80 | 65 | 5.20 | aborted | failed:track_limit_exceeded | - | - | 85.434 | 104.371 | 108.482 | 1.417 | 21.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.417m exceeded limit=1.400m |
| 80 | 70 | 5.60 | success | nonfinite_convergence | - | - | 140.189 | 231.178 | 311.411 | 0.014 | 0 | none | - |
| 80 | 75 | 6 | success | nonfinite_convergence | - | - | 147.348 | 227.877 | 343.904 | 0.014 | 0 | none | - |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 39.244 | 62.936 | 68.408 | 1.435 | 68.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.435m exceeded limit=1.400m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 87.539 | 175.332 | 201.680 | 1.608 | 28.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.608m exceeded limit=1.400m |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 67.535 | 141.952 | 155.280 | 1.709 | 21.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.709m exceeded limit=1.400m |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 128.474 | 196.427 | 210.802 | 1.610 | 27.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.610m exceeded limit=1.400m |
| 90 | 25 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 133.460 | 245.504 | 303.321 | 1.910 | 33.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.910m exceeded limit=1.400m |
| 90 | 30 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 134.172 | 178.831 | 194.572 | 1.441 | 2.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.441m exceeded limit=1.400m |
| 90 | 35 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 96.876 | 137.100 | 160.678 | 1.509 | 31.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.509m exceeded limit=1.400m |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 134.561 | 209.830 | 215.229 | 1.506 | 17.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.506m exceeded limit=1.400m |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 156.519 | 263.833 | 448.129 | 1.442 | 8.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.442m exceeded limit=1.400m |
| 90 | 50 | 4.50 | success | nonfinite_convergence | - | - | 88.567 | 149.662 | 190.614 | 19.687 | 2.7 | none | - |
| 90 | 55 | 4.95 | success | nonfinite_convergence | - | - | 176.405 | 288.894 | 323.889 | 0.014 | 0 | none | - |
| 90 | 60 | 5.40 | success | nonfinite_convergence | - | - | 129.963 | 184.810 | 306.027 | 37.036 | 17.5 | none | - |
| 90 | 65 | 5.85 | success | nonfinite_convergence | - | - | 112.895 | 150.552 | 174.876 | 125.250 | 31.8 | none | - |
| 90 | 70 | 6.30 | success | nonfinite_convergence | - | - | 168.533 | 257.335 | 361.184 | 0.014 | 0 | none | - |
| 90 | 75 | 6.75 | aborted | failed:track_limit_exceeded | - | - | 164.009 | 275.954 | 323.009 | 1.619 | 7.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.619m exceeded limit=1.400m |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 24.797 | 51.819 | 54.375 | 1.471 | 45.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.471m exceeded limit=1.400m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 75.954 | 120.823 | 132.300 | 1.552 | 70.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.552m exceeded limit=1.400m |
| 100 | 15 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 89.093 | 171.696 | 207.015 | 1.765 | 29.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.765m exceeded limit=1.400m |
| 100 | 20 | 2 | aborted | failed:track_limit_exceeded | - | - | 120.289 | 170.874 | 179.693 | 1.634 | 35.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.634m exceeded limit=1.400m |
| 100 | 25 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 126.035 | 164.211 | 191.769 | 1.693 | 12.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.693m exceeded limit=1.400m |
| 100 | 30 | 3 | aborted | failed:track_limit_exceeded | - | - | 139.501 | 212.592 | 271.347 | 1.577 | 34.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.577m exceeded limit=1.400m |
| 100 | 35 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 130.515 | 233.123 | 266.282 | 1.468 | 0.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.468m exceeded limit=1.400m |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 155.554 | 243.263 | 295.577 | 1.723 | 12.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.723m exceeded limit=1.400m |
| 100 | 45 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 125.085 | 198.768 | 203.229 | 1.698 | 17.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.698m exceeded limit=1.400m |
| 100 | 50 | 5 | aborted | failed:track_limit_exceeded | - | - | 149.794 | 272.765 | 316.226 | 1.485 | 20.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.485m exceeded limit=1.400m |
| 100 | 55 | 5.50 | success | nonfinite_convergence | - | - | 109.732 | 170.634 | 299.478 | 185.293 | 56.7 | none | - |
| 100 | 60 | 6 | success | nonfinite_convergence | - | - | 125.373 | 203.124 | 294.070 | 11.021 | 78.8 | none | - |
| 100 | 65 | 6.50 | success | nonfinite_convergence | - | - | 125.212 | 246.377 | 321.375 | 13.813 | 2.4 | none | - |
| 100 | 70 | 7 | success | nonfinite_convergence | - | - | 125.956 | 183.576 | 198.882 | 355.594 | 59.6 | none | - |
| 100 | 75 | 7.50 | success | nonfinite_convergence | - | - | 128.103 | 203.585 | 234.050 | 30.373 | 14.1 | none | - |
