# Control-Interval Sweep Summary for 1 Pendulum (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 31 / 23 / 23
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 60 ms / H=15
- Feasibility context: feasible
- Control interval: 60 ms, Horizon: 15 (0.90 s)
- Score: 0.032
- Convergence time: 3.960 s
- Avg / P95 / Max solve: 0.533 / 0.906 / 5.263 ms
- Cart max displacement: 0.800 m
- Max force: 55.4 N

## Why This Won

- Ranked from 23 scoreable candidates after `strict` filtering.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 60 ms / H=25 with max solve time 4.814 ms.
- Smallest cart displacement among converged rows: 50 ms / H=25 with cart max 0.572 m.
- Feasible coverage is 0.153 of the explored grid; relaxed-feasible coverage is 0.153.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 60 ms / H=15 | feasible | 0.032 | 3.960 | 0.533 | 0.906 | 5.263 | 0.800 | 55.4 |
| 2 | 50 ms / H=25 | feasible | 0.041 | 3.900 | 0.840 | 1.305 | 24.011 | 0.572 | 63.1 |
| 3 | 70 ms / H=15 | feasible | 0.132 | 3.990 | 0.852 | 2.408 | 11.249 | 0.721 | 51.7 |
| 4 | 60 ms / H=20 | feasible | 0.173 | 4.140 | 0.642 | 1.239 | 6.235 | 0.667 | 56.3 |
| 5 | 50 ms / H=20 | feasible | 0.177 | 4.050 | 0.791 | 1.871 | 7.806 | 0.800 | 62.7 |
| 6 | 70 ms / H=20 | feasible | 0.182 | 4.130 | 0.976 | 2.342 | 16.777 | 0.681 | 52.0 |
| 7 | 60 ms / H=25 | feasible | 0.250 | 4.200 | 0.787 | 1.565 | 4.814 | 0.771 | 56.5 |
| 8 | 30 ms / H=35 | feasible | 0.286 | 4.170 | 0.740 | 1.293 | 14.811 | 0.800 | 75.7 |

## Failure / Exclusion Breakdown

- `failed_run`: 119
- `nonfinite_convergence`: 8
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 23

## Best By Specialty

- Fastest convergence: 50 ms / H=25 (3.900 s)
- Lowest P95 solve time: 60 ms / H=15 (0.906 ms)
- Smallest cart displacement: 50 ms / H=25 (0.572 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=75 | feasible | 0.555 | 4.230 | 3.263 | 0.800 |
| 20 | 20 ms / H=50 | feasible | 0.518 | 4.240 | 3.007 | 0.800 |
| 30 | 30 ms / H=35 | feasible | 0.286 | 4.170 | 1.293 | 0.800 |
| 40 | 40 ms / H=30 | feasible | 0.457 | 4.320 | 1.983 | 0.753 |
| 50 | 50 ms / H=25 | feasible | 0.041 | 3.900 | 1.305 | 0.572 |
| 60 | 60 ms / H=15 | feasible | 0.032 | 3.960 | 0.906 | 0.800 |
| 70 | 70 ms / H=15 | feasible | 0.132 | 3.990 | 2.408 | 0.721 |
| 80 | 80 ms / H=40 | nonfinite_convergence | - | - | 4.132 | 0.800 |
| 90 | 90 ms / H=15 | nonfinite_convergence | - | - | 1.578 | 0.565 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 40 ms / H=5 | nonfinite_convergence | - | - | 0.721 | 0.793 |
| 15 | 60 ms / H=15 | feasible | 0.032 | 3.960 | 0.906 | 0.800 |
| 20 | 60 ms / H=20 | feasible | 0.173 | 4.140 | 1.239 | 0.667 |
| 25 | 50 ms / H=25 | feasible | 0.041 | 3.900 | 1.305 | 0.572 |
| 30 | 40 ms / H=30 | feasible | 0.457 | 4.320 | 1.983 | 0.753 |
| 35 | 30 ms / H=35 | feasible | 0.286 | 4.170 | 1.293 | 0.800 |
| 40 | 80 ms / H=40 | nonfinite_convergence | - | - | 4.132 | 0.800 |
| 45 | 30 ms / H=45 | feasible | 0.518 | 4.410 | 1.811 | 0.644 |
| 50 | 20 ms / H=50 | feasible | 0.518 | 4.240 | 3.007 | 0.800 |
| 55 | 20 ms / H=55 | feasible | 0.525 | 4.320 | 2.111 | 0.800 |
| 60 | 20 ms / H=60 | feasible | 0.727 | 4.500 | 2.870 | 0.800 |
| 65 | 20 ms / H=65 | feasible | 0.800 | 4.600 | 3.425 | 0.749 |
| 70 | 20 ms / H=70 | feasible | 0.850 | 4.660 | 3.148 | 0.711 |
| 75 | 10 ms / H=75 | feasible | 0.555 | 4.230 | 3.263 | 0.800 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:early_abort_slow_convergence | - | - | 0.175 | 0.272 | 1.275 | 0.791 | 65.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.99s |
| 10 | 10 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 0.354 | 0.546 | 9.970 | 0.784 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.99s |
| 10 | 15 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 0.373 | 0.548 | 4.480 | 0.765 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.99s |
| 10 | 20 | 0.20 | aborted | failed:unexpected_error | - | - | 0.914 | 1.639 | 23.302 | 0.800 | 79.2 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 10 | 25 | 0.25 | aborted | failed:unexpected_error | - | - | 0.618 | 0.891 | 8.170 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 10 | 30 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 0.999 | 2.844 | 15.197 | 0.800 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.91s exceeded cutoff=4.90s |
| 10 | 35 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 1.010 | 2.761 | 9.529 | 0.786 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.99s |
| 10 | 40 | 0.40 | aborted | failed:unexpected_error | - | - | 1.117 | 2.530 | 8.168 | 0.808 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.808m exceeded limit=0.800m |
| 10 | 45 | 0.45 | success | feasible | 0.718 | 4.450 | 0.911 | 1.741 | 16.470 | 0.762 | 80 | none | - |
| 10 | 50 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 1.031 | 1.843 | 9.605 | 0.788 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.99s |
| 10 | 55 | 0.55 | aborted | failed:early_abort_slow_convergence | - | - | 1.243 | 3.034 | 13.490 | 0.790 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.91s exceeded cutoff=4.90s |
| 10 | 60 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 1.738 | 4.691 | 20.771 | 0.800 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.99s |
| 10 | 65 | 0.65 | aborted | failed:unexpected_error | - | - | 1.506 | 2.653 | 11.400 | 0.800 | 64.6 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 10 | 70 | 0.70 | aborted | failed:unexpected_error | - | - | 2.654 | 5.540 | 11.937 | 0.801 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.801m exceeded limit=0.800m |
| 10 | 75 | 0.75 | success | feasible | 0.555 | 4.230 | 1.391 | 3.263 | 12.418 | 0.800 | 80 | none | - |
| 20 | 5 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 0.199 | 0.310 | 2.006 | 0.787 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.99s |
| 20 | 10 | 0.20 | aborted | failed:unexpected_error | - | - | 0.544 | 0.435 | 20.425 | 0.800 | 32.4 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 15 | 0.30 | aborted | failed:unexpected_error | - | - | 0.380 | 0.557 | 1.149 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 20 | 0.40 | aborted | failed:unexpected_error | - | - | 0.776 | 1.305 | 9.775 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 25 | 0.50 | aborted | failed:unexpected_error | - | - | 2.082 | 5.318 | 45.799 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 30 | 0.60 | aborted | failed:unexpected_error | - | - | 1.363 | 4.779 | 16.308 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 35 | 0.70 | aborted | failed:unexpected_error | - | - | 0.915 | 1.870 | 3.888 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 40 | 0.80 | aborted | failed:unexpected_error | - | - | 1.342 | 3.572 | 5.724 | 0.803 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.803m exceeded limit=0.800m |
| 20 | 45 | 0.90 | success | feasible | 0.682 | 4.460 | 1.002 | 2.502 | 16.343 | 0.800 | 80.0 | none | - |
| 20 | 50 | 1 | success | feasible | 0.518 | 4.240 | 1.142 | 3.007 | 13.174 | 0.800 | 80.0 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.525 | 4.320 | 1.047 | 2.111 | 15.754 | 0.800 | 80 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.727 | 4.500 | 1.179 | 2.870 | 13.762 | 0.800 | 80 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.800 | 4.600 | 1.442 | 3.425 | 21.713 | 0.749 | 80 | none | - |
| 20 | 70 | 1.40 | success | feasible | 0.850 | 4.660 | 1.317 | 3.148 | 14.059 | 0.711 | 80.0 | none | - |
| 20 | 75 | 1.50 | success | feasible | 0.923 | 4.740 | 1.532 | 4.236 | 20.563 | 0.799 | 80 | none | - |
| 30 | 5 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 0.224 | 0.379 | 2.101 | 0.788 | 72.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 30 | 10 | 0.30 | aborted | failed:unexpected_error | - | - | 0.392 | 0.740 | 1.199 | 0.800 | 78.4 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 15 | 0.45 | aborted | failed:unexpected_error | - | - | 0.410 | 0.583 | 1.179 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 20 | 0.60 | aborted | failed:unexpected_error | - | - | 0.855 | 2.207 | 10.381 | 0.800 | 72.8 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 25 | 0.75 | aborted | failed:unexpected_error | - | - | 0.896 | 1.649 | 8.703 | 0.800 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 30 | 0.90 | aborted | failed:unexpected_error | - | - | 1.421 | 1.151 | 39.906 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 35 | 1.05 | success | feasible | 0.286 | 4.170 | 0.740 | 1.293 | 14.811 | 0.800 | 75.7 | none | - |
| 30 | 40 | 1.20 | aborted | failed:unexpected_error | - | - | 0.940 | 1.986 | 4.114 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 45 | 1.35 | success | feasible | 0.518 | 4.410 | 0.933 | 1.811 | 12.399 | 0.644 | 76.0 | none | - |
| 30 | 50 | 1.50 | success | feasible | 0.682 | 4.650 | 0.885 | 1.481 | 7.090 | 0.781 | 80 | none | - |
| 30 | 55 | 1.65 | success | feasible | 0.818 | 4.770 | 1.084 | 2.269 | 14.692 | 0.800 | 76.9 | none | - |
| 30 | 60 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 1.236 | 1.875 | 14.150 | 0.800 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 30 | 65 | 1.95 | aborted | failed:early_abort_slow_convergence | - | - | 1.383 | 3.149 | 8.981 | 0.800 | 77.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.01s exceeded cutoff=4.99s |
| 30 | 70 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 1.258 | 1.905 | 6.545 | 0.785 | 77.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.01s exceeded cutoff=4.99s |
| 30 | 75 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 2.031 | 5.347 | 18.943 | 0.699 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 40 | 5 | 0.20 | success | nonfinite_convergence | - | - | 0.537 | 0.721 | 26.811 | 0.793 | 71.9 | none | - |
| 40 | 10 | 0.40 | aborted | failed:unexpected_error | - | - | 0.424 | 0.623 | 0.795 | 0.800 | 36.2 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 40 | 15 | 0.60 | aborted | failed:unexpected_error | - | - | 0.495 | 0.647 | 0.729 | 0.800 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 40 | 20 | 0.80 | aborted | failed:unexpected_error | - | - | 0.920 | 0.887 | 8.640 | 0.800 | 67.8 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 40 | 25 | 1 | aborted | failed:unexpected_error | - | - | 0.723 | 1.003 | 2.362 | 0.800 | 70.2 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 40 | 30 | 1.20 | success | feasible | 0.457 | 4.320 | 0.913 | 1.983 | 7.463 | 0.753 | 68.4 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.591 | 4.440 | 1.340 | 3.993 | 46.696 | 0.670 | 72.1 | none | - |
| 40 | 40 | 1.60 | aborted | failed:unexpected_error | - | - | 1.255 | 2.207 | 5.372 | 0.800 | 11.3 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 40 | 45 | 1.80 | success | feasible | 0.864 | 5 | 1.302 | 3.052 | 22.918 | 0.800 | 68.3 | none | - |
| 40 | 50 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 1.342 | 3.240 | 5.358 | 0.798 | 70.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.99s |
| 40 | 55 | 2.20 | aborted | failed:early_abort_slow_convergence | - | - | 1.516 | 3.248 | 9.562 | 0.745 | 68.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.99s |
| 40 | 60 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 2.104 | 5.954 | 12.318 | 0.785 | 69.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 40 | 65 | 2.60 | aborted | failed:early_abort_slow_convergence | - | - | 1.955 | 4.125 | 16.866 | 0.800 | 68.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 40 | 70 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 1.786 | 3.198 | 11.664 | 0.799 | 69.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 40 | 75 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 2.566 | 7.238 | 17.276 | 0.798 | 68.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 50 | 5 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 0.407 | 0.543 | 11.666 | 0.662 | 7.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 50 | 10 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.690 | 1.509 | 9.233 | 0.733 | 23.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 50 | 15 | 0.75 | aborted | failed:unexpected_error | - | - | 0.775 | 2.111 | 2.617 | 0.800 | 62.7 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 50 | 20 | 1 | success | feasible | 0.177 | 4.050 | 0.791 | 1.871 | 7.806 | 0.800 | 62.7 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.041 | 3.900 | 0.840 | 1.305 | 24.011 | 0.572 | 63.1 | none | - |
| 50 | 30 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.801 | 1.206 | 3.436 | 0.719 | 62.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.99s |
| 50 | 35 | 1.75 | aborted | failed:unexpected_error | - | - | 2.132 | 2.165 | 25.622 | 0.800 | 37.8 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 50 | 40 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 1.102 | 2.187 | 3.574 | 0.788 | 62.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 50 | 45 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 1.299 | 2.695 | 6.011 | 0.797 | 62.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 50 | 50 | 2.50 | aborted | failed:early_abort_slow_convergence | - | - | 1.649 | 5.116 | 10.185 | 0.800 | 62.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 50 | 55 | 2.75 | aborted | failed:early_abort_slow_convergence | - | - | 1.886 | 6.568 | 11.901 | 0.800 | 62.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 50 | 60 | 3 | aborted | failed:unexpected_error | - | - | 1.799 | 3.190 | 10.533 | 0.800 | 36.9 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 50 | 65 | 3.25 | aborted | failed:unexpected_error | - | - | 1.769 | 3.561 | 5.989 | 0.800 | 36.8 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 50 | 70 | 3.50 | aborted | failed:unexpected_error | - | - | 2.058 | 5.019 | 5.069 | 0.800 | 11.1 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 50 | 75 | 3.75 | aborted | failed:unexpected_error | - | - | 2.265 | 5.153 | 5.930 | 0.800 | 14.7 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 60 | 5 | 0.30 | aborted | failed:unexpected_error | - | - | 0.251 | 0.394 | 0.617 | 0.800 | 32.5 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 60 | 10 | 0.60 | aborted | failed:unexpected_error | - | - | 0.531 | 1.003 | 1.271 | 0.827 | 53.2 | unexpected_error | early_abort_cart_limit: cart_pos=0.827m exceeded limit=0.800m |
| 60 | 15 | 0.90 | success | feasible | 0.032 | 3.960 | 0.533 | 0.906 | 5.263 | 0.800 | 55.4 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.173 | 4.140 | 0.642 | 1.239 | 6.235 | 0.667 | 56.3 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0.250 | 4.200 | 0.787 | 1.565 | 4.814 | 0.771 | 56.5 | none | - |
| 60 | 30 | 1.80 | aborted | failed:unexpected_error | - | - | 0.929 | 1.835 | 3.275 | 0.800 | 23.4 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 60 | 35 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 1.146 | 2.374 | 8.673 | 0.800 | 55.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 60 | 40 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 1.380 | 2.330 | 13.833 | 0.800 | 56.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 60 | 45 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 1.313 | 2.058 | 12.595 | 0.800 | 56.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.04s exceeded cutoff=4.99s |
| 60 | 50 | 3 | success | nonfinite_convergence | - | - | 2.013 | 5.676 | 17.690 | 0.796 | 56.1 | none | - |
| 60 | 55 | 3.30 | success | nonfinite_convergence | - | - | 2.476 | 10.051 | 32.626 | 0.793 | 56.6 | none | - |
| 60 | 60 | 3.60 | success | nonfinite_convergence | - | - | 2.040 | 5.120 | 15.707 | 0.795 | 56.1 | none | - |
| 60 | 65 | 3.90 | aborted | failed:unexpected_error | - | - | 2.296 | 3.542 | 5.106 | 0.800 | 5.7 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 60 | 70 | 4.20 | aborted | failed:unexpected_error | - | - | 1.676 | 2.071 | 2.387 | 0.800 | 23.5 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 60 | 75 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 2.691 | 8.770 | 10.682 | 0.797 | 37.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.04s exceeded cutoff=4.99s |
| 70 | 5 | 0.35 | aborted | failed:unexpected_error | - | - | 0.364 | 0.498 | 0.507 | 0.800 | 33.3 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 70 | 10 | 0.70 | aborted | failed:unexpected_error | - | - | 0.881 | 3.943 | 6.019 | 0.800 | 48.9 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 70 | 15 | 1.05 | success | feasible | 0.132 | 3.990 | 0.852 | 2.408 | 11.249 | 0.721 | 51.7 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.182 | 4.130 | 0.976 | 2.342 | 16.777 | 0.681 | 52.0 | none | - |
| 70 | 25 | 1.75 | aborted | failed:unexpected_error | - | - | 0.902 | 1.169 | 1.451 | 0.800 | 23.0 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 30 | 2.10 | success | nonfinite_convergence | - | - | 1.494 | 3.257 | 16.596 | 0.800 | 52.2 | none | - |
| 70 | 35 | 2.45 | aborted | failed:unexpected_error | - | - | 1.196 | 1.538 | 2.234 | 0.800 | 9.1 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 40 | 2.80 | aborted | failed:unexpected_error | - | - | 2.185 | 6.237 | 8.256 | 0.800 | 21.6 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 45 | 3.15 | aborted | failed:unexpected_error | - | - | 2.016 | 5.800 | 11.895 | 0.800 | 22.9 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 50 | 3.50 | aborted | failed:unexpected_error | - | - | 1.692 | 2.550 | 4.992 | 0.800 | 22.6 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 55 | 3.85 | aborted | failed:unexpected_error | - | - | 1.993 | 3.828 | 4.758 | 0.800 | 5.1 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 70 | 60 | 4.20 | aborted | failed:unexpected_error | - | - | 2.342 | 3.982 | 10.615 | 0.800 | 21.1 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 65 | 4.55 | aborted | failed:unexpected_error | - | - | 2.356 | 4.384 | 7.880 | 0.800 | 22.0 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 70 | 4.90 | aborted | failed:early_abort_slow_convergence | - | - | 2.842 | 7.057 | 8.582 | 0.800 | 22.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.97s exceeded cutoff=4.90s |
| 70 | 75 | 5.25 | aborted | failed:unexpected_error | - | - | 4.255 | 10.562 | 15.120 | 0.800 | 23.0 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 80 | 5 | 0.40 | aborted | failed:unexpected_error | - | - | 0.333 | 0.477 | 0.500 | 0.800 | 21.2 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 80 | 10 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 0.628 | 1.043 | 6.281 | 0.410 | 11.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.96s exceeded cutoff=4.90s |
| 80 | 15 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 0.821 | 2.250 | 8.484 | 0.431 | 20.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.04s exceeded cutoff=4.99s |
| 80 | 20 | 1.60 | aborted | failed:early_abort_slow_convergence | - | - | 0.771 | 1.305 | 3.167 | 0.741 | 20.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.04s exceeded cutoff=4.99s |
| 80 | 25 | 2 | aborted | failed:unexpected_error | - | - | 0.856 | 1.143 | 1.219 | 0.800 | 6.3 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 30 | 2.40 | aborted | failed:unexpected_error | - | - | 1.568 | 4.046 | 5.820 | 0.800 | 17.9 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 35 | 2.80 | aborted | failed:unexpected_error | - | - | 1.448 | 3.978 | 4.609 | 0.800 | 20.3 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 40 | 3.20 | success | nonfinite_convergence | - | - | 1.772 | 4.132 | 13.910 | 0.800 | 21.4 | none | - |
| 80 | 45 | 3.60 | aborted | failed:unexpected_error | - | - | 2.639 | 8.986 | 16.389 | 0.800 | 21.5 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 50 | 4 | aborted | failed:early_abort_slow_convergence | - | - | 2.116 | 4.026 | 8.631 | 0.800 | 20.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.96s exceeded cutoff=4.90s |
| 80 | 55 | 4.40 | aborted | failed:early_abort_slow_convergence | - | - | 2.070 | 3.763 | 12.220 | 0.800 | 21.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.04s exceeded cutoff=4.99s |
| 80 | 60 | 4.80 | aborted | failed:unexpected_error | - | - | 2.036 | 3.392 | 4.422 | 0.800 | 21.4 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 65 | 5.20 | aborted | failed:early_abort_slow_convergence | - | - | 2.837 | 5.128 | 21.965 | 0.800 | 21.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.96s exceeded cutoff=4.90s |
| 80 | 70 | 5.60 | aborted | failed:unexpected_error | - | - | 3.419 | 7.347 | 29.303 | 0.800 | 21.5 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 80 | 75 | 6 | aborted | failed:unexpected_error | - | - | 2.940 | 5.754 | 6.395 | 0.800 | 19.5 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 5 | 0.45 | aborted | failed:unexpected_error | - | - | 0.359 | 0.609 | 0.762 | 0.800 | 18.8 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 90 | 10 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 0.750 | 0.792 | 9.538 | 0.370 | 11.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.04s exceeded cutoff=4.99s |
| 90 | 15 | 1.35 | success | nonfinite_convergence | - | - | 0.900 | 1.578 | 4.318 | 0.565 | 19.5 | none | - |
| 90 | 20 | 1.80 | aborted | failed:unexpected_error | - | - | 0.905 | 1.183 | 1.312 | 0.800 | 7.8 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 25 | 2.25 | aborted | failed:unexpected_error | - | - | 1.694 | 5.234 | 5.956 | 0.800 | 17.5 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 30 | 2.70 | aborted | failed:unexpected_error | - | - | 1.917 | 5.869 | 7.397 | 0.800 | 17.3 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 35 | 3.15 | aborted | failed:unexpected_error | - | - | 1.827 | 3.472 | 8.699 | 0.800 | 20.0 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 40 | 3.60 | aborted | failed:unexpected_error | - | - | 2.185 | 5.298 | 6.674 | 0.800 | 19.5 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 45 | 4.05 | aborted | failed:unexpected_error | - | - | 1.983 | 3.574 | 6.043 | 0.800 | 6.4 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 90 | 50 | 4.50 | aborted | failed:unexpected_error | - | - | 2.210 | 4.030 | 7.604 | 0.800 | 19.7 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 55 | 4.95 | success | nonfinite_convergence | - | - | 2.787 | 6.436 | 50.977 | 0.800 | 20.0 | none | - |
| 90 | 60 | 5.40 | aborted | failed:unexpected_error | - | - | 2.823 | 4.190 | 11.384 | 0.800 | 20.1 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 90 | 65 | 5.85 | aborted | failed:unexpected_error | - | - | 3.374 | 7.482 | 7.698 | 0.800 | 18.7 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 70 | 6.30 | aborted | failed:unexpected_error | - | - | 3.413 | 7.610 | 13.157 | 0.800 | 7.6 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 75 | 6.75 | aborted | failed:unexpected_error | - | - | 4.137 | 9.634 | 14.118 | 0.800 | 16.8 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 5 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.334 | 0.524 | 0.821 | 0.800 | 22.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.99s |
| 100 | 10 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 0.622 | 1.491 | 1.846 | 0.313 | 13.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
| 100 | 15 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.872 | 1.621 | 4.320 | 0.650 | 18.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
| 100 | 20 | 2 | aborted | failed:unexpected_error | - | - | 0.925 | 1.376 | 1.522 | 0.800 | 11.1 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 25 | 2.50 | aborted | failed:unexpected_error | - | - | 1.954 | 5.997 | 10.425 | 0.800 | 15.9 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 30 | 3 | aborted | failed:unexpected_error | - | - | 1.146 | 1.352 | 1.416 | 0.800 | 18.1 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 35 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 1.508 | 2.356 | 5.619 | 0.800 | 18.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.99s |
| 100 | 40 | 4 | aborted | failed:unexpected_error | - | - | 2.030 | 4.967 | 7.530 | 0.800 | 18.0 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 45 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 2.227 | 4.256 | 13.596 | 0.800 | 18.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
| 100 | 50 | 5 | aborted | failed:early_abort_slow_convergence | - | - | 2.714 | 4.945 | 12.376 | 0.800 | 18.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
| 100 | 55 | 5.50 | aborted | failed:unexpected_error | - | - | 3.328 | 6.234 | 6.673 | 0.800 | 18.8 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 100 | 60 | 6 | aborted | failed:unexpected_error | - | - | 2.990 | 6.516 | 6.962 | 0.800 | 17.4 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 65 | 6.50 | aborted | failed:unexpected_error | - | - | 3.740 | 7.789 | 10.819 | 0.800 | 6.9 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 70 | 7 | aborted | failed:unexpected_error | - | - | 3.174 | 5.955 | 11.468 | 0.800 | 18.6 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 100 | 75 | 7.50 | aborted | failed:early_abort_slow_convergence | - | - | 3.976 | 6.886 | 10.938 | 0.800 | 18.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
