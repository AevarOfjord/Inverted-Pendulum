# Control-Interval Sweep Summary for 1 Pendulum (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 53 / 53 / 53
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 70 ms / H=5
- Feasibility context: feasible
- Control interval: 70 ms, Horizon: 5 (0.35 s)
- Score: 0
- Convergence time: 0.980 s
- Avg / P95 / Max solve: 0.483 / 0.840 / 2.148 ms
- Cart max displacement: 0.587 m
- Max force: 74.7 N

## Why This Won

- Ranked from 53 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 70 ms / H=5 with max solve time 2.148 ms.
- Smallest cart displacement among converged rows: 20 ms / H=40 with cart max 0.291 m.
- Feasible coverage is 0.353 of the explored grid; relaxed-feasible coverage is 0.353.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms / H=5 | feasible | 0 | 0.980 | 0.483 | 0.840 | 2.148 | 0.587 | 74.7 |
| 2 | 40 ms / H=10 | feasible | 0.093 | 1.160 | 0.600 | 0.739 | 39.839 | 0.563 | 80 |
| 3 | 20 ms / H=20 | feasible | 0.106 | 1.120 | 0.623 | 0.979 | 13.115 | 0.533 | 80 |
| 4 | 10 ms / H=25 | feasible | 0.132 | 1.090 | 0.745 | 1.035 | 41.740 | 0.640 | 80 |
| 5 | 20 ms / H=15 | feasible | 0.134 | 1.160 | 0.571 | 0.979 | 37.578 | 0.619 | 80 |
| 6 | 60 ms / H=5 | feasible | 0.146 | 1.200 | 0.812 | 1.159 | 44.734 | 0.579 | 80.0 |
| 7 | 10 ms / H=35 | feasible | 0.158 | 1.060 | 0.898 | 1.353 | 41.272 | 0.624 | 80 |
| 8 | 10 ms / H=30 | feasible | 0.177 | 1.150 | 0.727 | 1.055 | 39.735 | 0.630 | 80 |

## Failure / Exclusion Breakdown

- `failed_run`: 97
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 53

## Best By Specialty

- Fastest convergence: 70 ms / H=5 (0.980 s)
- Lowest P95 solve time: 40 ms / H=10 (0.739 ms)
- Smallest cart displacement: 20 ms / H=40 (0.291 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=25 | feasible | 0.132 | 1.090 | 1.035 | 0.640 |
| 20 | 20 ms / H=20 | feasible | 0.106 | 1.120 | 0.979 | 0.533 |
| 30 | 30 ms / H=10 | feasible | 0.329 | 1.350 | 3.664 | 0.608 |
| 40 | 40 ms / H=10 | feasible | 0.093 | 1.160 | 0.739 | 0.563 |
| 50 | 50 ms / H=10 | feasible | 0.311 | 1.350 | 3.997 | 0.609 |
| 60 | 60 ms / H=5 | feasible | 0.146 | 1.200 | 1.159 | 0.579 |
| 70 | 70 ms / H=5 | feasible | 0 | 0.980 | 0.840 | 0.587 |
| 80 | 80 ms / H=5 | feasible | 0.353 | 1.440 | 2.224 | 0.575 |
| 90 | 90 ms / H=5 | feasible | 0.219 | 1.350 | 2.038 | 0.797 |
| 100 | 100 ms / H=10 | feasible | 0.487 | 1.700 | 3.695 | 0.437 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 70 ms / H=5 | feasible | 0 | 0.980 | 0.840 | 0.587 |
| 10 | 40 ms / H=10 | feasible | 0.093 | 1.160 | 0.739 | 0.563 |
| 15 | 20 ms / H=15 | feasible | 0.134 | 1.160 | 0.979 | 0.619 |
| 20 | 20 ms / H=20 | feasible | 0.106 | 1.120 | 0.979 | 0.533 |
| 25 | 10 ms / H=25 | feasible | 0.132 | 1.090 | 1.035 | 0.640 |
| 30 | 10 ms / H=30 | feasible | 0.177 | 1.150 | 1.055 | 0.630 |
| 35 | 10 ms / H=35 | feasible | 0.158 | 1.060 | 1.353 | 0.624 |
| 40 | 10 ms / H=40 | feasible | 0.189 | 1.090 | 1.541 | 0.638 |
| 45 | 10 ms / H=45 | feasible | 0.258 | 1.180 | 1.408 | 0.617 |
| 50 | 10 ms / H=50 | feasible | 0.412 | 1.200 | 9.689 | 0.373 |
| 55 | 10 ms / H=55 | feasible | 0.450 | 1.240 | 11.633 | 0.357 |
| 60 | 10 ms / H=60 | feasible | 0.530 | 1.350 | 12.305 | 0.421 |
| 65 | 10 ms / H=65 | feasible | 0.545 | 1.360 | 10.973 | 0.322 |
| 70 | 10 ms / H=70 | feasible | 0.610 | 1.410 | 14.587 | 0.322 |
| 75 | 10 ms / H=75 | feasible | 0.615 | 1.450 | 7.157 | 0.296 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 1.607 | 7.777 | 29.114 | 1.508 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.508m exceeded limit=1.500m |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 1.073 | 2.642 | 18.796 | 1.363 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=1.99s exceeded cutoff=1.98s |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 1.037 | 3.029 | 18.036 | 0.641 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=1.99s exceeded cutoff=1.98s |
| 10 | 20 | 0.20 | aborted | failed:slow_convergence | - | - | 2.571 | 10.657 | 65.271 | 0.642 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.17s exceeded cutoff=2.16s |
| 10 | 25 | 0.25 | success | feasible | 0.132 | 1.090 | 0.745 | 1.035 | 41.740 | 0.640 | 80 | none | - |
| 10 | 30 | 0.30 | success | feasible | 0.177 | 1.150 | 0.727 | 1.055 | 39.735 | 0.630 | 80 | none | - |
| 10 | 35 | 0.35 | success | feasible | 0.158 | 1.060 | 0.898 | 1.353 | 41.272 | 0.624 | 80 | none | - |
| 10 | 40 | 0.40 | success | feasible | 0.189 | 1.090 | 0.963 | 1.541 | 43.130 | 0.638 | 80 | none | - |
| 10 | 45 | 0.45 | success | feasible | 0.258 | 1.180 | 0.994 | 1.408 | 41.248 | 0.617 | 80 | none | - |
| 10 | 50 | 0.50 | success | feasible | 0.412 | 1.200 | 2.734 | 9.689 | 92.792 | 0.373 | 80 | none | - |
| 10 | 55 | 0.55 | success | feasible | 0.450 | 1.240 | 3.177 | 11.633 | 87.170 | 0.357 | 80 | none | - |
| 10 | 60 | 0.60 | success | feasible | 0.530 | 1.350 | 3.743 | 12.305 | 109.841 | 0.421 | 80 | none | - |
| 10 | 65 | 0.65 | success | feasible | 0.545 | 1.360 | 3.266 | 10.973 | 89.438 | 0.322 | 80 | none | - |
| 10 | 70 | 0.70 | success | feasible | 0.610 | 1.410 | 4.112 | 14.587 | 85.240 | 0.322 | 80 | none | - |
| 10 | 75 | 0.75 | success | feasible | 0.615 | 1.450 | 2.554 | 7.157 | 124.848 | 0.296 | 80 | none | - |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 0.678 | 2.193 | 6.553 | 1.456 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 20 | 10 | 0.20 | aborted | failed:slow_convergence | - | - | 1.336 | 3.486 | 41.949 | 0.637 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 20 | 15 | 0.30 | success | feasible | 0.134 | 1.160 | 0.571 | 0.979 | 37.578 | 0.619 | 80 | none | - |
| 20 | 20 | 0.40 | success | feasible | 0.106 | 1.120 | 0.623 | 0.979 | 13.115 | 0.533 | 80 | none | - |
| 20 | 25 | 0.50 | success | feasible | 0.365 | 1.260 | 1.932 | 3.845 | 91.230 | 0.582 | 80 | none | - |
| 20 | 30 | 0.60 | success | feasible | 0.482 | 1.360 | 1.742 | 6.031 | 51.213 | 0.460 | 80 | none | - |
| 20 | 35 | 0.70 | success | feasible | 0.520 | 1.400 | 2.016 | 6.994 | 68.227 | 0.312 | 80 | none | - |
| 20 | 40 | 0.80 | success | feasible | 0.646 | 1.540 | 2.577 | 7.424 | 56.303 | 0.291 | 80 | none | - |
| 20 | 45 | 0.90 | success | feasible | 0.733 | 1.740 | 2.234 | 8.910 | 37.802 | 0.307 | 80 | none | - |
| 20 | 50 | 1 | success | feasible | 0.775 | 1.860 | 2.471 | 7.388 | 78.361 | 0.302 | 80.0 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.850 | 1.980 | 3.805 | 15.455 | 127.497 | 0.401 | 80 | none | - |
| 20 | 60 | 1.20 | aborted | failed:slow_convergence | - | - | 4.626 | 15.584 | 67.985 | 0.452 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.08s exceeded cutoff=2.06s |
| 20 | 65 | 1.30 | aborted | failed:slow_convergence | - | - | 3.463 | 10.283 | 53.792 | 0.464 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 20 | 70 | 1.40 | aborted | failed:slow_convergence | - | - | 5.518 | 14.235 | 83.230 | 0.442 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 20 | 75 | 1.50 | aborted | failed:slow_convergence | - | - | 3.038 | 8.552 | 21.925 | 0.416 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.22s exceeded cutoff=2.20s |
| 30 | 5 | 0.15 | aborted | failed:slow_convergence | - | - | 1.520 | 4.901 | 38.895 | 0.830 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.01s exceeded cutoff=1.98s |
| 30 | 10 | 0.30 | success | feasible | 0.329 | 1.350 | 1.549 | 3.664 | 106.520 | 0.608 | 80 | none | - |
| 30 | 15 | 0.45 | success | feasible | 0.337 | 1.200 | 3.381 | 8.449 | 175.652 | 0.620 | 80 | none | - |
| 30 | 20 | 0.60 | success | feasible | 0.335 | 1.350 | 1.219 | 3.704 | 61.786 | 0.529 | 80 | none | - |
| 30 | 25 | 0.75 | success | feasible | 0.491 | 1.440 | 1.999 | 4.924 | 50.033 | 0.437 | 80.0 | none | - |
| 30 | 30 | 0.90 | success | feasible | 0.725 | 1.890 | 1.864 | 5.342 | 38.072 | 0.472 | 80 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.744 | 1.920 | 1.733 | 5.445 | 26.963 | 0.340 | 80 | none | - |
| 30 | 40 | 1.20 | aborted | failed:slow_convergence | - | - | 1.919 | 5.434 | 15.039 | 0.470 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.01s exceeded cutoff=1.98s |
| 30 | 45 | 1.35 | aborted | failed:slow_convergence | - | - | 2.438 | 7.674 | 28.289 | 0.465 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.01s exceeded cutoff=1.98s |
| 30 | 50 | 1.50 | aborted | failed:slow_convergence | - | - | 3.003 | 9.925 | 34.652 | 0.429 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.01s exceeded cutoff=1.98s |
| 30 | 55 | 1.65 | aborted | failed:slow_convergence | - | - | 3.671 | 12.821 | 32.324 | 0.426 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.01s exceeded cutoff=1.98s |
| 30 | 60 | 1.80 | aborted | failed:slow_convergence | - | - | 2.508 | 10.679 | 16.955 | 0.444 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.01s exceeded cutoff=1.98s |
| 30 | 65 | 1.95 | aborted | failed:slow_convergence | - | - | 4.812 | 18.583 | 55.426 | 0.439 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=2.06s |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 3.246 | 10.545 | 19.130 | 0.427 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.01s exceeded cutoff=1.98s |
| 30 | 75 | 2.25 | success | feasible | 0.906 | 3.300 | 4.279 | 15.098 | 90.947 | 0.418 | 80.0 | none | - |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 0.799 | 1.813 | 12.791 | 0.754 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 10 | 0.40 | success | feasible | 0.093 | 1.160 | 0.600 | 0.739 | 39.839 | 0.563 | 80 | none | - |
| 40 | 15 | 0.60 | success | feasible | 0.353 | 1.400 | 1.379 | 2.913 | 42.764 | 0.427 | 80 | none | - |
| 40 | 20 | 0.80 | success | feasible | 0.512 | 1.520 | 2.300 | 4.817 | 180.920 | 0.390 | 80 | none | - |
| 40 | 25 | 1 | success | feasible | 0.696 | 1.800 | 2.174 | 7.428 | 46.130 | 0.300 | 72.4 | none | - |
| 40 | 30 | 1.20 | aborted | failed:slow_convergence | - | - | 3.146 | 14.703 | 40.291 | 0.496 | 72.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 35 | 1.40 | aborted | failed:slow_convergence | - | - | 3.336 | 5.642 | 77.776 | 0.470 | 72.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 40 | 1.60 | aborted | failed:slow_convergence | - | - | 5.932 | 36.511 | 80.406 | 0.423 | 72.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 45 | 1.80 | aborted | failed:slow_convergence | - | - | 3.053 | 8.247 | 24.081 | 0.445 | 72.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 4.670 | 21.227 | 33.722 | 0.436 | 72.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 5.950 | 12.714 | 91.373 | 0.423 | 33.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 4.449 | 6.632 | 49.608 | 0.412 | 29.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 7.450 | 22.647 | 85.018 | 0.411 | 33.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 70 | 2.80 | success | feasible | 0.940 | 3.800 | 4.817 | 19.126 | 92.856 | 0.406 | 72.5 | none | - |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 5.108 | 14.553 | 51.296 | 0.167 | 11.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 5 | 0.25 | aborted | failed:slow_convergence | - | - | 0.543 | 1.144 | 3.920 | 0.758 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 10 | 0.50 | success | feasible | 0.311 | 1.350 | 1.119 | 3.997 | 30.683 | 0.609 | 80.0 | none | - |
| 50 | 15 | 0.75 | success | feasible | 0.479 | 1.450 | 1.731 | 5.883 | 30.406 | 0.459 | 80 | none | - |
| 50 | 20 | 1 | success | feasible | 0.602 | 1.750 | 1.369 | 5.179 | 11.816 | 0.310 | 64.3 | none | - |
| 50 | 25 | 1.25 | aborted | failed:slow_convergence | - | - | 3.154 | 14.585 | 25.536 | 0.496 | 65.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 30 | 1.50 | aborted | failed:slow_convergence | - | - | 1.944 | 4.830 | 8.367 | 0.429 | 65.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 35 | 1.75 | aborted | failed:slow_convergence | - | - | 1.892 | 4.721 | 8.923 | 0.432 | 65.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 40 | 2 | success | feasible | 0.787 | 3 | 3.040 | 8.406 | 73.235 | 0.439 | 65.0 | none | - |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 4.205 | 18.194 | 32.738 | 0.424 | 36.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 3.899 | 12.384 | 15.875 | 0.411 | 27.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.06s |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 4.993 | 26.237 | 37.530 | 0.409 | 21.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 4.385 | 11.141 | 19.213 | 0.267 | 10.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.06s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 2.988 | 6.580 | 15.883 | 0.130 | 12.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 3.975 | 8.762 | 23.481 | 0.130 | 8.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.06s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 4.715 | 13.780 | 28.481 | 0.124 | 7.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 60 | 5 | 0.30 | success | feasible | 0.146 | 1.200 | 0.812 | 1.159 | 44.734 | 0.579 | 80.0 | none | - |
| 60 | 10 | 0.60 | success | feasible | 0.482 | 1.620 | 1.169 | 3.420 | 43.016 | 0.821 | 80.0 | none | - |
| 60 | 15 | 0.90 | success | feasible | 0.493 | 1.620 | 1.662 | 4.784 | 38.742 | 0.406 | 61.4 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.692 | 2.040 | 1.900 | 6.012 | 72.872 | 0.478 | 58.7 | none | - |
| 60 | 25 | 1.50 | aborted | failed:slow_convergence | - | - | 4.077 | 14.208 | 62.642 | 0.397 | 58.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.22s exceeded cutoff=2.20s |
| 60 | 30 | 1.80 | aborted | failed:slow_convergence | - | - | 6.301 | 35.088 | 61.471 | 0.425 | 58.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=1.98s |
| 60 | 35 | 2.10 | success | feasible | 0.846 | 3.120 | 4.447 | 17.701 | 114.890 | 0.440 | 58.5 | none | - |
| 60 | 40 | 2.40 | success | feasible | 0.856 | 3.420 | 4.008 | 11.878 | 122.871 | 0.416 | 58.4 | none | - |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 5.116 | 17.926 | 54.230 | 0.413 | 29.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.06s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 2.716 | 7.440 | 8.986 | 0.225 | 10.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.06s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 3.318 | 10.514 | 17.072 | 0.133 | 12.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.22s exceeded cutoff=2.20s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 3.035 | 9.409 | 16.300 | 0.132 | 7.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=1.98s |
| 60 | 65 | 3.90 | success | feasible | 0.925 | 4.920 | 4.573 | 20.851 | 64.932 | 0.408 | 58.5 | none | - |
| 60 | 70 | 4.20 | aborted | failed:slow_convergence | - | - | 6.852 | 29.677 | 55.409 | 0.113 | 7.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.22s exceeded cutoff=2.20s |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 6.942 | 18.669 | 83.385 | 0.115 | 6.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.22s exceeded cutoff=2.20s |
| 70 | 5 | 0.35 | success | feasible | 0 | 0.980 | 0.483 | 0.840 | 2.148 | 0.587 | 74.7 | none | - |
| 70 | 10 | 0.70 | success | feasible | 0.515 | 1.470 | 2.437 | 8.647 | 78.344 | 0.303 | 77.6 | none | - |
| 70 | 15 | 1.05 | success | feasible | 0.617 | 1.820 | 2.062 | 7.243 | 41.911 | 0.435 | 53.8 | none | - |
| 70 | 20 | 1.40 | aborted | failed:slow_convergence | - | - | 3.785 | 5.020 | 69.219 | 0.456 | 53.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.24s exceeded cutoff=2.20s |
| 70 | 25 | 1.75 | aborted | failed:slow_convergence | - | - | 2.192 | 7.706 | 9.319 | 0.417 | 53.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 2.706 | 7.630 | 17.732 | 0.432 | 53.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 70 | 35 | 2.45 | aborted | failed:slow_convergence | - | - | 3.236 | 13.511 | 19.789 | 0.415 | 29.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 5.417 | 14.555 | 58.722 | 0.407 | 11.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 9.236 | 40.457 | 78.458 | 0.131 | 10.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.06s |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 4.803 | 16.424 | 22.181 | 0.128 | 11.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.24s exceeded cutoff=2.20s |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 4.103 | 7.435 | 22.254 | 0.109 | 6.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 70 | 60 | 4.20 | aborted | failed:slow_convergence | - | - | 6.143 | 17.658 | 64.882 | 0.111 | 7.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.06s |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 6.130 | 26.951 | 40.488 | 0.109 | 7.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 7.264 | 15.274 | 55.580 | 0.105 | 7.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.06s |
| 70 | 75 | 5.25 | aborted | failed:slow_convergence | - | - | 5.980 | 21.900 | 28.316 | 0.114 | 7.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 80 | 5 | 0.40 | success | feasible | 0.353 | 1.440 | 0.976 | 2.224 | 25.526 | 0.575 | 72.2 | none | - |
| 80 | 10 | 0.80 | success | feasible | 0.525 | 1.680 | 1.795 | 6.471 | 51.759 | 0.655 | 54.2 | none | - |
| 80 | 15 | 1.20 | success | feasible | 0.627 | 2 | 1.407 | 3.380 | 35.683 | 0.536 | 49.6 | none | - |
| 80 | 20 | 1.60 | aborted | failed:slow_convergence | - | - | 2.933 | 15.376 | 29.809 | 0.381 | 49.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.08s exceeded cutoff=2.06s |
| 80 | 25 | 2 | aborted | failed:slow_convergence | - | - | 4.734 | 17.067 | 67.079 | 0.418 | 49.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 30 | 2.40 | aborted | failed:slow_convergence | - | - | 2.132 | 5.269 | 10.909 | 0.400 | 27.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 2.213 | 6.566 | 10.783 | 0.392 | 9.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 5.092 | 19.914 | 23.917 | 0.131 | 9.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 2.672 | 8.463 | 9.464 | 0.126 | 8.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 50 | 4 | aborted | failed:slow_convergence | - | - | 4.715 | 12.056 | 26.992 | 0.109 | 7.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 6.385 | 20.730 | 29.283 | 0.112 | 7.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 6.027 | 16.737 | 64.869 | 0.108 | 7.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 8.872 | 24.539 | 123.843 | 0.108 | 7.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.24s exceeded cutoff=2.20s |
| 80 | 70 | 5.60 | aborted | failed:slow_convergence | - | - | 8.533 | 32.307 | 47.336 | 0.110 | 6.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 75 | 6 | aborted | failed:slow_convergence | - | - | 5.753 | 19.306 | 25.769 | 0.107 | 6.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 90 | 5 | 0.45 | success | feasible | 0.219 | 1.350 | 0.726 | 2.038 | 10.623 | 0.797 | 69.7 | none | - |
| 90 | 10 | 0.90 | success | feasible | 0.512 | 1.710 | 1.303 | 3.839 | 18.006 | 0.494 | 47.4 | none | - |
| 90 | 15 | 1.35 | aborted | failed:slow_convergence | - | - | 1.866 | 5.100 | 13.502 | 0.526 | 45.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 20 | 1.80 | aborted | failed:slow_convergence | - | - | 4.774 | 15.338 | 53.420 | 0.392 | 45.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.25s exceeded cutoff=2.20s |
| 90 | 25 | 2.25 | aborted | failed:slow_convergence | - | - | 4.530 | 22.057 | 41.142 | 0.384 | 27.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 4.672 | 14.505 | 21.146 | 0.372 | 26.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=2.06s |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 7.250 | 30.256 | 33.736 | 0.144 | 10.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 40 | 3.60 | aborted | failed:slow_convergence | - | - | 3.180 | 6.168 | 9.476 | 0.137 | 7.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 45 | 4.05 | aborted | failed:slow_convergence | - | - | 3.192 | 7.743 | 11.936 | 0.115 | 6.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 50 | 4.50 | aborted | failed:slow_convergence | - | - | 5.028 | 12.423 | 24.692 | 0.112 | 6.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 4.033 | 10.359 | 12.744 | 0.107 | 6.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 9.619 | 30.586 | 76.733 | 0.105 | 7.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.25s exceeded cutoff=2.20s |
| 90 | 65 | 5.85 | aborted | failed:slow_convergence | - | - | 9.285 | 43.693 | 85.343 | 0.102 | 5.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 70 | 6.30 | aborted | failed:slow_convergence | - | - | 6.984 | 14.752 | 25.583 | 0.114 | 6.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 11.201 | 33.458 | 41.778 | 0.093 | 5.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.25s exceeded cutoff=2.20s |
| 100 | 5 | 0.50 | aborted | failed:slow_convergence | - | - | 0.882 | 1.856 | 5.162 | 1.499 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 10 | 1 | success | feasible | 0.487 | 1.700 | 2.104 | 3.695 | 66.183 | 0.437 | 48.5 | none | - |
| 100 | 15 | 1.50 | aborted | failed:slow_convergence | - | - | 1.465 | 3.803 | 6.329 | 0.409 | 42.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.30s exceeded cutoff=2.20s |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 1.811 | 4.564 | 8.582 | 0.382 | 44.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 25 | 2.50 | success | feasible | 0.881 | 3.500 | 5.790 | 28.228 | 85.237 | 0.369 | 42.1 | none | - |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 4.364 | 12.678 | 16.451 | 0.133 | 15.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 2.818 | 6.573 | 9.772 | 0.126 | 7.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 40 | 4 | aborted | failed:slow_convergence | - | - | 7.619 | 25.557 | 48.232 | 0.102 | 7.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 7.863 | 36.230 | 45.168 | 0.106 | 7.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 5.868 | 12.829 | 16.032 | 0.108 | 6.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 55 | 5.50 | aborted | failed:slow_convergence | - | - | 7.274 | 25.048 | 37.948 | 0.099 | 5.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 60 | 6 | aborted | failed:slow_convergence | - | - | 7.897 | 23.722 | 38.712 | 0.094 | 5.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 65 | 6.50 | aborted | failed:slow_convergence | - | - | 4.834 | 9.934 | 13.354 | 0.033 | 3.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 70 | 7 | aborted | failed:slow_convergence | - | - | 7.543 | 17.736 | 45.905 | 0.057 | 3.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.06s |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 7.384 | 23.389 | 33.183 | 0.056 | 1.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.30s exceeded cutoff=2.20s |
