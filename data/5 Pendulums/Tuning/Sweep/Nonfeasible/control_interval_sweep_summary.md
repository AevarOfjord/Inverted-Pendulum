# Control-Interval Sweep Summary for 5 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 24 / 19 / 17
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 60 ms / H=25
- Feasibility context: feasible
- Control interval: 60 ms, Horizon: 25 (1.50 s)
- Score: 0.081
- Convergence time: 2.400 s
- Avg / P95 / Max solve: 33.683 / 82.153 / 134.459 ms
- Cart max displacement: 1.225 m
- Max force: 49.3 N

## Why This Won

- Ranked from 17 scoreable candidates after `strict` filtering.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 60 ms / H=25 with max solve time 134.459 ms.
- Smallest cart displacement among converged rows: 50 ms / H=50 with cart max 0.821 m.
- Feasible coverage is 0.113 of the explored grid; relaxed-feasible coverage is 0.113.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 60 ms / H=25 | feasible | 0.081 | 2.400 | 33.683 | 82.153 | 134.459 | 1.225 | 49.3 |
| 2 | 80 ms / H=20 | feasible | 0.106 | 2.560 | 42.304 | 93.272 | 143.058 | 1.321 | 46.0 |
| 3 | 100 ms / H=15 | feasible | 0.131 | 2.600 | 41.655 | 90.156 | 150.812 | 1.392 | 36.3 |
| 4 | 20 ms / H=60 | feasible | 0.281 | 2.160 | 35.125 | 103.484 | 256.807 | 1.017 | 80.0 |
| 5 | 50 ms / H=35 | feasible | 0.312 | 2.650 | 53.286 | 115.233 | 170.264 | 1.446 | 55.7 |
| 6 | 60 ms / H=30 | feasible | 0.359 | 2.760 | 49.022 | 103.906 | 173.605 | 1.378 | 48.0 |
| 7 | 30 ms / H=60 | feasible | 0.381 | 2.610 | 56.328 | 130.283 | 182.578 | 1.210 | 72.7 |
| 8 | 70 ms / H=25 | feasible | 0.406 | 2.800 | 56.316 | 119.194 | 173.143 | 1.459 | 44.9 |

## Failure / Exclusion Breakdown

- `failed_run`: 126
- `nonfinite_convergence`: 5
- `incomplete_hold`: 2
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 17

## Best By Specialty

- Fastest convergence: 20 ms / H=60 (2.160 s)
- Lowest P95 solve time: 60 ms / H=25 (82.153 ms)
- Smallest cart displacement: 50 ms / H=50 (0.821 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=60 | feasible | 0.281 | 2.160 | 103.484 | 1.017 |
| 30 | 30 ms / H=60 | feasible | 0.381 | 2.610 | 130.283 | 1.210 |
| 50 | 50 ms / H=35 | feasible | 0.312 | 2.650 | 115.233 | 1.446 |
| 60 | 60 ms / H=25 | feasible | 0.081 | 2.400 | 82.153 | 1.225 |
| 70 | 70 ms / H=25 | feasible | 0.406 | 2.800 | 119.194 | 1.459 |
| 80 | 80 ms / H=20 | feasible | 0.106 | 2.560 | 93.272 | 1.321 |
| 90 | 90 ms / H=20 | feasible | 0.594 | 2.970 | 236.287 | 1.308 |
| 100 | 100 ms / H=15 | feasible | 0.131 | 2.600 | 90.156 | 1.392 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 15 | 100 ms / H=15 | feasible | 0.131 | 2.600 | 90.156 | 1.392 |
| 20 | 80 ms / H=20 | feasible | 0.106 | 2.560 | 93.272 | 1.321 |
| 25 | 60 ms / H=25 | feasible | 0.081 | 2.400 | 82.153 | 1.225 |
| 30 | 60 ms / H=30 | feasible | 0.359 | 2.760 | 103.906 | 1.378 |
| 35 | 50 ms / H=35 | feasible | 0.312 | 2.650 | 115.233 | 1.446 |
| 40 | 50 ms / H=40 | feasible | 0.544 | 2.900 | 159.950 | 1.111 |
| 45 | 30 ms / H=45 | failed:track_limit_exceeded | - | 2.490 | 167.743 | 1.516 |
| 50 | 50 ms / H=50 | feasible | 1 | 3.400 | 653.653 | 0.821 |
| 55 | 20 ms / H=55 | nonfinite_convergence | - | - | 73.863 | 0.017 |
| 60 | 20 ms / H=60 | feasible | 0.281 | 2.160 | 103.484 | 1.017 |
| 65 | 30 ms / H=65 | feasible | 0.528 | 2.760 | 149.029 | 1.116 |
| 70 | 20 ms / H=70 | failed:track_limit_exceeded | - | 2.540 | 242.190 | 1.562 |
| 75 | 20 ms / H=75 | incomplete_hold | - | 2.400 | 275.899 | 1.336 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:slow_convergence | - | - | 13.811 | 29.256 | 77.472 | 0.290 | 61.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.17s exceeded cutoff=3.16s |
| 10 | 10 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 27.736 | 58.576 | 108.133 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 15 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 41.664 | 82.268 | 112.296 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 60.638 | 118.145 | 133.889 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 93.235 | 178.714 | 191.895 | 1.518 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.518m exceeded limit=1.500m |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 99.992 | 167.965 | 282.241 | 1.517 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.517m exceeded limit=1.500m |
| 10 | 35 | 0.35 | aborted | failed:slow_convergence | - | - | 115.584 | 212.005 | 301.950 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.17s exceeded cutoff=3.16s |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 148.288 | 257.578 | 323.151 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 45 | 0.45 | aborted | failed:slow_convergence | - | - | 155.308 | 333.116 | 401.504 | 1.495 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.17s exceeded cutoff=3.16s |
| 10 | 50 | 0.50 | aborted | failed:slow_convergence | - | - | 185.747 | 367.663 | 478.379 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.17s exceeded cutoff=3.16s |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 72.645 | 315.412 | 495.698 | 1.546 | 40.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.546m exceeded limit=1.500m |
| 10 | 60 | 0.60 | aborted | failed:slow_convergence | - | - | 34.244 | 79.268 | 356.595 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.17s exceeded cutoff=3.16s |
| 10 | 65 | 0.65 | aborted | failed:track_limit_exceeded | - | - | 35.532 | 78.977 | 448.639 | 1.508 | 0.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.508m exceeded limit=1.500m |
| 10 | 70 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 315.666 | 576.607 | 680.708 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 75 | 0.75 | aborted | failed:slow_convergence | - | - | 38.059 | 86.105 | 289.213 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.66s exceeded cutoff=3.65s |
| 20 | 5 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 14.633 | 35.759 | 90.690 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 34.283 | 80.833 | 89.673 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 20 | 15 | 0.30 | aborted | failed:slow_convergence | - | - | 53.081 | 106.097 | 173.804 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.16s |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 80.557 | 164.740 | 246.594 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 20 | 25 | 0.50 | aborted | failed:slow_convergence | - | - | 13.235 | 33.029 | 92.258 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.66s exceeded cutoff=3.65s |
| 20 | 30 | 0.60 | aborted | failed:slow_convergence | - | - | 15.701 | 32.611 | 84.054 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.16s |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 24.616 | 52.688 | 188.905 | 1.521 | 7.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.521m exceeded limit=1.500m |
| 20 | 40 | 0.80 | aborted | failed:slow_convergence | - | - | 21.723 | 46.735 | 147.102 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.16s |
| 20 | 45 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 226.956 | 348.967 | 446.413 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 50 | 1 | aborted | failed:slow_convergence | - | - | 138.676 | 202.195 | 404.121 | 1.480 | 61.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.16s |
| 20 | 55 | 1.10 | success | nonfinite_convergence | - | - | 22.586 | 73.863 | 324.582 | 0.017 | 0 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.281 | 2.160 | 35.125 | 103.484 | 256.807 | 1.017 | 80.0 | none | - |
| 20 | 65 | 1.30 | success | nonfinite_convergence | - | - | 48.478 | 101.409 | 398.492 | 0.017 | 0 | none | - |
| 20 | 70 | 1.40 | aborted | failed:track_limit_exceeded | - | 2.540 | 101.283 | 242.190 | 577.498 | 1.562 | 78.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.562m exceeded limit=1.500m |
| 20 | 75 | 1.50 | success | incomplete_hold | - | 2.400 | 144.313 | 275.899 | 541.363 | 1.336 | 80.0 | none | - |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 13.742 | 30.367 | 36.294 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 35.165 | 90.834 | 107.491 | 1.501 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.501m exceeded limit=1.500m |
| 30 | 15 | 0.45 | aborted | failed:slow_convergence | - | - | 9.384 | 23.324 | 119.204 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.16s |
| 30 | 20 | 0.60 | aborted | failed:slow_convergence | - | - | 12.510 | 30.844 | 99.903 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.16s |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 17.525 | 56.465 | 144.513 | 1.505 | 4.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.505m exceeded limit=1.500m |
| 30 | 30 | 0.90 | aborted | failed:slow_convergence | - | - | 15.961 | 31.580 | 116.607 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.66s exceeded cutoff=3.65s |
| 30 | 35 | 1.05 | success | nonfinite_convergence | - | - | 20.149 | 74.190 | 307.903 | 0.017 | 0 | none | - |
| 30 | 40 | 1.20 | aborted | failed:slow_convergence | - | - | 23.204 | 56.096 | 125.184 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.16s |
| 30 | 45 | 1.35 | aborted | failed:track_limit_exceeded | - | 2.490 | 59.889 | 167.743 | 272.015 | 1.516 | 78.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.516m exceeded limit=1.500m |
| 30 | 50 | 1.50 | aborted | failed:slow_convergence | - | - | 28.190 | 70.616 | 142.313 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.16s |
| 30 | 55 | 1.65 | aborted | failed:slow_convergence | - | - | 29.297 | 50.844 | 361.836 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.16s |
| 30 | 60 | 1.80 | success | feasible | 0.381 | 2.610 | 56.328 | 130.283 | 182.578 | 1.210 | 72.7 | none | - |
| 30 | 65 | 1.95 | success | feasible | 0.528 | 2.760 | 60.614 | 149.029 | 292.619 | 1.116 | 71.5 | none | - |
| 30 | 70 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 78.999 | 259.754 | 378.145 | 1.505 | 59.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.505m exceeded limit=1.500m |
| 30 | 75 | 2.25 | success | nonfinite_convergence | - | - | 60.226 | 108.854 | 567.697 | 0.017 | 0 | none | - |
| 40 | 5 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 69.805 | 152.394 | 188.926 | 1.505 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.505m exceeded limit=1.500m |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 42.112 | 120.701 | 140.269 | 1.686 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.686m exceeded limit=1.500m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 139.538 | 245.291 | 304.003 | 1.668 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.668m exceeded limit=1.500m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 133.083 | 268.408 | 291.665 | 1.508 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.508m exceeded limit=1.500m |
| 40 | 25 | 1 | aborted | failed:track_limit_exceeded | - | - | 61.639 | 219.692 | 253.523 | 1.686 | 42.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.686m exceeded limit=1.500m |
| 40 | 30 | 1.20 | aborted | failed:slow_convergence | - | - | 124.159 | 236.094 | 297.800 | 0.712 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
| 40 | 35 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 60.312 | 180.648 | 343.303 | 1.571 | 18.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.571m exceeded limit=1.500m |
| 40 | 40 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 89.043 | 331.614 | 397.243 | 1.612 | 15.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.612m exceeded limit=1.500m |
| 40 | 45 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 70.086 | 338.904 | 375.694 | 1.525 | 21.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.525m exceeded limit=1.500m |
| 40 | 50 | 2 | aborted | failed:track_limit_exceeded | - | - | 80.612 | 287.137 | 355.945 | 1.586 | 53.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.586m exceeded limit=1.500m |
| 40 | 55 | 2.20 | aborted | failed:track_limit_exceeded | - | - | 155.698 | 480.887 | 578.418 | 1.529 | 69.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.529m exceeded limit=1.500m |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 62.469 | 117.040 | 390.372 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
| 40 | 65 | 2.60 | aborted | failed:track_limit_exceeded | - | - | 133.482 | 450.739 | 668.591 | 1.531 | 42.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.531m exceeded limit=1.500m |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 436.614 | 746.509 | 1111.579 | 1.372 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
| 40 | 75 | 3 | aborted | failed:track_limit_exceeded | - | - | 139.695 | 487.950 | 521.912 | 1.547 | 21.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.547m exceeded limit=1.500m |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 29.840 | 73.895 | 110.742 | 1.564 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.564m exceeded limit=1.500m |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 40.239 | 171.415 | 190.103 | 1.646 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.646m exceeded limit=1.500m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 110.721 | 280.282 | 291.065 | 1.776 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.776m exceeded limit=1.500m |
| 50 | 20 | 1 | aborted | failed:track_limit_exceeded | - | - | 104.026 | 246.907 | 281.958 | 1.536 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.536m exceeded limit=1.500m |
| 50 | 25 | 1.25 | aborted | failed:slow_convergence | - | - | 134.755 | 202.190 | 226.480 | 0.842 | 58.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
| 50 | 30 | 1.50 | aborted | failed:track_limit_exceeded | - | 2.400 | 77.518 | 194.482 | 235.767 | 1.645 | 57.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.645m exceeded limit=1.500m |
| 50 | 35 | 1.75 | success | feasible | 0.312 | 2.650 | 53.286 | 115.233 | 170.264 | 1.446 | 55.7 | none | - |
| 50 | 40 | 2 | success | feasible | 0.544 | 2.900 | 71.026 | 159.950 | 321.540 | 1.111 | 55.8 | none | - |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 389.215 | 840.884 | 917.846 | 0.681 | 54.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
| 50 | 50 | 2.50 | success | feasible | 1 | 3.400 | 231.672 | 653.653 | 872.883 | 0.821 | 54.3 | none | - |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 522.288 | 891.347 | 1033.628 | 0.853 | 55.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 590.221 | 1035.617 | 1099.701 | 0.760 | 55.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 590.047 | 1129.442 | 1315.087 | 0.737 | 55.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 1580.937 | 2882.469 | 3064.498 | 1.013 | 13.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 1900.222 | 3357.123 | 3878.850 | 0.706 | 12.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 38.779 | 84.356 | 103.472 | 1.526 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.526m exceeded limit=1.500m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 47.058 | 179.453 | 196.248 | 1.597 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.597m exceeded limit=1.500m |
| 60 | 15 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 78.472 | 168.679 | 186.799 | 2.007 | 77.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.007m exceeded limit=1.500m |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | 2.160 | 52.192 | 134.585 | 195.247 | 1.510 | 52.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.510m exceeded limit=1.500m |
| 60 | 25 | 1.50 | success | feasible | 0.081 | 2.400 | 33.683 | 82.153 | 134.459 | 1.225 | 49.3 | none | - |
| 60 | 30 | 1.80 | success | feasible | 0.359 | 2.760 | 49.022 | 103.906 | 173.605 | 1.378 | 48.0 | none | - |
| 60 | 35 | 2.10 | success | feasible | 0.809 | 3 | 129.489 | 299.106 | 629.042 | 0.966 | 46.8 | none | - |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 365.450 | 672.503 | 954.588 | 0.683 | 46.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.16s |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 498.834 | 1069.121 | 1690.544 | 0.818 | 47.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.16s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 520.035 | 874.257 | 1590.144 | 0.759 | 47.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.16s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 936.698 | 2200.508 | 2544.249 | 0.741 | 34.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.16s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 1278.191 | 2526.445 | 2663.627 | 0.737 | 34.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.16s |
| 60 | 65 | 3.90 | aborted | failed:slow_convergence | - | - | 1355.207 | 2963.139 | 3074.959 | 0.163 | 3.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.16s |
| 60 | 70 | 4.20 | aborted | failed:slow_convergence | - | - | 1403.248 | 3034.123 | 3396.814 | 0.169 | 2.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.16s |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 1244.340 | 3315.580 | 3936.912 | 0.247 | 3.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.16s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 40.653 | 82.413 | 100.616 | 1.527 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.527m exceeded limit=1.500m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 79.060 | 209.293 | 246.722 | 1.787 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.787m exceeded limit=1.500m |
| 70 | 15 | 1.05 | aborted | failed:slow_convergence | - | - | 96.506 | 180.213 | 218.061 | 1.500 | 68.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.22s exceeded cutoff=3.16s |
| 70 | 20 | 1.40 | success | incomplete_hold | - | 2.310 | 66.263 | 160.975 | 221.265 | 1.184 | 40.2 | none | - |
| 70 | 25 | 1.75 | success | feasible | 0.406 | 2.800 | 56.316 | 119.194 | 173.143 | 1.459 | 44.9 | none | - |
| 70 | 30 | 2.10 | success | feasible | 0.837 | 3.010 | 148.909 | 336.465 | 577.043 | 0.967 | 41.6 | none | - |
| 70 | 35 | 2.45 | aborted | failed:slow_convergence | - | - | 426.781 | 848.644 | 936.291 | 0.803 | 42.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.22s exceeded cutoff=3.16s |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 559.985 | 998.017 | 1027.986 | 0.856 | 42.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.22s exceeded cutoff=3.16s |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 1023.515 | 2082.862 | 2269.269 | 0.709 | 42.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.22s exceeded cutoff=3.16s |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 1710.601 | 3024.860 | 4048.411 | 0.740 | 42.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.71s exceeded cutoff=3.65s |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 1092.696 | 2451.703 | 3185.116 | 0.138 | 4.7 | slow_convergence | early_abort_slow_convergence: sim_time=4.48s exceeded cutoff=3.65s |
| 70 | 60 | 4.20 | aborted | failed:slow_convergence | - | - | 1304.160 | 2888.323 | 3128.409 | 0.285 | 1.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.22s exceeded cutoff=3.16s |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 999.282 | 2795.503 | 3160.368 | 0.115 | 2.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.22s exceeded cutoff=3.16s |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 1018.557 | 3047.416 | 3720.717 | 0.101 | 2.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.22s exceeded cutoff=3.16s |
| 70 | 75 | 5.25 | aborted | failed:slow_convergence | - | - | 1805.939 | 3822.545 | 3985.353 | 0.068 | 4.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.22s exceeded cutoff=3.16s |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 22.062 | 43.487 | 50.713 | 2.179 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.179m exceeded limit=1.500m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 141.436 | 285.669 | 371.411 | 1.737 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.737m exceeded limit=1.500m |
| 80 | 15 | 1.20 | aborted | failed:track_limit_exceeded | - | 2.160 | 84.032 | 221.683 | 299.176 | 1.605 | 46.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.605m exceeded limit=1.500m |
| 80 | 20 | 1.60 | success | feasible | 0.106 | 2.560 | 42.304 | 93.272 | 143.058 | 1.321 | 46.0 | none | - |
| 80 | 25 | 2 | success | feasible | 0.569 | 2.960 | 123.142 | 250.530 | 447.518 | 1.122 | 36.3 | none | - |
| 80 | 30 | 2.40 | aborted | failed:track_limit_exceeded | - | 4.480 | 277.723 | 728.136 | 1170.667 | 1.613 | 40.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.613m exceeded limit=1.500m |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 501.692 | 865.301 | 988.210 | 0.797 | 37.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 926.017 | 1588.585 | 1954.306 | 0.741 | 37.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 991.242 | 2137.705 | 2290.331 | 0.985 | 5.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
| 80 | 50 | 4 | aborted | failed:slow_convergence | - | - | 998.407 | 2369.495 | 2532.891 | 0.290 | 3.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 362.385 | 1629.268 | 2494.828 | 1.291 | 1.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
| 80 | 60 | 4.80 | success | nonfinite_convergence | - | - | 563.012 | 2281.038 | 3044.269 | 0.781 | 2.8 | none | - |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 1102.742 | 3218.805 | 3460.863 | 0.098 | 1.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
| 80 | 70 | 5.60 | aborted | failed:slow_convergence | - | - | 1675.483 | 3814.298 | 3961.707 | 0.099 | 1.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
| 80 | 75 | 6 | aborted | failed:slow_convergence | - | - | 1122.698 | 3793.695 | 4015.063 | 0.097 | 1.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.96s exceeded cutoff=3.65s |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 37.471 | 95.396 | 112.535 | 1.897 | 69.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.897m exceeded limit=1.500m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 132.952 | 239.002 | 307.799 | 1.890 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.890m exceeded limit=1.500m |
| 90 | 15 | 1.35 | aborted | failed:slow_convergence | - | - | 174.890 | 318.238 | 337.197 | 1.254 | 52.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.16s |
| 90 | 20 | 1.80 | success | feasible | 0.594 | 2.970 | 112.277 | 236.287 | 294.803 | 1.308 | 37.3 | none | - |
| 90 | 25 | 2.25 | success | feasible | 0.844 | 3.060 | 184.345 | 377.346 | 818.256 | 0.875 | 30.7 | none | - |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 510.486 | 834.435 | 1056.839 | 0.982 | 36.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.16s |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 772.054 | 1900.482 | 2000.941 | 1.036 | 42.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.16s |
| 90 | 40 | 3.60 | aborted | failed:slow_convergence | - | - | 850.443 | 2069.430 | 2208.574 | 0.581 | 5.6 | slow_convergence | early_abort_slow_convergence: sim_time=6.93s exceeded cutoff=3.65s |
| 90 | 45 | 4.05 | aborted | failed:slow_convergence | - | - | 1152.437 | 2283.179 | 2765.258 | 0.160 | 3.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.16s |
| 90 | 50 | 4.50 | aborted | failed:slow_convergence | - | - | 848.568 | 2271.603 | 2519.711 | 0.145 | 2.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.16s |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 1091.932 | 2783.466 | 3002.411 | 0.047 | 1.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.16s |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 1175.176 | 2788.423 | 3165.994 | 0.070 | 1.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.16s |
| 90 | 65 | 5.85 | aborted | failed:slow_convergence | - | - | 1136.785 | 2041.521 | 2182.572 | 0.090 | 1.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.16s |
| 90 | 70 | 6.30 | aborted | failed:slow_convergence | - | - | 1732.883 | 3627.068 | 4080.083 | 0.080 | 1.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.16s |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 1462.576 | 3360.437 | 4230.169 | 0.051 | 1.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.16s |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 40.676 | 112.316 | 136.088 | 2.171 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.171m exceeded limit=1.500m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 155.707 | 232.967 | 243.653 | 1.531 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.531m exceeded limit=1.500m |
| 100 | 15 | 1.50 | success | feasible | 0.131 | 2.600 | 41.655 | 90.156 | 150.812 | 1.392 | 36.3 | none | - |
| 100 | 20 | 2 | success | feasible | 0.716 | 3 | 173.910 | 390.240 | 707.506 | 0.959 | 35.8 | none | - |
| 100 | 25 | 2.50 | aborted | failed:slow_convergence | - | - | 422.622 | 804.862 | 852.367 | 0.988 | 40.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 792.211 | 2112.576 | 2300.900 | 1.289 | 18.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.70s exceeded cutoff=3.65s |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 902.939 | 1763.253 | 1847.599 | 0.954 | 19.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
| 100 | 40 | 4 | aborted | failed:slow_convergence | - | - | 747.634 | 1849.560 | 1874.946 | 0.401 | 2.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 897.282 | 2243.720 | 2586.157 | 0.156 | 2.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 1152.932 | 2563.805 | 2761.054 | 0.034 | 1.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
| 100 | 55 | 5.50 | aborted | failed:slow_convergence | - | - | 526.804 | 2223.855 | 2952.586 | 0.155 | 1.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
| 100 | 60 | 6 | aborted | failed:slow_convergence | - | - | 1304.718 | 2820.432 | 3016.436 | 0.103 | 1.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
| 100 | 65 | 6.50 | aborted | failed:slow_convergence | - | - | 800.678 | 2392.147 | 2859.601 | 0.102 | 1.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
| 100 | 70 | 7 | aborted | failed:slow_convergence | - | - | 1396.405 | 3310.152 | 4490.881 | 0.040 | 1.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 454.420 | 1593.508 | 3504.552 | 0.061 | 1.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.16s |
