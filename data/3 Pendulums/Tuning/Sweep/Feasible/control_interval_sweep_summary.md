# Control-Interval Sweep Summary for 3 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 10 / 7 / 1
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 50 ms / H=25
- Feasibility context: feasible
- Control interval: 50 ms, Horizon: 25 (1.25 s)
- Score: 0
- Convergence time: 2.350 s
- Avg / P95 / Max solve: 1.040 / 1.381 / 30.550 ms
- Cart max displacement: 1.047 m
- Max force: 50.0 N

## Why This Won

- Ranked from 1 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 50 ms / H=25 with max solve time 30.550 ms.
- Smallest cart displacement among converged rows: 20 ms / H=75 with cart max 0.555 m.
- Feasible coverage is 0.007 of the explored grid; relaxed-feasible coverage is 0.007.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 ms / H=25 | feasible | 0 | 2.350 | 1.040 | 1.381 | 30.550 | 1.047 | 50.0 |

## Failure / Exclusion Breakdown

- `failed_run`: 140
- `nonfinite_convergence`: 3
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 6
- `feasible`: 1

## Best By Specialty

- Fastest convergence: 50 ms / H=25 (2.350 s)
- Lowest P95 solve time: 50 ms / H=25 (1.381 ms)
- Smallest cart displacement: 20 ms / H=75 (0.555 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=55 | deadline_missed | - | 2.340 | 2.546 | 1.156 |
| 30 | 30 ms / H=60 | deadline_missed | - | 2.460 | 2.707 | 1.034 |
| 40 | 40 ms / H=25 | deadline_missed | - | 1.800 | 2.246 | 1.169 |
| 50 | 50 ms / H=25 | feasible | 0 | 2.350 | 1.381 | 1.047 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 40 ms / H=5 | nonfinite_convergence | - | - | 0.627 | 32.649 |
| 25 | 50 ms / H=25 | feasible | 0 | 2.350 | 1.381 | 1.047 |
| 35 | 40 ms / H=35 | nonfinite_convergence | - | - | 2.995 | 1.157 |
| 45 | 20 ms / H=45 | deadline_missed | - | 2.380 | 2.260 | 1.100 |
| 55 | 20 ms / H=55 | deadline_missed | - | 2.340 | 2.546 | 1.156 |
| 60 | 30 ms / H=60 | deadline_missed | - | 2.460 | 2.707 | 1.034 |
| 65 | 30 ms / H=65 | deadline_missed | - | 2.670 | 4.205 | 1.011 |
| 75 | 20 ms / H=75 | deadline_missed | - | 2.560 | 3.702 | 0.555 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 1.182 | 4.362 | 31.292 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 10 | 10 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 1.459 | 3.982 | 27.378 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 10 | 15 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 2.589 | 7.852 | 86.713 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 3.415 | 8.886 | 42.875 | 1.217 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.217m exceeded limit=1.200m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 3.040 | 9.828 | 38.028 | 1.218 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.218m exceeded limit=1.200m |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 5.180 | 14.443 | 63.292 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 10 | 35 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 4.145 | 10.412 | 54.101 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 6.922 | 18.565 | 80.179 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 10 | 45 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 6.826 | 21.550 | 48.901 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 10 | 50 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 10.627 | 45.675 | 70.977 | 1.230 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.230m exceeded limit=1.200m |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 11.607 | 32.728 | 108.268 | 1.233 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.233m exceeded limit=1.200m |
| 10 | 60 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 10.464 | 30.621 | 83.442 | 1.240 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.240m exceeded limit=1.200m |
| 10 | 65 | 0.65 | aborted | failed:track_limit_exceeded | - | - | 12.286 | 30.326 | 37.722 | 1.206 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.206m exceeded limit=1.200m |
| 10 | 70 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 13.610 | 43.393 | 149.141 | 1.210 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.210m exceeded limit=1.200m |
| 10 | 75 | 0.75 | aborted | failed:slow_convergence | - | - | 6.893 | 18.894 | 93.033 | 0.874 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 20 | 5 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 0.685 | 2.246 | 4.602 | 1.200 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 2.504 | 4.259 | 69.913 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 2.488 | 8.342 | 15.212 | 1.367 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.367m exceeded limit=1.200m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 3.715 | 7.616 | 65.444 | 1.380 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.380m exceeded limit=1.200m |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 3.959 | 10.358 | 52.189 | 1.421 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.421m exceeded limit=1.200m |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 7.220 | 23.595 | 98.898 | 1.349 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.349m exceeded limit=1.200m |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 11.518 | 47.871 | 125.077 | 1.201 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.201m exceeded limit=1.200m |
| 20 | 40 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 7.503 | 17.154 | 67.128 | 1.268 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.268m exceeded limit=1.200m |
| 20 | 45 | 0.90 | success | deadline_missed | - | 2.380 | 1.769 | 2.260 | 39.283 | 1.100 | 80.0 | none | - |
| 20 | 50 | 1 | aborted | failed:track_limit_exceeded | - | - | 7.087 | 14.726 | 77.847 | 1.202 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.202m exceeded limit=1.200m |
| 20 | 55 | 1.10 | success | deadline_missed | - | 2.340 | 2.237 | 2.546 | 58.540 | 1.156 | 41.5 | none | - |
| 20 | 60 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 9.272 | 19.738 | 102.897 | 1.206 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.206m exceeded limit=1.200m |
| 20 | 65 | 1.30 | aborted | failed:track_limit_exceeded | - | - | 11.041 | 27.364 | 98.372 | 1.302 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.302m exceeded limit=1.200m |
| 20 | 70 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 12.749 | 45.285 | 118.585 | 1.233 | 77.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.233m exceeded limit=1.200m |
| 20 | 75 | 1.50 | success | deadline_missed | - | 2.560 | 2.819 | 3.702 | 50.338 | 0.555 | 62.7 | none | - |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 1.172 | 1.747 | 22.415 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.056 | 2.622 | 2.853 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 2.578 | 7.665 | 18.242 | 1.324 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.324m exceeded limit=1.200m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 2.466 | 5.983 | 10.067 | 1.252 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.252m exceeded limit=1.200m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 6.270 | 19.876 | 83.334 | 1.303 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.303m exceeded limit=1.200m |
| 30 | 30 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 6.031 | 18.766 | 86.999 | 1.406 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.406m exceeded limit=1.200m |
| 30 | 35 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 6.424 | 18.076 | 58.258 | 1.337 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.337m exceeded limit=1.200m |
| 30 | 40 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 8.416 | 27.113 | 54.508 | 1.285 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.285m exceeded limit=1.200m |
| 30 | 45 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 8.900 | 22.641 | 91.045 | 1.223 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.223m exceeded limit=1.200m |
| 30 | 50 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 4.627 | 7.910 | 14.795 | 1.236 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.236m exceeded limit=1.200m |
| 30 | 55 | 1.65 | aborted | failed:slow_convergence | - | - | 6.564 | 16.778 | 70.252 | 1.200 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 60 | 1.80 | success | deadline_missed | - | 2.460 | 2.312 | 2.707 | 62.383 | 1.034 | 54.4 | none | - |
| 30 | 65 | 1.95 | success | deadline_missed | - | 2.670 | 2.731 | 4.205 | 56.071 | 1.011 | 54.4 | none | - |
| 30 | 70 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 15.743 | 65.892 | 140.529 | 1.202 | 56.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.202m exceeded limit=1.200m |
| 30 | 75 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 11.786 | 35.191 | 81.806 | 1.207 | 60.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.207m exceeded limit=1.200m |
| 40 | 5 | 0.20 | success | nonfinite_convergence | - | - | 0.446 | 0.627 | 2.249 | 32.649 | 80 | none | - |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 1.899 | 3.457 | 4.043 | 1.293 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.293m exceeded limit=1.200m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 2.434 | 5.457 | 16.536 | 1.518 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.518m exceeded limit=1.200m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 3.323 | 4.817 | 23.260 | 1.234 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.234m exceeded limit=1.200m |
| 40 | 25 | 1 | success | deadline_missed | - | 1.800 | 1.753 | 2.246 | 41.582 | 1.169 | 60.6 | none | - |
| 40 | 30 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 4.845 | 12.995 | 22.384 | 1.200 | 28.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 40 | 35 | 1.40 | success | nonfinite_convergence | - | - | 2.566 | 2.995 | 46.861 | 1.157 | 46.8 | none | - |
| 40 | 40 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 6.149 | 18.385 | 27.317 | 1.200 | 49.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 40 | 45 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 3.224 | 3.748 | 12.696 | 1.200 | 48.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 6.210 | 11.112 | 19.591 | 1.176 | 48.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 8.520 | 23.723 | 82.648 | 1.137 | 17.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 60 | 2.40 | success | nonfinite_convergence | - | - | 4.303 | 5.418 | 61.945 | 1.175 | 45.9 | none | - |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 9.769 | 21.775 | 45.074 | 0.933 | 20.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 14.347 | 33.940 | 86.081 | 1.200 | 20.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 75 | 3 | aborted | failed:track_limit_exceeded | - | - | 6.121 | 18.587 | 19.261 | 1.200 | 19.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 0.754 | 1.325 | 1.894 | 1.250 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.250m exceeded limit=1.200m |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 1.917 | 3.966 | 4.382 | 1.224 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.224m exceeded limit=1.200m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 5.489 | 18.668 | 50.639 | 1.249 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.249m exceeded limit=1.200m |
| 50 | 20 | 1 | aborted | failed:track_limit_exceeded | - | - | 3.855 | 12.880 | 26.699 | 1.723 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.723m exceeded limit=1.200m |
| 50 | 25 | 1.25 | success | feasible | 0 | 2.350 | 1.040 | 1.381 | 30.550 | 1.047 | 50.0 | none | - |
| 50 | 30 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 6.718 | 15.361 | 72.110 | 1.257 | 58.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.257m exceeded limit=1.200m |
| 50 | 35 | 1.75 | aborted | failed:slow_convergence | - | - | 4.807 | 14.579 | 27.694 | 1.199 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 40 | 2 | aborted | failed:slow_convergence | - | - | 10.018 | 22.343 | 120.058 | 1.199 | 56.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 9.876 | 29.560 | 54.468 | 1.197 | 43.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 7.560 | 20.692 | 30.348 | 1.200 | 73.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 6.076 | 10.092 | 13.169 | 1.117 | 45.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 60 | 3 | aborted | failed:track_limit_exceeded | - | - | 12.345 | 43.109 | 79.904 | 1.200 | 18.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 50 | 65 | 3.25 | aborted | failed:track_limit_exceeded | - | - | 8.008 | 15.792 | 16.407 | 1.200 | 19.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 50 | 70 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 15.244 | 53.255 | 74.515 | 1.208 | 17.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.208m exceeded limit=1.200m |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 9.980 | 21.052 | 35.047 | 1.200 | 32.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.917 | 1.572 | 2.204 | 1.306 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.306m exceeded limit=1.200m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 2.165 | 4.291 | 4.591 | 1.206 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.206m exceeded limit=1.200m |
| 60 | 15 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 4.245 | 12.051 | 24.375 | 1.437 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.437m exceeded limit=1.200m |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 4.237 | 8.273 | 22.037 | 1.288 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.288m exceeded limit=1.200m |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 2.588 | 4.971 | 6.244 | 1.247 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.247m exceeded limit=1.200m |
| 60 | 30 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 13.922 | 34.170 | 42.796 | 1.200 | 39.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 60 | 35 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 3.925 | 8.583 | 11.857 | 1.200 | 23.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 60 | 40 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 7.151 | 18.548 | 18.934 | 1.202 | 21.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.202m exceeded limit=1.200m |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 9.164 | 21.371 | 53.048 | 0.966 | 50.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 13.705 | 37.008 | 47.374 | 1.107 | 38.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 55 | 3.30 | aborted | failed:track_limit_exceeded | - | - | 7.303 | 14.748 | 19.527 | 1.200 | 19.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 7.726 | 16.177 | 31.022 | 1.140 | 21.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 65 | 3.90 | aborted | failed:track_limit_exceeded | - | - | 19.306 | 52.758 | 81.531 | 1.215 | 15.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.215m exceeded limit=1.200m |
| 60 | 70 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 12.909 | 25.193 | 25.427 | 1.200 | 16.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 16.419 | 41.693 | 69.254 | 1.047 | 30.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 1.758 | 2.321 | 16.206 | 1.271 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.271m exceeded limit=1.200m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 3.253 | 11.346 | 14.028 | 1.267 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.267m exceeded limit=1.200m |
| 70 | 15 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 7.063 | 13.722 | 75.783 | 1.419 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.419m exceeded limit=1.200m |
| 70 | 20 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 6.860 | 25.980 | 32.653 | 1.202 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.202m exceeded limit=1.200m |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 5.944 | 20.791 | 27.553 | 1.285 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.285m exceeded limit=1.200m |
| 70 | 30 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 8.989 | 13.080 | 96.460 | 1.223 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.223m exceeded limit=1.200m |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 5.414 | 10.466 | 10.566 | 1.200 | 20.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 70 | 40 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 19.309 | 53.365 | 97.156 | 1.356 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.356m exceeded limit=1.200m |
| 70 | 45 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 16.745 | 39.119 | 96.974 | 1.244 | 78.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.244m exceeded limit=1.200m |
| 70 | 50 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 6.924 | 12.628 | 17.480 | 1.200 | 13.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 70 | 55 | 3.85 | aborted | failed:track_limit_exceeded | - | - | 14.366 | 61.979 | 72.622 | 1.211 | 15.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.211m exceeded limit=1.200m |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 8.961 | 13.437 | 76.300 | 1.200 | 17.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 22.849 | 49.333 | 147.005 | 1.200 | 26.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 70 | 4.90 | aborted | failed:track_limit_exceeded | - | - | 10.541 | 15.008 | 15.114 | 1.200 | 20.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 70 | 75 | 5.25 | aborted | failed:track_limit_exceeded | - | - | 9.955 | 14.458 | 15.643 | 1.200 | 17.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 1.356 | 3.278 | 6.294 | 1.201 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.201m exceeded limit=1.200m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 3.977 | 15.021 | 19.603 | 1.469 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.469m exceeded limit=1.200m |
| 80 | 15 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 4.444 | 16.135 | 20.304 | 1.349 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.349m exceeded limit=1.200m |
| 80 | 20 | 1.60 | aborted | failed:slow_convergence | - | - | 5.076 | 12.986 | 21.531 | 0.795 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 25 | 2 | aborted | failed:track_limit_exceeded | - | - | 4.106 | 8.321 | 8.891 | 1.279 | 58.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.279m exceeded limit=1.200m |
| 80 | 30 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 4.738 | 8.246 | 11.417 | 1.202 | 20.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.202m exceeded limit=1.200m |
| 80 | 35 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 4.517 | 8.209 | 14.961 | 1.695 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.695m exceeded limit=1.200m |
| 80 | 40 | 3.20 | aborted | failed:track_limit_exceeded | - | - | 9.139 | 25.018 | 50.230 | 1.759 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.759m exceeded limit=1.200m |
| 80 | 45 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 5.707 | 8.605 | 10.409 | 1.200 | 18.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 80 | 50 | 4 | aborted | failed:track_limit_exceeded | - | - | 13.259 | 36.745 | 84.197 | 1.200 | 15.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 80 | 55 | 4.40 | aborted | failed:track_limit_exceeded | - | - | 31.731 | 98.975 | 116.362 | 1.263 | 16.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.263m exceeded limit=1.200m |
| 80 | 60 | 4.80 | aborted | failed:track_limit_exceeded | - | - | 18.996 | 42.023 | 57.264 | 1.200 | 20.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 80 | 65 | 5.20 | aborted | failed:track_limit_exceeded | - | - | 12.179 | 29.802 | 38.368 | 1.200 | 19.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 80 | 70 | 5.60 | aborted | failed:track_limit_exceeded | - | - | 15.332 | 34.211 | 36.609 | 1.200 | 19.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 80 | 75 | 6 | aborted | failed:track_limit_exceeded | - | - | 15.261 | 30.451 | 36.667 | 1.200 | 14.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 1.453 | 1.660 | 9.574 | 1.499 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.499m exceeded limit=1.200m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 5.186 | 17.751 | 35.129 | 1.280 | 74.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.280m exceeded limit=1.200m |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 4.774 | 15.698 | 18.205 | 1.233 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.233m exceeded limit=1.200m |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 4.000 | 7.788 | 9.129 | 1.342 | 78.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.342m exceeded limit=1.200m |
| 90 | 25 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 6.229 | 15.489 | 24.057 | 1.200 | 11.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 30 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 6.226 | 13.129 | 13.747 | 1.244 | 41.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.244m exceeded limit=1.200m |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 12.004 | 53.056 | 54.623 | 1.170 | 47.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 7.511 | 11.445 | 13.806 | 1.200 | 14.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 8.027 | 13.819 | 20.788 | 1.200 | 20.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 14.331 | 44.800 | 78.904 | 1.505 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.505m exceeded limit=1.200m |
| 90 | 55 | 4.95 | aborted | failed:track_limit_exceeded | - | - | 19.062 | 38.799 | 59.175 | 1.200 | 30.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 60 | 5.40 | aborted | failed:track_limit_exceeded | - | - | 10.673 | 14.022 | 14.367 | 1.200 | 21.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 10.102 | 12.065 | 12.283 | 1.200 | 11.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 70 | 6.30 | aborted | failed:track_limit_exceeded | - | - | 14.556 | 26.738 | 30.381 | 1.200 | 21.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 75 | 6.75 | aborted | failed:track_limit_exceeded | - | - | 21.964 | 53.234 | 69.187 | 1.200 | 17.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 5 | 0.50 | aborted | failed:slow_convergence | - | - | 1.524 | 3.614 | 11.690 | 0.904 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 6.146 | 14.010 | 75.099 | 1.373 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.373m exceeded limit=1.200m |
| 100 | 15 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 3.247 | 4.448 | 4.470 | 1.475 | 65.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.475m exceeded limit=1.200m |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 7.811 | 24.027 | 61.300 | 1.162 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 25 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 6.808 | 13.923 | 16.593 | 1.231 | 15.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.231m exceeded limit=1.200m |
| 100 | 30 | 3 | aborted | failed:track_limit_exceeded | - | - | 9.031 | 25.707 | 27.707 | 1.237 | 21.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.237m exceeded limit=1.200m |
| 100 | 35 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 7.632 | 17.150 | 22.283 | 1.200 | 13.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 8.938 | 17.042 | 20.237 | 1.200 | 22.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 15.754 | 51.620 | 70.744 | 0.726 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 50 | 5 | aborted | failed:track_limit_exceeded | - | - | 19.331 | 43.095 | 43.286 | 1.200 | 16.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 12.579 | 32.348 | 39.536 | 1.200 | 20.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 60 | 6 | aborted | failed:track_limit_exceeded | - | - | 13.241 | 21.489 | 22.211 | 1.200 | 10.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 22.015 | 47.767 | 58.749 | 1.200 | 22.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 70 | 7 | aborted | failed:track_limit_exceeded | - | - | 12.690 | 34.446 | 42.756 | 1.200 | 19.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 75 | 7.50 | aborted | failed:track_limit_exceeded | - | - | 19.684 | 48.309 | 48.847 | 1.200 | 15.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
