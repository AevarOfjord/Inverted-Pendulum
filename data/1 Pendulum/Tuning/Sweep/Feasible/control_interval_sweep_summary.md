# Control-Interval Sweep Summary for 1 Pendulum (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 26 / 26 / 15
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 50 ms / H=10
- Feasibility context: feasible
- Control interval: 50 ms, Horizon: 10 (0.50 s)
- Score: 0.071
- Convergence time: 3.650 s
- Avg / P95 / Max solve: 0.146 / 0.185 / 0.224 ms
- Cart max displacement: 1.473 m
- Max force: 80 N

## Why This Won

- Ranked from 15 scoreable candidates after `strict` filtering.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 50 ms / H=10 with max solve time 0.224 ms.
- Smallest cart displacement among converged rows: 50 ms / H=25 with cart max 0.572 m.
- Feasible coverage is 0.100 of the explored grid; relaxed-feasible coverage is 0.100.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 ms / H=10 | feasible | 0.071 | 3.650 | 0.146 | 0.185 | 0.224 | 1.473 | 80 |
| 2 | 50 ms / H=40 | feasible | 0.129 | 3.350 | 0.337 | 0.410 | 0.587 | 1.209 | 62.5 |
| 3 | 40 ms / H=55 | feasible | 0.271 | 3.680 | 0.543 | 0.600 | 0.878 | 1.375 | 68.3 |
| 4 | 40 ms / H=60 | feasible | 0.343 | 3.720 | 0.593 | 0.681 | 0.787 | 1.497 | 69.0 |
| 5 | 50 ms / H=45 | feasible | 0.350 | 3.750 | 0.507 | 0.662 | 1.127 | 1.401 | 62.8 |
| 6 | 50 ms / H=25 | feasible | 0.357 | 3.900 | 0.370 | 0.352 | 22.633 | 0.572 | 63.1 |
| 7 | 50 ms / H=20 | feasible | 0.386 | 4.100 | 0.228 | 0.266 | 0.349 | 0.834 | 62.7 |
| 8 | 70 ms / H=20 | feasible | 0.414 | 4.130 | 0.293 | 0.342 | 0.518 | 0.681 | 52.0 |

## Failure / Exclusion Breakdown

- `failed_run`: 124
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 11
- `feasible`: 15

## Best By Specialty

- Fastest convergence: 50 ms / H=40 (3.350 s)
- Lowest P95 solve time: 50 ms / H=10 (0.185 ms)
- Smallest cart displacement: 50 ms / H=25 (0.572 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=60 | deadline_missed | - | 4.870 | 6.099 | 1.338 |
| 20 | 20 ms / H=60 | deadline_missed | - | 4.580 | 9.214 | 0.839 |
| 30 | 30 ms / H=35 | feasible | 0.925 | 4.320 | 3.573 | 0.880 |
| 40 | 40 ms / H=55 | feasible | 0.271 | 3.680 | 0.600 | 1.375 |
| 50 | 50 ms / H=10 | feasible | 0.071 | 3.650 | 0.185 | 1.473 |
| 60 | 60 ms / H=20 | feasible | 0.443 | 4.140 | 0.263 | 0.667 |
| 70 | 70 ms / H=20 | feasible | 0.414 | 4.130 | 0.342 | 0.681 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 50 ms / H=10 | feasible | 0.071 | 3.650 | 0.185 | 1.473 |
| 15 | 60 ms / H=15 | feasible | 0.475 | 4.200 | 0.210 | 0.938 |
| 20 | 50 ms / H=20 | feasible | 0.386 | 4.100 | 0.266 | 0.834 |
| 25 | 50 ms / H=25 | feasible | 0.357 | 3.900 | 0.352 | 0.572 |
| 30 | 40 ms / H=30 | feasible | 0.839 | 4.320 | 1.489 | 0.753 |
| 35 | 30 ms / H=35 | feasible | 0.925 | 4.320 | 3.573 | 0.880 |
| 40 | 50 ms / H=40 | feasible | 0.129 | 3.350 | 0.410 | 1.209 |
| 45 | 50 ms / H=45 | feasible | 0.350 | 3.750 | 0.662 | 1.401 |
| 55 | 40 ms / H=55 | feasible | 0.271 | 3.680 | 0.600 | 1.375 |
| 60 | 40 ms / H=60 | feasible | 0.343 | 3.720 | 0.681 | 1.497 |
| 65 | 40 ms / H=65 | deadline_missed | - | 3.920 | 12.371 | 1.500 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:slow_convergence | - | - | 0.958 | 1.683 | 96.330 | 1.491 | 63.8 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 0.536 | 0.848 | 35.051 | 1.480 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.93s exceeded cutoff=4.92s |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 0.752 | 1.702 | 30.154 | 1.464 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 0.712 | 1.450 | 35.772 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 25 | 0.25 | aborted | failed:slow_convergence | - | - | 1.008 | 2.319 | 26.747 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 10 | 30 | 0.30 | aborted | failed:slow_convergence | - | - | 1.317 | 3.694 | 21.404 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 10 | 35 | 0.35 | aborted | failed:slow_convergence | - | - | 1.351 | 3.723 | 33.690 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 1.370 | 3.047 | 31.567 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 45 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 2.324 | 6.230 | 47.341 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 50 | 0.50 | aborted | failed:slow_convergence | - | - | 2.387 | 7.871 | 80.131 | 1.482 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.93s exceeded cutoff=4.92s |
| 10 | 55 | 0.55 | aborted | failed:slow_convergence | - | - | 2.578 | 7.125 | 119.116 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 10 | 60 | 0.60 | success | deadline_missed | - | 4.870 | 2.101 | 6.099 | 68.083 | 1.338 | 80 | none | - |
| 10 | 65 | 0.65 | aborted | failed:slow_convergence | - | - | 1.812 | 5.363 | 49.225 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 10 | 70 | 0.70 | aborted | failed:slow_convergence | - | - | 1.002 | 1.821 | 6.669 | 1.453 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 10 | 75 | 0.75 | aborted | failed:slow_convergence | - | - | 1.183 | 1.647 | 31.418 | 1.486 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.93s exceeded cutoff=4.92s |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 0.187 | 0.380 | 2.862 | 1.483 | 66.4 | slow_convergence | early_abort_slow_convergence: sim_time=4.94s exceeded cutoff=4.92s |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 0.942 | 2.518 | 35.471 | 1.500 | 20.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 20 | 15 | 0.30 | aborted | failed:slow_convergence | - | - | 1.422 | 2.732 | 51.140 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 1.087 | 3.737 | 10.118 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 20 | 25 | 0.50 | aborted | failed:slow_convergence | - | - | 0.500 | 0.857 | 2.869 | 1.226 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 20 | 30 | 0.60 | aborted | failed:slow_convergence | - | - | 1.447 | 3.761 | 38.024 | 1.348 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 20 | 35 | 0.70 | aborted | failed:slow_convergence | - | - | 1.279 | 3.530 | 19.892 | 1.385 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 20 | 40 | 0.80 | success | deadline_missed | - | 4.780 | 0.973 | 1.709 | 29.610 | 1.339 | 80 | none | - |
| 20 | 45 | 0.90 | success | deadline_missed | - | 4.680 | 1.611 | 3.228 | 77.939 | 1.178 | 80 | none | - |
| 20 | 50 | 1 | aborted | failed:slow_convergence | - | - | 1.993 | 5.470 | 25.877 | 1.040 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 20 | 55 | 1.10 | aborted | failed:slow_convergence | - | - | 2.197 | 6.154 | 80.233 | 0.926 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 20 | 60 | 1.20 | success | deadline_missed | - | 4.580 | 2.845 | 9.214 | 59.103 | 0.839 | 80.0 | none | - |
| 20 | 65 | 1.30 | success | deadline_missed | - | 4.600 | 3.346 | 9.970 | 103.281 | 0.749 | 80 | none | - |
| 20 | 70 | 1.40 | aborted | failed:slow_convergence | - | - | 1.763 | 3.651 | 19.345 | 0.711 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 20 | 75 | 1.50 | aborted | failed:slow_convergence | - | - | 2.192 | 5.533 | 38.489 | 0.799 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 30 | 5 | 0.15 | aborted | failed:slow_convergence | - | - | 0.273 | 0.603 | 1.093 | 1.487 | 66.7 | slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.92s |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.521 | 1.339 | 1.987 | 1.500 | 79.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 30 | 15 | 0.45 | aborted | failed:slow_convergence | - | - | 1.508 | 2.562 | 47.258 | 1.500 | 71.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 30 | 20 | 0.60 | success | deadline_missed | - | 4.320 | 1.313 | 3.920 | 53.664 | 1.056 | 72.8 | none | - |
| 30 | 25 | 0.75 | aborted | failed:slow_convergence | - | - | 0.357 | 0.474 | 0.902 | 1.206 | 75.3 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 30 | 30 | 0.90 | aborted | failed:slow_convergence | - | - | 1.719 | 5.570 | 28.923 | 1.146 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 30 | 35 | 1.05 | success | feasible | 0.925 | 4.320 | 1.134 | 3.573 | 28.556 | 0.880 | 75.7 | none | - |
| 30 | 40 | 1.20 | aborted | failed:slow_convergence | - | - | 1.332 | 3.568 | 10.219 | 0.816 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 30 | 45 | 1.35 | success | deadline_missed | - | 4.410 | 0.985 | 1.647 | 30.977 | 0.644 | 76.0 | none | - |
| 30 | 50 | 1.50 | aborted | failed:slow_convergence | - | - | 1.805 | 5.186 | 22.008 | 0.781 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 30 | 55 | 1.65 | aborted | failed:slow_convergence | - | - | 1.802 | 5.940 | 21.617 | 0.910 | 77.4 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 30 | 60 | 1.80 | aborted | failed:slow_convergence | - | - | 3.362 | 8.447 | 84.836 | 1.036 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 30 | 65 | 1.95 | aborted | failed:slow_convergence | - | - | 2.132 | 9.265 | 25.056 | 1.161 | 78.5 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 2.629 | 7.531 | 44.904 | 1.282 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 3.627 | 6.684 | 88.907 | 1.396 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 0.661 | 1.184 | 17.613 | 1.480 | 67.2 | slow_convergence | early_abort_slow_convergence: sim_time=4.96s exceeded cutoff=4.92s |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 0.470 | 0.953 | 1.178 | 1.500 | 71.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 40 | 15 | 0.60 | aborted | failed:slow_convergence | - | - | 0.981 | 2.590 | 10.521 | 1.232 | 66.4 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 40 | 20 | 0.80 | success | deadline_missed | - | 4.440 | 1.322 | 2.903 | 43.754 | 1.160 | 68.5 | none | - |
| 40 | 25 | 1 | success | deadline_missed | - | 4.360 | 1.342 | 3.264 | 44.838 | 0.967 | 70.7 | none | - |
| 40 | 30 | 1.20 | success | feasible | 0.839 | 4.320 | 0.886 | 1.489 | 7.204 | 0.753 | 68.4 | none | - |
| 40 | 35 | 1.40 | aborted | failed:slow_convergence | - | - | 0.996 | 2.348 | 6.979 | 0.670 | 72.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 40 | 40 | 1.60 | aborted | failed:slow_convergence | - | - | 0.890 | 1.655 | 3.648 | 0.884 | 68.2 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 40 | 45 | 1.80 | aborted | failed:slow_convergence | - | - | 5.037 | 18.185 | 108.387 | 1.055 | 68.3 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 2.721 | 7.643 | 32.720 | 1.216 | 69.0 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 40 | 55 | 2.20 | success | feasible | 0.271 | 3.680 | 0.543 | 0.600 | 0.878 | 1.375 | 68.3 | none | - |
| 40 | 60 | 2.40 | success | feasible | 0.343 | 3.720 | 0.593 | 0.681 | 0.787 | 1.497 | 69.0 | none | - |
| 40 | 65 | 2.60 | success | deadline_missed | - | 3.920 | 4.123 | 12.371 | 91.778 | 1.500 | 69.0 | none | - |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 5.245 | 28.705 | 52.241 | 1.241 | 68.4 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 3.634 | 8.797 | 40.898 | 1.019 | 68.2 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 50 | 5 | 0.25 | aborted | failed:slow_convergence | - | - | 0.495 | 1.139 | 6.829 | 1.361 | 7.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 50 | 10 | 0.50 | success | feasible | 0.071 | 3.650 | 0.146 | 0.185 | 0.224 | 1.473 | 80 | none | - |
| 50 | 15 | 0.75 | success | feasible | 0.786 | 4.300 | 1.182 | 2.307 | 45.625 | 1.083 | 62.3 | none | - |
| 50 | 20 | 1 | success | feasible | 0.386 | 4.100 | 0.228 | 0.266 | 0.349 | 0.834 | 62.7 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.357 | 3.900 | 0.370 | 0.352 | 22.633 | 0.572 | 63.1 | none | - |
| 50 | 30 | 1.50 | aborted | failed:slow_convergence | - | - | 2.253 | 10.072 | 29.123 | 1.186 | 62.9 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 50 | 35 | 1.75 | success | feasible | 0.957 | 4.450 | 1.662 | 3.747 | 31.451 | 1.011 | 62.6 | none | - |
| 50 | 40 | 2 | success | feasible | 0.129 | 3.350 | 0.337 | 0.410 | 0.587 | 1.209 | 62.5 | none | - |
| 50 | 45 | 2.25 | success | feasible | 0.350 | 3.750 | 0.507 | 0.662 | 1.127 | 1.401 | 62.8 | none | - |
| 50 | 50 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 1.885 | 3.843 | 5.429 | 1.500 | 38.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 50 | 55 | 2.75 | aborted | failed:track_limit_exceeded | - | - | 2.842 | 8.586 | 20.894 | 1.500 | 37.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 1.432 | 2.329 | 4.778 | 1.067 | 62.6 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 3.640 | 6.965 | 64.006 | 0.992 | 62.8 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 4.392 | 13.280 | 64.027 | 0.942 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 3.037 | 7.470 | 15.413 | 0.981 | 62.8 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.433 | 1.301 | 1.628 | 1.500 | 40.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 0.627 | 1.264 | 1.752 | 1.500 | 57.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 60 | 15 | 0.90 | success | feasible | 0.475 | 4.200 | 0.184 | 0.210 | 0.308 | 0.938 | 55.6 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.443 | 4.140 | 0.228 | 0.263 | 0.316 | 0.667 | 56.3 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0.754 | 4.200 | 1.979 | 5.495 | 33.808 | 0.771 | 56.5 | none | - |
| 60 | 30 | 1.80 | aborted | failed:slow_convergence | - | - | 1.928 | 6.440 | 18.424 | 0.961 | 37.9 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 1.729 | 3.945 | 22.679 | 1.030 | 38.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 1.936 | 6.477 | 21.565 | 1.139 | 56.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 1.881 | 3.845 | 23.021 | 1.257 | 56.4 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 1.369 | 2.140 | 4.606 | 0.907 | 56.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.98s exceeded cutoff=4.92s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 3.705 | 12.518 | 30.232 | 0.886 | 56.4 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 3.559 | 6.715 | 34.101 | 0.860 | 56.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 60 | 65 | 3.90 | aborted | failed:slow_convergence | - | - | 4.092 | 9.585 | 69.385 | 0.981 | 24.3 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 60 | 70 | 4.20 | aborted | failed:slow_convergence | - | - | 2.399 | 5.168 | 7.824 | 1.117 | 36.9 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 3.008 | 7.961 | 21.856 | 1.086 | 23.7 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 0.588 | 1.501 | 2.373 | 1.500 | 42.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 70 | 10 | 0.70 | aborted | failed:slow_convergence | - | - | 1.088 | 3.274 | 17.513 | 1.158 | 48.9 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 70 | 15 | 1.05 | success | deadline_missed | - | 3.990 | 2.248 | 5.693 | 101.079 | 0.721 | 51.7 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.414 | 4.130 | 0.293 | 0.342 | 0.518 | 0.681 | 52.0 | none | - |
| 70 | 25 | 1.75 | aborted | failed:slow_convergence | - | - | 1.766 | 6.950 | 15.348 | 1.082 | 52.0 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 1.962 | 3.185 | 32.814 | 0.955 | 52.0 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 70 | 35 | 2.45 | aborted | failed:slow_convergence | - | - | 1.919 | 6.040 | 8.549 | 1.196 | 19.8 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 1.779 | 3.760 | 11.079 | 1.311 | 15.7 | slow_convergence | early_abort_slow_convergence: sim_time=4.97s exceeded cutoff=4.92s |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 2.337 | 4.361 | 34.064 | 1.017 | 33.2 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 2.190 | 3.385 | 9.687 | 0.993 | 36.8 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 70 | 55 | 3.85 | aborted | failed:track_limit_exceeded | - | - | 2.524 | 2.966 | 36.692 | 1.500 | 19.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 5.490 | 26.220 | 33.987 | 1.500 | 22.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 70 | 65 | 4.55 | aborted | failed:track_limit_exceeded | - | - | 3.225 | 5.615 | 16.064 | 1.500 | 19.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 3.579 | 9.338 | 20.998 | 1.113 | 22.8 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 70 | 75 | 5.25 | aborted | failed:slow_convergence | - | - | 7.260 | 31.539 | 138.721 | 1.453 | 23.4 | slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.44s |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 2.396 | 8.564 | 32.722 | 1.500 | 43.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 80 | 10 | 0.80 | aborted | failed:slow_convergence | - | - | 0.620 | 1.757 | 2.383 | 1.082 | 6.5 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 80 | 15 | 1.20 | aborted | failed:slow_convergence | - | - | 1.295 | 3.729 | 15.341 | 0.800 | 20.8 | slow_convergence | early_abort_slow_convergence: sim_time=4.96s exceeded cutoff=4.92s |
| 80 | 20 | 1.60 | aborted | failed:slow_convergence | - | - | 1.301 | 2.655 | 13.605 | 0.815 | 20.5 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 80 | 25 | 2 | aborted | failed:slow_convergence | - | - | 2.331 | 6.582 | 19.462 | 0.885 | 20.3 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 80 | 30 | 2.40 | aborted | failed:slow_convergence | - | - | 1.480 | 3.600 | 12.100 | 1.161 | 19.3 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 2.372 | 10.700 | 16.081 | 1.335 | 17.7 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 3.168 | 14.613 | 32.729 | 1.182 | 21.7 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 2.908 | 6.363 | 26.846 | 1.394 | 20.9 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 80 | 50 | 4 | aborted | failed:track_limit_exceeded | - | - | 3.232 | 8.776 | 28.692 | 1.500 | 16.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 80 | 55 | 4.40 | aborted | failed:track_limit_exceeded | - | - | 3.353 | 9.253 | 33.677 | 1.500 | 16.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 3.456 | 9.452 | 23.859 | 1.500 | 21.7 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 2.846 | 4.882 | 11.043 | 1.422 | 21.2 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 80 | 70 | 5.60 | aborted | failed:slow_convergence | - | - | 2.763 | 4.097 | 20.385 | 0.975 | 21.2 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 80 | 75 | 6 | aborted | failed:slow_convergence | - | - | 7.006 | 24.740 | 77.478 | 0.822 | 21.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 0.374 | 0.508 | 0.548 | 1.500 | 18.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 10 | 0.90 | aborted | failed:slow_convergence | - | - | 0.638 | 1.086 | 2.000 | 1.001 | 8.7 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 90 | 15 | 1.35 | aborted | failed:slow_convergence | - | - | 2.069 | 5.840 | 35.572 | 0.909 | 19.5 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 90 | 20 | 1.80 | aborted | failed:slow_convergence | - | - | 1.214 | 2.660 | 6.676 | 0.887 | 19.9 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 90 | 25 | 2.25 | aborted | failed:slow_convergence | - | - | 2.529 | 6.463 | 36.285 | 1.072 | 19.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 1.151 | 1.862 | 2.158 | 1.334 | 20.9 | slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.92s |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 4.216 | 14.996 | 62.705 | 1.163 | 19.6 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 90 | 40 | 3.60 | aborted | failed:slow_convergence | - | - | 1.906 | 3.169 | 7.256 | 1.299 | 19.0 | slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.92s |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 3.243 | 10.866 | 14.829 | 1.500 | 18.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 2.720 | 4.748 | 13.295 | 1.500 | 17.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 55 | 4.95 | aborted | failed:track_limit_exceeded | - | - | 2.897 | 8.598 | 13.581 | 1.500 | 19.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 3.542 | 8.608 | 13.320 | 1.256 | 20.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 90 | 65 | 5.85 | aborted | failed:slow_convergence | - | - | 9.163 | 45.413 | 69.583 | 0.796 | 19.5 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 90 | 70 | 6.30 | aborted | failed:slow_convergence | - | - | 4.219 | 13.146 | 23.317 | 0.900 | 19.3 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 8.731 | 32.210 | 66.176 | 1.019 | 19.7 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 100 | 5 | 0.50 | aborted | failed:slow_convergence | - | - | 0.597 | 1.693 | 2.300 | 1.493 | 14.9 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 100 | 10 | 1 | aborted | failed:slow_convergence | - | - | 0.999 | 2.828 | 7.098 | 0.887 | 13.4 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 100 | 15 | 1.50 | aborted | failed:slow_convergence | - | - | 1.304 | 3.053 | 10.786 | 0.816 | 18.6 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 1.048 | 1.684 | 2.349 | 0.930 | 18.1 | slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.92s |
| 100 | 25 | 2.50 | aborted | failed:slow_convergence | - | - | 2.720 | 6.550 | 39.385 | 1.258 | 17.9 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 2.038 | 5.547 | 10.060 | 1.178 | 17.6 | slow_convergence | early_abort_slow_convergence: sim_time=5.50s exceeded cutoff=5.44s |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 2.713 | 7.658 | 25.193 | 1.283 | 18.5 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 2.234 | 5.630 | 13.457 | 1.500 | 17.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 45 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 3.448 | 10.638 | 18.150 | 1.500 | 14.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 50 | 5 | aborted | failed:track_limit_exceeded | - | - | 1.954 | 3.167 | 3.926 | 1.500 | 17.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 55 | 5.50 | aborted | failed:slow_convergence | - | - | 6.979 | 26.978 | 87.929 | 1.168 | 18.7 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 100 | 60 | 6 | aborted | failed:slow_convergence | - | - | 4.570 | 8.178 | 47.003 | 1.215 | 18.2 | slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.92s |
| 100 | 65 | 6.50 | aborted | failed:slow_convergence | - | - | 3.302 | 6.818 | 17.857 | 0.949 | 18.2 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 100 | 70 | 7 | aborted | failed:slow_convergence | - | - | 8.632 | 33.907 | 154.347 | 1.100 | 18.5 | slow_convergence | early_abort_slow_convergence: sim_time=5.50s exceeded cutoff=5.44s |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 6.645 | 16.447 | 97.521 | 0.802 | 18.8 | slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.92s |
