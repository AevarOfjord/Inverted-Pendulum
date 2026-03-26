# Control-Interval Sweep Summary for 2 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 41 / 41 / 19
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 70 ms / H=10
- Feasibility context: feasible
- Control interval: 70 ms, Horizon: 10 (0.70 s)
- Score: 0.017
- Convergence time: 1.820 s
- Avg / P95 / Max solve: 0.748 / 0.988 / 2.295 ms
- Cart max displacement: 0.532 m
- Max force: 50.3 N

## Why This Won

- Ranked from 19 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 80 ms / H=10 with max solve time 1.525 ms.
- Smallest cart displacement among converged rows: 90 ms / H=15 with cart max 0.432 m.
- Feasible coverage is 0.127 of the explored grid; relaxed-feasible coverage is 0.127.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms / H=10 | feasible | 0.017 | 1.820 | 0.748 | 0.988 | 2.295 | 0.532 | 50.3 |
| 2 | 70 ms / H=20 | feasible | 0.106 | 2.100 | 1.312 | 1.743 | 2.455 | 0.645 | 22.5 |
| 3 | 60 ms / H=15 | feasible | 0.167 | 2.640 | 0.832 | 1.250 | 1.732 | 0.966 | 39.0 |
| 4 | 80 ms / H=10 | feasible | 0.175 | 2.640 | 0.759 | 1.097 | 1.525 | 0.734 | 38.3 |
| 5 | 50 ms / H=30 | feasible | 0.194 | 2.450 | 1.476 | 2.007 | 5.823 | 0.885 | 28.1 |
| 6 | 40 ms / H=20 | feasible | 0.258 | 2.640 | 1.001 | 1.328 | 2.030 | 0.943 | 48.8 |
| 7 | 50 ms / H=25 | feasible | 0.333 | 2.650 | 1.284 | 1.778 | 2.882 | 0.612 | 32.7 |
| 8 | 90 ms / H=15 | feasible | 0.383 | 2.700 | 1.291 | 1.760 | 2.191 | 0.432 | 27.3 |

## Failure / Exclusion Breakdown

- `failed_run`: 109
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 22
- `feasible`: 19

## Best By Specialty

- Fastest convergence: 70 ms / H=10 (1.820 s)
- Lowest P95 solve time: 70 ms / H=10 (0.988 ms)
- Smallest cart displacement: 90 ms / H=15 (0.432 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=75 | deadline_missed | - | 3.120 | 17.286 | 1.152 |
| 20 | 20 ms / H=60 | deadline_missed | - | 2.220 | 10.564 | 0.810 |
| 30 | 30 ms / H=35 | feasible | 0.806 | 2.760 | 6.912 | 1.063 |
| 40 | 40 ms / H=20 | feasible | 0.258 | 2.640 | 1.328 | 0.943 |
| 50 | 50 ms / H=30 | feasible | 0.194 | 2.450 | 2.007 | 0.885 |
| 60 | 60 ms / H=15 | feasible | 0.167 | 2.640 | 1.250 | 0.966 |
| 70 | 70 ms / H=10 | feasible | 0.017 | 1.820 | 0.988 | 0.532 |
| 80 | 80 ms / H=10 | feasible | 0.175 | 2.640 | 1.097 | 0.734 |
| 90 | 90 ms / H=15 | feasible | 0.383 | 2.700 | 1.760 | 0.432 |
| 100 | 100 ms / H=10 | feasible | 0.867 | 3.200 | 8.757 | 1.277 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 70 ms / H=10 | feasible | 0.017 | 1.820 | 0.988 | 0.532 |
| 15 | 60 ms / H=15 | feasible | 0.167 | 2.640 | 1.250 | 0.966 |
| 20 | 70 ms / H=20 | feasible | 0.106 | 2.100 | 1.743 | 0.645 |
| 25 | 50 ms / H=25 | feasible | 0.333 | 2.650 | 1.778 | 0.612 |
| 30 | 50 ms / H=30 | feasible | 0.194 | 2.450 | 2.007 | 0.885 |
| 35 | 30 ms / H=35 | feasible | 0.806 | 2.760 | 6.912 | 1.063 |
| 40 | 30 ms / H=40 | deadline_missed | - | 2.610 | 10.809 | 0.651 |
| 45 | 40 ms / H=45 | feasible | 0.442 | 2.680 | 2.869 | 0.934 |
| 50 | 30 ms / H=50 | deadline_missed | - | 2.790 | 13.363 | 1.082 |
| 55 | 20 ms / H=55 | deadline_missed | - | 2.880 | 11.476 | 0.965 |
| 60 | 20 ms / H=60 | deadline_missed | - | 2.220 | 10.564 | 0.810 |
| 65 | 20 ms / H=65 | deadline_missed | - | 2.780 | 17.423 | 1.151 |
| 70 | 20 ms / H=70 | deadline_missed | - | 3.020 | 16.969 | 1.244 |
| 75 | 10 ms / H=75 | deadline_missed | - | 3.120 | 17.286 | 1.152 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 0.621 | 1.792 | 7.048 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 1.441 | 4.985 | 23.942 | 1.429 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.23s exceeded cutoff=3.22s |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 1.447 | 5.555 | 27.341 | 1.474 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 2.022 | 4.619 | 53.820 | 1.504 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.504m exceeded limit=1.500m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 2.787 | 9.425 | 40.626 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 2.646 | 7.388 | 26.586 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 35 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 3.397 | 11.765 | 39.251 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 40 | 0.40 | aborted | failed:slow_convergence | - | - | 3.190 | 10.191 | 41.828 | 1.413 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 45 | 0.45 | aborted | failed:slow_convergence | - | - | 3.641 | 12.449 | 27.366 | 0.839 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.23s exceeded cutoff=3.22s |
| 10 | 50 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 4.297 | 14.758 | 32.625 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 55 | 0.55 | aborted | failed:slow_convergence | - | - | 4.666 | 14.238 | 56.310 | 1.334 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.23s exceeded cutoff=3.22s |
| 10 | 60 | 0.60 | aborted | failed:slow_convergence | - | - | 4.668 | 15.286 | 43.175 | 1.187 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 65 | 0.65 | aborted | failed:slow_convergence | - | - | 4.044 | 11.673 | 27.180 | 1.225 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.23s exceeded cutoff=3.22s |
| 10 | 70 | 0.70 | aborted | failed:slow_convergence | - | - | 4.998 | 12.608 | 40.525 | 1.141 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.13s exceeded cutoff=3.12s |
| 10 | 75 | 0.75 | success | deadline_missed | - | 3.120 | 5.289 | 17.286 | 48.196 | 1.152 | 80.0 | none | - |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 0.936 | 3.566 | 16.810 | 1.477 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.14s exceeded cutoff=3.12s |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 1.923 | 4.681 | 29.166 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.906 | 5.527 | 30.297 | 1.501 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.501m exceeded limit=1.500m |
| 20 | 20 | 0.40 | aborted | failed:slow_convergence | - | - | 1.591 | 5.151 | 13.335 | 0.910 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.14s exceeded cutoff=3.12s |
| 20 | 25 | 0.50 | aborted | failed:slow_convergence | - | - | 2.199 | 7.187 | 32.127 | 0.877 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 20 | 30 | 0.60 | aborted | failed:slow_convergence | - | - | 2.637 | 9.123 | 34.511 | 1.141 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.14s exceeded cutoff=3.12s |
| 20 | 35 | 0.70 | aborted | failed:slow_convergence | - | - | 2.925 | 9.105 | 24.028 | 1.168 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 20 | 40 | 0.80 | success | deadline_missed | - | 3.060 | 2.820 | 8.732 | 55.953 | 1.056 | 80 | none | - |
| 20 | 45 | 0.90 | aborted | failed:slow_convergence | - | - | 3.403 | 11.388 | 41.088 | 1.445 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 20 | 50 | 1 | success | deadline_missed | - | 2.800 | 3.663 | 12.909 | 53.561 | 1.078 | 46.3 | none | - |
| 20 | 55 | 1.10 | success | deadline_missed | - | 2.880 | 3.649 | 11.476 | 41.622 | 0.965 | 37.2 | none | - |
| 20 | 60 | 1.20 | success | deadline_missed | - | 2.220 | 3.685 | 10.564 | 47.685 | 0.810 | 36.4 | none | - |
| 20 | 65 | 1.30 | success | deadline_missed | - | 2.780 | 5.162 | 17.423 | 89.052 | 1.151 | 53.0 | none | - |
| 20 | 70 | 1.40 | success | deadline_missed | - | 3.020 | 5.455 | 16.969 | 58.676 | 1.244 | 60.0 | none | - |
| 20 | 75 | 1.50 | aborted | failed:slow_convergence | - | - | 5.989 | 16.330 | 147.028 | 1.312 | 53.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.14s exceeded cutoff=3.12s |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 1.265 | 4.444 | 30.471 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.933 | 5.304 | 23.841 | 1.504 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.504m exceeded limit=1.500m |
| 30 | 15 | 0.45 | aborted | failed:slow_convergence | - | - | 1.930 | 7.632 | 17.471 | 1.037 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 30 | 20 | 0.60 | success | deadline_missed | - | 3.180 | 1.569 | 3.998 | 45.082 | 0.732 | 43.1 | none | - |
| 30 | 25 | 0.75 | success | deadline_missed | - | 2.790 | 2.222 | 8.271 | 40.953 | 0.961 | 61.0 | none | - |
| 30 | 30 | 0.90 | success | deadline_missed | - | 2.550 | 2.183 | 8.181 | 32.784 | 0.973 | 54.3 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.806 | 2.760 | 2.305 | 6.912 | 22.635 | 1.063 | 46.5 | none | - |
| 30 | 40 | 1.20 | success | deadline_missed | - | 2.610 | 3.130 | 10.809 | 50.778 | 0.651 | 33.9 | none | - |
| 30 | 45 | 1.35 | success | deadline_missed | - | 2.670 | 3.239 | 9.337 | 50.158 | 1.052 | 40.7 | none | - |
| 30 | 50 | 1.50 | success | deadline_missed | - | 2.790 | 4.200 | 13.363 | 103.130 | 1.082 | 41.0 | none | - |
| 30 | 55 | 1.65 | success | deadline_missed | - | 2.910 | 3.815 | 11.274 | 49.623 | 1.075 | 37.6 | none | - |
| 30 | 60 | 1.80 | success | deadline_missed | - | 2.850 | 3.686 | 10.640 | 55.997 | 1.017 | 38.7 | none | - |
| 30 | 65 | 1.95 | success | deadline_missed | - | 2.970 | 8.125 | 27.765 | 85.011 | 1.045 | 34.6 | none | - |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 4.435 | 13.289 | 20.024 | 1.254 | 42.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 6.666 | 18.658 | 36.145 | 1.386 | 38.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 0.956 | 2.235 | 9.913 | 1.351 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.16s exceeded cutoff=3.12s |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 2.718 | 9.879 | 27.711 | 1.599 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.599m exceeded limit=1.500m |
| 40 | 15 | 0.60 | aborted | failed:slow_convergence | - | - | 1.442 | 3.407 | 10.907 | 0.624 | 60.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.16s exceeded cutoff=3.12s |
| 40 | 20 | 0.80 | success | feasible | 0.258 | 2.640 | 1.001 | 1.328 | 2.030 | 0.943 | 48.8 | none | - |
| 40 | 25 | 1 | success | deadline_missed | - | 2.800 | 3.116 | 12.954 | 52.994 | 1.125 | 42.4 | none | - |
| 40 | 30 | 1.20 | success | feasible | 0.425 | 2.680 | 1.399 | 1.960 | 4.048 | 0.776 | 35.1 | none | - |
| 40 | 35 | 1.40 | success | deadline_missed | - | 2.120 | 3.801 | 13.430 | 42.260 | 0.760 | 28.8 | none | - |
| 40 | 40 | 1.60 | success | deadline_missed | - | 3 | 6.619 | 22.566 | 90.670 | 1.122 | 33.3 | none | - |
| 40 | 45 | 1.80 | success | feasible | 0.442 | 2.680 | 2.108 | 2.869 | 4.888 | 0.934 | 35.8 | none | - |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 4.557 | 11.242 | 27.539 | 1.293 | 44.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 5.285 | 12.571 | 42.816 | 1.414 | 37.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.16s exceeded cutoff=3.12s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 5.552 | 17.266 | 33.107 | 1.499 | 64.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 7.088 | 23.886 | 49.665 | 1.137 | 36.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.16s exceeded cutoff=3.12s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 7.946 | 20.546 | 119.193 | 1.474 | 41.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.16s exceeded cutoff=3.12s |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 7.075 | 16.730 | 32.398 | 1.031 | 45.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 50 | 5 | 0.25 | aborted | failed:slow_convergence | - | - | 0.774 | 1.764 | 5.199 | 1.499 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 10 | 0.50 | aborted | failed:slow_convergence | - | - | 2.468 | 6.833 | 22.481 | 1.476 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.22s |
| 50 | 15 | 0.75 | success | feasible | 0.944 | 3 | 2.626 | 11.439 | 30.126 | 0.729 | 45.7 | none | - |
| 50 | 20 | 1 | success | feasible | 0.817 | 2.850 | 2.435 | 7.353 | 25.521 | 1.077 | 39.0 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.333 | 2.650 | 1.284 | 1.778 | 2.882 | 0.612 | 32.7 | none | - |
| 50 | 30 | 1.50 | success | feasible | 0.194 | 2.450 | 1.476 | 2.007 | 5.823 | 0.885 | 28.1 | none | - |
| 50 | 35 | 1.75 | success | deadline_missed | - | 2.450 | 6.299 | 20.409 | 86.690 | 0.883 | 32.4 | none | - |
| 50 | 40 | 2 | aborted | failed:slow_convergence | - | - | 3.128 | 6.837 | 22.706 | 1.188 | 39.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 3.896 | 11.585 | 25.015 | 1.443 | 33.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.22s |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 4.374 | 10.801 | 15.154 | 1.500 | 29.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.22s |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 5.635 | 16.423 | 39.794 | 1.476 | 31.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.40s |
| 50 | 60 | 3 | success | deadline_missed | - | 3.350 | 5.875 | 16.542 | 88.939 | 0.856 | 47.5 | none | - |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 9.580 | 22.843 | 68.847 | 1.293 | 56.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 7.779 | 24.028 | 33.497 | 1.376 | 33.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.22s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 7.580 | 20.322 | 22.524 | 1.500 | 37.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.756 | 1.598 | 3.203 | 1.981 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.981m exceeded limit=1.500m |
| 60 | 10 | 0.60 | aborted | failed:slow_convergence | - | - | 1.503 | 6.218 | 11.856 | 0.973 | 54.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.12s |
| 60 | 15 | 0.90 | success | feasible | 0.167 | 2.640 | 0.832 | 1.250 | 1.732 | 0.966 | 39.0 | none | - |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 3.652 | 15.227 | 20.750 | 1.746 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.746m exceeded limit=1.500m |
| 60 | 25 | 1.50 | success | deadline_missed | - | 2.400 | 4.460 | 15.017 | 110.926 | 0.872 | 28.6 | none | - |
| 60 | 30 | 1.80 | success | feasible | 0.872 | 2.880 | 3.509 | 11.430 | 30.334 | 1.001 | 30.7 | none | - |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 2.857 | 7.404 | 20.942 | 1.359 | 37.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 7.183 | 33.585 | 60.624 | 1.467 | 36.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 3.577 | 8.315 | 18.643 | 1.351 | 51.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.12s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 4.251 | 11.156 | 18.518 | 0.945 | 47.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 5.260 | 13.412 | 23.395 | 1.246 | 36.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 5.140 | 16.620 | 21.571 | 1.402 | 34.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 60 | 65 | 3.90 | aborted | failed:slow_convergence | - | - | 6.342 | 21.168 | 43.985 | 1.487 | 38.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 60 | 70 | 4.20 | aborted | failed:slow_convergence | - | - | 8.279 | 18.852 | 39.076 | 1.473 | 39.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 5.131 | 9.021 | 27.208 | 1.348 | 38.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 1.366 | 4.061 | 4.287 | 1.612 | 71.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.612m exceeded limit=1.500m |
| 70 | 10 | 0.70 | success | feasible | 0.017 | 1.820 | 0.748 | 0.988 | 2.295 | 0.532 | 50.3 | none | - |
| 70 | 15 | 1.05 | success | feasible | 0.761 | 2.800 | 2.458 | 8.594 | 25.121 | 1.072 | 48.2 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.106 | 2.100 | 1.312 | 1.743 | 2.455 | 0.645 | 22.5 | none | - |
| 70 | 25 | 1.75 | success | feasible | 0.733 | 2.730 | 4.042 | 13.366 | 31.908 | 0.953 | 28.9 | none | - |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 6.185 | 19.002 | 45.858 | 1.343 | 41.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 9.052 | 20.071 | 56.690 | 1.693 | 78.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.693m exceeded limit=1.500m |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 5.255 | 9.660 | 39.203 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.22s |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 9.526 | 21.559 | 50.868 | 1.285 | 28.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.22s |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 6.123 | 14.033 | 25.842 | 1.349 | 37.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 7.558 | 20.280 | 25.617 | 1.477 | 38.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.87s exceeded cutoff=2.82s |
| 70 | 60 | 4.20 | aborted | failed:slow_convergence | - | - | 9.945 | 45.790 | 62.263 | 1.500 | 35.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 8.049 | 21.148 | 30.263 | 1.400 | 35.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.22s |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 5.055 | 7.597 | 8.663 | 1.396 | 29.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.87s exceeded cutoff=2.82s |
| 70 | 75 | 5.25 | aborted | failed:slow_convergence | - | - | 7.231 | 17.336 | 25.450 | 1.423 | 29.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.87s exceeded cutoff=2.82s |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 1.501 | 4.636 | 16.765 | 1.626 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.626m exceeded limit=1.500m |
| 80 | 10 | 0.80 | success | feasible | 0.175 | 2.640 | 0.759 | 1.097 | 1.525 | 0.734 | 38.3 | none | - |
| 80 | 15 | 1.20 | success | feasible | 0.608 | 2.720 | 2.623 | 9.221 | 32.552 | 0.860 | 39.8 | none | - |
| 80 | 20 | 1.60 | success | feasible | 0.592 | 2.720 | 2.914 | 8.413 | 23.445 | 0.982 | 43.6 | none | - |
| 80 | 25 | 2 | aborted | failed:slow_convergence | - | - | 3.949 | 7.308 | 49.105 | 1.235 | 41.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.22s |
| 80 | 30 | 2.40 | aborted | failed:slow_convergence | - | - | 5.047 | 14.376 | 25.437 | 1.487 | 51.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.22s |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 3.580 | 8.631 | 9.628 | 1.493 | 27.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.22s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 2.459 | 2.996 | 3.060 | 0.925 | 31.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 5.611 | 8.916 | 56.555 | 1.434 | 37.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.40s |
| 80 | 50 | 4 | aborted | failed:slow_convergence | - | - | 7.242 | 17.463 | 22.499 | 1.477 | 37.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.22s |
| 80 | 55 | 4.40 | aborted | failed:track_limit_exceeded | - | - | 9.088 | 39.361 | 50.345 | 1.500 | 18.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 5.703 | 11.676 | 17.521 | 1.367 | 34.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.12s |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 6.650 | 13.103 | 15.758 | 1.448 | 29.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.12s |
| 80 | 70 | 5.60 | aborted | failed:slow_convergence | - | - | 6.647 | 13.517 | 15.111 | 1.471 | 39.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.12s |
| 80 | 75 | 6 | aborted | failed:track_limit_exceeded | - | - | 9.930 | 17.974 | 19.585 | 1.500 | 41.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 5 | 0.45 | aborted | failed:slow_convergence | - | - | 0.755 | 1.378 | 1.821 | 1.011 | 21.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 2.714 | 8.099 | 10.933 | 1.561 | 56.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.561m exceeded limit=1.500m |
| 90 | 15 | 1.35 | success | feasible | 0.383 | 2.700 | 1.291 | 1.760 | 2.191 | 0.432 | 27.3 | none | - |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 4.312 | 11.583 | 20.308 | 1.703 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.703m exceeded limit=1.500m |
| 90 | 25 | 2.25 | aborted | failed:slow_convergence | - | - | 4.725 | 10.478 | 40.329 | 1.500 | 42.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 6.288 | 18.363 | 23.514 | 1.433 | 57.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 5.484 | 11.437 | 29.361 | 1.003 | 38.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 90 | 40 | 3.60 | aborted | failed:slow_convergence | - | - | 5.950 | 15.259 | 15.721 | 1.356 | 37.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 10.946 | 41.084 | 55.227 | 1.503 | 26.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.503m exceeded limit=1.500m |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 8.820 | 16.161 | 22.348 | 1.500 | 15.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 9.441 | 18.434 | 60.500 | 1.461 | 29.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 15.309 | 52.694 | 108.942 | 1.420 | 29.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 15.543 | 32.131 | 44.268 | 1.500 | 39.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 70 | 6.30 | aborted | failed:track_limit_exceeded | - | - | 9.971 | 20.979 | 29.237 | 1.500 | 37.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 75 | 6.75 | aborted | failed:track_limit_exceeded | - | - | 8.778 | 13.451 | 15.644 | 1.500 | 15.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 1.497 | 4.498 | 7.601 | 1.654 | 51.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.654m exceeded limit=1.500m |
| 100 | 10 | 1 | success | feasible | 0.867 | 3.200 | 2.478 | 8.757 | 28.097 | 1.277 | 36.0 | none | - |
| 100 | 15 | 1.50 | aborted | failed:slow_convergence | - | - | 3.142 | 7.990 | 17.992 | 0.802 | 26.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.12s |
| 100 | 20 | 2 | aborted | failed:track_limit_exceeded | - | - | 4.235 | 10.924 | 19.916 | 1.867 | 69.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.867m exceeded limit=1.500m |
| 100 | 25 | 2.50 | aborted | failed:slow_convergence | - | - | 3.824 | 8.374 | 12.157 | 1.296 | 46.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.22s |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 4.391 | 9.768 | 16.968 | 0.923 | 41.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.22s |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 7.073 | 14.850 | 20.280 | 1.318 | 52.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.12s |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 6.576 | 13.146 | 18.288 | 1.500 | 33.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 11.527 | 37.680 | 74.476 | 1.454 | 33.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.22s |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 10.418 | 17.224 | 23.720 | 1.335 | 28.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.22s |
| 100 | 55 | 5.50 | aborted | failed:slow_convergence | - | - | 10.608 | 33.438 | 38.728 | 1.500 | 33.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.22s |
| 100 | 60 | 6 | aborted | failed:track_limit_exceeded | - | - | 6.951 | 13.285 | 34.481 | 1.500 | 36.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 7.295 | 12.312 | 16.172 | 1.500 | 14.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 70 | 7 | aborted | failed:slow_convergence | - | - | 11.631 | 25.744 | 36.629 | 1.500 | 35.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.12s |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 17.960 | 37.986 | 42.227 | 1.419 | 37.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.22s |
