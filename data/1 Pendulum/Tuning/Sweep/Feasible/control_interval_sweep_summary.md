# Control-Interval Sweep Summary for 1 Pendulum (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 28 / 24 / 8
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 60 ms / H=15
- Feasibility context: feasible
- Control interval: 60 ms, Horizon: 15 (0.90 s)
- Score: 0.086
- Convergence time: 3.960 s
- Avg / P95 / Max solve: 0.861 / 1.020 / 27.411 ms
- Cart max displacement: 0.800 m
- Max force: 55.4 N

## Why This Won

- Ranked from 8 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 60 ms / H=35 with max solve time 7.329 ms.
- Smallest cart displacement among converged rows: 50 ms / H=25 with cart max 0.572 m.
- Feasible coverage is 0.053 of the explored grid; relaxed-feasible coverage is 0.053.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 60 ms / H=15 | feasible | 0.086 | 3.960 | 0.861 | 1.020 | 27.411 | 0.800 | 55.4 |
| 2 | 70 ms / H=15 | feasible | 0.100 | 3.990 | 0.564 | 0.911 | 9.017 | 0.721 | 51.7 |
| 3 | 60 ms / H=20 | feasible | 0.443 | 4.140 | 0.731 | 1.019 | 30.545 | 0.667 | 56.3 |
| 4 | 50 ms / H=20 | feasible | 0.457 | 4.050 | 0.701 | 1.148 | 12.670 | 0.800 | 62.7 |
| 5 | 70 ms / H=20 | feasible | 0.471 | 4.130 | 0.819 | 1.222 | 8.249 | 0.681 | 52.0 |
| 6 | 60 ms / H=25 | feasible | 0.629 | 4.200 | 0.960 | 1.032 | 43.310 | 0.771 | 56.5 |
| 7 | 40 ms / H=30 | feasible | 0.900 | 4.320 | 0.651 | 1.154 | 10.022 | 0.753 | 68.4 |
| 8 | 60 ms / H=35 | feasible | 0.914 | 6.120 | 0.869 | 1.228 | 7.329 | 0.800 | 55.9 |

## Failure / Exclusion Breakdown

- `failed_run`: 122
- `nonfinite_convergence`: 4
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 16
- `feasible`: 8

## Best By Specialty

- Fastest convergence: 60 ms / H=15 (3.960 s)
- Lowest P95 solve time: 70 ms / H=15 (0.911 ms)
- Smallest cart displacement: 50 ms / H=25 (0.572 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=55 | deadline_missed | - | 4.140 | 10.786 | 0.790 |
| 20 | 20 ms / H=20 | deadline_missed | - | 2.640 | 8.104 | 0.610 |
| 30 | 30 ms / H=35 | deadline_missed | - | 4.170 | 1.230 | 0.800 |
| 40 | 40 ms / H=30 | feasible | 0.900 | 4.320 | 1.154 | 0.753 |
| 50 | 50 ms / H=20 | feasible | 0.457 | 4.050 | 1.148 | 0.800 |
| 60 | 60 ms / H=15 | feasible | 0.086 | 3.960 | 1.020 | 0.800 |
| 70 | 70 ms / H=15 | feasible | 0.100 | 3.990 | 0.911 | 0.721 |
| 80 | 80 ms / H=50 | nonfinite_convergence | - | - | 8.920 | 0.800 |
| 90 | 90 ms / H=15 | nonfinite_convergence | - | - | 9.492 | 0.565 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 10 ms / H=5 | nonfinite_convergence | - | - | 0.936 | 0.791 |
| 15 | 60 ms / H=15 | feasible | 0.086 | 3.960 | 1.020 | 0.800 |
| 20 | 60 ms / H=20 | feasible | 0.443 | 4.140 | 1.019 | 0.667 |
| 25 | 60 ms / H=25 | feasible | 0.629 | 4.200 | 1.032 | 0.771 |
| 30 | 40 ms / H=30 | feasible | 0.900 | 4.320 | 1.154 | 0.753 |
| 35 | 60 ms / H=35 | feasible | 0.914 | 6.120 | 1.228 | 0.800 |
| 45 | 30 ms / H=45 | deadline_missed | - | 4.410 | 6.932 | 0.644 |
| 50 | 20 ms / H=50 | deadline_missed | - | 4.240 | 9.319 | 0.800 |
| 55 | 10 ms / H=55 | deadline_missed | - | 4.140 | 10.786 | 0.790 |
| 60 | 20 ms / H=60 | deadline_missed | - | 4.500 | 10.490 | 0.800 |
| 65 | 20 ms / H=65 | deadline_missed | - | 3.460 | 8.471 | 0.620 |
| 70 | 10 ms / H=70 | deadline_missed | - | 4.270 | 7.009 | 0.800 |
| 75 | 20 ms / H=75 | deadline_missed | - | 4.620 | 14.895 | 0.799 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | success | nonfinite_convergence | - | - | 0.607 | 0.936 | 63.959 | 0.791 | 65.6 | none | - |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 0.732 | 2.003 | 32.223 | 0.784 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.97s exceeded cutoff=4.96s |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 0.944 | 3.797 | 32.649 | 0.766 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=5.15s exceeded cutoff=5.14s |
| 10 | 20 | 0.20 | aborted | failed:slow_convergence | - | - | 1.550 | 7.451 | 31.184 | 0.800 | 78.7 | slow_convergence | early_abort_slow_convergence: sim_time=5.18s exceeded cutoff=5.17s |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 1.389 | 4.045 | 21.563 | 0.800 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 10 | 30 | 0.30 | aborted | failed:slow_convergence | - | - | 2.181 | 5.747 | 72.435 | 0.800 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.91s exceeded cutoff=4.90s |
| 10 | 35 | 0.35 | aborted | failed:slow_convergence | - | - | 2.925 | 13.168 | 82.567 | 0.786 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=5.15s exceeded cutoff=5.14s |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 2.906 | 12.610 | 43.724 | 0.800 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 10 | 45 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 2.435 | 8.320 | 13.404 | 0.800 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 10 | 50 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 2.332 | 7.042 | 51.773 | 0.800 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 10 | 55 | 0.55 | success | deadline_missed | - | 4.140 | 2.873 | 10.786 | 162.190 | 0.790 | 80 | none | - |
| 10 | 60 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 3.273 | 15.638 | 41.892 | 0.801 | 60.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.801m exceeded limit=0.800m |
| 10 | 65 | 0.65 | aborted | failed:track_limit_exceeded | - | - | 2.828 | 7.958 | 26.964 | 0.800 | 64.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 10 | 70 | 0.70 | success | deadline_missed | - | 4.270 | 2.504 | 7.009 | 65.452 | 0.800 | 80 | none | - |
| 10 | 75 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 4.158 | 14.152 | 61.867 | 0.803 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.803m exceeded limit=0.800m |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 0.651 | 1.591 | 25.792 | 0.787 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=6.02s exceeded cutoff=6.00s |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 0.534 | 2.221 | 6.211 | 0.800 | 32.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.603 | 1.251 | 1.726 | 0.800 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 20 | 0.40 | success | deadline_missed | - | 2.640 | 2.054 | 8.104 | 72.256 | 0.610 | 80 | none | - |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 1.302 | 6.556 | 16.509 | 0.800 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 2.091 | 4.290 | 51.388 | 0.800 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 1.794 | 3.664 | 25.681 | 0.809 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.809m exceeded limit=0.800m |
| 20 | 40 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 2.553 | 3.156 | 67.393 | 0.842 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.842m exceeded limit=0.800m |
| 20 | 45 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 1.591 | 3.874 | 22.581 | 0.801 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.801m exceeded limit=0.800m |
| 20 | 50 | 1 | success | deadline_missed | - | 4.240 | 3.040 | 9.319 | 110.454 | 0.800 | 80.0 | none | - |
| 20 | 55 | 1.10 | success | deadline_missed | - | 4.320 | 3.395 | 16.248 | 63.411 | 0.800 | 80 | none | - |
| 20 | 60 | 1.20 | success | deadline_missed | - | 4.500 | 3.032 | 10.490 | 51.982 | 0.800 | 80 | none | - |
| 20 | 65 | 1.30 | success | deadline_missed | - | 3.460 | 2.779 | 8.471 | 78.886 | 0.620 | 80.0 | none | - |
| 20 | 70 | 1.40 | aborted | failed:slow_convergence | - | - | 2.646 | 7.302 | 40.154 | 0.711 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=4.48s exceeded cutoff=4.46s |
| 20 | 75 | 1.50 | success | deadline_missed | - | 4.620 | 3.504 | 14.895 | 58.311 | 0.799 | 80 | none | - |
| 30 | 5 | 0.15 | aborted | failed:slow_convergence | - | - | 0.781 | 1.046 | 49.256 | 0.788 | 72.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.66s exceeded cutoff=3.64s |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.455 | 1.165 | 24.579 | 0.800 | 78.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 1.138 | 3.759 | 12.803 | 0.800 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 0.937 | 2.286 | 10.089 | 0.800 | 72.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 0.858 | 2.812 | 3.754 | 0.800 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 30 | 0.90 | success | nonfinite_convergence | - | - | 0.778 | 1.168 | 11.825 | 245.886 | 80 | none | - |
| 30 | 35 | 1.05 | success | deadline_missed | - | 4.170 | 0.837 | 1.230 | 39.044 | 0.800 | 75.7 | none | - |
| 30 | 40 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 1.342 | 3.382 | 9.223 | 0.800 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 45 | 1.35 | success | deadline_missed | - | 4.410 | 2.128 | 6.932 | 56.331 | 0.644 | 76.0 | none | - |
| 30 | 50 | 1.50 | success | deadline_missed | - | 4.770 | 3.229 | 14.156 | 89.498 | 0.781 | 80 | none | - |
| 30 | 55 | 1.65 | success | deadline_missed | - | 4.830 | 2.205 | 6.182 | 52.789 | 0.800 | 75.9 | none | - |
| 30 | 60 | 1.80 | aborted | failed:slow_convergence | - | - | 3.875 | 17.572 | 57.013 | 0.800 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.47s exceeded cutoff=4.46s |
| 30 | 65 | 1.95 | aborted | failed:slow_convergence | - | - | 2.647 | 7.481 | 45.213 | 0.800 | 77.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 2.222 | 6.412 | 28.383 | 0.785 | 77.3 | slow_convergence | early_abort_slow_convergence: sim_time=5.34s exceeded cutoff=5.32s |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 2.575 | 8.702 | 23.493 | 0.699 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=5.34s exceeded cutoff=5.32s |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 0.525 | 0.751 | 7.614 | 0.793 | 67.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.68s exceeded cutoff=3.64s |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 0.568 | 1.120 | 2.314 | 0.800 | 36.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 0.766 | 0.999 | 5.020 | 0.800 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 1.198 | 4.527 | 8.528 | 0.800 | 67.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 40 | 25 | 1 | aborted | failed:track_limit_exceeded | - | - | 2.376 | 4.572 | 32.749 | 0.800 | 70.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 40 | 30 | 1.20 | success | feasible | 0.900 | 4.320 | 0.651 | 1.154 | 10.022 | 0.753 | 68.4 | none | - |
| 40 | 35 | 1.40 | success | deadline_missed | - | 4.440 | 2.551 | 6.763 | 63.375 | 0.670 | 72.1 | none | - |
| 40 | 40 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 2.950 | 8.374 | 29.343 | 0.800 | 11.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 40 | 45 | 1.80 | success | deadline_missed | - | 5 | 2.989 | 9.305 | 95.003 | 0.800 | 68.3 | none | - |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 1.066 | 1.704 | 2.761 | 0.798 | 70.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.68s exceeded cutoff=3.64s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 4.331 | 13.458 | 71.461 | 0.745 | 68.4 | slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.14s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 4.389 | 12.511 | 77.493 | 0.785 | 69.8 | slow_convergence | early_abort_slow_convergence: sim_time=5.08s exceeded cutoff=5.05s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 4.338 | 15.230 | 89.328 | 0.799 | 68.2 | slow_convergence | early_abort_slow_convergence: sim_time=4.48s exceeded cutoff=4.46s |
| 40 | 70 | 2.80 | success | deadline_missed | - | 6.680 | 3.886 | 15.935 | 74.367 | 0.799 | 69.5 | none | - |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 4.080 | 12.952 | 59.154 | 0.797 | 68.2 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.17s |
| 50 | 5 | 0.25 | aborted | failed:slow_convergence | - | - | 0.878 | 3.821 | 13.848 | 0.662 | 7.1 | slow_convergence | early_abort_slow_convergence: sim_time=5.15s exceeded cutoff=5.14s |
| 50 | 10 | 0.50 | aborted | failed:slow_convergence | - | - | 1.516 | 5.657 | 40.581 | 0.733 | 23.8 | slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.96s |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 0.731 | 1.200 | 4.955 | 0.800 | 62.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 50 | 20 | 1 | success | feasible | 0.457 | 4.050 | 0.701 | 1.148 | 12.670 | 0.800 | 62.7 | none | - |
| 50 | 25 | 1.25 | success | deadline_missed | - | 3.900 | 2.130 | 4.354 | 76.316 | 0.572 | 63.1 | none | - |
| 50 | 30 | 1.50 | aborted | failed:slow_convergence | - | - | 1.776 | 7.038 | 25.495 | 0.719 | 62.9 | slow_convergence | early_abort_slow_convergence: sim_time=5.15s exceeded cutoff=5.14s |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 3.131 | 8.420 | 31.666 | 0.800 | 37.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 50 | 40 | 2 | aborted | failed:slow_convergence | - | - | 2.337 | 8.527 | 19.964 | 0.788 | 62.8 | slow_convergence | early_abort_slow_convergence: sim_time=5.15s exceeded cutoff=5.14s |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 3.389 | 13.045 | 50.888 | 0.797 | 62.7 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.17s |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 3.583 | 13.432 | 70.581 | 0.800 | 62.7 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.17s |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 3.722 | 17.262 | 37.370 | 0.800 | 62.6 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.17s |
| 50 | 60 | 3 | aborted | failed:track_limit_exceeded | - | - | 2.379 | 6.434 | 17.589 | 0.800 | 36.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 50 | 65 | 3.25 | aborted | failed:track_limit_exceeded | - | - | 4.821 | 13.714 | 66.004 | 0.800 | 36.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 50 | 70 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 3.034 | 9.392 | 11.016 | 0.800 | 11.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 50 | 75 | 3.75 | aborted | failed:track_limit_exceeded | - | - | 1.771 | 2.359 | 2.699 | 0.800 | 14.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.628 | 2.057 | 4.483 | 0.800 | 32.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 1.140 | 4.391 | 5.356 | 0.827 | 53.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.827m exceeded limit=0.800m |
| 60 | 15 | 0.90 | success | feasible | 0.086 | 3.960 | 0.861 | 1.020 | 27.411 | 0.800 | 55.4 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.443 | 4.140 | 0.731 | 1.019 | 30.545 | 0.667 | 56.3 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0.629 | 4.200 | 0.960 | 1.032 | 43.310 | 0.771 | 56.5 | none | - |
| 60 | 30 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 1.490 | 3.806 | 15.034 | 0.800 | 23.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 60 | 35 | 2.10 | success | feasible | 0.914 | 6.120 | 0.869 | 1.228 | 7.329 | 0.800 | 55.9 | none | - |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 2.293 | 7.589 | 17.453 | 0.800 | 56.8 | slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.17s |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 2.520 | 9.690 | 19.584 | 0.800 | 56.6 | slow_convergence | early_abort_slow_convergence: sim_time=5.10s exceeded cutoff=5.05s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 3.597 | 8.903 | 53.124 | 0.796 | 56.1 | slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.14s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 3.218 | 9.467 | 28.415 | 0.793 | 56.6 | slow_convergence | early_abort_slow_convergence: sim_time=4.98s exceeded cutoff=4.96s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 3.059 | 11.051 | 38.440 | 0.795 | 56.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.98s exceeded cutoff=4.96s |
| 60 | 65 | 3.90 | aborted | failed:track_limit_exceeded | - | - | 2.216 | 4.457 | 5.085 | 0.800 | 5.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 60 | 70 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 2.561 | 4.294 | 14.615 | 0.800 | 23.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 3.036 | 7.572 | 19.060 | 0.797 | 37.2 | slow_convergence | early_abort_slow_convergence: sim_time=4.98s exceeded cutoff=4.96s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 0.796 | 1.236 | 1.322 | 0.800 | 33.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 1.541 | 1.170 | 22.347 | 0.800 | 48.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 70 | 15 | 1.05 | success | feasible | 0.100 | 3.990 | 0.564 | 0.911 | 9.017 | 0.721 | 51.7 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.471 | 4.130 | 0.819 | 1.222 | 8.249 | 0.681 | 52.0 | none | - |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 3.031 | 10.075 | 12.731 | 0.800 | 23.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 2.405 | 6.554 | 36.116 | 0.800 | 52.2 | slow_convergence | early_abort_slow_convergence: sim_time=4.97s exceeded cutoff=4.96s |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 1.740 | 3.274 | 3.436 | 0.800 | 9.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 40 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 1.938 | 3.687 | 9.966 | 0.800 | 21.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 45 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 3.238 | 12.946 | 16.470 | 0.800 | 22.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 50 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 4.774 | 8.530 | 68.534 | 0.800 | 22.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 55 | 3.85 | aborted | failed:track_limit_exceeded | - | - | 2.287 | 3.971 | 5.412 | 0.800 | 5.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 4.362 | 18.157 | 28.093 | 0.800 | 21.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 12.501 | 71.901 | 95.094 | 0.800 | 22.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.64s exceeded cutoff=3.64s |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 6.750 | 22.762 | 41.655 | 0.800 | 22.7 | slow_convergence | early_abort_slow_convergence: sim_time=5.18s exceeded cutoff=5.14s |
| 70 | 75 | 5.25 | aborted | failed:track_limit_exceeded | - | - | 4.291 | 9.692 | 24.632 | 0.800 | 23.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 0.351 | 0.503 | 0.540 | 0.800 | 21.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 80 | 10 | 0.80 | aborted | failed:slow_convergence | - | - | 1.589 | 5.145 | 21.629 | 0.410 | 11.7 | slow_convergence | early_abort_slow_convergence: sim_time=5.12s exceeded cutoff=5.05s |
| 80 | 15 | 1.20 | aborted | failed:slow_convergence | - | - | 0.923 | 1.408 | 6.010 | 0.431 | 20.5 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.14s |
| 80 | 20 | 1.60 | aborted | failed:slow_convergence | - | - | 3.131 | 7.043 | 53.930 | 0.741 | 20.5 | slow_convergence | early_abort_slow_convergence: sim_time=4.96s exceeded cutoff=4.90s |
| 80 | 25 | 2 | aborted | failed:track_limit_exceeded | - | - | 1.752 | 4.068 | 4.177 | 0.800 | 6.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 30 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 2.098 | 5.207 | 8.297 | 0.800 | 17.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 35 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 2.049 | 5.299 | 9.909 | 0.800 | 20.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 2.986 | 10.178 | 26.965 | 0.800 | 21.4 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.14s |
| 80 | 45 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 6.310 | 17.635 | 95.190 | 0.800 | 21.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 50 | 4 | success | nonfinite_convergence | - | - | 3.773 | 8.920 | 46.885 | 0.800 | 20.9 | none | - |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 7.421 | 28.070 | 80.743 | 0.800 | 21.3 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.14s |
| 80 | 60 | 4.80 | aborted | failed:track_limit_exceeded | - | - | 4.025 | 9.067 | 13.023 | 0.800 | 21.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 8.003 | 42.085 | 76.723 | 0.800 | 21.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.68s exceeded cutoff=3.64s |
| 80 | 70 | 5.60 | aborted | failed:track_limit_exceeded | - | - | 3.467 | 7.545 | 13.473 | 0.800 | 21.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 80 | 75 | 6 | aborted | failed:track_limit_exceeded | - | - | 5.905 | 17.118 | 27.870 | 0.800 | 19.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 0.523 | 0.917 | 0.922 | 0.800 | 18.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 90 | 10 | 0.90 | aborted | failed:slow_convergence | - | - | 1.282 | 2.118 | 19.273 | 0.370 | 11.9 | slow_convergence | early_abort_slow_convergence: sim_time=4.23s exceeded cutoff=3.64s |
| 90 | 15 | 1.35 | success | nonfinite_convergence | - | - | 3.568 | 9.492 | 78.747 | 0.565 | 19.5 | none | - |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 1.201 | 1.899 | 2.051 | 0.800 | 7.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 25 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 2.985 | 8.373 | 9.403 | 0.800 | 17.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 30 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 1.522 | 2.527 | 4.265 | 0.800 | 17.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 35 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 2.332 | 3.345 | 19.367 | 0.800 | 20.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 1.895 | 3.210 | 5.726 | 0.800 | 19.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 6.465 | 20.588 | 44.803 | 0.800 | 6.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 3.034 | 7.105 | 11.684 | 0.800 | 19.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 7.716 | 27.116 | 39.884 | 0.800 | 20.0 | slow_convergence | early_abort_slow_convergence: sim_time=4.50s exceeded cutoff=4.46s |
| 90 | 60 | 5.40 | aborted | failed:track_limit_exceeded | - | - | 3.894 | 11.330 | 20.222 | 0.800 | 20.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 4.500 | 11.038 | 14.830 | 0.800 | 18.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 70 | 6.30 | aborted | failed:track_limit_exceeded | - | - | 2.386 | 3.523 | 3.553 | 0.800 | 7.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 75 | 6.75 | aborted | failed:track_limit_exceeded | - | - | 3.265 | 4.447 | 4.794 | 0.800 | 16.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 5 | 0.50 | aborted | failed:slow_convergence | - | - | 2.149 | 11.971 | 14.843 | 0.800 | 22.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.70s exceeded cutoff=3.64s |
| 100 | 10 | 1 | aborted | failed:slow_convergence | - | - | 0.942 | 2.321 | 4.728 | 0.313 | 13.4 | slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
| 100 | 15 | 1.50 | aborted | failed:slow_convergence | - | - | 1.695 | 4.997 | 16.522 | 0.650 | 18.6 | slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
| 100 | 20 | 2 | aborted | failed:track_limit_exceeded | - | - | 0.925 | 1.241 | 1.266 | 0.800 | 11.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 25 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 1.488 | 2.581 | 4.514 | 0.800 | 15.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 30 | 3 | aborted | failed:track_limit_exceeded | - | - | 4.126 | 15.463 | 21.562 | 0.800 | 18.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 3.464 | 10.020 | 33.019 | 0.800 | 18.8 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.14s |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 2.776 | 8.736 | 12.935 | 0.800 | 18.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 4.361 | 9.166 | 49.810 | 0.800 | 18.7 | slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.96s |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 4.903 | 12.771 | 46.403 | 0.800 | 18.7 | slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.96s |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 2.787 | 3.440 | 13.371 | 0.800 | 18.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 100 | 60 | 6 | aborted | failed:track_limit_exceeded | - | - | 4.550 | 7.817 | 8.616 | 0.800 | 17.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 3.161 | 5.013 | 5.135 | 0.800 | 6.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 70 | 7 | aborted | failed:track_limit_exceeded | - | - | 8.510 | 33.909 | 62.921 | 0.800 | 18.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 4.344 | 11.840 | 19.299 | 0.800 | 18.6 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.17s |
