# Control-Interval Sweep Summary for 3 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 17 / 17 / 16
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 30 ms / H=35
- Feasibility context: feasible
- Control interval: 30 ms, Horizon: 35 (1.05 s)
- Score: 0.107
- Convergence time: 2.070 s
- Avg / P95 / Max solve: 0.856 / 1.215 / 2.225 ms
- Cart max displacement: 1.108 m
- Max force: 37.0 N

## Why This Won

- Ranked from 16 scoreable candidates after `strict` filtering.
- It offers the best conservative tradeoff between convergence speed and P95 solve time.

## Landscape Insights

- Best latency headroom row: 30 ms / H=30 with max solve time 1.276 ms.
- Smallest cart displacement among converged rows: 60 ms / H=55 with cart max 0.663 m.
- Feasible coverage is 0.107 of the explored grid; relaxed-feasible coverage is 0.107.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 30 ms / H=35 | feasible | 0.107 | 2.070 | 0.856 | 1.215 | 2.225 | 1.108 | 37.0 |
| 2 | 40 ms / H=20 | feasible | 0.140 | 2.400 | 0.934 | 1.048 | 43.750 | 1.426 | 41.8 |
| 3 | 20 ms / H=55 | feasible | 0.180 | 1.920 | 1.404 | 2.097 | 11.492 | 0.973 | 35.1 |
| 4 | 30 ms / H=30 | feasible | 0.230 | 2.460 | 0.651 | 0.826 | 1.276 | 1.332 | 37.5 |
| 5 | 20 ms / H=35 | feasible | 0.290 | 2.460 | 0.683 | 0.843 | 1.596 | 1.459 | 51.0 |
| 6 | 30 ms / H=45 | feasible | 0.320 | 2.760 | 0.986 | 1.166 | 14.066 | 0.940 | 35.6 |
| 7 | 10 ms / H=75 | feasible | 0.353 | 2.240 | 1.784 | 2.560 | 20.509 | 1.317 | 35.0 |
| 8 | 30 ms / H=55 | feasible | 0.427 | 3.300 | 1.149 | 1.295 | 25.919 | 0.971 | 32.6 |

## Failure / Exclusion Breakdown

- `failed_run`: 133
- `nonfinite_convergence`: 0
- `incomplete_hold`: 1
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 16

## Best By Specialty

- Fastest convergence: 20 ms / H=55 (1.920 s)
- Lowest P95 solve time: 30 ms / H=30 (0.826 ms)
- Smallest cart displacement: 60 ms / H=55 (0.663 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=75 | feasible | 0.353 | 2.240 | 2.560 | 1.317 |
| 20 | 20 ms / H=55 | feasible | 0.180 | 1.920 | 2.097 | 0.973 |
| 30 | 30 ms / H=35 | feasible | 0.107 | 2.070 | 1.215 | 1.108 |
| 40 | 40 ms / H=20 | feasible | 0.140 | 2.400 | 1.048 | 1.426 |
| 50 | 50 ms / H=65 | feasible | 0.513 | 3.800 | 2.502 | 0.714 |
| 60 | 60 ms / H=55 | feasible | 0.540 | 3.900 | 2.830 | 0.663 |
| 70 | 70 ms / H=60 | feasible | 0.893 | 4.970 | 14.511 | 0.766 |
| 100 | 100 ms / H=20 | feasible | 0.767 | 4.700 | 9.116 | 1.247 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 40 ms / H=20 | feasible | 0.140 | 2.400 | 1.048 | 1.426 |
| 30 | 30 ms / H=30 | feasible | 0.230 | 2.460 | 0.826 | 1.332 |
| 35 | 30 ms / H=35 | feasible | 0.107 | 2.070 | 1.215 | 1.108 |
| 45 | 30 ms / H=45 | feasible | 0.320 | 2.760 | 1.166 | 0.940 |
| 55 | 20 ms / H=55 | feasible | 0.180 | 1.920 | 2.097 | 0.973 |
| 60 | 60 ms / H=60 | feasible | 0.780 | 4.260 | 12.141 | 0.961 |
| 65 | 50 ms / H=65 | feasible | 0.513 | 3.800 | 2.502 | 0.714 |
| 70 | 50 ms / H=70 | feasible | 0.813 | 4.200 | 15.457 | 1.064 |
| 75 | 10 ms / H=75 | feasible | 0.353 | 2.240 | 2.560 | 1.317 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 0.550 | 0.908 | 22.115 | 1.500 | 62.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 1.057 | 2.907 | 47.353 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.97s exceeded cutoff=4.96s |
| 10 | 15 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 1.190 | 3.559 | 12.058 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 1.468 | 3.953 | 26.935 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 2.645 | 9.766 | 23.558 | 1.515 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.515m exceeded limit=1.500m |
| 10 | 30 | 0.30 | aborted | failed:slow_convergence | - | - | 1.506 | 2.714 | 11.770 | 1.207 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.07s exceeded cutoff=3.07s |
| 10 | 35 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 3.105 | 6.772 | 17.557 | 1.505 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.505m exceeded limit=1.500m |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 3.329 | 10.991 | 29.938 | 1.530 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.530m exceeded limit=1.500m |
| 10 | 45 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 2.975 | 8.790 | 14.278 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 50 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 3.265 | 8.665 | 17.090 | 1.500 | 76.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 3.539 | 9.538 | 47.562 | 1.500 | 36.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 60 | 0.60 | aborted | failed:slow_convergence | - | - | 3.363 | 8.079 | 18.894 | 1.498 | 72.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.47s exceeded cutoff=3.46s |
| 10 | 65 | 0.65 | success | incomplete_hold | - | 2.280 | 2.219 | 4.176 | 33.667 | 1.464 | 53.5 | none | - |
| 10 | 70 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 5.011 | 14.104 | 43.018 | 1.520 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.520m exceeded limit=1.500m |
| 10 | 75 | 0.75 | success | feasible | 0.353 | 2.240 | 1.784 | 2.560 | 20.509 | 1.317 | 35.0 | none | - |
| 20 | 5 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 0.719 | 1.437 | 32.793 | 1.500 | 42.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 0.864 | 1.515 | 10.564 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.633 | 3.971 | 23.176 | 1.529 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.529m exceeded limit=1.500m |
| 20 | 20 | 0.40 | aborted | failed:slow_convergence | - | - | 1.237 | 2.620 | 7.522 | 1.440 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.07s |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 2.255 | 6.494 | 7.813 | 1.583 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.583m exceeded limit=1.500m |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 3.239 | 9.731 | 23.600 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 35 | 0.70 | success | feasible | 0.290 | 2.460 | 0.683 | 0.843 | 1.596 | 1.459 | 51.0 | none | - |
| 20 | 40 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 4.670 | 12.341 | 51.982 | 1.568 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.568m exceeded limit=1.500m |
| 20 | 45 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 3.559 | 9.113 | 19.168 | 1.510 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.510m exceeded limit=1.500m |
| 20 | 50 | 1 | aborted | failed:track_limit_exceeded | - | - | 4.288 | 10.205 | 21.992 | 1.526 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.526m exceeded limit=1.500m |
| 20 | 55 | 1.10 | success | feasible | 0.180 | 1.920 | 1.404 | 2.097 | 11.492 | 0.973 | 35.1 | none | - |
| 20 | 60 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 4.966 | 11.155 | 34.021 | 1.502 | 44.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.502m exceeded limit=1.500m |
| 20 | 65 | 1.30 | aborted | failed:slow_convergence | - | - | 3.716 | 7.566 | 11.842 | 0.366 | 4.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.07s |
| 20 | 70 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 6.567 | 18.230 | 57.403 | 1.501 | 73.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.501m exceeded limit=1.500m |
| 20 | 75 | 1.50 | aborted | failed:slow_convergence | - | - | 4.150 | 8.176 | 49.855 | 0.632 | 34.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.07s |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 0.690 | 0.891 | 15.053 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.704 | 2.470 | 12.676 | 1.508 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.508m exceeded limit=1.500m |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 2.785 | 10.027 | 20.430 | 1.518 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.518m exceeded limit=1.500m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 2.041 | 5.664 | 15.747 | 1.510 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.510m exceeded limit=1.500m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 1.810 | 3.328 | 6.021 | 1.514 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.514m exceeded limit=1.500m |
| 30 | 30 | 0.90 | success | feasible | 0.230 | 2.460 | 0.651 | 0.826 | 1.276 | 1.332 | 37.5 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.107 | 2.070 | 0.856 | 1.215 | 2.225 | 1.108 | 37.0 | none | - |
| 30 | 40 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 4.144 | 9.293 | 34.778 | 1.535 | 67.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.535m exceeded limit=1.500m |
| 30 | 45 | 1.35 | success | feasible | 0.320 | 2.760 | 0.986 | 1.166 | 14.066 | 0.940 | 35.6 | none | - |
| 30 | 50 | 1.50 | aborted | failed:slow_convergence | - | - | 3.145 | 8.091 | 11.832 | 1.188 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.09s exceeded cutoff=3.07s |
| 30 | 55 | 1.65 | success | feasible | 0.427 | 3.300 | 1.149 | 1.295 | 25.919 | 0.971 | 32.6 | none | - |
| 30 | 60 | 1.80 | aborted | failed:slow_convergence | - | - | 5.869 | 15.651 | 31.799 | 1.468 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.48s exceeded cutoff=3.46s |
| 30 | 65 | 1.95 | aborted | failed:track_limit_exceeded | - | - | 5.229 | 12.932 | 18.641 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 30 | 70 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 5.880 | 14.803 | 15.738 | 1.501 | 25.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.501m exceeded limit=1.500m |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 4.376 | 8.112 | 52.699 | 1.146 | 33.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.09s exceeded cutoff=3.07s |
| 40 | 5 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 0.718 | 1.296 | 6.108 | 1.500 | 19.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 1.013 | 1.644 | 4.378 | 1.500 | 77.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 1.899 | 4.738 | 11.373 | 1.699 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.699m exceeded limit=1.500m |
| 40 | 20 | 0.80 | success | feasible | 0.140 | 2.400 | 0.934 | 1.048 | 43.750 | 1.426 | 41.8 | none | - |
| 40 | 25 | 1 | aborted | failed:track_limit_exceeded | - | - | 3.342 | 9.060 | 19.193 | 1.569 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.569m exceeded limit=1.500m |
| 40 | 30 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 2.583 | 4.280 | 11.683 | 1.553 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.553m exceeded limit=1.500m |
| 40 | 35 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 5.831 | 17.486 | 45.456 | 1.524 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.524m exceeded limit=1.500m |
| 40 | 40 | 1.60 | aborted | failed:slow_convergence | - | - | 4.404 | 9.899 | 18.417 | 1.273 | 76.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.07s |
| 40 | 45 | 1.80 | aborted | failed:slow_convergence | - | - | 4.275 | 12.546 | 34.849 | 1.005 | 36.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.07s |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 6.287 | 14.167 | 21.356 | 1.494 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.07s |
| 40 | 55 | 2.20 | aborted | failed:track_limit_exceeded | - | - | 8.065 | 17.518 | 24.086 | 1.727 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.727m exceeded limit=1.500m |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 5.010 | 12.691 | 19.009 | 0.815 | 31.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.48s exceeded cutoff=3.46s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 8.561 | 19.211 | 35.174 | 1.485 | 37.0 | slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 10.770 | 22.738 | 79.863 | 1.001 | 38.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.32s exceeded cutoff=4.30s |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 5.264 | 9.228 | 14.628 | 0.556 | 31.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.07s |
| 50 | 5 | 0.25 | aborted | failed:slow_convergence | - | - | 0.555 | 0.892 | 4.583 | 1.295 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.50s exceeded cutoff=4.30s |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 1.992 | 7.987 | 10.008 | 1.531 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.531m exceeded limit=1.500m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 2.219 | 7.568 | 12.184 | 1.603 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.603m exceeded limit=1.500m |
| 50 | 20 | 1 | aborted | failed:track_limit_exceeded | - | - | 2.321 | 5.285 | 9.137 | 1.700 | 71.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.700m exceeded limit=1.500m |
| 50 | 25 | 1.25 | aborted | failed:track_limit_exceeded | - | - | 3.269 | 9.123 | 18.637 | 1.549 | 71.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.549m exceeded limit=1.500m |
| 50 | 30 | 1.50 | aborted | failed:slow_convergence | - | - | 3.953 | 12.425 | 20.034 | 1.305 | 60.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.10s exceeded cutoff=3.07s |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 4.216 | 9.170 | 10.156 | 1.557 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.557m exceeded limit=1.500m |
| 50 | 40 | 2 | aborted | failed:track_limit_exceeded | - | - | 5.910 | 16.370 | 24.480 | 1.567 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.567m exceeded limit=1.500m |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 5.953 | 14.180 | 23.045 | 1.468 | 50.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.10s exceeded cutoff=3.07s |
| 50 | 50 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 5.813 | 12.563 | 33.082 | 1.604 | 38.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.604m exceeded limit=1.500m |
| 50 | 55 | 2.75 | aborted | failed:track_limit_exceeded | - | - | 8.934 | 18.711 | 22.056 | 1.512 | 66.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.512m exceeded limit=1.500m |
| 50 | 60 | 3 | aborted | failed:track_limit_exceeded | - | - | 9.267 | 19.470 | 26.858 | 1.545 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.545m exceeded limit=1.500m |
| 50 | 65 | 3.25 | success | feasible | 0.513 | 3.800 | 2.047 | 2.502 | 3.517 | 0.714 | 31.4 | none | - |
| 50 | 70 | 3.50 | success | feasible | 0.813 | 4.200 | 6.201 | 15.457 | 25.738 | 1.064 | 29.8 | none | - |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 6.430 | 15.358 | 20.499 | 0.986 | 30.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.50s exceeded cutoff=3.46s |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.631 | 0.909 | 4.069 | 1.816 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.816m exceeded limit=1.500m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 1.914 | 5.864 | 10.570 | 1.558 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.558m exceeded limit=1.500m |
| 60 | 15 | 0.90 | aborted | failed:slow_convergence | - | - | 1.447 | 3.602 | 12.395 | 0.773 | 42.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.48s exceeded cutoff=3.46s |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 1.853 | 3.017 | 5.466 | 1.501 | 29.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.501m exceeded limit=1.500m |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 2.377 | 7.217 | 7.844 | 1.569 | 58.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.569m exceeded limit=1.500m |
| 60 | 30 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 4.094 | 13.426 | 33.314 | 1.853 | 57.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.853m exceeded limit=1.500m |
| 60 | 35 | 2.10 | success | feasible | 0.667 | 3.960 | 3.037 | 6.484 | 79.406 | 1.344 | 31.8 | none | - |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 5.885 | 12.734 | 19.672 | 1.392 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.48s exceeded cutoff=3.46s |
| 60 | 45 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 8.186 | 24.386 | 42.197 | 1.536 | 44.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.536m exceeded limit=1.500m |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 3.779 | 8.808 | 13.655 | 0.395 | 29.8 | slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 60 | 55 | 3.30 | success | feasible | 0.540 | 3.900 | 2.006 | 2.830 | 6.372 | 0.663 | 31.5 | none | - |
| 60 | 60 | 3.60 | success | feasible | 0.780 | 4.260 | 5.543 | 12.141 | 39.524 | 0.961 | 27.4 | none | - |
| 60 | 65 | 3.90 | aborted | failed:slow_convergence | - | - | 4.918 | 8.619 | 14.521 | 1.043 | 10.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.07s |
| 60 | 70 | 4.20 | aborted | failed:slow_convergence | - | - | 7.480 | 16.703 | 28.945 | 0.549 | 9.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.48s exceeded cutoff=3.46s |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 7.537 | 16.505 | 30.152 | 1.211 | 10.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.48s exceeded cutoff=3.46s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 1.171 | 4.306 | 8.808 | 1.982 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.982m exceeded limit=1.500m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 2.039 | 6.188 | 14.663 | 1.520 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.520m exceeded limit=1.500m |
| 70 | 15 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 3.561 | 9.711 | 18.235 | 1.594 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.594m exceeded limit=1.500m |
| 70 | 20 | 1.40 | aborted | failed:slow_convergence | - | - | 2.380 | 4.122 | 5.098 | 1.497 | 41.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.07s |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 3.028 | 6.170 | 7.075 | 1.701 | 62.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.701m exceeded limit=1.500m |
| 70 | 30 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 3.674 | 8.176 | 9.032 | 1.500 | 10.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 70 | 35 | 2.45 | aborted | failed:slow_convergence | - | - | 5.841 | 11.803 | 21.637 | 1.440 | 68.3 | slow_convergence | early_abort_slow_convergence: sim_time=4.97s exceeded cutoff=4.96s |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 7.346 | 15.021 | 19.610 | 0.956 | 27.9 | slow_convergence | early_abort_slow_convergence: sim_time=4.34s exceeded cutoff=4.30s |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 4.659 | 8.773 | 15.526 | 0.494 | 31.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.50s exceeded cutoff=3.46s |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 6.685 | 17.925 | 21.995 | 0.931 | 12.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.07s |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 7.873 | 20.607 | 55.546 | 1.087 | 31.6 | slow_convergence | early_abort_slow_convergence: sim_time=4.97s exceeded cutoff=4.96s |
| 70 | 60 | 4.20 | success | feasible | 0.893 | 4.970 | 6.838 | 14.511 | 25.555 | 0.766 | 28.4 | none | - |
| 70 | 65 | 4.55 | success | feasible | 0.980 | 5.110 | 7.985 | 18.406 | 65.253 | 1.087 | 31.2 | none | - |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 9.215 | 19.035 | 32.557 | 1.445 | 10.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.07s |
| 70 | 75 | 5.25 | aborted | failed:slow_convergence | - | - | 10.778 | 19.577 | 37.158 | 1.266 | 11.3 | slow_convergence | early_abort_slow_convergence: sim_time=4.34s exceeded cutoff=4.30s |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 2.002 | 9.690 | 11.076 | 1.559 | 66.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.559m exceeded limit=1.500m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 2.219 | 7.778 | 16.744 | 1.594 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.594m exceeded limit=1.500m |
| 80 | 15 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 1.839 | 3.285 | 6.716 | 1.500 | 23.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 80 | 20 | 1.60 | aborted | failed:slow_convergence | - | - | 3.443 | 9.832 | 19.096 | 1.261 | 67.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.07s |
| 80 | 25 | 2 | aborted | failed:slow_convergence | - | - | 2.730 | 6.139 | 11.438 | 1.254 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.52s exceeded cutoff=3.46s |
| 80 | 30 | 2.40 | aborted | failed:slow_convergence | - | - | 3.210 | 5.503 | 12.843 | 1.326 | 28.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.52s exceeded cutoff=3.46s |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 5.112 | 9.301 | 14.736 | 1.109 | 44.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.07s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 8.105 | 17.489 | 23.427 | 1.239 | 28.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.52s exceeded cutoff=3.46s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 8.694 | 16.988 | 23.064 | 1.024 | 64.7 | slow_convergence | early_abort_slow_convergence: sim_time=4.32s exceeded cutoff=4.30s |
| 80 | 50 | 4 | aborted | failed:slow_convergence | - | - | 5.729 | 11.630 | 16.647 | 1.235 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.96s exceeded cutoff=4.90s |
| 80 | 55 | 4.40 | aborted | failed:track_limit_exceeded | - | - | 6.756 | 16.192 | 40.072 | 1.686 | 40.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.686m exceeded limit=1.500m |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 8.129 | 15.094 | 21.967 | 1.500 | 15.0 | slow_convergence | early_abort_slow_convergence: sim_time=4.96s exceeded cutoff=4.90s |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 14.582 | 29.043 | 33.206 | 1.377 | 10.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.07s |
| 80 | 70 | 5.60 | aborted | failed:slow_convergence | - | - | 7.685 | 17.078 | 21.800 | 0.856 | 9.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.52s exceeded cutoff=3.46s |
| 80 | 75 | 6 | aborted | failed:track_limit_exceeded | - | - | 14.632 | 23.918 | 88.494 | 1.502 | 11.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.502m exceeded limit=1.500m |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 1.161 | 2.686 | 8.251 | 1.762 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.762m exceeded limit=1.500m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 5.664 | 16.190 | 25.786 | 2.021 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.021m exceeded limit=1.500m |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 2.655 | 5.736 | 14.046 | 2.151 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.151m exceeded limit=1.500m |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 4.122 | 12.599 | 21.595 | 1.514 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.514m exceeded limit=1.500m |
| 90 | 25 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 6.367 | 12.877 | 24.621 | 2.122 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.122m exceeded limit=1.500m |
| 90 | 30 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 4.661 | 7.914 | 8.803 | 1.531 | 41.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.531m exceeded limit=1.500m |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 6.404 | 13.055 | 15.831 | 0.923 | 34.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.51s exceeded cutoff=3.46s |
| 90 | 40 | 3.60 | aborted | failed:slow_convergence | - | - | 5.352 | 9.589 | 12.492 | 1.500 | 16.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.07s |
| 90 | 45 | 4.05 | aborted | failed:slow_convergence | - | - | 8.237 | 18.048 | 21.728 | 0.646 | 12.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.51s exceeded cutoff=3.07s |
| 90 | 50 | 4.50 | aborted | failed:slow_convergence | - | - | 11.786 | 22.878 | 57.133 | 1.006 | 10.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.96s exceeded cutoff=3.46s |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 7.448 | 11.397 | 12.180 | 1.423 | 6.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.07s |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 16.389 | 30.849 | 40.758 | 1.292 | 11.5 | slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 90 | 65 | 5.85 | aborted | failed:slow_convergence | - | - | 15.603 | 32.344 | 46.982 | 1.402 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=6.30s exceeded cutoff=4.96s |
| 90 | 70 | 6.30 | aborted | failed:slow_convergence | - | - | 8.571 | 13.365 | 17.373 | 1.105 | 8.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.07s |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 15.900 | 31.992 | 48.661 | 1.173 | 7.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.07s |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 1.389 | 2.149 | 13.525 | 1.557 | 46.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.557m exceeded limit=1.500m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 2.076 | 8.251 | 9.030 | 1.802 | 73.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.802m exceeded limit=1.500m |
| 100 | 15 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 4.007 | 11.815 | 20.923 | 1.511 | 71.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.511m exceeded limit=1.500m |
| 100 | 20 | 2 | success | feasible | 0.767 | 4.700 | 3.278 | 9.116 | 19.383 | 1.247 | 30.3 | none | - |
| 100 | 25 | 2.50 | aborted | failed:slow_convergence | - | - | 4.637 | 12.476 | 14.084 | 1.049 | 26.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.50s exceeded cutoff=3.46s |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 4.912 | 7.768 | 8.754 | 1.108 | 23.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.10s exceeded cutoff=3.07s |
| 100 | 35 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 7.561 | 19.138 | 23.103 | 1.523 | 15.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.523m exceeded limit=1.500m |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 8.403 | 23.794 | 25.861 | 1.503 | 6.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.503m exceeded limit=1.500m |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 7.004 | 16.230 | 19.491 | 1.115 | 19.0 | slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 7.113 | 10.896 | 19.223 | 1.243 | 9.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.10s exceeded cutoff=3.07s |
| 100 | 55 | 5.50 | aborted | failed:slow_convergence | - | - | 15.101 | 31.931 | 35.666 | 1.169 | 17.6 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.30s |
| 100 | 60 | 6 | aborted | failed:track_limit_exceeded | - | - | 15.794 | 27.582 | 40.457 | 1.520 | 22.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.520m exceeded limit=1.500m |
| 100 | 65 | 6.50 | aborted | failed:slow_convergence | - | - | 8.363 | 11.730 | 18.579 | 1.340 | 6.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.50s exceeded cutoff=3.46s |
| 100 | 70 | 7 | aborted | failed:slow_convergence | - | - | 17.947 | 28.123 | 31.193 | 1.449 | 9.4 | slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.96s |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 10.821 | 21.851 | 28.660 | 1.400 | 7.7 | slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
