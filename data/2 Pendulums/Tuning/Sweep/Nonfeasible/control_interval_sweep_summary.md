# Control-Interval Sweep Summary for 2 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 35 / 35 / 35
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 70 ms / H=10
- Feasibility context: feasible
- Control interval: 70 ms, Horizon: 10 (0.70 s)
- Score: 0
- Convergence time: 1.820 s
- Avg / P95 / Max solve: 0.602 / 0.970 / 5.369 ms
- Cart max displacement: 0.532 m
- Max force: 50.3 N

## Why This Won

- Ranked from 35 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 60 ms / H=15 with max solve time 3.833 ms.
- Smallest cart displacement among converged rows: 90 ms / H=15 with cart max 0.432 m.
- Feasible coverage is 0.233 of the explored grid; relaxed-feasible coverage is 0.233.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms / H=10 | feasible | 0 | 1.820 | 0.602 | 0.970 | 5.369 | 0.532 | 50.3 |
| 2 | 70 ms / H=20 | feasible | 0.047 | 2.100 | 1.131 | 1.380 | 28.390 | 0.645 | 22.5 |
| 3 | 60 ms / H=15 | feasible | 0.101 | 2.400 | 0.588 | 0.905 | 3.833 | 0.950 | 44.1 |
| 4 | 40 ms / H=35 | feasible | 0.103 | 2.120 | 1.381 | 1.970 | 18.817 | 0.760 | 28.7 |
| 5 | 60 ms / H=25 | feasible | 0.110 | 2.400 | 0.989 | 1.121 | 20.538 | 0.872 | 28.6 |
| 6 | 20 ms / H=60 | feasible | 0.176 | 2.200 | 1.430 | 1.918 | 68.251 | 0.809 | 37.0 |
| 7 | 50 ms / H=30 | feasible | 0.176 | 2.450 | 1.283 | 1.568 | 42.046 | 0.885 | 28.1 |
| 8 | 30 ms / H=30 | feasible | 0.221 | 2.490 | 0.594 | 0.823 | 14.550 | 0.917 | 51.3 |

## Failure / Exclusion Breakdown

- `failed_run`: 115
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 35

## Best By Specialty

- Fastest convergence: 70 ms / H=10 (1.820 s)
- Lowest P95 solve time: 30 ms / H=30 (0.823 ms)
- Smallest cart displacement: 90 ms / H=15 (0.432 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=75 | feasible | 0.846 | 2.760 | 12.606 | 0.944 |
| 20 | 20 ms / H=60 | feasible | 0.176 | 2.200 | 1.918 | 0.809 |
| 30 | 30 ms / H=30 | feasible | 0.221 | 2.490 | 0.823 | 0.917 |
| 40 | 40 ms / H=35 | feasible | 0.103 | 2.120 | 1.970 | 0.760 |
| 50 | 50 ms / H=30 | feasible | 0.176 | 2.450 | 1.568 | 0.885 |
| 60 | 60 ms / H=15 | feasible | 0.101 | 2.400 | 0.905 | 0.950 |
| 70 | 70 ms / H=10 | feasible | 0 | 1.820 | 0.970 | 0.532 |
| 80 | 80 ms / H=10 | feasible | 0.271 | 2.560 | 2.224 | 0.808 |
| 90 | 90 ms / H=15 | feasible | 0.482 | 2.700 | 6.426 | 0.432 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 70 ms / H=10 | feasible | 0 | 1.820 | 0.970 | 0.532 |
| 15 | 60 ms / H=15 | feasible | 0.101 | 2.400 | 0.905 | 0.950 |
| 20 | 70 ms / H=20 | feasible | 0.047 | 2.100 | 1.380 | 0.645 |
| 25 | 60 ms / H=25 | feasible | 0.110 | 2.400 | 1.121 | 0.872 |
| 30 | 50 ms / H=30 | feasible | 0.176 | 2.450 | 1.568 | 0.885 |
| 35 | 40 ms / H=35 | feasible | 0.103 | 2.120 | 1.970 | 0.760 |
| 40 | 30 ms / H=40 | feasible | 0.500 | 2.610 | 6.246 | 0.627 |
| 45 | 20 ms / H=45 | feasible | 0.296 | 2.480 | 2.227 | 0.895 |
| 50 | 20 ms / H=50 | feasible | 0.646 | 2.680 | 7.788 | 0.998 |
| 55 | 20 ms / H=55 | feasible | 0.900 | 2.840 | 8.753 | 0.918 |
| 60 | 20 ms / H=60 | feasible | 0.176 | 2.200 | 1.918 | 0.809 |
| 65 | 30 ms / H=65 | feasible | 0.876 | 2.850 | 10.022 | 0.999 |
| 70 | 20 ms / H=70 | feasible | 0.497 | 2.520 | 9.729 | 1 |
| 75 | 20 ms / H=75 | feasible | 0.322 | 2.480 | 2.913 | 1.000 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 0.655 | 0.732 | 30.460 | 1.000 | 77.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 1.125 | 1.628 | 70.959 | 0.900 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 1.249 | 3.057 | 20.560 | 1.000 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 1.615 | 4.042 | 9.317 | 1 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 1.903 | 5.417 | 20.159 | 1 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 2.031 | 7.462 | 27.152 | 1.000 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 35 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 4.747 | 28.447 | 45.784 | 1.000 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 40 | 0.40 | aborted | failed:slow_convergence | - | - | 2.491 | 8.510 | 42.222 | 1 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 45 | 0.45 | aborted | failed:slow_convergence | - | - | 2.139 | 5.549 | 33.689 | 0.843 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 50 | 0.50 | aborted | failed:slow_convergence | - | - | 3.127 | 10.639 | 52.963 | 0.972 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 55 | 0.55 | aborted | failed:slow_convergence | - | - | 3.447 | 8.976 | 53.758 | 0.940 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 60 | 0.60 | aborted | failed:slow_convergence | - | - | 3.364 | 9.293 | 73.556 | 0.995 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 65 | 0.65 | aborted | failed:slow_convergence | - | - | 3.850 | 10.807 | 57.013 | 0.981 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 70 | 0.70 | aborted | failed:slow_convergence | - | - | 2.689 | 5.885 | 43.883 | 0.943 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 75 | 0.75 | success | feasible | 0.846 | 2.760 | 3.487 | 12.606 | 76.328 | 0.944 | 80.0 | none | - |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 1.018 | 1.558 | 52.608 | 0.904 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 2.543 | 10.130 | 48.304 | 1.000 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.654 | 7.418 | 9.264 | 1.056 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.056m exceeded limit=1.000m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 1.292 | 3.939 | 6.854 | 1 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 25 | 0.50 | success | feasible | 0.885 | 4.700 | 1.490 | 3.747 | 70.958 | 0.877 | 80 | none | - |
| 20 | 30 | 0.60 | success | feasible | 0.935 | 3.580 | 2.300 | 7.618 | 70.223 | 0.990 | 80 | none | - |
| 20 | 35 | 0.70 | aborted | failed:slow_convergence | - | - | 1.750 | 5.335 | 20.597 | 0.959 | 71.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 20 | 40 | 0.80 | success | feasible | 0.531 | 2.600 | 2.282 | 8.321 | 78.532 | 0.910 | 80.0 | none | - |
| 20 | 45 | 0.90 | success | feasible | 0.296 | 2.480 | 1.540 | 2.227 | 63.695 | 0.895 | 73.8 | none | - |
| 20 | 50 | 1 | success | feasible | 0.646 | 2.680 | 2.628 | 7.788 | 76.544 | 0.998 | 42.6 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.900 | 2.840 | 2.935 | 8.753 | 73.877 | 0.918 | 36.6 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.176 | 2.200 | 1.430 | 1.918 | 68.251 | 0.809 | 37.0 | none | - |
| 20 | 65 | 1.30 | aborted | failed:track_limit_exceeded | - | - | 3.452 | 9.607 | 18.037 | 1.000 | 33.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 20 | 70 | 1.40 | success | feasible | 0.497 | 2.520 | 3.208 | 9.729 | 58.386 | 1 | 49.6 | none | - |
| 20 | 75 | 1.50 | success | feasible | 0.322 | 2.480 | 1.787 | 2.913 | 33.440 | 1.000 | 53.1 | none | - |
| 30 | 5 | 0.15 | aborted | failed:slow_convergence | - | - | 0.920 | 2.349 | 18.056 | 0.909 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 30 | 10 | 0.30 | aborted | failed:slow_convergence | - | - | 1.191 | 4.307 | 18.827 | 0.932 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 1.539 | 2.097 | 50.126 | 1 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 30 | 20 | 0.60 | aborted | failed:slow_convergence | - | - | 1.115 | 2.471 | 13.320 | 0.732 | 43.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 30 | 25 | 0.75 | success | feasible | 0.753 | 2.790 | 1.345 | 4.530 | 28.950 | 0.952 | 60.3 | none | - |
| 30 | 30 | 0.90 | success | feasible | 0.221 | 2.490 | 0.594 | 0.823 | 14.550 | 0.917 | 51.3 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.553 | 2.670 | 1.945 | 5.809 | 54.552 | 0.958 | 39.9 | none | - |
| 30 | 40 | 1.20 | success | feasible | 0.500 | 2.610 | 2.118 | 6.246 | 56.411 | 0.627 | 32.9 | none | - |
| 30 | 45 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 2.087 | 4.083 | 8.819 | 1.000 | 23.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 30 | 50 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 2.535 | 6.078 | 8.884 | 1.000 | 33.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 30 | 55 | 1.65 | aborted | failed:track_limit_exceeded | - | - | 2.959 | 8.147 | 11.846 | 1.000 | 37.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 30 | 60 | 1.80 | success | feasible | 0.741 | 2.730 | 3.007 | 10.279 | 40.036 | 0.980 | 32.3 | none | - |
| 30 | 65 | 1.95 | success | feasible | 0.876 | 2.850 | 3.148 | 10.022 | 60.484 | 0.999 | 36.2 | none | - |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 3.905 | 13.064 | 25.368 | 1.000 | 67.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 4.472 | 11.163 | 68.538 | 1.000 | 35.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 40 | 5 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 1.789 | 9.026 | 19.389 | 1.000 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 1.013 | 2.461 | 5.394 | 1.091 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.091m exceeded limit=1.000m |
| 40 | 15 | 0.60 | aborted | failed:slow_convergence | - | - | 1.091 | 2.695 | 4.355 | 0.624 | 60.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 40 | 20 | 0.80 | success | feasible | 0.625 | 2.760 | 1.580 | 2.995 | 74.918 | 0.967 | 38.5 | none | - |
| 40 | 25 | 1 | aborted | failed:track_limit_exceeded | - | - | 1.897 | 4.822 | 4.887 | 1.000 | 37.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 40 | 30 | 1.20 | success | feasible | 0.415 | 2.640 | 1.667 | 3.605 | 13.240 | 0.754 | 35.3 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.103 | 2.120 | 1.381 | 1.970 | 18.817 | 0.760 | 28.7 | none | - |
| 40 | 40 | 1.60 | success | feasible | 0.575 | 2.680 | 2.803 | 7.497 | 70.766 | 1.000 | 34.9 | none | - |
| 40 | 45 | 1.80 | success | feasible | 0.478 | 2.600 | 3.421 | 9.390 | 83.057 | 0.916 | 28.7 | none | - |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 3.782 | 9.362 | 58.229 | 0.986 | 33.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 4.004 | 14.923 | 25.394 | 0.999 | 36.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 4.437 | 12.640 | 15.359 | 1.000 | 72.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 4.272 | 12.662 | 26.573 | 0.832 | 47.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 4.627 | 9.633 | 29.015 | 0.847 | 50.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 6.466 | 15.372 | 75.663 | 1 | 51.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 4.085 | 7.346 | 92.163 | 1.057 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.057m exceeded limit=1.000m |
| 50 | 10 | 0.50 | aborted | failed:slow_convergence | - | - | 1.184 | 2.657 | 15.689 | 0.918 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 15 | 0.75 | aborted | failed:slow_convergence | - | - | 2.455 | 3.466 | 72.568 | 0.918 | 67.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 20 | 1 | success | feasible | 0.591 | 2.700 | 1.948 | 6.936 | 30.765 | 0.981 | 31.0 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.453 | 2.650 | 1.760 | 5.034 | 14.101 | 0.604 | 33.7 | none | - |
| 50 | 30 | 1.50 | success | feasible | 0.176 | 2.450 | 1.283 | 1.568 | 42.046 | 0.885 | 28.1 | none | - |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 6.446 | 11.260 | 126.160 | 1.131 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.131m exceeded limit=1.000m |
| 50 | 40 | 2 | aborted | failed:track_limit_exceeded | - | - | 5.658 | 30.163 | 33.507 | 1.000 | 49.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 45 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 3.190 | 6.770 | 12.191 | 1.000 | 32.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 50 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 5.181 | 21.112 | 37.987 | 1.000 | 25.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 4.428 | 9.319 | 58.801 | 0.758 | 45.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 60 | 3 | success | feasible | 0.888 | 3.450 | 4.476 | 12.036 | 80.122 | 1.000 | 36.4 | none | - |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 4.412 | 8.658 | 21.249 | 1.000 | 33.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 70 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 7.624 | 27.132 | 40.822 | 1.000 | 15.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 50 | 75 | 3.75 | aborted | failed:track_limit_exceeded | - | - | 4.847 | 9.997 | 11.996 | 1.000 | 41.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.745 | 2.595 | 4.427 | 1.008 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.008m exceeded limit=1.000m |
| 60 | 10 | 0.60 | aborted | failed:slow_convergence | - | - | 0.980 | 2.523 | 7.087 | 0.973 | 54.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 60 | 15 | 0.90 | success | feasible | 0.101 | 2.400 | 0.588 | 0.905 | 3.833 | 0.950 | 44.1 | none | - |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 6.050 | 14.359 | 50.017 | 1.001 | 66.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.001m exceeded limit=1.000m |
| 60 | 25 | 1.50 | success | feasible | 0.110 | 2.400 | 0.989 | 1.121 | 20.538 | 0.872 | 28.6 | none | - |
| 60 | 30 | 1.80 | success | feasible | 0.747 | 2.820 | 2.681 | 7.536 | 55.277 | 0.987 | 33.7 | none | - |
| 60 | 35 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 3.594 | 11.253 | 24.688 | 1.000 | 11.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 2.509 | 4.910 | 11.860 | 0.996 | 41.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 2.289 | 3.594 | 5.749 | 1.000 | 60.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 3.784 | 9.482 | 17.896 | 1.000 | 27.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 60 | 55 | 3.30 | aborted | failed:track_limit_exceeded | - | - | 6.866 | 18.811 | 25.763 | 1.000 | 21.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 60 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 7.580 | 21.324 | 29.170 | 1.000 | 37.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 65 | 3.90 | aborted | failed:track_limit_exceeded | - | - | 5.485 | 16.849 | 28.421 | 1.000 | 22.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 70 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 4.857 | 9.454 | 20.373 | 1.000 | 42.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 75 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 9.455 | 26.107 | 40.382 | 1.000 | 28.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 0.642 | 0.997 | 4.667 | 1.000 | 41.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 10 | 0.70 | success | feasible | 0 | 1.820 | 0.602 | 0.970 | 5.369 | 0.532 | 50.3 | none | - |
| 70 | 15 | 1.05 | success | feasible | 0.647 | 2.730 | 1.752 | 7.407 | 16.578 | 0.985 | 49.0 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.047 | 2.100 | 1.131 | 1.380 | 28.390 | 0.645 | 22.5 | none | - |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 1.727 | 2.503 | 3.181 | 1.000 | 24.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 30 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 3.492 | 11.489 | 15.590 | 1 | 11.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 6.405 | 18.749 | 23.942 | 1.000 | 31.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 40 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 6.695 | 28.606 | 65.620 | 1.000 | 22.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 45 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 3.682 | 8.316 | 14.390 | 1.000 | 25.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 50 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 4.395 | 10.262 | 18.328 | 1.000 | 20.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 5.916 | 16.626 | 30.349 | 1.000 | 28.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.87s exceeded cutoff=2.82s |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 5.938 | 12.093 | 18.019 | 1.000 | 42.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 6.277 | 12.856 | 16.589 | 0.993 | 38.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.87s exceeded cutoff=2.82s |
| 70 | 70 | 4.90 | aborted | failed:track_limit_exceeded | - | - | 7.583 | 19.432 | 24.459 | 1.000 | 27.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 75 | 5.25 | aborted | failed:track_limit_exceeded | - | - | 9.009 | 19.600 | 22.978 | 1.000 | 27.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 5 | 0.40 | aborted | failed:slow_convergence | - | - | 1.816 | 11.432 | 25.914 | 0.991 | 52.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 10 | 0.80 | success | feasible | 0.271 | 2.560 | 1.279 | 2.224 | 39.076 | 0.808 | 45.4 | none | - |
| 80 | 15 | 1.20 | success | feasible | 0.560 | 2.720 | 1.727 | 6.604 | 21.753 | 0.865 | 28.6 | none | - |
| 80 | 20 | 1.60 | success | feasible | 0.551 | 2.720 | 2.425 | 6.256 | 59.038 | 0.982 | 43.6 | none | - |
| 80 | 25 | 2 | aborted | failed:track_limit_exceeded | - | - | 2.780 | 7.482 | 14.288 | 1.190 | 63.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.190m exceeded limit=1.000m |
| 80 | 30 | 2.40 | aborted | failed:slow_convergence | - | - | 4.314 | 18.290 | 22.786 | 0.894 | 50.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 3.153 | 8.999 | 15.253 | 1.000 | 53.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 3.756 | 10.914 | 14.536 | 1.000 | 37.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 5.149 | 13.079 | 20.363 | 1.000 | 25.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 50 | 4 | aborted | failed:track_limit_exceeded | - | - | 6.308 | 16.201 | 25.043 | 1.000 | 15.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 9.793 | 21.523 | 82.641 | 1.000 | 42.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 60 | 4.80 | aborted | failed:track_limit_exceeded | - | - | 7.086 | 10.788 | 76.123 | 1.000 | 27.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 80 | 65 | 5.20 | aborted | failed:track_limit_exceeded | - | - | 7.368 | 20.511 | 30.623 | 1.000 | 19.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 70 | 5.60 | aborted | failed:track_limit_exceeded | - | - | 6.592 | 15.741 | 24.128 | 1.000 | 48.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 80 | 75 | 6 | aborted | failed:slow_convergence | - | - | 13.617 | 32.845 | 63.505 | 0.997 | 40.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 5 | 0.45 | aborted | failed:slow_convergence | - | - | 1.041 | 4.167 | 7.740 | 0.413 | 13.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 1.117 | 2.136 | 2.578 | 1.000 | 34.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 90 | 15 | 1.35 | success | feasible | 0.482 | 2.700 | 2.039 | 6.426 | 23.000 | 0.432 | 27.3 | none | - |
| 90 | 20 | 1.80 | aborted | failed:slow_convergence | - | - | 3.100 | 5.323 | 23.146 | 1.000 | 46.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 25 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 3.520 | 8.706 | 10.278 | 1.000 | 10.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 6.881 | 13.124 | 74.832 | 0.957 | 58.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 4.731 | 8.589 | 16.721 | 0.960 | 48.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 5.463 | 12.505 | 15.117 | 1.000 | 24.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 4.236 | 7.589 | 7.883 | 1.000 | 19.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 9.171 | 21.989 | 37.794 | 1.000 | 39.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 90 | 55 | 4.95 | aborted | failed:track_limit_exceeded | - | - | 6.917 | 14.833 | 16.535 | 1.000 | 20.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 60 | 5.40 | aborted | failed:track_limit_exceeded | - | - | 7.692 | 17.531 | 26.572 | 1.000 | 26.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 9.273 | 19.158 | 91.078 | 1.000 | 42.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 90 | 70 | 6.30 | aborted | failed:slow_convergence | - | - | 10.726 | 24.790 | 76.820 | 0.987 | 39.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 13.815 | 25.155 | 96.072 | 0.996 | 36.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 0.819 | 1.849 | 2.407 | 1.407 | 66.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.407m exceeded limit=1.000m |
| 100 | 10 | 1 | aborted | failed:slow_convergence | - | - | 1.853 | 9.647 | 14.473 | 0.960 | 42.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 15 | 1.50 | aborted | failed:slow_convergence | - | - | 1.563 | 3.454 | 6.834 | 0.802 | 26.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 5.026 | 17.246 | 29.435 | 0.975 | 59.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 25 | 2.50 | aborted | failed:slow_convergence | - | - | 3.694 | 7.791 | 9.899 | 0.983 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 4.643 | 9.970 | 10.685 | 0.770 | 59.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 35 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 7.089 | 29.658 | 36.099 | 1.000 | 25.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 3.705 | 7.485 | 11.073 | 1.000 | 18.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 4.711 | 8.996 | 14.033 | 0.812 | 36.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 50 | 5 | aborted | failed:track_limit_exceeded | - | - | 10.866 | 25.305 | 54.914 | 1.000 | 26.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 9.855 | 20.910 | 30.979 | 1.000 | 35.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 100 | 60 | 6 | aborted | failed:track_limit_exceeded | - | - | 7.525 | 18.109 | 21.368 | 1.000 | 33.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 8.476 | 19.749 | 25.104 | 1.000 | 15.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 70 | 7 | aborted | failed:slow_convergence | - | - | 8.348 | 16.434 | 18.342 | 0.996 | 36.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 7.944 | 18.090 | 29.375 | 0.996 | 32.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
