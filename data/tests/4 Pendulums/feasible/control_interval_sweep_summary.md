# Control-Interval Sweep Summary for 4 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 2 / 2 / 0
- Sweep mode: `deadline_enforced`
- Recommendation mode: `no_viable_config`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- No viable config found: 148 failed, 2 missed control deadlines.

## Why This Won

- No row remained scoreable after feasibility filtering.

## Landscape Insights

- Best latency headroom row: 30 ms / H=30 with max solve time 33.942 ms.
- Smallest cart displacement among converged rows: 30 ms / H=30 with cart max 0.789 m.
- Feasible coverage is 0 of the explored grid; relaxed-feasible coverage is 0.

## Failure / Exclusion Breakdown

- `failed_run`: 148
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 2
- `feasible`: 0

## Best By Specialty

- Smallest cart displacement: 30 ms / H=30 (0.789 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 30 | 30 ms / H=30 | deadline_missed | - | 2.130 | 21.860 | 0.789 |
| 60 | 60 ms / H=20 | deadline_missed | - | 2.220 | 41.258 | 1.270 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 60 ms / H=20 | deadline_missed | - | 2.220 | 41.258 | 1.270 |
| 30 | 30 ms / H=30 | deadline_missed | - | 2.130 | 21.860 | 0.789 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:early_abort_slow_convergence | - | - | 5.180 | 8.387 | 17.713 | 1.400 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.23s exceeded cutoff=3.22s |
| 10 | 10 | 0.10 | aborted | failed:unexpected_error | - | - | 8.665 | 11.931 | 15.594 | 1.401 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.401m exceeded limit=1.400m |
| 10 | 15 | 0.15 | aborted | failed:unexpected_error | - | - | 11.421 | 18.109 | 48.817 | 1.407 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.407m exceeded limit=1.400m |
| 10 | 20 | 0.20 | aborted | failed:unexpected_error | - | - | 12.878 | 22.864 | 57.693 | 1.437 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.437m exceeded limit=1.400m |
| 10 | 25 | 0.25 | aborted | failed:unexpected_error | - | - | 16.233 | 41.027 | 50.177 | 1.483 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.483m exceeded limit=1.400m |
| 10 | 30 | 0.30 | aborted | failed:unexpected_error | - | - | 13.590 | 21.425 | 40.713 | 1.422 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.422m exceeded limit=1.400m |
| 10 | 35 | 0.35 | aborted | failed:unexpected_error | - | - | 18.623 | 33.237 | 47.007 | 1.431 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.431m exceeded limit=1.400m |
| 10 | 40 | 0.40 | aborted | failed:unexpected_error | - | - | 19.189 | 39.050 | 54.874 | 1.468 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.468m exceeded limit=1.400m |
| 10 | 45 | 0.45 | aborted | failed:unexpected_error | - | - | 26.903 | 67.277 | 112.782 | 1.421 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.421m exceeded limit=1.400m |
| 10 | 50 | 0.50 | aborted | failed:unexpected_error | - | - | 23.065 | 45.465 | 72.347 | 1.447 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.447m exceeded limit=1.400m |
| 10 | 55 | 0.55 | aborted | failed:unexpected_error | - | - | 28.490 | 69.332 | 129.805 | 1.450 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.450m exceeded limit=1.400m |
| 10 | 60 | 0.60 | aborted | failed:unexpected_error | - | - | 27.400 | 50.758 | 126.161 | 1.426 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.426m exceeded limit=1.400m |
| 10 | 65 | 0.65 | aborted | failed:unexpected_error | - | - | 21.970 | 42.328 | 68.297 | 1.443 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.443m exceeded limit=1.400m |
| 10 | 70 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 24.863 | 46.499 | 100.264 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.23s exceeded cutoff=3.22s |
| 10 | 75 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 25.363 | 47.783 | 82.550 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.23s exceeded cutoff=3.22s |
| 20 | 5 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 5.986 | 10.982 | 32.422 | 1.400 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 20 | 10 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 12.463 | 23.639 | 35.261 | 1.344 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 20 | 15 | 0.30 | aborted | failed:unexpected_error | - | - | 19.450 | 29.078 | 37.898 | 1.425 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.425m exceeded limit=1.400m |
| 20 | 20 | 0.40 | aborted | failed:unexpected_error | - | - | 24.124 | 35.905 | 38.478 | 1.487 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.487m exceeded limit=1.400m |
| 20 | 25 | 0.50 | aborted | failed:unexpected_error | - | - | 18.842 | 26.788 | 27.907 | 1.528 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.528m exceeded limit=1.400m |
| 20 | 30 | 0.60 | aborted | failed:unexpected_error | - | - | 17.167 | 25.527 | 27.566 | 1.573 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.573m exceeded limit=1.400m |
| 20 | 35 | 0.70 | aborted | failed:unexpected_error | - | - | 25.553 | 46.894 | 90.200 | 1.489 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.489m exceeded limit=1.400m |
| 20 | 40 | 0.80 | aborted | failed:unexpected_error | - | - | 30.308 | 40.168 | 52.855 | 1.582 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.582m exceeded limit=1.400m |
| 20 | 45 | 0.90 | aborted | failed:unexpected_error | - | - | 27.163 | 61.707 | 81.724 | 1.488 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.488m exceeded limit=1.400m |
| 20 | 50 | 1 | aborted | failed:unexpected_error | - | - | 28.894 | 45.833 | 113.957 | 1.587 | 77.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.587m exceeded limit=1.400m |
| 20 | 55 | 1.10 | aborted | failed:unexpected_error | - | - | 34.838 | 59.101 | 64.765 | 1.582 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.582m exceeded limit=1.400m |
| 20 | 60 | 1.20 | aborted | failed:unexpected_error | - | - | 34.672 | 51.279 | 96.568 | 1.432 | 52.9 | unexpected_error | early_abort_cart_limit: cart_pos=1.432m exceeded limit=1.400m |
| 20 | 65 | 1.30 | aborted | failed:unexpected_error | - | - | 30.407 | 43.113 | 45.793 | 1.582 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.582m exceeded limit=1.400m |
| 20 | 70 | 1.40 | aborted | failed:unexpected_error | - | - | 32.048 | 67.789 | 110.293 | 1.460 | 77.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.460m exceeded limit=1.400m |
| 20 | 75 | 1.50 | aborted | failed:unexpected_error | - | - | 31.939 | 45.992 | 49.041 | 1.506 | 43.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.506m exceeded limit=1.400m |
| 30 | 5 | 0.15 | aborted | failed:unexpected_error | - | - | 6.715 | 18.925 | 32.614 | 1.400 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.400m exceeded limit=1.400m |
| 30 | 10 | 0.30 | aborted | failed:unexpected_error | - | - | 12.311 | 17.799 | 46.801 | 1.437 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.437m exceeded limit=1.400m |
| 30 | 15 | 0.45 | aborted | failed:unexpected_error | - | - | 23.117 | 36.045 | 36.238 | 1.433 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.433m exceeded limit=1.400m |
| 30 | 20 | 0.60 | aborted | failed:unexpected_error | - | - | 21.569 | 38.839 | 40.925 | 1.612 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.612m exceeded limit=1.400m |
| 30 | 25 | 0.75 | aborted | failed:unexpected_error | - | - | 19.499 | 32.674 | 40.206 | 1.412 | 75.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.412m exceeded limit=1.400m |
| 30 | 30 | 0.90 | success | deadline_missed | - | 2.130 | 6.387 | 21.860 | 33.942 | 0.789 | 80.0 | none | - |
| 30 | 35 | 1.05 | aborted | failed:unexpected_error | - | - | 37.478 | 48.005 | 52.988 | 1.681 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.681m exceeded limit=1.400m |
| 30 | 40 | 1.20 | aborted | failed:unexpected_error | - | - | 35.981 | 48.464 | 66.139 | 1.463 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.463m exceeded limit=1.400m |
| 30 | 45 | 1.35 | aborted | failed:unexpected_error | - | - | 39.978 | 69.211 | 184.210 | 1.606 | 43.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.606m exceeded limit=1.400m |
| 30 | 50 | 1.50 | aborted | failed:unexpected_error | - | - | 32.932 | 44.394 | 66.886 | 1.421 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.421m exceeded limit=1.400m |
| 30 | 55 | 1.65 | aborted | failed:unexpected_error | - | - | 39.314 | 54.111 | 65.299 | 1.453 | 50.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.453m exceeded limit=1.400m |
| 30 | 60 | 1.80 | aborted | failed:unexpected_error | - | - | 40.245 | 56.634 | 115.844 | 1.450 | 6.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.450m exceeded limit=1.400m |
| 30 | 65 | 1.95 | aborted | failed:unexpected_error | - | - | 36.920 | 50.044 | 58.008 | 1.522 | 45.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.522m exceeded limit=1.400m |
| 30 | 70 | 2.10 | aborted | failed:unexpected_error | - | - | 51.550 | 79.768 | 117.059 | 1.457 | 24.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.457m exceeded limit=1.400m |
| 30 | 75 | 2.25 | aborted | failed:unexpected_error | - | - | 46.452 | 81.579 | 90.960 | 1.527 | 24.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.527m exceeded limit=1.400m |
| 40 | 5 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 11.275 | 25.247 | 44.607 | 1.396 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 40 | 10 | 0.40 | aborted | failed:unexpected_error | - | - | 28.504 | 49.716 | 68.500 | 1.555 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.555m exceeded limit=1.400m |
| 40 | 15 | 0.60 | aborted | failed:unexpected_error | - | - | 24.182 | 38.363 | 46.859 | 1.919 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.919m exceeded limit=1.400m |
| 40 | 20 | 0.80 | aborted | failed:unexpected_error | - | - | 33.684 | 51.182 | 73.415 | 1.586 | 77.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.586m exceeded limit=1.400m |
| 40 | 25 | 1 | aborted | failed:unexpected_error | - | - | 40.880 | 68.053 | 77.306 | 1.671 | 59.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.671m exceeded limit=1.400m |
| 40 | 30 | 1.20 | aborted | failed:unexpected_error | - | - | 29.769 | 60.620 | 76.452 | 1.542 | 69.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.542m exceeded limit=1.400m |
| 40 | 35 | 1.40 | aborted | failed:unexpected_error | - | - | 49.612 | 68.075 | 80.469 | 1.411 | 56.1 | unexpected_error | early_abort_cart_limit: cart_pos=1.411m exceeded limit=1.400m |
| 40 | 40 | 1.60 | aborted | failed:unexpected_error | - | - | 49.856 | 71.017 | 71.700 | 1.515 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.515m exceeded limit=1.400m |
| 40 | 45 | 1.80 | aborted | failed:unexpected_error | - | - | 59.322 | 89.512 | 101.874 | 1.697 | 45.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.697m exceeded limit=1.400m |
| 40 | 50 | 2 | aborted | failed:unexpected_error | - | - | 58.254 | 79.357 | 81.462 | 1.415 | 29.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.415m exceeded limit=1.400m |
| 40 | 55 | 2.20 | aborted | failed:unexpected_error | - | - | 64.528 | 101.617 | 140.216 | 1.585 | 54.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.585m exceeded limit=1.400m |
| 40 | 60 | 2.40 | aborted | failed:unexpected_error | - | - | 68.811 | 113.864 | 245.874 | 1.638 | 29.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.638m exceeded limit=1.400m |
| 40 | 65 | 2.60 | aborted | failed:unexpected_error | - | - | 64.716 | 94.666 | 180.373 | 1.452 | 35.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.452m exceeded limit=1.400m |
| 40 | 70 | 2.80 | aborted | failed:unexpected_error | - | - | 72.174 | 104.317 | 160.155 | 1.517 | 32.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.517m exceeded limit=1.400m |
| 40 | 75 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 65.526 | 87.314 | 132.051 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 50 | 5 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 13.002 | 27.948 | 32.081 | 1.380 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.22s |
| 50 | 10 | 0.50 | aborted | failed:unexpected_error | - | - | 27.424 | 51.335 | 53.112 | 1.477 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.477m exceeded limit=1.400m |
| 50 | 15 | 0.75 | aborted | failed:unexpected_error | - | - | 22.312 | 60.800 | 62.424 | 1.491 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.491m exceeded limit=1.400m |
| 50 | 20 | 1 | aborted | failed:unexpected_error | - | - | 41.524 | 71.604 | 86.296 | 1.566 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.566m exceeded limit=1.400m |
| 50 | 25 | 1.25 | aborted | failed:unexpected_error | - | - | 53.429 | 93.728 | 118.910 | 1.540 | 30.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.540m exceeded limit=1.400m |
| 50 | 30 | 1.50 | aborted | failed:unexpected_error | - | - | 57.198 | 72.254 | 79.780 | 1.430 | 35.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.430m exceeded limit=1.400m |
| 50 | 35 | 1.75 | aborted | failed:unexpected_error | - | - | 55.129 | 75.167 | 85.416 | 1.442 | 41.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.442m exceeded limit=1.400m |
| 50 | 40 | 2 | aborted | failed:unexpected_error | - | - | 62.613 | 84.382 | 88.715 | 1.475 | 55.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.475m exceeded limit=1.400m |
| 50 | 45 | 2.25 | aborted | failed:unexpected_error | - | - | 58.157 | 78.198 | 85.552 | 1.481 | 42.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.481m exceeded limit=1.400m |
| 50 | 50 | 2.50 | aborted | failed:unexpected_error | - | - | 69.800 | 96.468 | 106.462 | 1.447 | 9.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.447m exceeded limit=1.400m |
| 50 | 55 | 2.75 | aborted | failed:unexpected_error | - | - | 69.525 | 101.664 | 117.510 | 1.513 | 25.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.513m exceeded limit=1.400m |
| 50 | 60 | 3 | aborted | failed:unexpected_error | - | - | 66.978 | 88.714 | 109.698 | 1.454 | 13.9 | unexpected_error | early_abort_cart_limit: cart_pos=1.454m exceeded limit=1.400m |
| 50 | 65 | 3.25 | aborted | failed:unexpected_error | - | - | 71.287 | 95.244 | 124.622 | 1.609 | 34.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.609m exceeded limit=1.400m |
| 50 | 70 | 3.50 | aborted | failed:unexpected_error | - | - | 82.017 | 161.241 | 224.092 | 1.492 | 40.9 | unexpected_error | early_abort_cart_limit: cart_pos=1.492m exceeded limit=1.400m |
| 50 | 75 | 3.75 | aborted | failed:early_abort_slow_convergence | - | - | 99.721 | 174.284 | 347.115 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.22s |
| 60 | 5 | 0.30 | aborted | failed:unexpected_error | - | - | 13.695 | 32.940 | 44.270 | 1.556 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.556m exceeded limit=1.400m |
| 60 | 10 | 0.60 | aborted | failed:unexpected_error | - | - | 19.770 | 30.139 | 40.564 | 1.400 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.400m exceeded limit=1.400m |
| 60 | 15 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 31.077 | 51.139 | 136.308 | 1.217 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 60 | 20 | 1.20 | success | deadline_missed | - | 2.220 | 12.847 | 41.258 | 61.004 | 1.270 | 55.4 | none | - |
| 60 | 25 | 1.50 | aborted | failed:unexpected_error | - | - | 34.728 | 64.242 | 83.164 | 1.445 | 43.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.445m exceeded limit=1.400m |
| 60 | 30 | 1.80 | aborted | failed:unexpected_error | - | - | 71.727 | 98.881 | 204.888 | 1.706 | 28.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.706m exceeded limit=1.400m |
| 60 | 35 | 2.10 | aborted | failed:unexpected_error | - | - | 69.833 | 101.328 | 110.037 | 1.667 | 47.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.667m exceeded limit=1.400m |
| 60 | 40 | 2.40 | aborted | failed:unexpected_error | - | - | 66.270 | 92.145 | 122.179 | 1.434 | 19.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.434m exceeded limit=1.400m |
| 60 | 45 | 2.70 | aborted | failed:unexpected_error | - | - | 65.008 | 82.180 | 104.654 | 1.664 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.664m exceeded limit=1.400m |
| 60 | 50 | 3 | aborted | failed:unexpected_error | - | - | 68.366 | 80.352 | 86.108 | 1.485 | 18.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.485m exceeded limit=1.400m |
| 60 | 55 | 3.30 | aborted | failed:unexpected_error | - | - | 77.112 | 97.866 | 103.588 | 1.410 | 27.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.410m exceeded limit=1.400m |
| 60 | 60 | 3.60 | aborted | failed:unexpected_error | - | - | 80.595 | 115.708 | 132.271 | 1.446 | 4.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.446m exceeded limit=1.400m |
| 60 | 65 | 3.90 | aborted | failed:unexpected_error | - | - | 112.425 | 234.249 | 319.926 | 1.688 | 25.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.688m exceeded limit=1.400m |
| 60 | 70 | 4.20 | aborted | failed:unexpected_error | - | - | 91.678 | 180.078 | 230.309 | 1.474 | 7.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.474m exceeded limit=1.400m |
| 60 | 75 | 4.50 | aborted | failed:unexpected_error | - | - | 79.001 | 110.722 | 152.738 | 1.636 | 43.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.636m exceeded limit=1.400m |
| 70 | 5 | 0.35 | aborted | failed:unexpected_error | - | - | 27.062 | 62.205 | 93.227 | 1.622 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.622m exceeded limit=1.400m |
| 70 | 10 | 0.70 | aborted | failed:unexpected_error | - | - | 39.211 | 72.594 | 93.466 | 1.451 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.451m exceeded limit=1.400m |
| 70 | 15 | 1.05 | aborted | failed:unexpected_error | - | - | 48.691 | 100.172 | 124.359 | 1.535 | 47.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.535m exceeded limit=1.400m |
| 70 | 20 | 1.40 | aborted | failed:unexpected_error | - | - | 57.189 | 110.898 | 174.590 | 1.460 | 36.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.460m exceeded limit=1.400m |
| 70 | 25 | 1.75 | aborted | failed:unexpected_error | - | - | 73.337 | 97.719 | 100.449 | 1.431 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.431m exceeded limit=1.400m |
| 70 | 30 | 2.10 | aborted | failed:unexpected_error | - | - | 57.441 | 95.648 | 113.424 | 1.477 | 57.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.477m exceeded limit=1.400m |
| 70 | 35 | 2.45 | aborted | failed:unexpected_error | - | - | 89.049 | 127.988 | 138.645 | 1.757 | 63.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.757m exceeded limit=1.400m |
| 70 | 40 | 2.80 | aborted | failed:unexpected_error | - | - | 81.224 | 101.344 | 106.329 | 1.665 | 50.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.665m exceeded limit=1.400m |
| 70 | 45 | 3.15 | aborted | failed:unexpected_error | - | - | 88.323 | 115.335 | 116.169 | 1.411 | 10.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.411m exceeded limit=1.400m |
| 70 | 50 | 3.50 | aborted | failed:unexpected_error | - | - | 85.411 | 108.451 | 113.721 | 1.829 | 36.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.829m exceeded limit=1.400m |
| 70 | 55 | 3.85 | aborted | failed:early_abort_slow_convergence | - | - | 103.211 | 144.637 | 291.287 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.22s |
| 70 | 60 | 4.20 | aborted | failed:early_abort_slow_convergence | - | - | 105.532 | 161.486 | 200.213 | 0.616 | 1.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.22s |
| 70 | 65 | 4.55 | aborted | failed:unexpected_error | - | - | 96.759 | 132.694 | 133.346 | 1.724 | 25.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.724m exceeded limit=1.400m |
| 70 | 70 | 4.90 | aborted | failed:early_abort_slow_convergence | - | - | 215.508 | 386.437 | 409.157 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.22s |
| 70 | 75 | 5.25 | aborted | failed:unexpected_error | - | - | 159.489 | 337.025 | 402.280 | 1.464 | 13.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.464m exceeded limit=1.400m |
| 80 | 5 | 0.40 | aborted | failed:unexpected_error | - | - | 22.613 | 48.997 | 51.966 | 1.608 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.608m exceeded limit=1.400m |
| 80 | 10 | 0.80 | aborted | failed:unexpected_error | - | - | 21.489 | 31.466 | 32.955 | 1.438 | 79.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.438m exceeded limit=1.400m |
| 80 | 15 | 1.20 | aborted | failed:unexpected_error | - | - | 57.150 | 85.781 | 86.939 | 1.555 | 56.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.555m exceeded limit=1.400m |
| 80 | 20 | 1.60 | aborted | failed:early_abort_slow_convergence | - | - | 45.206 | 100.213 | 130.313 | 1.168 | 15.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.22s |
| 80 | 25 | 2 | aborted | failed:unexpected_error | - | - | 90.137 | 161.157 | 209.893 | 1.575 | 41.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.575m exceeded limit=1.400m |
| 80 | 30 | 2.40 | aborted | failed:unexpected_error | - | - | 113.357 | 190.737 | 223.576 | 1.637 | 39.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.637m exceeded limit=1.400m |
| 80 | 35 | 2.80 | aborted | failed:unexpected_error | - | - | 105.496 | 139.769 | 153.718 | 1.597 | 37.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.597m exceeded limit=1.400m |
| 80 | 40 | 3.20 | aborted | failed:unexpected_error | - | - | 104.705 | 151.169 | 175.599 | 1.417 | 22.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.417m exceeded limit=1.400m |
| 80 | 45 | 3.60 | aborted | failed:unexpected_error | - | - | 101.568 | 123.832 | 166.992 | 1.461 | 21.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.461m exceeded limit=1.400m |
| 80 | 50 | 4 | aborted | failed:unexpected_error | - | - | 90.174 | 120.280 | 138.199 | 1.616 | 27.1 | unexpected_error | early_abort_cart_limit: cart_pos=1.616m exceeded limit=1.400m |
| 80 | 55 | 4.40 | aborted | failed:early_abort_slow_convergence | - | - | 167.359 | 316.405 | 433.417 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.22s |
| 80 | 60 | 4.80 | aborted | failed:early_abort_slow_convergence | - | - | 186.039 | 360.858 | 406.575 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.22s |
| 80 | 65 | 5.20 | aborted | failed:early_abort_slow_convergence | - | - | 257.027 | 524.762 | 611.118 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.22s |
| 80 | 70 | 5.60 | aborted | failed:unexpected_error | - | - | 143.179 | 309.385 | 351.212 | 1.593 | 6.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.593m exceeded limit=1.400m |
| 80 | 75 | 6 | aborted | failed:early_abort_slow_convergence | - | - | 125.912 | 201.565 | 379.035 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.22s |
| 90 | 5 | 0.45 | aborted | failed:unexpected_error | - | - | 33.566 | 52.958 | 54.708 | 1.435 | 68.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.435m exceeded limit=1.400m |
| 90 | 10 | 0.90 | aborted | failed:unexpected_error | - | - | 48.815 | 96.025 | 101.515 | 1.427 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.427m exceeded limit=1.400m |
| 90 | 15 | 1.35 | aborted | failed:unexpected_error | - | - | 46.850 | 85.730 | 109.179 | 1.474 | 38.1 | unexpected_error | early_abort_cart_limit: cart_pos=1.474m exceeded limit=1.400m |
| 90 | 20 | 1.80 | aborted | failed:unexpected_error | - | - | 92.335 | 110.756 | 114.361 | 1.602 | 27.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.602m exceeded limit=1.400m |
| 90 | 25 | 2.25 | aborted | failed:unexpected_error | - | - | 67.374 | 114.575 | 118.798 | 1.425 | 35.1 | unexpected_error | early_abort_cart_limit: cart_pos=1.425m exceeded limit=1.400m |
| 90 | 30 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 111.913 | 155.097 | 200.602 | 1.137 | 3.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 90 | 35 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 121.112 | 180.990 | 208.030 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 90 | 40 | 3.60 | aborted | failed:unexpected_error | - | - | 119.755 | 174.273 | 181.605 | 1.457 | 37.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.457m exceeded limit=1.400m |
| 90 | 45 | 4.05 | aborted | failed:unexpected_error | - | - | 119.858 | 169.124 | 189.023 | 1.608 | 27.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.608m exceeded limit=1.400m |
| 90 | 50 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 129.905 | 181.327 | 252.310 | 1.322 | 3.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 90 | 55 | 4.95 | aborted | failed:unexpected_error | - | - | 139.169 | 204.867 | 209.470 | 1.424 | 23.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.424m exceeded limit=1.400m |
| 90 | 60 | 5.40 | aborted | failed:unexpected_error | - | - | 168.114 | 318.546 | 390.475 | 1.665 | 20.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.665m exceeded limit=1.400m |
| 90 | 65 | 5.85 | aborted | failed:early_abort_slow_convergence | - | - | 217.648 | 446.566 | 536.179 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 90 | 70 | 6.30 | aborted | failed:unexpected_error | - | - | 90.384 | 117.012 | 119.580 | 1.558 | 15.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.558m exceeded limit=1.400m |
| 90 | 75 | 6.75 | aborted | failed:early_abort_slow_convergence | - | - | 267.161 | 458.685 | 576.502 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 100 | 5 | 0.50 | aborted | failed:unexpected_error | - | - | 18.265 | 32.349 | 33.449 | 1.471 | 45.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.471m exceeded limit=1.400m |
| 100 | 10 | 1 | aborted | failed:unexpected_error | - | - | 48.735 | 85.235 | 109.747 | 1.654 | 70.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.654m exceeded limit=1.400m |
| 100 | 15 | 1.50 | aborted | failed:unexpected_error | - | - | 56.940 | 71.881 | 116.562 | 1.718 | 29.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.718m exceeded limit=1.400m |
| 100 | 20 | 2 | aborted | failed:unexpected_error | - | - | 78.879 | 113.068 | 118.180 | 1.443 | 35.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.443m exceeded limit=1.400m |
| 100 | 25 | 2.50 | aborted | failed:unexpected_error | - | - | 133.138 | 186.323 | 194.643 | 1.619 | 4.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.619m exceeded limit=1.400m |
| 100 | 30 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 86.022 | 132.037 | 151.917 | 1.400 | 34.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.22s |
| 100 | 35 | 3.50 | aborted | failed:unexpected_error | - | - | 101.514 | 176.506 | 209.830 | 1.420 | 1.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.420m exceeded limit=1.400m |
| 100 | 40 | 4 | aborted | failed:unexpected_error | - | - | 130.787 | 199.305 | 230.575 | 1.411 | 10.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.411m exceeded limit=1.400m |
| 100 | 45 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 154.574 | 216.379 | 268.555 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.22s |
| 100 | 50 | 5 | aborted | failed:unexpected_error | - | - | 127.603 | 205.855 | 248.620 | 1.539 | 4.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.539m exceeded limit=1.400m |
| 100 | 55 | 5.50 | aborted | failed:unexpected_error | - | - | 153.045 | 201.115 | 224.956 | 1.598 | 15.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.598m exceeded limit=1.400m |
| 100 | 60 | 6 | aborted | failed:unexpected_error | - | - | 151.669 | 232.561 | 285.255 | 1.498 | 7.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.498m exceeded limit=1.400m |
| 100 | 65 | 6.50 | aborted | failed:early_abort_slow_convergence | - | - | 235.587 | 386.976 | 486.166 | 0.242 | 14.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.22s |
| 100 | 70 | 7 | aborted | failed:early_abort_slow_convergence | - | - | 149.841 | 190.605 | 242.944 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.22s |
| 100 | 75 | 7.50 | aborted | failed:unexpected_error | - | - | 148.948 | 170.523 | 172.362 | 1.621 | 15.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.621m exceeded limit=1.400m |
