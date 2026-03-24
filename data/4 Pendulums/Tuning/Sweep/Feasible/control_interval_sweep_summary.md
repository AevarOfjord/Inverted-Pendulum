# Control-Interval Sweep Summary for 4 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 26 / 1 / 0
- Sweep mode: `deadline_enforced`
- Recommendation mode: `no_viable_config`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- No viable config found: 124 failed, 25 never converged, 1 did not hold balance for 2s.

## Why This Won

- No row remained scoreable after feasibility filtering.

## Landscape Insights

- Best latency headroom row: 100 ms / H=40 with max solve time 142.696 ms.
- Smallest cart displacement among converged rows: 100 ms / H=40 with cart max 41.302 m.
- Feasible coverage is 0 of the explored grid; relaxed-feasible coverage is 0.

## Failure / Exclusion Breakdown

- `failed_run`: 124
- `nonfinite_convergence`: 25
- `incomplete_hold`: 1
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 0

## Best By Specialty

- Smallest cart displacement: 100 ms / H=40 (41.302 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=65 | nonfinite_convergence | - | - | 92.672 | 0.014 |
| 20 | 20 ms / H=70 | nonfinite_convergence | - | - | 82.277 | 0.014 |
| 30 | 30 ms / H=65 | nonfinite_convergence | - | - | 103.365 | 0.014 |
| 40 | 40 ms / H=55 | nonfinite_convergence | - | - | 117.179 | 0.014 |
| 60 | 60 ms / H=75 | nonfinite_convergence | - | - | 161.441 | 0.014 |
| 70 | 70 ms / H=65 | nonfinite_convergence | - | - | 186.807 | 0.014 |
| 80 | 80 ms / H=55 | nonfinite_convergence | - | - | 86.542 | 304.352 |
| 90 | 90 ms / H=60 | nonfinite_convergence | - | - | 109.727 | 49.918 |
| 100 | 100 ms / H=40 | incomplete_hold | - | 5.200 | 104.594 | 41.302 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 40 | 100 ms / H=40 | incomplete_hold | - | 5.200 | 104.594 | 41.302 |
| 45 | 90 ms / H=45 | nonfinite_convergence | - | - | 114.990 | 177.626 |
| 55 | 80 ms / H=55 | nonfinite_convergence | - | - | 86.542 | 304.352 |
| 60 | 90 ms / H=60 | nonfinite_convergence | - | - | 109.727 | 49.918 |
| 65 | 10 ms / H=65 | nonfinite_convergence | - | - | 92.672 | 0.014 |
| 70 | 20 ms / H=70 | nonfinite_convergence | - | - | 82.277 | 0.014 |
| 75 | 90 ms / H=75 | nonfinite_convergence | - | - | 143.450 | 68.998 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 9.476 | 17.146 | 64.369 | 1.518 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.518m exceeded limit=1.500m |
| 10 | 10 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 12.536 | 28.780 | 79.727 | 1.501 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.501m exceeded limit=1.500m |
| 10 | 15 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 15.257 | 34.252 | 60.926 | 1.516 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.516m exceeded limit=1.500m |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 22.402 | 70.964 | 106.210 | 1.519 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.519m exceeded limit=1.500m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 19.747 | 43.787 | 51.670 | 1.552 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.552m exceeded limit=1.500m |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 17.804 | 38.271 | 63.370 | 1.561 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.561m exceeded limit=1.500m |
| 10 | 35 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 29.122 | 72.236 | 86.276 | 1.555 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.555m exceeded limit=1.500m |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 27.210 | 60.210 | 69.647 | 1.537 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.537m exceeded limit=1.500m |
| 10 | 45 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 31.350 | 65.370 | 223.991 | 1.582 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.582m exceeded limit=1.500m |
| 10 | 50 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 38.048 | 89.439 | 133.676 | 1.563 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.563m exceeded limit=1.500m |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 27.543 | 74.208 | 102.454 | 1.581 | 64.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.581m exceeded limit=1.500m |
| 10 | 60 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 42.705 | 81.948 | 131.828 | 1.582 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.582m exceeded limit=1.500m |
| 10 | 65 | 0.65 | success | nonfinite_convergence | - | - | 44.473 | 92.672 | 272.257 | 0.014 | 0 | none | - |
| 10 | 70 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 20.103 | 40.959 | 109.978 | 1.541 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.541m exceeded limit=1.500m |
| 10 | 75 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 59.804 | 125.394 | 150.793 | 1.582 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.582m exceeded limit=1.500m |
| 20 | 5 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 8.318 | 19.638 | 42.150 | 1.513 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.513m exceeded limit=1.500m |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 20.121 | 43.916 | 52.687 | 1.545 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.545m exceeded limit=1.500m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 29.909 | 102.003 | 123.753 | 1.694 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.694m exceeded limit=1.500m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 25.208 | 55.265 | 82.338 | 1.564 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.564m exceeded limit=1.500m |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 34.478 | 64.922 | 75.956 | 1.636 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.636m exceeded limit=1.500m |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 38.476 | 84.502 | 95.777 | 1.510 | 40.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.510m exceeded limit=1.500m |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 35.545 | 70.370 | 72.808 | 1.541 | 24.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.541m exceeded limit=1.500m |
| 20 | 40 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 33.383 | 71.675 | 106.374 | 1.506 | 72.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.506m exceeded limit=1.500m |
| 20 | 45 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 50.836 | 97.565 | 119.807 | 1.564 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.564m exceeded limit=1.500m |
| 20 | 50 | 1 | aborted | failed:track_limit_exceeded | - | - | 34.731 | 69.347 | 76.331 | 1.582 | 60.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.582m exceeded limit=1.500m |
| 20 | 55 | 1.10 | aborted | failed:track_limit_exceeded | - | - | 42.076 | 78.555 | 110.036 | 1.641 | 68.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.641m exceeded limit=1.500m |
| 20 | 60 | 1.20 | success | nonfinite_convergence | - | - | 51.787 | 115.220 | 186.463 | 0.014 | 0 | none | - |
| 20 | 65 | 1.30 | aborted | failed:track_limit_exceeded | - | - | 60.798 | 157.365 | 188.986 | 1.603 | 70.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.603m exceeded limit=1.500m |
| 20 | 70 | 1.40 | success | nonfinite_convergence | - | - | 44.442 | 82.277 | 141.897 | 0.014 | 0 | none | - |
| 20 | 75 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 57.975 | 102.181 | 119.115 | 1.544 | 36.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.544m exceeded limit=1.500m |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 10.492 | 32.471 | 50.237 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 20.453 | 42.743 | 47.125 | 1.526 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.526m exceeded limit=1.500m |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 34.981 | 56.625 | 60.875 | 1.534 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.534m exceeded limit=1.500m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 28.022 | 42.678 | 57.782 | 1.530 | 46.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.530m exceeded limit=1.500m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 29.082 | 47.469 | 65.189 | 1.574 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.574m exceeded limit=1.500m |
| 30 | 30 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 31.762 | 65.553 | 81.834 | 1.684 | 59.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.684m exceeded limit=1.500m |
| 30 | 35 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 44.657 | 69.450 | 87.948 | 1.511 | 63.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.511m exceeded limit=1.500m |
| 30 | 40 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 44.580 | 69.552 | 82.082 | 1.533 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.533m exceeded limit=1.500m |
| 30 | 45 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 51.210 | 90.341 | 102.134 | 1.682 | 47.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.682m exceeded limit=1.500m |
| 30 | 50 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 48.963 | 82.266 | 91.406 | 1.580 | 41.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.580m exceeded limit=1.500m |
| 30 | 55 | 1.65 | aborted | failed:track_limit_exceeded | - | - | 72.961 | 159.193 | 169.327 | 1.588 | 10.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.588m exceeded limit=1.500m |
| 30 | 60 | 1.80 | success | nonfinite_convergence | - | - | 61.784 | 127.782 | 261.807 | 0.014 | 0 | none | - |
| 30 | 65 | 1.95 | success | nonfinite_convergence | - | - | 55.061 | 103.365 | 174.993 | 0.014 | 0 | none | - |
| 30 | 70 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 61.791 | 116.808 | 218.703 | 1.504 | 12.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.504m exceeded limit=1.500m |
| 30 | 75 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 99.431 | 219.932 | 351.752 | 1.600 | 49.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.600m exceeded limit=1.500m |
| 40 | 5 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 13.644 | 29.604 | 49.104 | 1.564 | 50.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.564m exceeded limit=1.500m |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 39.899 | 63.057 | 70.846 | 1.640 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.640m exceeded limit=1.500m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 47.269 | 73.500 | 92.525 | 1.740 | 45.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.740m exceeded limit=1.500m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 36.523 | 64.859 | 77.013 | 1.741 | 49.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.741m exceeded limit=1.500m |
| 40 | 25 | 1 | aborted | failed:track_limit_exceeded | - | - | 58.006 | 78.306 | 81.347 | 1.615 | 70.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.615m exceeded limit=1.500m |
| 40 | 30 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 66.457 | 137.614 | 158.293 | 1.526 | 66.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.526m exceeded limit=1.500m |
| 40 | 35 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 76.155 | 162.785 | 166.591 | 1.505 | 31.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.505m exceeded limit=1.500m |
| 40 | 40 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 70.770 | 105.035 | 167.059 | 1.678 | 56.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.678m exceeded limit=1.500m |
| 40 | 45 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 74.066 | 130.952 | 139.199 | 1.724 | 26.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.724m exceeded limit=1.500m |
| 40 | 50 | 2 | aborted | failed:track_limit_exceeded | - | - | 79.181 | 148.254 | 158.991 | 1.560 | 23.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.560m exceeded limit=1.500m |
| 40 | 55 | 2.20 | success | nonfinite_convergence | - | - | 73.927 | 117.179 | 177.397 | 0.014 | 0 | none | - |
| 40 | 60 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 84.718 | 151.137 | 224.985 | 1.665 | 25.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.665m exceeded limit=1.500m |
| 40 | 65 | 2.60 | success | nonfinite_convergence | - | - | 80.402 | 140.257 | 276.151 | 0.014 | 0 | none | - |
| 40 | 70 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 65.284 | 124.129 | 147.763 | 1.672 | 29.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.672m exceeded limit=1.500m |
| 40 | 75 | 3 | aborted | failed:track_limit_exceeded | - | - | 95.607 | 156.026 | 199.278 | 1.650 | 11.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.650m exceeded limit=1.500m |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 20.379 | 49.272 | 68.214 | 1.588 | 66.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.588m exceeded limit=1.500m |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 29.067 | 58.467 | 76.835 | 1.686 | 75.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.686m exceeded limit=1.500m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 41.546 | 76.623 | 78.329 | 1.564 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.564m exceeded limit=1.500m |
| 50 | 20 | 1 | aborted | failed:track_limit_exceeded | - | - | 47.779 | 68.692 | 75.899 | 1.547 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.547m exceeded limit=1.500m |
| 50 | 25 | 1.25 | aborted | failed:track_limit_exceeded | - | - | 56.879 | 106.211 | 124.009 | 1.622 | 35.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.622m exceeded limit=1.500m |
| 50 | 30 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 67.364 | 108.642 | 172.095 | 1.505 | 40.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.505m exceeded limit=1.500m |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 79.377 | 133.689 | 136.848 | 1.514 | 42.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.514m exceeded limit=1.500m |
| 50 | 40 | 2 | aborted | failed:track_limit_exceeded | - | - | 75.943 | 143.736 | 154.500 | 1.826 | 40.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.826m exceeded limit=1.500m |
| 50 | 45 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 64.003 | 84.922 | 88.662 | 1.516 | 17.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.516m exceeded limit=1.500m |
| 50 | 50 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 91.453 | 187.663 | 232.976 | 1.566 | 38.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.566m exceeded limit=1.500m |
| 50 | 55 | 2.75 | aborted | failed:track_limit_exceeded | - | - | 82.663 | 121.210 | 135.770 | 1.542 | 33.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.542m exceeded limit=1.500m |
| 50 | 60 | 3 | aborted | failed:track_limit_exceeded | - | - | 116.434 | 205.529 | 269.963 | 1.571 | 11.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.571m exceeded limit=1.500m |
| 50 | 65 | 3.25 | aborted | failed:track_limit_exceeded | - | - | 61.086 | 102.352 | 141.623 | 1.807 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.807m exceeded limit=1.500m |
| 50 | 70 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 80.706 | 111.778 | 117.660 | 1.602 | 34.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.602m exceeded limit=1.500m |
| 50 | 75 | 3.75 | aborted | failed:track_limit_exceeded | - | - | 95.244 | 184.815 | 193.368 | 1.747 | 74.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.747m exceeded limit=1.500m |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 22.320 | 70.195 | 113.523 | 1.534 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.534m exceeded limit=1.500m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 28.309 | 66.226 | 75.515 | 1.883 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.883m exceeded limit=1.500m |
| 60 | 15 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 50.030 | 118.450 | 133.622 | 1.849 | 63.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.849m exceeded limit=1.500m |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 51.263 | 88.413 | 97.926 | 1.511 | 55.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.511m exceeded limit=1.500m |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 61.537 | 124.394 | 171.132 | 1.622 | 44.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.622m exceeded limit=1.500m |
| 60 | 30 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 79.573 | 112.138 | 117.326 | 1.572 | 37.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.572m exceeded limit=1.500m |
| 60 | 35 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 94.494 | 143.947 | 164.094 | 1.830 | 36.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.830m exceeded limit=1.500m |
| 60 | 40 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 85.182 | 119.538 | 136.723 | 2.377 | 77.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.377m exceeded limit=1.500m |
| 60 | 45 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 91.369 | 146.395 | 160.888 | 1.635 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.635m exceeded limit=1.500m |
| 60 | 50 | 3 | aborted | failed:track_limit_exceeded | - | - | 98.582 | 162.462 | 206.312 | 1.751 | 17.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.751m exceeded limit=1.500m |
| 60 | 55 | 3.30 | aborted | failed:track_limit_exceeded | - | - | 125.144 | 230.184 | 361.730 | 1.599 | 4.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.599m exceeded limit=1.500m |
| 60 | 60 | 3.60 | success | nonfinite_convergence | - | - | 109.212 | 177.801 | 226.708 | 0.014 | 0 | none | - |
| 60 | 65 | 3.90 | aborted | failed:track_limit_exceeded | - | - | 114.941 | 183.374 | 202.371 | 1.850 | 50.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.850m exceeded limit=1.500m |
| 60 | 70 | 4.20 | success | nonfinite_convergence | - | - | 112.502 | 173.239 | 548.429 | 0.014 | 0 | none | - |
| 60 | 75 | 4.50 | success | nonfinite_convergence | - | - | 107.902 | 161.441 | 313.986 | 0.014 | 0 | none | - |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 32.925 | 71.969 | 86.538 | 1.952 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.952m exceeded limit=1.500m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 58.496 | 108.945 | 117.604 | 1.504 | 76.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.504m exceeded limit=1.500m |
| 70 | 15 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 85.620 | 124.615 | 133.990 | 1.692 | 47.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.692m exceeded limit=1.500m |
| 70 | 20 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 86.543 | 150.796 | 163.120 | 1.911 | 30.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.911m exceeded limit=1.500m |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 82.513 | 114.688 | 123.067 | 1.658 | 24.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.658m exceeded limit=1.500m |
| 70 | 30 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 75.789 | 134.308 | 171.481 | 1.744 | 22.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.744m exceeded limit=1.500m |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 111.923 | 183.192 | 219.537 | 1.530 | 16.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.530m exceeded limit=1.500m |
| 70 | 40 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 113.252 | 176.141 | 223.661 | 1.627 | 7.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.627m exceeded limit=1.500m |
| 70 | 45 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 107.785 | 151.488 | 157.814 | 1.534 | 7.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.534m exceeded limit=1.500m |
| 70 | 50 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 104.539 | 153.613 | 168.491 | 1.752 | 15.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.752m exceeded limit=1.500m |
| 70 | 55 | 3.85 | success | nonfinite_convergence | - | - | 129.147 | 199.099 | 223.004 | 0.014 | 0 | none | - |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 170.546 | 379.177 | 522.526 | 1.501 | 0.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.501m exceeded limit=1.500m |
| 70 | 65 | 4.55 | success | nonfinite_convergence | - | - | 133.548 | 186.807 | 236.191 | 0.014 | 0 | none | - |
| 70 | 70 | 4.90 | success | nonfinite_convergence | - | - | 151.315 | 232.858 | 336.614 | 0.014 | 0 | none | - |
| 70 | 75 | 5.25 | aborted | failed:track_limit_exceeded | - | - | 139.689 | 227.793 | 241.680 | 1.655 | 24.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.655m exceeded limit=1.500m |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 68.770 | 127.335 | 144.695 | 1.564 | 78.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.564m exceeded limit=1.500m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 65.032 | 89.326 | 91.590 | 1.514 | 38.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.514m exceeded limit=1.500m |
| 80 | 15 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 58.440 | 95.338 | 105.650 | 1.928 | 70.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.928m exceeded limit=1.500m |
| 80 | 20 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 76.962 | 119.369 | 127.226 | 1.616 | 51.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.616m exceeded limit=1.500m |
| 80 | 25 | 2 | aborted | failed:track_limit_exceeded | - | - | 114.404 | 159.106 | 159.823 | 1.649 | 15.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.649m exceeded limit=1.500m |
| 80 | 30 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 96.461 | 167.805 | 207.286 | 1.760 | 10.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.760m exceeded limit=1.500m |
| 80 | 35 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 106.587 | 169.487 | 191.312 | 1.612 | 5.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.612m exceeded limit=1.500m |
| 80 | 40 | 3.20 | aborted | failed:track_limit_exceeded | - | - | 109.602 | 163.282 | 190.525 | 1.686 | 5.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.686m exceeded limit=1.500m |
| 80 | 45 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 124.563 | 203.310 | 285.636 | 1.646 | 18.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.646m exceeded limit=1.500m |
| 80 | 50 | 4 | aborted | failed:track_limit_exceeded | - | - | 118.382 | 160.008 | 176.551 | 1.585 | 11.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.585m exceeded limit=1.500m |
| 80 | 55 | 4.40 | success | nonfinite_convergence | - | - | 52.323 | 86.542 | 101.993 | 304.352 | 54.2 | none | - |
| 80 | 60 | 4.80 | success | nonfinite_convergence | - | - | 153.378 | 236.563 | 424.402 | 0.014 | 0 | none | - |
| 80 | 65 | 5.20 | aborted | failed:track_limit_exceeded | - | - | 137.472 | 233.835 | 302.117 | 1.539 | 4.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.539m exceeded limit=1.500m |
| 80 | 70 | 5.60 | success | nonfinite_convergence | - | - | 144.646 | 222.771 | 288.808 | 0.014 | 0 | none | - |
| 80 | 75 | 6 | success | nonfinite_convergence | - | - | 143.942 | 190.363 | 289.210 | 0.014 | 0 | none | - |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 53.609 | 90.170 | 95.803 | 1.725 | 60.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.725m exceeded limit=1.500m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 60.154 | 116.471 | 122.269 | 1.686 | 21.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.686m exceeded limit=1.500m |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 99.463 | 132.329 | 160.831 | 1.974 | 45.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.974m exceeded limit=1.500m |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 96.517 | 134.981 | 137.783 | 1.670 | 26.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.670m exceeded limit=1.500m |
| 90 | 25 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 122.214 | 195.855 | 253.063 | 1.594 | 3.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.594m exceeded limit=1.500m |
| 90 | 30 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 115.293 | 153.653 | 157.353 | 1.531 | 2.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.531m exceeded limit=1.500m |
| 90 | 35 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 102.634 | 163.188 | 230.971 | 1.630 | 7.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.630m exceeded limit=1.500m |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 145.004 | 230.181 | 242.456 | 1.528 | 8.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.528m exceeded limit=1.500m |
| 90 | 45 | 4.05 | success | nonfinite_convergence | - | - | 67.871 | 114.990 | 132.096 | 177.626 | 27.3 | none | - |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 125.654 | 200.533 | 234.392 | 1.644 | 4.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.644m exceeded limit=1.500m |
| 90 | 55 | 4.95 | aborted | failed:track_limit_exceeded | - | - | 176.502 | 344.450 | 432.936 | 1.526 | 36.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.526m exceeded limit=1.500m |
| 90 | 60 | 5.40 | success | nonfinite_convergence | - | - | 66.005 | 109.727 | 128.404 | 49.918 | 30.2 | none | - |
| 90 | 65 | 5.85 | success | nonfinite_convergence | - | - | 83.646 | 128.150 | 148.566 | 11.187 | 44.0 | none | - |
| 90 | 70 | 6.30 | success | nonfinite_convergence | - | - | 92.730 | 162.603 | 218.786 | 153.067 | 37.7 | none | - |
| 90 | 75 | 6.75 | success | nonfinite_convergence | - | - | 90.524 | 143.450 | 208.929 | 68.998 | 59.6 | none | - |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 42.554 | 84.947 | 99.612 | 1.835 | 59.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.835m exceeded limit=1.500m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 70.916 | 128.756 | 142.378 | 1.972 | 69.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.972m exceeded limit=1.500m |
| 100 | 15 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 98.464 | 161.316 | 206.563 | 1.586 | 23.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.586m exceeded limit=1.500m |
| 100 | 20 | 2 | aborted | failed:track_limit_exceeded | - | - | 67.383 | 133.381 | 243.440 | 1.506 | 35.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.506m exceeded limit=1.500m |
| 100 | 25 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 126.893 | 156.066 | 161.603 | 1.535 | 7.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.535m exceeded limit=1.500m |
| 100 | 30 | 3 | aborted | failed:track_limit_exceeded | - | - | 126.945 | 202.385 | 217.830 | 2.016 | 18.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.016m exceeded limit=1.500m |
| 100 | 35 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 157.218 | 244.025 | 248.884 | 1.745 | 24.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.745m exceeded limit=1.500m |
| 100 | 40 | 4 | success | incomplete_hold | - | 5.200 | 46.051 | 104.594 | 142.696 | 41.302 | 66.0 | none | - |
| 100 | 45 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 173.038 | 300.399 | 384.529 | 1.772 | 10.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.772m exceeded limit=1.500m |
| 100 | 50 | 5 | aborted | failed:track_limit_exceeded | - | - | 157.407 | 258.836 | 456.690 | 1.540 | 3.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.540m exceeded limit=1.500m |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 174.991 | 339.351 | 401.093 | 1.627 | 35.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.627m exceeded limit=1.500m |
| 100 | 60 | 6 | success | nonfinite_convergence | - | - | 77.326 | 122.365 | 135.897 | 157.895 | 24.7 | none | - |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 171.708 | 383.601 | 457.402 | 1.611 | 2.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.611m exceeded limit=1.500m |
| 100 | 70 | 7 | success | nonfinite_convergence | - | - | 79.522 | 115.440 | 153.160 | 27.026 | 33.9 | none | - |
| 100 | 75 | 7.50 | success | nonfinite_convergence | - | - | 143.748 | 230.629 | 257.754 | 0.014 | 0 | none | - |
