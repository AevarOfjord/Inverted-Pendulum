# Control-Interval Sweep Summary for 3 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 11 / 11 / 11
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 40 ms / H=25
- Feasibility context: feasible
- Control interval: 40 ms, Horizon: 25 (1 s)
- Score: 0.060
- Convergence time: 1.800 s
- Avg / P95 / Max solve: 1.152 / 1.448 / 6.758 ms
- Cart max displacement: 1.169 m
- Max force: 60.6 N

## Why This Won

- Ranked from 11 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 30 ms / H=30 with max solve time 1.154 ms.
- Smallest cart displacement among converged rows: 20 ms / H=75 with cart max 0.555 m.
- Feasible coverage is 0.073 of the explored grid; relaxed-feasible coverage is 0.073.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 40 ms / H=25 | feasible | 0.060 | 1.800 | 1.152 | 1.448 | 6.758 | 1.169 | 60.6 |
| 2 | 30 ms / H=30 | feasible | 0.100 | 1.920 | 0.838 | 1.052 | 1.154 | 1.034 | 80 |
| 3 | 50 ms / H=25 | feasible | 0.210 | 2.350 | 1.128 | 1.317 | 3.206 | 1.047 | 50.0 |
| 4 | 20 ms / H=55 | feasible | 0.320 | 2.320 | 1.476 | 1.794 | 2.840 | 1.156 | 41.5 |
| 5 | 20 ms / H=45 | feasible | 0.430 | 2.380 | 1.199 | 1.483 | 1.873 | 1.100 | 80.0 |
| 6 | 30 ms / H=40 | feasible | 0.470 | 2.400 | 1.222 | 1.449 | 17.200 | 1.137 | 37.0 |
| 7 | 30 ms / H=60 | feasible | 0.630 | 2.460 | 2.254 | 3.695 | 49.047 | 1.034 | 54.4 |
| 8 | 50 ms / H=30 | feasible | 0.720 | 2.650 | 1.457 | 2.218 | 3.684 | 0.846 | 43.5 |

## Failure / Exclusion Breakdown

- `failed_run`: 139
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 11

## Best By Specialty

- Fastest convergence: 40 ms / H=25 (1.800 s)
- Lowest P95 solve time: 30 ms / H=30 (1.052 ms)
- Smallest cart displacement: 20 ms / H=75 (0.555 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=55 | feasible | 0.320 | 2.320 | 1.794 | 1.156 |
| 30 | 30 ms / H=30 | feasible | 0.100 | 1.920 | 1.052 | 1.034 |
| 40 | 40 ms / H=25 | feasible | 0.060 | 1.800 | 1.448 | 1.169 |
| 50 | 50 ms / H=25 | feasible | 0.210 | 2.350 | 1.317 | 1.047 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 25 | 40 ms / H=25 | feasible | 0.060 | 1.800 | 1.448 | 1.169 |
| 30 | 30 ms / H=30 | feasible | 0.100 | 1.920 | 1.052 | 1.034 |
| 40 | 30 ms / H=40 | feasible | 0.470 | 2.400 | 1.449 | 1.137 |
| 45 | 20 ms / H=45 | feasible | 0.430 | 2.380 | 1.483 | 1.100 |
| 55 | 20 ms / H=55 | feasible | 0.320 | 2.320 | 1.794 | 1.156 |
| 60 | 30 ms / H=60 | feasible | 0.630 | 2.460 | 3.695 | 1.034 |
| 65 | 20 ms / H=65 | feasible | 0.800 | 2.640 | 2.480 | 0.967 |
| 75 | 20 ms / H=75 | feasible | 0.790 | 2.560 | 4.093 | 0.555 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 0.323 | 0.445 | 2.192 | 1.200 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 0.604 | 0.990 | 5.994 | 1.189 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.80s |
| 10 | 15 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 0.966 | 1.472 | 13.095 | 1.248 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.248m exceeded limit=1.200m |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 1.780 | 2.828 | 39.630 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 1.224 | 2.060 | 5.041 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.775 | 2.963 | 8.026 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 10 | 35 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 2.265 | 4.029 | 13.542 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 2.701 | 5.516 | 10.577 | 1.228 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.228m exceeded limit=1.200m |
| 10 | 45 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 5.143 | 14.408 | 28.680 | 1.211 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.211m exceeded limit=1.200m |
| 10 | 50 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 4.032 | 8.881 | 12.386 | 1.220 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.220m exceeded limit=1.200m |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 5.262 | 11.132 | 14.976 | 1.202 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.202m exceeded limit=1.200m |
| 10 | 60 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 5.411 | 9.684 | 16.350 | 1.214 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.214m exceeded limit=1.200m |
| 10 | 65 | 0.65 | aborted | failed:track_limit_exceeded | - | - | 6.759 | 13.867 | 15.540 | 1.261 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.261m exceeded limit=1.200m |
| 10 | 70 | 0.70 | aborted | failed:slow_convergence | - | - | 3.173 | 5.972 | 10.364 | 0.697 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 75 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 7.818 | 17.402 | 21.997 | 1.215 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.215m exceeded limit=1.200m |
| 20 | 5 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 0.371 | 0.618 | 4.350 | 1.200 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 1.200 | 1.777 | 25.822 | 1.253 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.253m exceeded limit=1.200m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.151 | 2.397 | 4.109 | 1.367 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.367m exceeded limit=1.200m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 2.154 | 8.051 | 22.911 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 2.020 | 3.444 | 12.595 | 1.282 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.282m exceeded limit=1.200m |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 3.017 | 5.929 | 15.769 | 1.248 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.248m exceeded limit=1.200m |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 2.587 | 6.195 | 10.463 | 1.236 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.236m exceeded limit=1.200m |
| 20 | 40 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 4.423 | 8.495 | 30.317 | 1.419 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.419m exceeded limit=1.200m |
| 20 | 45 | 0.90 | success | feasible | 0.430 | 2.380 | 1.199 | 1.483 | 1.873 | 1.100 | 80.0 | none | - |
| 20 | 50 | 1 | aborted | failed:track_limit_exceeded | - | - | 3.951 | 8.548 | 14.002 | 1.208 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.208m exceeded limit=1.200m |
| 20 | 55 | 1.10 | success | feasible | 0.320 | 2.320 | 1.476 | 1.794 | 2.840 | 1.156 | 41.5 | none | - |
| 20 | 60 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 4.046 | 7.751 | 12.209 | 1.204 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.204m exceeded limit=1.200m |
| 20 | 65 | 1.30 | success | feasible | 0.800 | 2.640 | 1.946 | 2.480 | 43.555 | 0.967 | 50.9 | none | - |
| 20 | 70 | 1.40 | aborted | failed:slow_convergence | - | - | 3.465 | 6.538 | 9.887 | 1.199 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 20 | 75 | 1.50 | success | feasible | 0.790 | 2.560 | 2.487 | 4.093 | 25.877 | 0.555 | 62.7 | none | - |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 0.383 | 0.445 | 4.489 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.673 | 0.889 | 0.923 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 1.544 | 3.472 | 4.217 | 1.324 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.324m exceeded limit=1.200m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 1.327 | 2.673 | 3.603 | 1.252 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.252m exceeded limit=1.200m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 2.320 | 4.831 | 9.924 | 1.245 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.245m exceeded limit=1.200m |
| 30 | 30 | 0.90 | success | feasible | 0.100 | 1.920 | 0.838 | 1.052 | 1.154 | 1.034 | 80 | none | - |
| 30 | 35 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 2.472 | 5.603 | 9.411 | 1.226 | 61.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.226m exceeded limit=1.200m |
| 30 | 40 | 1.20 | success | feasible | 0.470 | 2.400 | 1.222 | 1.449 | 17.200 | 1.137 | 37.0 | none | - |
| 30 | 45 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 4.339 | 8.549 | 10.934 | 1.420 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.420m exceeded limit=1.200m |
| 30 | 50 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 3.416 | 5.002 | 33.384 | 1.236 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.236m exceeded limit=1.200m |
| 30 | 55 | 1.65 | aborted | failed:slow_convergence | - | - | 2.899 | 6.100 | 9.783 | 1.200 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 60 | 1.80 | success | feasible | 0.630 | 2.460 | 2.254 | 3.695 | 49.047 | 1.034 | 54.4 | none | - |
| 30 | 65 | 1.95 | success | feasible | 0.970 | 2.670 | 2.395 | 3.759 | 12.739 | 1.011 | 54.4 | none | - |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 5.850 | 12.165 | 16.107 | 1.146 | 51.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 30 | 75 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 8.638 | 16.684 | 66.348 | 1.345 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.345m exceeded limit=1.200m |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 0.633 | 0.887 | 7.437 | 1.167 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.68s exceeded cutoff=3.65s |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 1.132 | 1.650 | 3.784 | 1.293 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.293m exceeded limit=1.200m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 1.296 | 2.309 | 3.055 | 1.518 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.518m exceeded limit=1.200m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 2.260 | 4.016 | 8.559 | 1.234 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.234m exceeded limit=1.200m |
| 40 | 25 | 1 | success | feasible | 0.060 | 1.800 | 1.152 | 1.448 | 6.758 | 1.169 | 60.6 | none | - |
| 40 | 30 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 2.348 | 3.086 | 9.306 | 1.200 | 28.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 40 | 35 | 1.40 | aborted | failed:slow_convergence | - | - | 2.582 | 4.136 | 7.594 | 1.157 | 46.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 40 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 3.348 | 5.017 | 10.589 | 1.200 | 49.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 40 | 45 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 3.418 | 6.022 | 10.255 | 1.200 | 48.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 3.950 | 7.445 | 14.709 | 1.176 | 48.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.68s exceeded cutoff=3.65s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 4.446 | 8.262 | 12.068 | 1.137 | 17.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.92s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 4.913 | 9.505 | 13.404 | 1.175 | 45.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.68s exceeded cutoff=3.65s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 5.582 | 10.851 | 15.320 | 0.970 | 50.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.68s exceeded cutoff=3.65s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 5.846 | 9.650 | 14.252 | 1.200 | 21.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 75 | 3 | aborted | failed:track_limit_exceeded | - | - | 6.740 | 11.863 | 12.605 | 1.200 | 19.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 0.671 | 0.879 | 4.355 | 1.250 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.250m exceeded limit=1.200m |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 1.215 | 1.903 | 2.377 | 1.224 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.224m exceeded limit=1.200m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 2.111 | 8.134 | 10.097 | 1.246 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.246m exceeded limit=1.200m |
| 50 | 20 | 1 | aborted | failed:track_limit_exceeded | - | - | 2.220 | 4.251 | 10.914 | 1.723 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.723m exceeded limit=1.200m |
| 50 | 25 | 1.25 | success | feasible | 0.210 | 2.350 | 1.128 | 1.317 | 3.206 | 1.047 | 50.0 | none | - |
| 50 | 30 | 1.50 | success | feasible | 0.720 | 2.650 | 1.457 | 2.218 | 3.684 | 0.846 | 43.5 | none | - |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 3.028 | 5.357 | 28.349 | 1.602 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.602m exceeded limit=1.200m |
| 50 | 40 | 2 | aborted | failed:slow_convergence | - | - | 3.841 | 6.372 | 12.287 | 1.199 | 56.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.65s exceeded cutoff=3.65s |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 3.372 | 7.994 | 11.737 | 1.196 | 30.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.95s exceeded cutoff=2.92s |
| 50 | 50 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 3.767 | 6.977 | 10.727 | 1.374 | 73.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.374m exceeded limit=1.200m |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 6.105 | 11.930 | 14.172 | 1.117 | 45.4 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=3.65s |
| 50 | 60 | 3 | aborted | failed:track_limit_exceeded | - | - | 4.916 | 7.520 | 7.543 | 1.200 | 17.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 50 | 65 | 3.25 | aborted | failed:track_limit_exceeded | - | - | 5.841 | 12.232 | 13.661 | 1.200 | 19.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 50 | 70 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 5.510 | 8.959 | 10.858 | 1.200 | 18.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 6.185 | 10.575 | 12.078 | 1.200 | 36.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.65s exceeded cutoff=3.65s |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.847 | 2.391 | 2.771 | 1.306 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.306m exceeded limit=1.200m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 1.510 | 4.378 | 9.104 | 1.206 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.206m exceeded limit=1.200m |
| 60 | 15 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 1.314 | 2.260 | 2.565 | 1.437 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.437m exceeded limit=1.200m |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 2.830 | 6.735 | 13.542 | 1.288 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.288m exceeded limit=1.200m |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 2.068 | 4.632 | 4.955 | 1.247 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.247m exceeded limit=1.200m |
| 60 | 30 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 2.305 | 2.993 | 3.629 | 1.200 | 39.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 60 | 35 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 2.581 | 4.588 | 7.054 | 1.200 | 23.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 60 | 40 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 3.902 | 7.349 | 9.920 | 1.202 | 21.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.202m exceeded limit=1.200m |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 4.774 | 8.621 | 10.118 | 1.017 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.66s exceeded cutoff=3.65s |
| 60 | 50 | 3 | aborted | failed:track_limit_exceeded | - | - | 5.477 | 10.106 | 15.397 | 1.284 | 44.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.284m exceeded limit=1.200m |
| 60 | 55 | 3.30 | aborted | failed:track_limit_exceeded | - | - | 4.698 | 10.196 | 13.663 | 1.200 | 19.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 4.063 | 6.150 | 7.645 | 1.140 | 42.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.66s exceeded cutoff=3.65s |
| 60 | 65 | 3.90 | aborted | failed:track_limit_exceeded | - | - | 9.353 | 21.572 | 23.152 | 1.200 | 17.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 60 | 70 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 7.658 | 14.378 | 14.817 | 1.200 | 16.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 10.010 | 16.505 | 17.422 | 0.999 | 30.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 0.767 | 1.337 | 1.680 | 1.271 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.271m exceeded limit=1.200m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 1.765 | 4.129 | 4.678 | 1.267 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.267m exceeded limit=1.200m |
| 70 | 15 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 2.037 | 4.618 | 6.753 | 1.227 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.227m exceeded limit=1.200m |
| 70 | 20 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 3.947 | 12.157 | 16.286 | 1.202 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.202m exceeded limit=1.200m |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 2.825 | 5.039 | 7.055 | 1.285 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.285m exceeded limit=1.200m |
| 70 | 30 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 4.386 | 9.044 | 9.292 | 1.774 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.774m exceeded limit=1.200m |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 3.548 | 5.409 | 5.455 | 1.200 | 20.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 7.054 | 11.780 | 17.156 | 0.833 | 64.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 6.481 | 12.601 | 15.922 | 1.189 | 78.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.71s exceeded cutoff=3.65s |
| 70 | 50 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 4.501 | 5.943 | 6.523 | 1.200 | 13.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 70 | 55 | 3.85 | aborted | failed:track_limit_exceeded | - | - | 5.684 | 13.811 | 15.583 | 1.200 | 21.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 8.955 | 16.688 | 22.905 | 1.200 | 17.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 9.671 | 18.116 | 19.585 | 1.200 | 26.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 70 | 4.90 | aborted | failed:track_limit_exceeded | - | - | 7.879 | 13.671 | 16.885 | 1.200 | 20.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 70 | 75 | 5.25 | aborted | failed:track_limit_exceeded | - | - | 6.803 | 10.161 | 11.575 | 1.200 | 17.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 0.566 | 0.694 | 0.787 | 1.201 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.201m exceeded limit=1.200m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 1.423 | 2.091 | 2.347 | 1.469 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.469m exceeded limit=1.200m |
| 80 | 15 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 2.227 | 5.358 | 7.570 | 1.349 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.349m exceeded limit=1.200m |
| 80 | 20 | 1.60 | aborted | failed:slow_convergence | - | - | 2.791 | 6.135 | 8.365 | 0.795 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 25 | 2 | aborted | failed:track_limit_exceeded | - | - | 2.491 | 3.876 | 5.821 | 1.279 | 58.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.279m exceeded limit=1.200m |
| 80 | 30 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 3.411 | 6.653 | 8.066 | 1.202 | 20.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.202m exceeded limit=1.200m |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 5.251 | 10.825 | 22.146 | 1.045 | 39.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.92s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 5.010 | 7.893 | 12.904 | 1.125 | 40.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 45 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 4.228 | 5.695 | 6.312 | 1.200 | 18.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 80 | 50 | 4 | aborted | failed:track_limit_exceeded | - | - | 4.780 | 6.521 | 7.836 | 1.200 | 15.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 80 | 55 | 4.40 | aborted | failed:track_limit_exceeded | - | - | 9.849 | 16.890 | 31.556 | 1.200 | 16.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 80 | 60 | 4.80 | aborted | failed:track_limit_exceeded | - | - | 12.776 | 19.528 | 35.046 | 1.200 | 20.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 80 | 65 | 5.20 | aborted | failed:track_limit_exceeded | - | - | 6.857 | 10.087 | 10.328 | 1.200 | 19.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 80 | 70 | 5.60 | aborted | failed:track_limit_exceeded | - | - | 8.942 | 15.589 | 17.160 | 1.200 | 19.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 80 | 75 | 6 | aborted | failed:track_limit_exceeded | - | - | 8.849 | 15.245 | 15.671 | 1.200 | 14.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 1.036 | 1.887 | 5.389 | 1.499 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.499m exceeded limit=1.200m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 1.868 | 3.478 | 3.856 | 1.280 | 74.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.280m exceeded limit=1.200m |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 1.772 | 2.408 | 3.389 | 1.233 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.233m exceeded limit=1.200m |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 2.522 | 4.442 | 4.852 | 1.342 | 78.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.342m exceeded limit=1.200m |
| 90 | 25 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 4.128 | 8.617 | 8.739 | 1.200 | 11.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 30 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 4.117 | 6.196 | 6.929 | 1.244 | 41.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.244m exceeded limit=1.200m |
| 90 | 35 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 5.949 | 11.773 | 20.995 | 1.286 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.286m exceeded limit=1.200m |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 4.237 | 5.099 | 5.112 | 1.200 | 14.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 5.107 | 8.769 | 11.646 | 1.200 | 20.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 90 | 50 | 4.50 | aborted | failed:slow_convergence | - | - | 5.755 | 10.074 | 13.545 | 1.200 | 23.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 9.264 | 15.557 | 16.697 | 1.200 | 30.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 60 | 5.40 | aborted | failed:track_limit_exceeded | - | - | 7.668 | 14.762 | 18.841 | 1.200 | 21.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 8.252 | 9.922 | 9.948 | 1.200 | 11.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 70 | 6.30 | aborted | failed:track_limit_exceeded | - | - | 7.961 | 13.010 | 15.774 | 1.200 | 21.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 75 | 6.75 | aborted | failed:track_limit_exceeded | - | - | 6.180 | 9.842 | 10.333 | 1.200 | 17.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 5 | 0.50 | aborted | failed:slow_convergence | - | - | 0.749 | 0.831 | 4.055 | 0.904 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 1.348 | 1.871 | 3.999 | 1.373 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.373m exceeded limit=1.200m |
| 100 | 15 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 2.568 | 5.552 | 5.858 | 1.475 | 65.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.475m exceeded limit=1.200m |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 2.426 | 3.811 | 5.505 | 1.195 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.70s exceeded cutoff=3.65s |
| 100 | 25 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 4.308 | 9.527 | 11.509 | 1.231 | 15.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.231m exceeded limit=1.200m |
| 100 | 30 | 3 | aborted | failed:track_limit_exceeded | - | - | 5.009 | 9.332 | 11.508 | 1.237 | 21.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.237m exceeded limit=1.200m |
| 100 | 35 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 5.046 | 10.670 | 14.275 | 1.200 | 13.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 5.960 | 10.421 | 12.497 | 1.200 | 22.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 4.995 | 9.263 | 18.354 | 0.726 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 50 | 5 | aborted | failed:track_limit_exceeded | - | - | 6.542 | 8.414 | 8.582 | 1.200 | 16.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 9.389 | 22.772 | 31.924 | 1.200 | 20.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 60 | 6 | aborted | failed:track_limit_exceeded | - | - | 8.377 | 11.506 | 11.817 | 1.200 | 10.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 10.631 | 16.089 | 16.887 | 1.200 | 22.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 70 | 7 | aborted | failed:track_limit_exceeded | - | - | 9.988 | 16.331 | 20.273 | 1.200 | 19.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 75 | 7.50 | aborted | failed:track_limit_exceeded | - | - | 11.765 | 26.634 | 38.654 | 1.200 | 15.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
