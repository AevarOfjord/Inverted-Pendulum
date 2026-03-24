# Control-Interval Sweep Summary for 3 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 13 / 12 / 8
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 30 ms / H=35
- Feasibility context: feasible
- Control interval: 30 ms, Horizon: 35 (1.05 s)
- Score: 0.143
- Convergence time: 2.070 s
- Avg / P95 / Max solve: 0.885 / 1.389 / 2.718 ms
- Cart max displacement: 1.108 m
- Max force: 37.0 N

## Why This Won

- Ranked from 8 scoreable candidates after `strict` filtering.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 30 ms / H=35 with max solve time 2.718 ms.
- Smallest cart displacement among converged rows: 60 ms / H=55 with cart max 0.663 m.
- Feasible coverage is 0.053 of the explored grid; relaxed-feasible coverage is 0.053.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 30 ms / H=35 | feasible | 0.143 | 2.070 | 0.885 | 1.389 | 2.718 | 1.108 | 37.0 |
| 2 | 40 ms / H=20 | feasible | 0.200 | 2.400 | 1.057 | 1.747 | 2.925 | 1.426 | 41.8 |
| 3 | 20 ms / H=55 | feasible | 0.257 | 1.920 | 0.945 | 1.659 | 10.597 | 0.973 | 35.1 |
| 4 | 30 ms / H=30 | feasible | 0.479 | 2.460 | 0.892 | 1.660 | 5.862 | 1.332 | 37.5 |
| 5 | 20 ms / H=35 | feasible | 0.564 | 2.460 | 0.970 | 1.586 | 2.818 | 1.459 | 51.0 |
| 6 | 60 ms / H=55 | feasible | 0.586 | 3.900 | 2.126 | 3.007 | 4.274 | 0.663 | 31.5 |
| 7 | 60 ms / H=35 | feasible | 0.771 | 3.960 | 2.206 | 3.576 | 18.028 | 1.344 | 31.8 |
| 8 | 60 ms / H=60 | feasible | 1 | 4.260 | 3.373 | 5.062 | 18.862 | 0.961 | 27.4 |

## Failure / Exclusion Breakdown

- `failed_run`: 137
- `nonfinite_convergence`: 1
- `incomplete_hold`: 1
- `track_limit_exceeded`: 0
- `deadline_missed`: 3
- `feasible`: 8

## Best By Specialty

- Fastest convergence: 20 ms / H=55 (1.920 s)
- Lowest P95 solve time: 30 ms / H=35 (1.389 ms)
- Smallest cart displacement: 60 ms / H=55 (0.663 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=70 | deadline_missed | - | 2.220 | 18.523 | 1.391 |
| 20 | 20 ms / H=55 | feasible | 0.257 | 1.920 | 1.659 | 0.973 |
| 30 | 30 ms / H=35 | feasible | 0.143 | 2.070 | 1.389 | 1.108 |
| 40 | 40 ms / H=20 | feasible | 0.200 | 2.400 | 1.747 | 1.426 |
| 60 | 60 ms / H=55 | feasible | 0.586 | 3.900 | 3.007 | 0.663 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 40 ms / H=20 | feasible | 0.200 | 2.400 | 1.747 | 1.426 |
| 30 | 30 ms / H=30 | feasible | 0.479 | 2.460 | 1.660 | 1.332 |
| 35 | 30 ms / H=35 | feasible | 0.143 | 2.070 | 1.389 | 1.108 |
| 50 | 30 ms / H=50 | deadline_missed | - | 3.150 | 2.574 | 1.188 |
| 55 | 20 ms / H=55 | feasible | 0.257 | 1.920 | 1.659 | 0.973 |
| 60 | 60 ms / H=60 | feasible | 1 | 4.260 | 5.062 | 0.961 |
| 65 | 10 ms / H=65 | incomplete_hold | - | 2.300 | 6.295 | 1.467 |
| 70 | 10 ms / H=70 | deadline_missed | - | 2.220 | 18.523 | 1.391 |
| 75 | 10 ms / H=75 | deadline_missed | - | 2.370 | 18.505 | 1.323 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 0.556 | 1.178 | 4.876 | 1.500 | 62.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 10 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 1.138 | 4.155 | 21.775 | 1.500 | 71.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 15 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 1.380 | 3.398 | 34.001 | 1.501 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.501m exceeded limit=1.500m |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 1.850 | 7.120 | 15.923 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 25 | 0.25 | aborted | failed:slow_convergence | - | - | 2.350 | 7.369 | 26.228 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.07s exceeded cutoff=3.07s |
| 10 | 30 | 0.30 | aborted | failed:slow_convergence | - | - | 1.414 | 2.432 | 6.621 | 1.207 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.07s exceeded cutoff=3.07s |
| 10 | 35 | 0.35 | aborted | failed:slow_convergence | - | - | 4.194 | 17.231 | 82.566 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.23s exceeded cutoff=3.22s |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 6.162 | 15.781 | 76.431 | 1.575 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.575m exceeded limit=1.500m |
| 10 | 45 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 3.616 | 10.075 | 16.982 | 1.502 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.502m exceeded limit=1.500m |
| 10 | 50 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 4.534 | 15.227 | 64.569 | 1.500 | 76.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 8.111 | 26.318 | 65.059 | 1.501 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.501m exceeded limit=1.500m |
| 10 | 60 | 0.60 | aborted | failed:slow_convergence | - | - | 3.909 | 9.207 | 31.069 | 1.498 | 74.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.23s exceeded cutoff=3.22s |
| 10 | 65 | 0.65 | success | incomplete_hold | - | 2.300 | 3.212 | 6.295 | 41.206 | 1.467 | 54.2 | none | - |
| 10 | 70 | 0.70 | success | deadline_missed | - | 2.220 | 4.794 | 18.523 | 97.546 | 1.391 | 37.1 | none | - |
| 10 | 75 | 0.75 | success | deadline_missed | - | 2.370 | 6.303 | 18.505 | 114.441 | 1.323 | 35.1 | none | - |
| 20 | 5 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 0.330 | 0.601 | 0.740 | 1.500 | 42.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 0.781 | 1.924 | 4.495 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 15 | 0.30 | aborted | failed:slow_convergence | - | - | 2.373 | 10.827 | 32.350 | 1.483 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 20 | 20 | 0.40 | aborted | failed:slow_convergence | - | - | 1.875 | 6.186 | 17.793 | 1.440 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.07s |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 1.933 | 4.101 | 5.648 | 1.583 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.583m exceeded limit=1.500m |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 2.977 | 7.809 | 16.987 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 35 | 0.70 | success | feasible | 0.564 | 2.460 | 0.970 | 1.586 | 2.818 | 1.459 | 51.0 | none | - |
| 20 | 40 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 4.158 | 13.060 | 59.044 | 1.524 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.524m exceeded limit=1.500m |
| 20 | 45 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 3.667 | 8.156 | 14.315 | 1.510 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.510m exceeded limit=1.500m |
| 20 | 50 | 1 | aborted | failed:track_limit_exceeded | - | - | 7.401 | 18.968 | 37.885 | 1.501 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.501m exceeded limit=1.500m |
| 20 | 55 | 1.10 | success | feasible | 0.257 | 1.920 | 0.945 | 1.659 | 10.597 | 0.973 | 35.1 | none | - |
| 20 | 60 | 1.20 | success | nonfinite_convergence | - | - | 2.822 | 5.040 | 7.324 | 41.501 | 80 | none | - |
| 20 | 65 | 1.30 | aborted | failed:slow_convergence | - | - | 8.401 | 24.816 | 79.287 | 0.372 | 4.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.07s |
| 20 | 70 | 1.40 | aborted | failed:slow_convergence | - | - | 7.355 | 16.362 | 41.303 | 1.218 | 74.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 20 | 75 | 1.50 | aborted | failed:slow_convergence | - | - | 4.536 | 9.912 | 29.323 | 0.632 | 34.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.07s |
| 30 | 5 | 0.15 | aborted | failed:slow_convergence | - | - | 0.557 | 0.947 | 9.195 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.821 | 2.977 | 31.530 | 1.508 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.508m exceeded limit=1.500m |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 1.362 | 3.507 | 4.539 | 1.518 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.518m exceeded limit=1.500m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 3.964 | 13.456 | 42.956 | 1.516 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.516m exceeded limit=1.500m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 3.128 | 7.459 | 51.723 | 1.549 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.549m exceeded limit=1.500m |
| 30 | 30 | 0.90 | success | feasible | 0.479 | 2.460 | 0.892 | 1.660 | 5.862 | 1.332 | 37.5 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.143 | 2.070 | 0.885 | 1.389 | 2.718 | 1.108 | 37.0 | none | - |
| 30 | 40 | 1.20 | aborted | failed:slow_convergence | - | - | 4.786 | 14.404 | 21.156 | 1.500 | 67.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 30 | 45 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 5.210 | 12.814 | 45.497 | 1.535 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.535m exceeded limit=1.500m |
| 30 | 50 | 1.50 | success | deadline_missed | - | 3.150 | 1.526 | 2.574 | 38.271 | 1.188 | 80 | none | - |
| 30 | 55 | 1.65 | aborted | failed:slow_convergence | - | - | 3.169 | 6.136 | 17.550 | 0.971 | 32.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 30 | 60 | 1.80 | aborted | failed:slow_convergence | - | - | 12.110 | 46.349 | 140.508 | 1.426 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 30 | 65 | 1.95 | aborted | failed:slow_convergence | - | - | 9.897 | 33.373 | 79.701 | 1.489 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 6.322 | 22.210 | 43.699 | 1.488 | 35.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 7.279 | 22.307 | 59.692 | 1.149 | 32.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.09s exceeded cutoff=3.07s |
| 40 | 5 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 0.752 | 1.943 | 3.915 | 1.500 | 19.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 0.855 | 1.235 | 1.480 | 1.500 | 77.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 2.299 | 3.642 | 28.003 | 1.699 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.699m exceeded limit=1.500m |
| 40 | 20 | 0.80 | success | feasible | 0.200 | 2.400 | 1.057 | 1.747 | 2.925 | 1.426 | 41.8 | none | - |
| 40 | 25 | 1 | aborted | failed:track_limit_exceeded | - | - | 4.564 | 17.705 | 20.543 | 1.569 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.569m exceeded limit=1.500m |
| 40 | 30 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 3.514 | 9.797 | 14.059 | 1.553 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.553m exceeded limit=1.500m |
| 40 | 35 | 1.40 | aborted | failed:slow_convergence | - | - | 9.029 | 27.186 | 41.328 | 1.209 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 40 | 40 | 1.60 | aborted | failed:slow_convergence | - | - | 9.372 | 24.366 | 66.962 | 1.191 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.07s |
| 40 | 45 | 1.80 | aborted | failed:slow_convergence | - | - | 4.823 | 12.178 | 19.995 | 1.005 | 36.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.07s |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 11.713 | 36.967 | 65.954 | 1.494 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.07s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 12.201 | 41.156 | 77.496 | 1.299 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 5.927 | 16.299 | 28.567 | 0.815 | 31.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 8.037 | 24.029 | 29.033 | 0.956 | 16.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 10.998 | 21.404 | 57.902 | 0.620 | 38.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 6.286 | 11.422 | 30.212 | 0.556 | 31.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.07s |
| 50 | 5 | 0.25 | aborted | failed:slow_convergence | - | - | 0.892 | 2.639 | 5.705 | 1.295 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.22s |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 1.382 | 2.918 | 3.171 | 1.531 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.531m exceeded limit=1.500m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 3.859 | 8.572 | 52.771 | 1.527 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.527m exceeded limit=1.500m |
| 50 | 20 | 1 | aborted | failed:track_limit_exceeded | - | - | 3.430 | 9.268 | 16.856 | 1.700 | 71.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.700m exceeded limit=1.500m |
| 50 | 25 | 1.25 | aborted | failed:slow_convergence | - | - | 3.096 | 6.985 | 19.647 | 1.334 | 71.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.22s |
| 50 | 30 | 1.50 | aborted | failed:slow_convergence | - | - | 6.842 | 23.037 | 56.596 | 1.305 | 60.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.10s exceeded cutoff=3.07s |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 3.744 | 7.654 | 9.327 | 1.557 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.557m exceeded limit=1.500m |
| 50 | 40 | 2 | aborted | failed:slow_convergence | - | - | 6.672 | 18.994 | 25.832 | 1.469 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.22s |
| 50 | 45 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 9.139 | 20.045 | 50.922 | 1.530 | 50.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.530m exceeded limit=1.500m |
| 50 | 50 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 5.704 | 15.666 | 34.550 | 1.604 | 38.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.604m exceeded limit=1.500m |
| 50 | 55 | 2.75 | aborted | failed:track_limit_exceeded | - | - | 10.931 | 24.161 | 85.044 | 1.515 | 66.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.515m exceeded limit=1.500m |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 15.913 | 45.055 | 56.149 | 0.852 | 64.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.22s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 5.905 | 13.634 | 20.937 | 0.714 | 31.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.22s |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 6.592 | 16.179 | 23.972 | 1.064 | 29.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.22s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 14.737 | 49.295 | 88.497 | 1.009 | 30.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.22s |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 2.622 | 10.578 | 40.056 | 1.816 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.816m exceeded limit=1.500m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 1.639 | 3.444 | 5.743 | 1.558 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.558m exceeded limit=1.500m |
| 60 | 15 | 0.90 | aborted | failed:slow_convergence | - | - | 1.739 | 4.176 | 12.981 | 0.773 | 42.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 1.871 | 3.622 | 4.262 | 1.501 | 29.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.501m exceeded limit=1.500m |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 2.132 | 3.291 | 4.998 | 1.569 | 58.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.569m exceeded limit=1.500m |
| 60 | 30 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 6.811 | 22.006 | 38.094 | 1.853 | 57.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.853m exceeded limit=1.500m |
| 60 | 35 | 2.10 | success | feasible | 0.771 | 3.960 | 2.206 | 3.576 | 18.028 | 1.344 | 31.8 | none | - |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 5.533 | 14.227 | 71.302 | 1.320 | 37.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.07s |
| 60 | 45 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 7.305 | 13.506 | 43.166 | 1.536 | 44.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.536m exceeded limit=1.500m |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 3.910 | 6.074 | 16.058 | 0.395 | 29.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 60 | 55 | 3.30 | success | feasible | 0.586 | 3.900 | 2.126 | 3.007 | 4.274 | 0.663 | 31.5 | none | - |
| 60 | 60 | 3.60 | success | feasible | 1 | 4.260 | 3.373 | 5.062 | 18.862 | 0.961 | 27.4 | none | - |
| 60 | 65 | 3.90 | aborted | failed:slow_convergence | - | - | 9.533 | 25.460 | 30.689 | 1.043 | 10.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.07s |
| 60 | 70 | 4.20 | aborted | failed:slow_convergence | - | - | 7.763 | 17.757 | 24.582 | 0.522 | 9.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 16.184 | 35.365 | 201.372 | 1.211 | 10.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 0.918 | 2.226 | 5.894 | 1.982 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.982m exceeded limit=1.500m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 1.295 | 2.282 | 2.410 | 1.520 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.520m exceeded limit=1.500m |
| 70 | 15 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 2.340 | 4.199 | 10.376 | 1.594 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.594m exceeded limit=1.500m |
| 70 | 20 | 1.40 | aborted | failed:slow_convergence | - | - | 5.554 | 16.270 | 56.054 | 1.497 | 41.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.07s |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 6.884 | 17.867 | 35.106 | 1.701 | 62.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.701m exceeded limit=1.500m |
| 70 | 30 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 7.344 | 30.447 | 32.100 | 1.500 | 10.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 70 | 35 | 2.45 | aborted | failed:slow_convergence | - | - | 8.387 | 24.084 | 65.009 | 1.440 | 68.3 | slow_convergence | early_abort_slow_convergence: sim_time=4.97s exceeded cutoff=4.96s |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 7.188 | 13.730 | 29.838 | 0.956 | 27.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.22s |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 10.389 | 28.244 | 87.513 | 0.582 | 29.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.22s |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 7.181 | 16.678 | 34.307 | 0.931 | 12.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.07s |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 8.743 | 24.861 | 42.562 | 1.087 | 31.6 | slow_convergence | early_abort_slow_convergence: sim_time=4.97s exceeded cutoff=4.96s |
| 70 | 60 | 4.20 | aborted | failed:slow_convergence | - | - | 8.464 | 17.355 | 19.402 | 0.588 | 12.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.22s |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 11.211 | 33.804 | 50.794 | 1.087 | 31.2 | slow_convergence | early_abort_slow_convergence: sim_time=4.97s exceeded cutoff=4.96s |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 14.763 | 34.248 | 56.847 | 1.445 | 10.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.07s |
| 70 | 75 | 5.25 | aborted | failed:slow_convergence | - | - | 13.582 | 30.434 | 40.186 | 1.266 | 10.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.22s |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 0.844 | 1.271 | 2.204 | 1.559 | 66.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.559m exceeded limit=1.500m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 9.809 | 46.330 | 59.211 | 1.594 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.594m exceeded limit=1.500m |
| 80 | 15 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 1.753 | 3.228 | 6.291 | 1.500 | 23.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 80 | 20 | 1.60 | aborted | failed:slow_convergence | - | - | 4.814 | 16.265 | 17.355 | 1.261 | 67.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.07s |
| 80 | 25 | 2 | aborted | failed:slow_convergence | - | - | 4.020 | 11.721 | 19.840 | 1.254 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.07s |
| 80 | 30 | 2.40 | aborted | failed:slow_convergence | - | - | 8.391 | 34.614 | 49.490 | 1.326 | 28.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.07s |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 9.192 | 27.953 | 49.488 | 1.109 | 44.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.07s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 10.361 | 23.478 | 29.627 | 1.239 | 28.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.22s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 7.988 | 16.805 | 19.078 | 1.015 | 15.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.22s |
| 80 | 50 | 4 | aborted | failed:slow_convergence | - | - | 7.982 | 24.732 | 39.584 | 0.789 | 20.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.22s |
| 80 | 55 | 4.40 | aborted | failed:track_limit_exceeded | - | - | 5.617 | 17.936 | 31.515 | 1.686 | 40.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.686m exceeded limit=1.500m |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 9.523 | 25.039 | 33.607 | 1.500 | 7.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.22s |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 18.181 | 48.682 | 52.673 | 1.377 | 10.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.07s |
| 80 | 70 | 5.60 | aborted | failed:slow_convergence | - | - | 9.252 | 19.005 | 38.896 | 0.856 | 9.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.22s |
| 80 | 75 | 6 | aborted | failed:track_limit_exceeded | - | - | 18.977 | 59.008 | 84.604 | 1.521 | 10.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.521m exceeded limit=1.500m |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 1.058 | 2.310 | 3.266 | 1.762 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.762m exceeded limit=1.500m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 1.582 | 2.621 | 2.953 | 2.021 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.021m exceeded limit=1.500m |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 3.583 | 9.397 | 29.309 | 2.151 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.151m exceeded limit=1.500m |
| 90 | 20 | 1.80 | aborted | failed:slow_convergence | - | - | 3.622 | 7.403 | 8.171 | 1.079 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 90 | 25 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 6.002 | 15.162 | 21.596 | 2.122 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.122m exceeded limit=1.500m |
| 90 | 30 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 5.613 | 10.862 | 13.447 | 1.531 | 41.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.531m exceeded limit=1.500m |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 10.310 | 31.848 | 43.180 | 0.923 | 17.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 90 | 40 | 3.60 | aborted | failed:slow_convergence | - | - | 6.654 | 16.092 | 18.687 | 1.500 | 16.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.07s |
| 90 | 45 | 4.05 | aborted | failed:slow_convergence | - | - | 9.978 | 17.330 | 99.045 | 0.511 | 9.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.07s |
| 90 | 50 | 4.50 | aborted | failed:slow_convergence | - | - | 14.911 | 45.039 | 52.257 | 0.975 | 10.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 16.884 | 40.230 | 70.067 | 1.423 | 6.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.07s |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 12.943 | 29.801 | 35.062 | 1.181 | 8.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 90 | 65 | 5.85 | aborted | failed:slow_convergence | - | - | 20.068 | 40.251 | 87.211 | 1.395 | 10.5 | slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=4.96s |
| 90 | 70 | 6.30 | aborted | failed:slow_convergence | - | - | 14.847 | 36.830 | 66.012 | 1.105 | 8.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.07s |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 31.425 | 76.864 | 110.970 | 1.173 | 7.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.07s |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 1.435 | 3.673 | 10.793 | 1.557 | 46.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.557m exceeded limit=1.500m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 2.333 | 4.275 | 4.320 | 1.802 | 73.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.802m exceeded limit=1.500m |
| 100 | 15 | 1.50 | aborted | failed:slow_convergence | - | - | 2.958 | 8.019 | 15.198 | 1.285 | 71.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.22s |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 7.118 | 27.217 | 34.366 | 1.247 | 30.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.22s |
| 100 | 25 | 2.50 | aborted | failed:slow_convergence | - | - | 6.263 | 22.189 | 46.162 | 1.049 | 26.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.22s |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 6.672 | 23.332 | 36.892 | 1.108 | 23.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.10s exceeded cutoff=3.07s |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 5.390 | 7.264 | 9.290 | 1.424 | 14.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.22s |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 8.501 | 18.336 | 19.971 | 1.503 | 6.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.503m exceeded limit=1.500m |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 5.754 | 8.777 | 11.078 | 0.516 | 13.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.22s |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 5.888 | 9.645 | 10.279 | 1.243 | 9.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.10s exceeded cutoff=3.07s |
| 100 | 55 | 5.50 | aborted | failed:slow_convergence | - | - | 21.236 | 60.933 | 65.692 | 1.169 | 10.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.22s |
| 100 | 60 | 6 | aborted | failed:slow_convergence | - | - | 13.531 | 28.707 | 36.596 | 1.349 | 5.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.22s |
| 100 | 65 | 6.50 | aborted | failed:slow_convergence | - | - | 15.073 | 32.733 | 44.634 | 1.340 | 6.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.10s exceeded cutoff=3.07s |
| 100 | 70 | 7 | aborted | failed:slow_convergence | - | - | 18.820 | 48.454 | 57.856 | 1.389 | 6.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.22s |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 12.481 | 19.229 | 50.373 | 1.259 | 1.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.22s |
