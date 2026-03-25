# Control-Interval Sweep Summary for 3 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 13 / 12 / 12
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 40 ms / H=25
- Feasibility context: feasible
- Control interval: 40 ms, Horizon: 25 (1 s)
- Score: 0.082
- Convergence time: 1.800 s
- Avg / P95 / Max solve: 1.946 / 2.302 / 64.744 ms
- Cart max displacement: 1.169 m
- Max force: 60.6 N

## Why This Won

- Ranked from 12 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 50 ms / H=30 with max solve time 21.204 ms.
- Smallest cart displacement among converged rows: 20 ms / H=75 with cart max 0.555 m.
- Feasible coverage is 0.080 of the explored grid; relaxed-feasible coverage is 0.080.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 40 ms / H=25 | feasible | 0.082 | 1.800 | 1.946 | 2.302 | 64.744 | 1.169 | 60.6 |
| 2 | 30 ms / H=30 | feasible | 0.118 | 1.920 | 1.403 | 1.449 | 62.547 | 1.034 | 80 |
| 3 | 50 ms / H=25 | feasible | 0.191 | 2.350 | 1.688 | 1.720 | 65.824 | 1.047 | 50.0 |
| 4 | 20 ms / H=55 | feasible | 0.291 | 2.320 | 2.095 | 2.443 | 59.424 | 1.156 | 41.5 |
| 5 | 30 ms / H=40 | feasible | 0.427 | 2.400 | 1.551 | 2.131 | 27.323 | 1.137 | 37.0 |
| 6 | 20 ms / H=45 | feasible | 0.445 | 2.380 | 1.848 | 2.805 | 53.185 | 1.100 | 80.0 |
| 7 | 30 ms / H=60 | feasible | 0.518 | 2.460 | 2.357 | 2.943 | 45.634 | 1.034 | 54.4 |
| 8 | 50 ms / H=30 | feasible | 0.600 | 2.650 | 1.843 | 2.243 | 21.204 | 0.846 | 43.5 |

## Failure / Exclusion Breakdown

- `failed_run`: 137
- `nonfinite_convergence`: 1
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 12

## Best By Specialty

- Fastest convergence: 40 ms / H=25 (1.800 s)
- Lowest P95 solve time: 30 ms / H=30 (1.449 ms)
- Smallest cart displacement: 20 ms / H=75 (0.555 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=55 | feasible | 0.291 | 2.320 | 2.443 | 1.156 |
| 30 | 30 ms / H=30 | feasible | 0.118 | 1.920 | 1.449 | 1.034 |
| 40 | 40 ms / H=25 | feasible | 0.082 | 1.800 | 2.302 | 1.169 |
| 50 | 50 ms / H=25 | feasible | 0.191 | 2.350 | 1.720 | 1.047 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 25 | 40 ms / H=25 | feasible | 0.082 | 1.800 | 2.302 | 1.169 |
| 30 | 30 ms / H=30 | feasible | 0.118 | 1.920 | 1.449 | 1.034 |
| 40 | 30 ms / H=40 | feasible | 0.427 | 2.400 | 2.131 | 1.137 |
| 45 | 20 ms / H=45 | feasible | 0.445 | 2.380 | 2.805 | 1.100 |
| 55 | 20 ms / H=55 | feasible | 0.291 | 2.320 | 2.443 | 1.156 |
| 60 | 30 ms / H=60 | feasible | 0.518 | 2.460 | 2.943 | 1.034 |
| 65 | 20 ms / H=65 | feasible | 0.727 | 2.640 | 3.338 | 0.967 |
| 70 | 20 ms / H=70 | feasible | 1 | 2.860 | 14.027 | 1.199 |
| 75 | 20 ms / H=75 | feasible | 0.691 | 2.560 | 4.008 | 0.555 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 0.527 | 1.207 | 13.452 | 1.200 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 1.364 | 3.946 | 23.611 | 1.189 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.93s exceeded cutoff=2.92s |
| 10 | 15 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 1.725 | 6.080 | 20.862 | 1.248 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.248m exceeded limit=1.200m |
| 10 | 20 | 0.20 | aborted | failed:slow_convergence | - | - | 2.689 | 9.116 | 53.953 | 1.109 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 2.899 | 8.049 | 57.443 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 3.184 | 10.909 | 21.920 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 10 | 35 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 4.346 | 16.287 | 25.356 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 5.363 | 17.084 | 56.957 | 1.228 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.228m exceeded limit=1.200m |
| 10 | 45 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 7.738 | 19.791 | 58.863 | 1.211 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.211m exceeded limit=1.200m |
| 10 | 50 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 6.987 | 18.455 | 51.550 | 1.220 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.220m exceeded limit=1.200m |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 10.121 | 20.192 | 97.852 | 1.202 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.202m exceeded limit=1.200m |
| 10 | 60 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 9.294 | 21.554 | 43.609 | 1.214 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.214m exceeded limit=1.200m |
| 10 | 65 | 0.65 | aborted | failed:track_limit_exceeded | - | - | 12.430 | 28.148 | 87.312 | 1.261 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.261m exceeded limit=1.200m |
| 10 | 70 | 0.70 | aborted | failed:slow_convergence | - | - | 5.929 | 16.302 | 56.386 | 0.697 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 75 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 13.942 | 31.234 | 77.513 | 1.215 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.215m exceeded limit=1.200m |
| 20 | 5 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 0.556 | 0.886 | 17.312 | 1.200 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 1.529 | 4.884 | 9.937 | 1.253 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.253m exceeded limit=1.200m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.728 | 4.303 | 10.895 | 1.367 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.367m exceeded limit=1.200m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 5.211 | 33.399 | 46.684 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 3.604 | 8.941 | 59.293 | 1.282 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.282m exceeded limit=1.200m |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 4.255 | 10.024 | 15.527 | 1.248 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.248m exceeded limit=1.200m |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 5.743 | 17.677 | 28.343 | 1.236 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.236m exceeded limit=1.200m |
| 20 | 40 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 7.951 | 21.007 | 42.543 | 1.419 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.419m exceeded limit=1.200m |
| 20 | 45 | 0.90 | success | feasible | 0.445 | 2.380 | 1.848 | 2.805 | 53.185 | 1.100 | 80.0 | none | - |
| 20 | 50 | 1 | aborted | failed:track_limit_exceeded | - | - | 7.857 | 19.595 | 76.816 | 1.208 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.208m exceeded limit=1.200m |
| 20 | 55 | 1.10 | success | feasible | 0.291 | 2.320 | 2.095 | 2.443 | 59.424 | 1.156 | 41.5 | none | - |
| 20 | 60 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 7.614 | 15.213 | 87.995 | 1.204 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.204m exceeded limit=1.200m |
| 20 | 65 | 1.30 | success | feasible | 0.727 | 2.640 | 2.723 | 3.338 | 68.210 | 0.967 | 50.9 | none | - |
| 20 | 70 | 1.40 | success | feasible | 1 | 2.860 | 5.644 | 14.027 | 80.992 | 1.199 | 80.0 | none | - |
| 20 | 75 | 1.50 | success | feasible | 0.691 | 2.560 | 2.979 | 4.008 | 67.570 | 0.555 | 62.7 | none | - |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 0.730 | 1.377 | 6.644 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.872 | 1.126 | 3.019 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 1.741 | 4.065 | 7.284 | 1.324 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.324m exceeded limit=1.200m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 3.453 | 13.611 | 27.308 | 1.252 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.252m exceeded limit=1.200m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 3.474 | 8.343 | 14.714 | 1.245 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.245m exceeded limit=1.200m |
| 30 | 30 | 0.90 | success | feasible | 0.118 | 1.920 | 1.403 | 1.449 | 62.547 | 1.034 | 80 | none | - |
| 30 | 35 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 4.891 | 12.846 | 68.244 | 1.226 | 61.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.226m exceeded limit=1.200m |
| 30 | 40 | 1.20 | success | feasible | 0.427 | 2.400 | 1.551 | 2.131 | 27.323 | 1.137 | 37.0 | none | - |
| 30 | 45 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 7.216 | 21.595 | 69.627 | 1.420 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.420m exceeded limit=1.200m |
| 30 | 50 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 6.973 | 19.647 | 55.867 | 1.236 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.236m exceeded limit=1.200m |
| 30 | 55 | 1.65 | aborted | failed:slow_convergence | - | - | 4.740 | 12.232 | 21.810 | 1.200 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 60 | 1.80 | success | feasible | 0.518 | 2.460 | 2.357 | 2.943 | 45.634 | 1.034 | 54.4 | none | - |
| 30 | 65 | 1.95 | success | feasible | 0.909 | 2.670 | 5.396 | 13.661 | 78.922 | 1.011 | 54.4 | none | - |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 10.013 | 22.717 | 63.134 | 1.146 | 51.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 14.421 | 27.426 | 96.237 | 1.200 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 1.265 | 3.221 | 14.768 | 1.167 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 5.563 | 14.418 | 56.669 | 1.293 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.293m exceeded limit=1.200m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 2.943 | 8.545 | 36.606 | 1.518 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.518m exceeded limit=1.200m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 3.704 | 11.528 | 21.557 | 1.234 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.234m exceeded limit=1.200m |
| 40 | 25 | 1 | success | feasible | 0.082 | 1.800 | 1.946 | 2.302 | 64.744 | 1.169 | 60.6 | none | - |
| 40 | 30 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 6.139 | 17.297 | 48.400 | 1.200 | 28.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 40 | 35 | 1.40 | aborted | failed:slow_convergence | - | - | 4.386 | 9.754 | 29.502 | 1.157 | 46.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 40 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 6.222 | 15.457 | 43.438 | 1.200 | 49.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 40 | 45 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 4.386 | 7.693 | 11.274 | 1.200 | 48.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 6.420 | 14.465 | 33.242 | 1.176 | 48.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 8.886 | 17.064 | 78.297 | 1.137 | 17.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 60 | 2.40 | success | nonfinite_convergence | - | - | 9.424 | 18.855 | 80.484 | 1.175 | 45.9 | none | - |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 10.627 | 25.893 | 56.296 | 0.930 | 20.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 10.454 | 21.351 | 33.295 | 1.200 | 21.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 75 | 3 | aborted | failed:track_limit_exceeded | - | - | 11.958 | 63.155 | 76.093 | 1.200 | 19.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 1.522 | 5.767 | 15.575 | 1.250 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.250m exceeded limit=1.200m |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 2.788 | 13.210 | 24.549 | 1.224 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.224m exceeded limit=1.200m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 2.587 | 7.816 | 9.043 | 1.246 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.246m exceeded limit=1.200m |
| 50 | 20 | 1 | aborted | failed:track_limit_exceeded | - | - | 3.594 | 10.645 | 16.936 | 1.723 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.723m exceeded limit=1.200m |
| 50 | 25 | 1.25 | success | feasible | 0.191 | 2.350 | 1.688 | 1.720 | 65.824 | 1.047 | 50.0 | none | - |
| 50 | 30 | 1.50 | success | feasible | 0.600 | 2.650 | 1.843 | 2.243 | 21.204 | 0.846 | 43.5 | none | - |
| 50 | 35 | 1.75 | aborted | failed:slow_convergence | - | - | 4.696 | 13.781 | 15.091 | 1.199 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 40 | 2 | aborted | failed:slow_convergence | - | - | 5.896 | 14.493 | 36.673 | 1.199 | 56.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 5.654 | 14.994 | 19.480 | 1.196 | 30.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 6.820 | 14.237 | 58.907 | 1.200 | 73.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 7.281 | 13.699 | 29.530 | 1.117 | 45.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 60 | 3 | aborted | failed:track_limit_exceeded | - | - | 7.069 | 13.542 | 20.101 | 1.200 | 17.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 50 | 65 | 3.25 | aborted | failed:track_limit_exceeded | - | - | 9.875 | 21.913 | 47.733 | 1.200 | 19.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 50 | 70 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 11.244 | 26.191 | 46.622 | 1.200 | 18.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 11.475 | 20.360 | 96.815 | 1.200 | 32.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.95s exceeded cutoff=2.92s |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.906 | 2.155 | 3.702 | 1.306 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.306m exceeded limit=1.200m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 2.062 | 5.715 | 9.495 | 1.206 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.206m exceeded limit=1.200m |
| 60 | 15 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 1.970 | 2.570 | 7.660 | 1.437 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.437m exceeded limit=1.200m |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 5.455 | 20.523 | 40.934 | 1.288 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.288m exceeded limit=1.200m |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 4.535 | 15.319 | 17.720 | 1.247 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.247m exceeded limit=1.200m |
| 60 | 30 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 4.618 | 9.204 | 25.447 | 1.200 | 39.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 60 | 35 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 7.902 | 16.614 | 19.659 | 1.200 | 23.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 60 | 40 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 8.761 | 19.767 | 74.472 | 1.202 | 21.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.202m exceeded limit=1.200m |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 9.026 | 19.789 | 35.600 | 0.966 | 50.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 8.210 | 16.359 | 19.882 | 1.107 | 38.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 55 | 3.30 | aborted | failed:track_limit_exceeded | - | - | 7.242 | 16.407 | 17.933 | 1.200 | 19.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 6.987 | 14.366 | 17.950 | 1.140 | 21.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 65 | 3.90 | aborted | failed:track_limit_exceeded | - | - | 16.045 | 30.909 | 32.882 | 1.200 | 17.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 60 | 70 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 10.898 | 20.565 | 45.043 | 1.200 | 16.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 16.411 | 28.472 | 97.761 | 0.999 | 30.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 2.747 | 17.049 | 22.740 | 1.271 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.271m exceeded limit=1.200m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 4.373 | 12.269 | 34.090 | 1.267 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.267m exceeded limit=1.200m |
| 70 | 15 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 8.690 | 32.481 | 46.473 | 1.227 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.227m exceeded limit=1.200m |
| 70 | 20 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 6.183 | 18.963 | 67.961 | 1.202 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.202m exceeded limit=1.200m |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 6.692 | 17.695 | 27.291 | 1.285 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.285m exceeded limit=1.200m |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 8.090 | 20.565 | 70.867 | 1.200 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 7.452 | 22.068 | 27.430 | 1.200 | 20.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 70 | 40 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 11.303 | 23.732 | 47.161 | 1.589 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.589m exceeded limit=1.200m |
| 70 | 45 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 11.079 | 21.701 | 74.420 | 1.329 | 78.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.329m exceeded limit=1.200m |
| 70 | 50 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 10.822 | 20.499 | 25.651 | 1.200 | 13.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 70 | 55 | 3.85 | aborted | failed:track_limit_exceeded | - | - | 7.380 | 11.854 | 12.913 | 1.200 | 21.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 13.547 | 23.508 | 75.288 | 1.200 | 17.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 17.574 | 35.715 | 62.498 | 1.200 | 26.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 70 | 4.90 | aborted | failed:track_limit_exceeded | - | - | 11.113 | 17.416 | 17.933 | 1.200 | 20.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 70 | 75 | 5.25 | aborted | failed:track_limit_exceeded | - | - | 15.963 | 37.675 | 44.441 | 1.200 | 17.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 1.113 | 2.242 | 2.967 | 1.201 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.201m exceeded limit=1.200m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 2.012 | 3.540 | 5.328 | 1.469 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.469m exceeded limit=1.200m |
| 80 | 15 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 3.257 | 9.092 | 10.329 | 1.349 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.349m exceeded limit=1.200m |
| 80 | 20 | 1.60 | aborted | failed:slow_convergence | - | - | 4.677 | 14.527 | 19.470 | 0.795 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 25 | 2 | aborted | failed:track_limit_exceeded | - | - | 4.178 | 11.517 | 13.723 | 1.279 | 58.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.279m exceeded limit=1.200m |
| 80 | 30 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 5.016 | 11.842 | 12.326 | 1.202 | 20.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.202m exceeded limit=1.200m |
| 80 | 35 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 10.570 | 24.240 | 133.463 | 1.695 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.695m exceeded limit=1.200m |
| 80 | 40 | 3.20 | aborted | failed:track_limit_exceeded | - | - | 11.431 | 27.822 | 70.807 | 1.759 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.759m exceeded limit=1.200m |
| 80 | 45 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 7.767 | 14.012 | 18.923 | 1.200 | 18.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 80 | 50 | 4 | aborted | failed:track_limit_exceeded | - | - | 11.627 | 33.740 | 73.604 | 1.200 | 15.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 80 | 55 | 4.40 | aborted | failed:track_limit_exceeded | - | - | 17.067 | 34.211 | 97.194 | 1.200 | 16.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 80 | 60 | 4.80 | aborted | failed:track_limit_exceeded | - | - | 17.249 | 34.758 | 38.779 | 1.200 | 20.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 80 | 65 | 5.20 | aborted | failed:track_limit_exceeded | - | - | 17.882 | 57.981 | 68.424 | 1.200 | 19.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 80 | 70 | 5.60 | aborted | failed:track_limit_exceeded | - | - | 14.056 | 26.853 | 28.199 | 1.200 | 19.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 80 | 75 | 6 | aborted | failed:track_limit_exceeded | - | - | 12.994 | 26.957 | 38.050 | 1.200 | 14.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 1.996 | 4.294 | 17.972 | 1.499 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.499m exceeded limit=1.200m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 3.314 | 8.529 | 14.882 | 1.280 | 74.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.280m exceeded limit=1.200m |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 3.752 | 10.923 | 13.498 | 1.233 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.233m exceeded limit=1.200m |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 7.543 | 11.414 | 70.811 | 1.342 | 78.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.342m exceeded limit=1.200m |
| 90 | 25 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 5.171 | 12.218 | 15.177 | 1.200 | 11.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 30 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 7.345 | 15.373 | 21.178 | 1.244 | 41.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.244m exceeded limit=1.200m |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 7.113 | 11.880 | 22.049 | 1.170 | 47.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 6.297 | 11.164 | 15.610 | 1.200 | 14.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 10.897 | 35.323 | 45.676 | 1.200 | 20.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 10.280 | 20.764 | 79.823 | 1.505 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.505m exceeded limit=1.200m |
| 90 | 55 | 4.95 | aborted | failed:track_limit_exceeded | - | - | 18.263 | 32.827 | 77.661 | 1.200 | 30.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 60 | 5.40 | aborted | failed:track_limit_exceeded | - | - | 13.044 | 26.937 | 31.233 | 1.200 | 21.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 12.477 | 17.701 | 18.304 | 1.200 | 11.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 70 | 6.30 | aborted | failed:track_limit_exceeded | - | - | 17.044 | 35.295 | 52.750 | 1.200 | 21.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 75 | 6.75 | aborted | failed:track_limit_exceeded | - | - | 22.681 | 67.646 | 82.867 | 1.200 | 17.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 5 | 0.50 | aborted | failed:slow_convergence | - | - | 1.324 | 2.882 | 14.322 | 0.904 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 1.589 | 2.470 | 3.640 | 1.373 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.373m exceeded limit=1.200m |
| 100 | 15 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 3.643 | 10.221 | 14.893 | 1.475 | 65.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.475m exceeded limit=1.200m |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 4.769 | 14.999 | 31.595 | 1.162 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 25 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 5.127 | 10.334 | 16.025 | 1.231 | 15.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.231m exceeded limit=1.200m |
| 100 | 30 | 3 | aborted | failed:track_limit_exceeded | - | - | 8.361 | 15.776 | 20.950 | 1.237 | 21.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.237m exceeded limit=1.200m |
| 100 | 35 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 7.635 | 16.132 | 20.744 | 1.200 | 13.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 10.325 | 21.906 | 26.271 | 1.200 | 22.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 10.272 | 23.225 | 39.725 | 0.726 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 50 | 5 | aborted | failed:track_limit_exceeded | - | - | 8.847 | 16.268 | 20.661 | 1.200 | 16.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 22.664 | 67.397 | 78.265 | 1.200 | 20.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 60 | 6 | aborted | failed:track_limit_exceeded | - | - | 16.305 | 30.855 | 32.399 | 1.200 | 10.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 18.472 | 42.781 | 52.888 | 1.200 | 22.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 70 | 7 | aborted | failed:track_limit_exceeded | - | - | 10.359 | 16.916 | 17.516 | 1.200 | 19.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 75 | 7.50 | aborted | failed:track_limit_exceeded | - | - | 24.212 | 71.711 | 80.045 | 1.200 | 15.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
