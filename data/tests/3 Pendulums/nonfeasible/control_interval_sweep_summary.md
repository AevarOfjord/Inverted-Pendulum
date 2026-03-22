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
- Score: 0.055
- Convergence time: 1.800 s
- Avg / P95 / Max solve: 2.023 / 3.422 / 45.808 ms
- Cart max displacement: 1.169 m
- Max force: 60.6 N

## Why This Won

- Ranked from 12 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 50 ms / H=25 with max solve time 6.691 ms.
- Smallest cart displacement among converged rows: 20 ms / H=75 with cart max 0.555 m.
- Feasible coverage is 0.080 of the explored grid; relaxed-feasible coverage is 0.080.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 40 ms / H=25 | feasible | 0.055 | 1.800 | 2.023 | 3.422 | 45.808 | 1.169 | 60.6 |
| 2 | 30 ms / H=30 | feasible | 0.145 | 1.920 | 1.495 | 3.066 | 8.896 | 1.034 | 80 |
| 3 | 50 ms / H=25 | feasible | 0.191 | 2.350 | 1.705 | 2.698 | 6.691 | 1.047 | 50.0 |
| 4 | 20 ms / H=55 | feasible | 0.291 | 2.320 | 1.930 | 3.445 | 14.737 | 1.156 | 41.5 |
| 5 | 30 ms / H=40 | feasible | 0.455 | 2.400 | 2.046 | 5.030 | 36.057 | 1.137 | 37.0 |
| 6 | 20 ms / H=45 | feasible | 0.500 | 2.380 | 2.175 | 4.979 | 10.542 | 1.100 | 80.0 |
| 7 | 30 ms / H=60 | feasible | 0.600 | 2.460 | 2.337 | 5.628 | 25.289 | 1.034 | 54.4 |
| 8 | 50 ms / H=30 | feasible | 0.600 | 2.650 | 2.165 | 4.253 | 8.202 | 0.846 | 43.5 |

## Failure / Exclusion Breakdown

- `failed_run`: 137
- `nonfinite_convergence`: 1
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 12

## Best By Specialty

- Fastest convergence: 40 ms / H=25 (1.800 s)
- Lowest P95 solve time: 50 ms / H=25 (2.698 ms)
- Smallest cart displacement: 20 ms / H=75 (0.555 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=55 | feasible | 0.291 | 2.320 | 3.445 | 1.156 |
| 30 | 30 ms / H=30 | feasible | 0.145 | 1.920 | 3.066 | 1.034 |
| 40 | 40 ms / H=25 | feasible | 0.055 | 1.800 | 3.422 | 1.169 |
| 50 | 50 ms / H=25 | feasible | 0.191 | 2.350 | 2.698 | 1.047 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 25 | 40 ms / H=25 | feasible | 0.055 | 1.800 | 3.422 | 1.169 |
| 30 | 30 ms / H=30 | feasible | 0.145 | 1.920 | 3.066 | 1.034 |
| 40 | 30 ms / H=40 | feasible | 0.455 | 2.400 | 5.030 | 1.137 |
| 45 | 20 ms / H=45 | feasible | 0.500 | 2.380 | 4.979 | 1.100 |
| 55 | 20 ms / H=55 | feasible | 0.291 | 2.320 | 3.445 | 1.156 |
| 60 | 30 ms / H=60 | feasible | 0.600 | 2.460 | 5.628 | 1.034 |
| 65 | 20 ms / H=65 | feasible | 0.782 | 2.640 | 5.862 | 0.967 |
| 75 | 20 ms / H=75 | feasible | 0.745 | 2.560 | 5.912 | 0.555 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:unexpected_error | - | - | 0.307 | 0.467 | 0.709 | 1.200 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 10 | 10 | 0.10 | aborted | failed:unexpected_error | - | - | 0.687 | 1.252 | 15.802 | 1.200 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 10 | 15 | 0.15 | aborted | failed:unexpected_error | - | - | 1.538 | 4.634 | 9.729 | 1.248 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.248m exceeded limit=1.200m |
| 10 | 20 | 0.20 | aborted | failed:unexpected_error | - | - | 1.698 | 3.653 | 20.386 | 1.200 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 10 | 25 | 0.25 | aborted | failed:unexpected_error | - | - | 1.358 | 2.681 | 7.520 | 1.200 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 10 | 30 | 0.30 | aborted | failed:unexpected_error | - | - | 2.184 | 5.900 | 8.817 | 1.200 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 10 | 35 | 0.35 | aborted | failed:unexpected_error | - | - | 2.392 | 4.277 | 10.049 | 1.200 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 10 | 40 | 0.40 | aborted | failed:unexpected_error | - | - | 2.526 | 4.439 | 10.030 | 1.228 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.228m exceeded limit=1.200m |
| 10 | 45 | 0.45 | aborted | failed:unexpected_error | - | - | 4.750 | 9.759 | 15.960 | 1.211 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.211m exceeded limit=1.200m |
| 10 | 50 | 0.50 | aborted | failed:unexpected_error | - | - | 4.658 | 9.870 | 22.112 | 1.220 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.220m exceeded limit=1.200m |
| 10 | 55 | 0.55 | aborted | failed:unexpected_error | - | - | 5.656 | 11.152 | 15.958 | 1.202 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.202m exceeded limit=1.200m |
| 10 | 60 | 0.60 | aborted | failed:unexpected_error | - | - | 5.656 | 10.449 | 46.388 | 1.214 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.214m exceeded limit=1.200m |
| 10 | 65 | 0.65 | aborted | failed:unexpected_error | - | - | 6.779 | 11.588 | 14.527 | 1.261 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.261m exceeded limit=1.200m |
| 10 | 70 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 3.370 | 6.173 | 11.635 | 0.697 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 75 | 0.75 | aborted | failed:unexpected_error | - | - | 6.122 | 11.008 | 14.599 | 1.215 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.215m exceeded limit=1.200m |
| 20 | 5 | 0.10 | aborted | failed:unexpected_error | - | - | 0.400 | 0.457 | 5.089 | 1.200 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 20 | 10 | 0.20 | aborted | failed:unexpected_error | - | - | 0.909 | 1.674 | 6.691 | 1.253 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.253m exceeded limit=1.200m |
| 20 | 15 | 0.30 | aborted | failed:unexpected_error | - | - | 1.484 | 3.704 | 6.887 | 1.367 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.367m exceeded limit=1.200m |
| 20 | 20 | 0.40 | aborted | failed:unexpected_error | - | - | 2.182 | 9.515 | 19.961 | 1.200 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 20 | 25 | 0.50 | aborted | failed:unexpected_error | - | - | 1.786 | 3.730 | 6.614 | 1.282 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.282m exceeded limit=1.200m |
| 20 | 30 | 0.60 | aborted | failed:unexpected_error | - | - | 2.734 | 5.053 | 7.974 | 1.248 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.248m exceeded limit=1.200m |
| 20 | 35 | 0.70 | aborted | failed:unexpected_error | - | - | 2.485 | 4.701 | 9.653 | 1.236 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.236m exceeded limit=1.200m |
| 20 | 40 | 0.80 | aborted | failed:unexpected_error | - | - | 4.200 | 8.156 | 11.346 | 1.419 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.419m exceeded limit=1.200m |
| 20 | 45 | 0.90 | success | feasible | 0.500 | 2.380 | 2.175 | 4.979 | 10.542 | 1.100 | 80.0 | none | - |
| 20 | 50 | 1 | aborted | failed:unexpected_error | - | - | 4.624 | 9.766 | 13.885 | 1.208 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.208m exceeded limit=1.200m |
| 20 | 55 | 1.10 | success | feasible | 0.291 | 2.320 | 1.930 | 3.445 | 14.737 | 1.156 | 41.5 | none | - |
| 20 | 60 | 1.20 | aborted | failed:unexpected_error | - | - | 4.503 | 9.673 | 14.684 | 1.204 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.204m exceeded limit=1.200m |
| 20 | 65 | 1.30 | success | feasible | 0.782 | 2.640 | 2.927 | 5.862 | 12.165 | 0.967 | 50.9 | none | - |
| 20 | 70 | 1.40 | aborted | failed:early_abort_slow_convergence | - | - | 3.502 | 5.960 | 13.312 | 1.199 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 20 | 75 | 1.50 | success | feasible | 0.745 | 2.560 | 3.065 | 5.912 | 10.752 | 0.555 | 62.7 | none | - |
| 30 | 5 | 0.15 | aborted | failed:unexpected_error | - | - | 0.303 | 0.395 | 0.463 | 1.200 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 30 | 10 | 0.30 | aborted | failed:unexpected_error | - | - | 0.759 | 1.053 | 1.676 | 1.200 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 30 | 15 | 0.45 | aborted | failed:unexpected_error | - | - | 1.156 | 2.053 | 2.165 | 1.324 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.324m exceeded limit=1.200m |
| 30 | 20 | 0.60 | aborted | failed:unexpected_error | - | - | 1.521 | 2.749 | 6.111 | 1.252 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.252m exceeded limit=1.200m |
| 30 | 25 | 0.75 | aborted | failed:unexpected_error | - | - | 2.270 | 4.286 | 5.035 | 1.245 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.245m exceeded limit=1.200m |
| 30 | 30 | 0.90 | success | feasible | 0.145 | 1.920 | 1.495 | 3.066 | 8.896 | 1.034 | 80 | none | - |
| 30 | 35 | 1.05 | aborted | failed:unexpected_error | - | - | 2.258 | 3.962 | 8.944 | 1.226 | 61.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.226m exceeded limit=1.200m |
| 30 | 40 | 1.20 | success | feasible | 0.455 | 2.400 | 2.046 | 5.030 | 36.057 | 1.137 | 37.0 | none | - |
| 30 | 45 | 1.35 | aborted | failed:unexpected_error | - | - | 4.289 | 7.853 | 18.594 | 1.420 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.420m exceeded limit=1.200m |
| 30 | 50 | 1.50 | aborted | failed:unexpected_error | - | - | 3.733 | 7.915 | 11.251 | 1.236 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.236m exceeded limit=1.200m |
| 30 | 55 | 1.65 | success | feasible | 0.809 | 3.060 | 2.480 | 4.561 | 11.213 | 1.200 | 80 | none | - |
| 30 | 60 | 1.80 | success | feasible | 0.600 | 2.460 | 2.337 | 5.628 | 25.289 | 1.034 | 54.4 | none | - |
| 30 | 65 | 1.95 | success | feasible | 0.827 | 2.670 | 2.884 | 5.261 | 16.251 | 1.011 | 54.4 | none | - |
| 30 | 70 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 6.152 | 13.157 | 18.304 | 1.146 | 51.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 30 | 75 | 2.25 | aborted | failed:unexpected_error | - | - | 8.128 | 15.750 | 18.824 | 1.345 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.345m exceeded limit=1.200m |
| 40 | 5 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 0.680 | 0.850 | 6.113 | 1.167 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 10 | 0.40 | aborted | failed:unexpected_error | - | - | 1.407 | 2.948 | 5.429 | 1.293 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.293m exceeded limit=1.200m |
| 40 | 15 | 0.60 | aborted | failed:unexpected_error | - | - | 1.378 | 2.210 | 5.299 | 1.518 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.518m exceeded limit=1.200m |
| 40 | 20 | 0.80 | aborted | failed:unexpected_error | - | - | 2.141 | 3.819 | 4.875 | 1.234 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.234m exceeded limit=1.200m |
| 40 | 25 | 1 | success | feasible | 0.055 | 1.800 | 2.023 | 3.422 | 45.808 | 1.169 | 60.6 | none | - |
| 40 | 30 | 1.20 | aborted | failed:unexpected_error | - | - | 3.370 | 6.563 | 9.763 | 1.200 | 28.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 40 | 35 | 1.40 | aborted | failed:early_abort_slow_convergence | - | - | 3.035 | 6.114 | 17.256 | 1.157 | 46.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.36s exceeded cutoff=3.35s |
| 40 | 40 | 1.60 | aborted | failed:unexpected_error | - | - | 2.759 | 3.496 | 5.546 | 1.200 | 49.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 40 | 45 | 1.80 | aborted | failed:unexpected_error | - | - | 3.808 | 7.723 | 9.781 | 1.200 | 48.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 40 | 50 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 4.440 | 7.825 | 12.636 | 1.176 | 48.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.36s exceeded cutoff=3.35s |
| 40 | 55 | 2.20 | aborted | failed:early_abort_slow_convergence | - | - | 3.773 | 5.322 | 6.735 | 1.156 | 35.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.36s exceeded cutoff=3.35s |
| 40 | 60 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 4.865 | 8.217 | 9.047 | 1.175 | 45.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.36s exceeded cutoff=3.35s |
| 40 | 65 | 2.60 | success | nonfinite_convergence | - | - | 4.274 | 8.508 | 12.995 | 1.143 | 50.7 | none | - |
| 40 | 70 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 6.482 | 10.109 | 11.575 | 1.200 | 24.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.48s exceeded cutoff=3.46s |
| 40 | 75 | 3 | aborted | failed:unexpected_error | - | - | 5.929 | 8.611 | 9.166 | 1.200 | 19.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 50 | 5 | 0.25 | aborted | failed:unexpected_error | - | - | 0.548 | 0.919 | 1.005 | 1.250 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.250m exceeded limit=1.200m |
| 50 | 10 | 0.50 | aborted | failed:unexpected_error | - | - | 1.418 | 2.670 | 5.375 | 1.224 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.224m exceeded limit=1.200m |
| 50 | 15 | 0.75 | aborted | failed:unexpected_error | - | - | 1.733 | 2.223 | 6.519 | 1.246 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.246m exceeded limit=1.200m |
| 50 | 20 | 1 | aborted | failed:unexpected_error | - | - | 1.909 | 3.575 | 6.923 | 1.723 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.723m exceeded limit=1.200m |
| 50 | 25 | 1.25 | success | feasible | 0.191 | 2.350 | 1.705 | 2.698 | 6.691 | 1.047 | 50.0 | none | - |
| 50 | 30 | 1.50 | success | feasible | 0.600 | 2.650 | 2.165 | 4.253 | 8.202 | 0.846 | 43.5 | none | - |
| 50 | 35 | 1.75 | aborted | failed:early_abort_slow_convergence | - | - | 2.739 | 5.279 | 6.651 | 1.199 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.35s |
| 50 | 40 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 3.254 | 4.605 | 5.624 | 1.199 | 56.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 45 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 3.389 | 6.702 | 8.995 | 1.196 | 30.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.35s |
| 50 | 50 | 2.50 | aborted | failed:early_abort_slow_convergence | - | - | 3.958 | 7.942 | 8.217 | 1.200 | 73.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.50s exceeded cutoff=3.46s |
| 50 | 55 | 2.75 | aborted | failed:unexpected_error | - | - | 5.716 | 11.569 | 28.168 | 1.455 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.455m exceeded limit=1.200m |
| 50 | 60 | 3 | aborted | failed:unexpected_error | - | - | 4.806 | 9.920 | 11.038 | 1.200 | 17.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 50 | 65 | 3.25 | aborted | failed:unexpected_error | - | - | 4.550 | 5.639 | 5.655 | 1.200 | 19.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 50 | 70 | 3.50 | aborted | failed:unexpected_error | - | - | 6.360 | 10.663 | 10.824 | 1.200 | 18.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 50 | 75 | 3.75 | aborted | failed:early_abort_slow_convergence | - | - | 6.278 | 10.594 | 13.668 | 1.200 | 32.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 60 | 5 | 0.30 | aborted | failed:unexpected_error | - | - | 0.545 | 0.814 | 0.865 | 1.306 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.306m exceeded limit=1.200m |
| 60 | 10 | 0.60 | aborted | failed:unexpected_error | - | - | 1.023 | 1.789 | 1.880 | 1.206 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.206m exceeded limit=1.200m |
| 60 | 15 | 0.90 | aborted | failed:unexpected_error | - | - | 1.419 | 2.112 | 2.123 | 1.437 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.437m exceeded limit=1.200m |
| 60 | 20 | 1.20 | aborted | failed:unexpected_error | - | - | 2.469 | 5.793 | 6.323 | 1.288 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.288m exceeded limit=1.200m |
| 60 | 25 | 1.50 | aborted | failed:unexpected_error | - | - | 2.082 | 3.274 | 3.710 | 1.247 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.247m exceeded limit=1.200m |
| 60 | 30 | 1.80 | aborted | failed:unexpected_error | - | - | 2.262 | 3.501 | 5.467 | 1.200 | 39.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 60 | 35 | 2.10 | aborted | failed:unexpected_error | - | - | 5.056 | 13.952 | 33.091 | 1.200 | 23.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 60 | 40 | 2.40 | aborted | failed:unexpected_error | - | - | 3.766 | 6.536 | 8.948 | 1.202 | 21.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.202m exceeded limit=1.200m |
| 60 | 45 | 2.70 | aborted | failed:unexpected_error | - | - | 5.115 | 8.031 | 11.201 | 1.374 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.374m exceeded limit=1.200m |
| 60 | 50 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 5.784 | 9.135 | 12.412 | 1.107 | 38.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.36s exceeded cutoff=3.35s |
| 60 | 55 | 3.30 | aborted | failed:unexpected_error | - | - | 3.697 | 4.557 | 4.635 | 1.200 | 19.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 60 | 60 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 4.398 | 7.198 | 8.554 | 1.140 | 21.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 60 | 65 | 3.90 | aborted | failed:unexpected_error | - | - | 9.540 | 18.522 | 18.677 | 1.200 | 17.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 60 | 70 | 4.20 | aborted | failed:unexpected_error | - | - | 7.210 | 10.238 | 11.370 | 1.200 | 16.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 60 | 75 | 4.50 | aborted | failed:unexpected_error | - | - | 11.523 | 19.666 | 28.228 | 1.280 | 79.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.280m exceeded limit=1.200m |
| 70 | 5 | 0.35 | aborted | failed:unexpected_error | - | - | 0.743 | 1.166 | 1.975 | 1.271 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.271m exceeded limit=1.200m |
| 70 | 10 | 0.70 | aborted | failed:unexpected_error | - | - | 1.590 | 2.668 | 4.854 | 1.267 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.267m exceeded limit=1.200m |
| 70 | 15 | 1.05 | aborted | failed:unexpected_error | - | - | 3.408 | 8.804 | 11.410 | 1.227 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.227m exceeded limit=1.200m |
| 70 | 20 | 1.40 | aborted | failed:unexpected_error | - | - | 2.318 | 3.897 | 3.974 | 1.202 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.202m exceeded limit=1.200m |
| 70 | 25 | 1.75 | aborted | failed:unexpected_error | - | - | 3.390 | 5.897 | 6.237 | 1.285 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.285m exceeded limit=1.200m |
| 70 | 30 | 2.10 | aborted | failed:unexpected_error | - | - | 3.683 | 6.645 | 7.569 | 1.774 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.774m exceeded limit=1.200m |
| 70 | 35 | 2.45 | aborted | failed:unexpected_error | - | - | 4.131 | 7.448 | 7.450 | 1.200 | 20.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 70 | 40 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 7.642 | 13.529 | 17.055 | 0.833 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.36s exceeded cutoff=3.35s |
| 70 | 45 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 6.037 | 9.216 | 12.876 | 1.189 | 78.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.36s exceeded cutoff=3.35s |
| 70 | 50 | 3.50 | aborted | failed:unexpected_error | - | - | 4.483 | 6.035 | 7.022 | 1.200 | 13.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 70 | 55 | 3.85 | aborted | failed:unexpected_error | - | - | 6.162 | 11.974 | 13.778 | 1.200 | 21.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 70 | 60 | 4.20 | aborted | failed:unexpected_error | - | - | 9.352 | 16.380 | 18.114 | 1.200 | 17.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 70 | 65 | 4.55 | aborted | failed:early_abort_slow_convergence | - | - | 10.918 | 25.785 | 27.232 | 1.200 | 26.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 70 | 4.90 | aborted | failed:unexpected_error | - | - | 7.843 | 17.356 | 24.866 | 1.200 | 20.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 70 | 75 | 5.25 | aborted | failed:unexpected_error | - | - | 7.100 | 11.773 | 12.682 | 1.200 | 17.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 80 | 5 | 0.40 | aborted | failed:unexpected_error | - | - | 0.595 | 0.806 | 0.856 | 1.201 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.201m exceeded limit=1.200m |
| 80 | 10 | 0.80 | aborted | failed:unexpected_error | - | - | 1.802 | 3.779 | 9.988 | 1.469 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.469m exceeded limit=1.200m |
| 80 | 15 | 1.20 | aborted | failed:unexpected_error | - | - | 2.035 | 3.362 | 5.814 | 1.349 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.349m exceeded limit=1.200m |
| 80 | 20 | 1.60 | aborted | failed:early_abort_slow_convergence | - | - | 2.402 | 3.941 | 5.785 | 0.795 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.92s |
| 80 | 25 | 2 | aborted | failed:unexpected_error | - | - | 3.389 | 9.330 | 13.275 | 1.279 | 58.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.279m exceeded limit=1.200m |
| 80 | 30 | 2.40 | aborted | failed:unexpected_error | - | - | 3.176 | 4.805 | 6.920 | 1.202 | 20.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.202m exceeded limit=1.200m |
| 80 | 35 | 2.80 | aborted | failed:unexpected_error | - | - | 6.141 | 13.286 | 16.839 | 1.695 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.695m exceeded limit=1.200m |
| 80 | 40 | 3.20 | aborted | failed:early_abort_slow_convergence | - | - | 5.115 | 7.512 | 9.299 | 1.125 | 40.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.92s |
| 80 | 45 | 3.60 | aborted | failed:unexpected_error | - | - | 5.095 | 7.929 | 8.080 | 1.200 | 18.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 80 | 50 | 4 | aborted | failed:unexpected_error | - | - | 5.992 | 9.631 | 11.385 | 1.200 | 15.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 80 | 55 | 4.40 | aborted | failed:unexpected_error | - | - | 9.884 | 17.143 | 21.069 | 1.200 | 16.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 80 | 60 | 4.80 | aborted | failed:unexpected_error | - | - | 12.209 | 18.763 | 19.213 | 1.200 | 20.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 80 | 65 | 5.20 | aborted | failed:unexpected_error | - | - | 7.570 | 14.375 | 16.864 | 1.200 | 19.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 80 | 70 | 5.60 | aborted | failed:unexpected_error | - | - | 9.707 | 15.110 | 15.538 | 1.200 | 19.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 80 | 75 | 6 | aborted | failed:unexpected_error | - | - | 8.006 | 11.189 | 12.120 | 1.200 | 14.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 5 | 0.45 | aborted | failed:unexpected_error | - | - | 0.995 | 1.133 | 5.212 | 1.499 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.499m exceeded limit=1.200m |
| 90 | 10 | 0.90 | aborted | failed:unexpected_error | - | - | 2.162 | 4.312 | 6.932 | 1.280 | 74.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.280m exceeded limit=1.200m |
| 90 | 15 | 1.35 | aborted | failed:unexpected_error | - | - | 2.144 | 4.671 | 5.739 | 1.233 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.233m exceeded limit=1.200m |
| 90 | 20 | 1.80 | aborted | failed:unexpected_error | - | - | 3.435 | 6.372 | 10.141 | 1.342 | 78.1 | unexpected_error | early_abort_cart_limit: cart_pos=1.342m exceeded limit=1.200m |
| 90 | 25 | 2.25 | aborted | failed:unexpected_error | - | - | 2.750 | 4.279 | 6.014 | 1.200 | 11.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 30 | 2.70 | aborted | failed:unexpected_error | - | - | 4.891 | 8.764 | 9.056 | 1.244 | 41.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.244m exceeded limit=1.200m |
| 90 | 35 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 5.388 | 9.232 | 11.813 | 1.170 | 67.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.92s |
| 90 | 40 | 3.60 | aborted | failed:unexpected_error | - | - | 4.185 | 5.049 | 5.193 | 1.200 | 14.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 90 | 45 | 4.05 | aborted | failed:unexpected_error | - | - | 5.816 | 9.667 | 10.016 | 1.200 | 20.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 90 | 50 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 6.057 | 9.358 | 11.003 | 1.200 | 23.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 55 | 4.95 | aborted | failed:early_abort_slow_convergence | - | - | 10.758 | 18.050 | 18.664 | 1.200 | 30.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.35s |
| 90 | 60 | 5.40 | aborted | failed:unexpected_error | - | - | 7.943 | 13.951 | 17.236 | 1.200 | 21.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 65 | 5.85 | aborted | failed:unexpected_error | - | - | 9.676 | 17.333 | 21.669 | 1.200 | 11.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 70 | 6.30 | aborted | failed:unexpected_error | - | - | 7.867 | 9.177 | 9.237 | 1.200 | 21.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 75 | 6.75 | aborted | failed:unexpected_error | - | - | 9.259 | 11.945 | 13.120 | 1.200 | 17.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 5 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.675 | 0.849 | 0.873 | 0.904 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 10 | 1 | aborted | failed:unexpected_error | - | - | 1.171 | 1.484 | 1.490 | 1.373 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.373m exceeded limit=1.200m |
| 100 | 15 | 1.50 | aborted | failed:unexpected_error | - | - | 2.126 | 3.002 | 3.973 | 1.475 | 65.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.475m exceeded limit=1.200m |
| 100 | 20 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 2.739 | 4.898 | 6.164 | 1.195 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.35s |
| 100 | 25 | 2.50 | aborted | failed:unexpected_error | - | - | 3.716 | 4.736 | 5.075 | 1.231 | 15.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.231m exceeded limit=1.200m |
| 100 | 30 | 3 | aborted | failed:unexpected_error | - | - | 5.384 | 8.521 | 11.778 | 1.237 | 21.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.237m exceeded limit=1.200m |
| 100 | 35 | 3.50 | aborted | failed:unexpected_error | - | - | 4.117 | 6.209 | 7.790 | 1.200 | 13.1 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 100 | 40 | 4 | aborted | failed:unexpected_error | - | - | 6.236 | 9.830 | 9.893 | 1.200 | 22.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 100 | 45 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 5.763 | 9.163 | 17.423 | 0.726 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.00s exceeded cutoff=2.92s |
| 100 | 50 | 5 | aborted | failed:unexpected_error | - | - | 7.708 | 12.545 | 14.303 | 1.200 | 16.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 55 | 5.50 | aborted | failed:unexpected_error | - | - | 10.599 | 23.068 | 31.850 | 1.200 | 20.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 60 | 6 | aborted | failed:unexpected_error | - | - | 9.359 | 21.170 | 23.949 | 1.200 | 10.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 65 | 6.50 | aborted | failed:unexpected_error | - | - | 11.934 | 20.720 | 23.087 | 1.200 | 22.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 70 | 7 | aborted | failed:unexpected_error | - | - | 10.899 | 18.904 | 20.558 | 1.200 | 19.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 75 | 7.50 | aborted | failed:unexpected_error | - | - | 12.034 | 28.183 | 38.026 | 1.200 | 15.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
