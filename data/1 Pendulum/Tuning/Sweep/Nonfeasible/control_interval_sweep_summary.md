# Control-Interval Sweep Summary for 1 Pendulum (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 28 / 25 / 25
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 50 ms / H=10
- Feasibility context: feasible
- Control interval: 50 ms, Horizon: 10 (0.50 s)
- Score: 0.029
- Convergence time: 3.650 s
- Avg / P95 / Max solve: 0.159 / 0.201 / 0.327 ms
- Cart max displacement: 1.473 m
- Max force: 80 N

## Why This Won

- Ranked from 25 scoreable candidates after `strict` filtering.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 50 ms / H=10 with max solve time 0.327 ms.
- Smallest cart displacement among converged rows: 50 ms / H=25 with cart max 0.572 m.
- Feasible coverage is 0.167 of the explored grid; relaxed-feasible coverage is 0.167.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 ms / H=10 | feasible | 0.029 | 3.650 | 0.159 | 0.201 | 0.327 | 1.473 | 80 |
| 2 | 50 ms / H=40 | feasible | 0.050 | 3.350 | 0.431 | 0.510 | 0.798 | 1.209 | 62.5 |
| 3 | 40 ms / H=55 | feasible | 0.146 | 3.680 | 0.599 | 0.689 | 0.866 | 1.375 | 68.3 |
| 4 | 40 ms / H=60 | feasible | 0.188 | 3.720 | 0.645 | 0.750 | 0.994 | 1.497 | 69.0 |
| 5 | 50 ms / H=45 | feasible | 0.192 | 3.750 | 0.603 | 0.836 | 1.325 | 1.401 | 62.8 |
| 6 | 50 ms / H=25 | feasible | 0.208 | 3.900 | 0.357 | 0.559 | 1.260 | 0.572 | 63.1 |
| 7 | 70 ms / H=15 | feasible | 0.217 | 3.990 | 0.301 | 0.407 | 0.802 | 0.721 | 51.7 |
| 8 | 50 ms / H=20 | feasible | 0.271 | 4.100 | 0.283 | 0.357 | 0.767 | 0.834 | 62.7 |

## Failure / Exclusion Breakdown

- `failed_run`: 122
- `nonfinite_convergence`: 3
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 25

## Best By Specialty

- Fastest convergence: 50 ms / H=40 (3.350 s)
- Lowest P95 solve time: 50 ms / H=10 (0.201 ms)
- Smallest cart displacement: 50 ms / H=25 (0.572 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=60 | feasible | 0.912 | 4.580 | 5.392 | 0.839 |
| 30 | 30 ms / H=20 | feasible | 0.613 | 4.320 | 2.118 | 1.056 |
| 40 | 40 ms / H=55 | feasible | 0.146 | 3.680 | 0.689 | 1.375 |
| 50 | 50 ms / H=10 | feasible | 0.029 | 3.650 | 0.201 | 1.473 |
| 60 | 60 ms / H=20 | feasible | 0.442 | 4.140 | 2.845 | 0.667 |
| 70 | 70 ms / H=15 | feasible | 0.217 | 3.990 | 0.407 | 0.721 |
| 100 | 100 ms / H=30 | nonfinite_convergence | - | - | 9.491 | 1.178 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 50 ms / H=10 | feasible | 0.029 | 3.650 | 0.201 | 1.473 |
| 15 | 70 ms / H=15 | feasible | 0.217 | 3.990 | 0.407 | 0.721 |
| 20 | 50 ms / H=20 | feasible | 0.271 | 4.100 | 0.357 | 0.834 |
| 25 | 50 ms / H=25 | feasible | 0.208 | 3.900 | 0.559 | 0.572 |
| 30 | 40 ms / H=30 | feasible | 0.575 | 4.320 | 1.764 | 0.753 |
| 35 | 30 ms / H=35 | feasible | 0.662 | 4.320 | 3.007 | 0.880 |
| 40 | 50 ms / H=40 | feasible | 0.050 | 3.350 | 0.510 | 1.209 |
| 45 | 50 ms / H=45 | feasible | 0.192 | 3.750 | 0.836 | 1.401 |
| 55 | 40 ms / H=55 | feasible | 0.146 | 3.680 | 0.689 | 1.375 |
| 60 | 40 ms / H=60 | feasible | 0.188 | 3.720 | 0.750 | 1.497 |
| 65 | 40 ms / H=65 | feasible | 0.287 | 3.920 | 1.092 | 1.500 |
| 70 | 100 ms / H=70 | nonfinite_convergence | - | - | 13.703 | 1.500 |
| 75 | 70 ms / H=75 | nonfinite_convergence | - | - | 8.951 | 1.407 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:slow_convergence | - | - | 0.354 | 0.834 | 11.616 | 1.491 | 63.4 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 0.472 | 1.252 | 16.643 | 1.480 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=5.45s exceeded cutoff=5.44s |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 0.757 | 1.952 | 20.576 | 1.464 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 10 | 20 | 0.20 | aborted | failed:slow_convergence | - | - | 0.924 | 2.720 | 10.256 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 10 | 25 | 0.25 | aborted | failed:slow_convergence | - | - | 1.042 | 3.105 | 8.899 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 10 | 30 | 0.30 | aborted | failed:slow_convergence | - | - | 1.300 | 3.650 | 17.623 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 10 | 35 | 0.35 | aborted | failed:slow_convergence | - | - | 1.507 | 3.561 | 26.954 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 1.995 | 7.161 | 27.440 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 45 | 0.45 | aborted | failed:slow_convergence | - | - | 1.560 | 4.209 | 18.151 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 10 | 50 | 0.50 | aborted | failed:slow_convergence | - | - | 1.530 | 3.733 | 20.293 | 1.491 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.93s exceeded cutoff=4.92s |
| 10 | 55 | 0.55 | aborted | failed:slow_convergence | - | - | 1.750 | 5.009 | 17.629 | 1.449 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 10 | 60 | 0.60 | aborted | failed:slow_convergence | - | - | 1.757 | 4.977 | 18.845 | 1.479 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.93s exceeded cutoff=4.92s |
| 10 | 65 | 0.65 | aborted | failed:slow_convergence | - | - | 2.051 | 5.340 | 19.883 | 1.472 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 10 | 70 | 0.70 | aborted | failed:slow_convergence | - | - | 1.410 | 2.317 | 9.286 | 1.453 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 10 | 75 | 0.75 | aborted | failed:slow_convergence | - | - | 2.143 | 5.635 | 50.632 | 1.486 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.93s exceeded cutoff=4.92s |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 0.551 | 0.870 | 24.644 | 1.483 | 66.4 | slow_convergence | early_abort_slow_convergence: sim_time=4.94s exceeded cutoff=4.92s |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 0.482 | 1.190 | 3.045 | 1.500 | 20.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 20 | 15 | 0.30 | aborted | failed:slow_convergence | - | - | 0.843 | 2.783 | 10.328 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 0.962 | 2.781 | 7.938 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 20 | 25 | 0.50 | aborted | failed:slow_convergence | - | - | 0.729 | 1.354 | 4.247 | 1.226 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 20 | 30 | 0.60 | aborted | failed:slow_convergence | - | - | 1.294 | 3.944 | 29.424 | 1.348 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 20 | 35 | 0.70 | aborted | failed:slow_convergence | - | - | 1.147 | 2.831 | 10.873 | 1.385 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 20 | 40 | 0.80 | success | feasible | 0.962 | 4.780 | 1.215 | 3.139 | 21.728 | 1.338 | 80 | none | - |
| 20 | 45 | 0.90 | success | feasible | 0.946 | 4.680 | 1.421 | 3.292 | 25.901 | 1.178 | 80 | none | - |
| 20 | 50 | 1 | aborted | failed:slow_convergence | - | - | 1.658 | 4.366 | 19.968 | 1.040 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 20 | 55 | 1.10 | aborted | failed:slow_convergence | - | - | 1.716 | 4.823 | 15.979 | 0.926 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 20 | 60 | 1.20 | success | feasible | 0.912 | 4.580 | 1.707 | 5.392 | 40.107 | 0.839 | 80.0 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.929 | 4.600 | 1.882 | 4.144 | 44.748 | 0.749 | 80 | none | - |
| 20 | 70 | 1.40 | aborted | failed:slow_convergence | - | - | 2.128 | 5.644 | 15.521 | 0.711 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 20 | 75 | 1.50 | aborted | failed:slow_convergence | - | - | 2.155 | 6.586 | 18.655 | 0.799 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 30 | 5 | 0.15 | aborted | failed:slow_convergence | - | - | 0.608 | 0.884 | 19.267 | 1.487 | 66.7 | slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.92s |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.744 | 1.908 | 8.488 | 1.500 | 79.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 30 | 15 | 0.45 | aborted | failed:slow_convergence | - | - | 0.668 | 1.580 | 7.862 | 1.492 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 30 | 20 | 0.60 | success | feasible | 0.613 | 4.320 | 0.836 | 2.118 | 13.012 | 1.056 | 72.8 | none | - |
| 30 | 25 | 0.75 | aborted | failed:slow_convergence | - | - | 0.786 | 1.632 | 5.208 | 1.206 | 75.3 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 30 | 30 | 0.90 | aborted | failed:slow_convergence | - | - | 1.035 | 2.892 | 10.976 | 1.146 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 30 | 35 | 1.05 | success | feasible | 0.662 | 4.320 | 1.254 | 3.007 | 36.025 | 0.880 | 75.7 | none | - |
| 30 | 40 | 1.20 | aborted | failed:slow_convergence | - | - | 1.643 | 4.938 | 12.775 | 0.816 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 30 | 45 | 1.35 | success | feasible | 0.775 | 4.410 | 1.470 | 4.322 | 21.419 | 0.644 | 76.0 | none | - |
| 30 | 50 | 1.50 | aborted | failed:slow_convergence | - | - | 1.916 | 6.781 | 15.598 | 0.781 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 30 | 55 | 1.65 | aborted | failed:slow_convergence | - | - | 1.737 | 4.289 | 12.018 | 0.910 | 77.4 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 30 | 60 | 1.80 | aborted | failed:slow_convergence | - | - | 1.844 | 5.321 | 15.071 | 1.038 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 30 | 65 | 1.95 | aborted | failed:slow_convergence | - | - | 1.965 | 5.279 | 9.888 | 1.161 | 78.5 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 2.290 | 5.307 | 14.398 | 1.282 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 2.356 | 6.452 | 12.703 | 1.396 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 0.543 | 1.462 | 13.533 | 1.480 | 67.2 | slow_convergence | early_abort_slow_convergence: sim_time=4.96s exceeded cutoff=4.92s |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 0.955 | 1.897 | 7.142 | 1.500 | 71.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 40 | 15 | 0.60 | aborted | failed:slow_convergence | - | - | 0.861 | 2.283 | 10.043 | 1.232 | 66.4 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 40 | 20 | 0.80 | success | feasible | 0.792 | 4.440 | 1.655 | 4.630 | 58.801 | 1.160 | 68.5 | none | - |
| 40 | 25 | 1 | success | feasible | 0.708 | 4.360 | 1.378 | 3.666 | 13.492 | 0.967 | 70.7 | none | - |
| 40 | 30 | 1.20 | success | feasible | 0.575 | 4.320 | 1.061 | 1.764 | 14.001 | 0.753 | 68.4 | none | - |
| 40 | 35 | 1.40 | aborted | failed:slow_convergence | - | - | 1.536 | 4.097 | 9.500 | 0.670 | 72.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 40 | 40 | 1.60 | aborted | failed:slow_convergence | - | - | 1.793 | 5.438 | 18.217 | 0.884 | 68.2 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 40 | 45 | 1.80 | aborted | failed:slow_convergence | - | - | 1.900 | 5.598 | 13.841 | 1.053 | 68.3 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 1.980 | 4.500 | 14.532 | 1.216 | 69.0 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 40 | 55 | 2.20 | success | feasible | 0.146 | 3.680 | 0.599 | 0.689 | 0.866 | 1.375 | 68.3 | none | - |
| 40 | 60 | 2.40 | success | feasible | 0.188 | 3.720 | 0.645 | 0.750 | 0.994 | 1.497 | 69.0 | none | - |
| 40 | 65 | 2.60 | success | feasible | 0.287 | 3.920 | 0.758 | 1.092 | 1.886 | 1.500 | 69.0 | none | - |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 2.714 | 7.185 | 14.267 | 1.226 | 68.3 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 3.559 | 9.329 | 15.977 | 1.019 | 68.2 | slow_convergence | early_abort_slow_convergence: sim_time=4.36s exceeded cutoff=4.35s |
| 50 | 5 | 0.25 | aborted | failed:slow_convergence | - | - | 0.476 | 0.893 | 8.116 | 1.361 | 7.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 50 | 10 | 0.50 | success | feasible | 0.029 | 3.650 | 0.159 | 0.201 | 0.327 | 1.473 | 80 | none | - |
| 50 | 15 | 0.75 | success | feasible | 0.567 | 4.300 | 0.929 | 3.604 | 10.835 | 1.083 | 62.3 | none | - |
| 50 | 20 | 1 | success | feasible | 0.271 | 4.100 | 0.283 | 0.357 | 0.767 | 0.834 | 62.7 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.208 | 3.900 | 0.357 | 0.559 | 1.260 | 0.572 | 63.1 | none | - |
| 50 | 30 | 1.50 | aborted | failed:slow_convergence | - | - | 1.579 | 5.227 | 9.316 | 1.186 | 62.9 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 50 | 35 | 1.75 | success | feasible | 0.783 | 4.450 | 1.453 | 4.231 | 13.802 | 1.011 | 62.6 | none | - |
| 50 | 40 | 2 | success | feasible | 0.050 | 3.350 | 0.431 | 0.510 | 0.798 | 1.209 | 62.5 | none | - |
| 50 | 45 | 2.25 | success | feasible | 0.192 | 3.750 | 0.603 | 0.836 | 1.325 | 1.401 | 62.8 | none | - |
| 50 | 50 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 2.498 | 7.434 | 11.048 | 1.500 | 38.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 50 | 55 | 2.75 | aborted | failed:track_limit_exceeded | - | - | 2.392 | 4.462 | 8.436 | 1.500 | 37.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 2.625 | 7.057 | 13.610 | 1.067 | 62.6 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 2.795 | 5.934 | 13.419 | 0.992 | 62.8 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 3.680 | 8.941 | 43.657 | 0.942 | 62.8 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 3.300 | 7.615 | 14.749 | 0.981 | 62.8 | slow_convergence | early_abort_slow_convergence: sim_time=4.35s exceeded cutoff=4.35s |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.528 | 1.430 | 1.532 | 1.500 | 40.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 0.671 | 1.108 | 3.347 | 1.500 | 57.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 60 | 15 | 0.90 | success | feasible | 0.498 | 4.200 | 1.178 | 2.889 | 63.220 | 0.938 | 55.6 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.442 | 4.140 | 1.083 | 2.845 | 13.633 | 0.667 | 56.3 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0.460 | 4.200 | 1.035 | 2.157 | 11.944 | 0.771 | 56.5 | none | - |
| 60 | 30 | 1.80 | aborted | failed:slow_convergence | - | - | 1.647 | 6.262 | 12.695 | 0.961 | 37.9 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 1.843 | 5.222 | 10.218 | 1.030 | 38.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 2.210 | 6.686 | 20.315 | 1.139 | 56.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 2.258 | 4.520 | 41.861 | 1.257 | 56.4 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 2.093 | 4.601 | 13.697 | 0.907 | 56.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.98s exceeded cutoff=4.92s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 2.407 | 6.013 | 9.042 | 0.886 | 56.4 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 3.217 | 10.139 | 15.626 | 0.860 | 56.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 60 | 65 | 3.90 | aborted | failed:slow_convergence | - | - | 2.733 | 6.230 | 9.425 | 0.981 | 24.3 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 60 | 70 | 4.20 | aborted | failed:slow_convergence | - | - | 3.584 | 8.803 | 19.779 | 1.117 | 36.9 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 3.532 | 9.914 | 12.198 | 1.086 | 23.7 | slow_convergence | early_abort_slow_convergence: sim_time=4.38s exceeded cutoff=4.35s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 0.655 | 1.608 | 4.076 | 1.500 | 42.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 70 | 10 | 0.70 | aborted | failed:slow_convergence | - | - | 0.713 | 1.845 | 4.347 | 1.158 | 48.9 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 70 | 15 | 1.05 | success | feasible | 0.217 | 3.990 | 0.301 | 0.407 | 0.802 | 0.721 | 51.7 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.287 | 4.130 | 0.365 | 0.423 | 1.045 | 0.681 | 52.0 | none | - |
| 70 | 25 | 1.75 | aborted | failed:slow_convergence | - | - | 1.593 | 3.349 | 12.468 | 1.082 | 52.0 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 2.001 | 5.051 | 10.475 | 0.955 | 52.0 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 70 | 35 | 2.45 | aborted | failed:slow_convergence | - | - | 2.177 | 7.065 | 12.843 | 1.196 | 19.8 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 2.271 | 6.106 | 9.810 | 1.311 | 15.7 | slow_convergence | early_abort_slow_convergence: sim_time=4.97s exceeded cutoff=4.92s |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 3.274 | 8.182 | 11.531 | 1.017 | 33.2 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 2.662 | 6.809 | 14.546 | 0.993 | 36.8 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 70 | 55 | 3.85 | aborted | failed:track_limit_exceeded | - | - | 2.795 | 8.635 | 11.298 | 1.500 | 19.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 3.490 | 9.220 | 15.962 | 1.500 | 22.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 70 | 65 | 4.55 | aborted | failed:track_limit_exceeded | - | - | 2.951 | 5.818 | 15.022 | 1.500 | 19.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 4.455 | 9.573 | 33.834 | 1.113 | 22.8 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 70 | 75 | 5.25 | success | nonfinite_convergence | - | - | 3.045 | 8.951 | 16.898 | 1.407 | 36.9 | none | - |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 0.329 | 0.431 | 0.441 | 1.500 | 43.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 80 | 10 | 0.80 | aborted | failed:slow_convergence | - | - | 0.767 | 1.552 | 4.343 | 1.082 | 6.5 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 80 | 15 | 1.20 | aborted | failed:slow_convergence | - | - | 0.987 | 2.811 | 4.476 | 0.800 | 20.8 | slow_convergence | early_abort_slow_convergence: sim_time=4.96s exceeded cutoff=4.92s |
| 80 | 20 | 1.60 | aborted | failed:slow_convergence | - | - | 1.424 | 2.969 | 9.246 | 0.815 | 20.5 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 80 | 25 | 2 | aborted | failed:slow_convergence | - | - | 1.734 | 5.348 | 11.287 | 0.885 | 20.3 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 80 | 30 | 2.40 | aborted | failed:slow_convergence | - | - | 1.874 | 5.144 | 9.666 | 1.161 | 19.3 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 1.942 | 3.841 | 9.230 | 1.335 | 17.7 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 2.574 | 6.529 | 17.503 | 1.182 | 21.7 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 2.483 | 5.721 | 9.671 | 1.394 | 20.9 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 80 | 50 | 4 | aborted | failed:track_limit_exceeded | - | - | 2.850 | 6.452 | 8.020 | 1.500 | 16.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 80 | 55 | 4.40 | aborted | failed:track_limit_exceeded | - | - | 2.417 | 4.100 | 5.191 | 1.500 | 16.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 3.037 | 7.653 | 11.953 | 1.500 | 21.7 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 3.807 | 10.254 | 12.074 | 1.422 | 21.2 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 80 | 70 | 5.60 | aborted | failed:slow_convergence | - | - | 4.479 | 13.287 | 18.669 | 0.975 | 21.2 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 80 | 75 | 6 | aborted | failed:slow_convergence | - | - | 4.172 | 9.435 | 16.950 | 0.822 | 21.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 0.565 | 1.226 | 1.829 | 1.500 | 18.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 10 | 0.90 | aborted | failed:slow_convergence | - | - | 1.449 | 5.148 | 10.756 | 1.001 | 8.7 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 90 | 15 | 1.35 | aborted | failed:slow_convergence | - | - | 1.433 | 5.116 | 8.339 | 0.909 | 19.5 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 90 | 20 | 1.80 | aborted | failed:slow_convergence | - | - | 2.044 | 5.587 | 9.915 | 0.887 | 19.9 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 90 | 25 | 2.25 | aborted | failed:slow_convergence | - | - | 2.138 | 4.989 | 9.947 | 1.072 | 19.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.92s |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 1.644 | 2.709 | 6.600 | 1.334 | 20.9 | slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.92s |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 1.995 | 4.430 | 12.037 | 1.163 | 19.6 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 90 | 40 | 3.60 | aborted | failed:slow_convergence | - | - | 2.826 | 6.301 | 29.864 | 1.299 | 19.0 | slow_convergence | early_abort_slow_convergence: sim_time=5.49s exceeded cutoff=5.44s |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 2.707 | 5.369 | 7.353 | 1.500 | 18.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 3.602 | 9.154 | 12.099 | 1.500 | 17.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 55 | 4.95 | aborted | failed:track_limit_exceeded | - | - | 3.659 | 6.425 | 11.826 | 1.500 | 19.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 4.082 | 8.305 | 10.813 | 1.256 | 20.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 90 | 65 | 5.85 | aborted | failed:slow_convergence | - | - | 4.464 | 10.573 | 15.866 | 0.796 | 19.5 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 90 | 70 | 6.30 | aborted | failed:slow_convergence | - | - | 5.212 | 12.015 | 22.581 | 0.900 | 19.3 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 4.559 | 9.699 | 13.121 | 1.019 | 19.7 | slow_convergence | early_abort_slow_convergence: sim_time=4.41s exceeded cutoff=4.35s |
| 100 | 5 | 0.50 | aborted | failed:slow_convergence | - | - | 0.546 | 1.008 | 2.282 | 1.493 | 14.9 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 100 | 10 | 1 | aborted | failed:slow_convergence | - | - | 0.884 | 1.903 | 3.357 | 0.887 | 13.4 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 100 | 15 | 1.50 | aborted | failed:slow_convergence | - | - | 1.290 | 3.030 | 7.531 | 0.816 | 18.6 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 1.338 | 2.635 | 6.194 | 0.930 | 18.1 | slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.92s |
| 100 | 25 | 2.50 | aborted | failed:slow_convergence | - | - | 1.531 | 2.709 | 2.966 | 1.258 | 17.9 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 100 | 30 | 3 | success | nonfinite_convergence | - | - | 4.038 | 9.491 | 125.591 | 1.178 | 17.6 | none | - |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 2.658 | 4.467 | 24.725 | 1.283 | 18.5 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 2.407 | 4.801 | 8.634 | 1.500 | 17.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 45 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 3.141 | 7.114 | 15.454 | 1.500 | 14.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 50 | 5 | aborted | failed:track_limit_exceeded | - | - | 3.048 | 6.991 | 11.877 | 1.500 | 17.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 55 | 5.50 | aborted | failed:slow_convergence | - | - | 4.054 | 8.950 | 13.065 | 1.168 | 18.7 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 100 | 60 | 6 | aborted | failed:slow_convergence | - | - | 3.912 | 9.391 | 17.004 | 1.215 | 18.2 | slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.92s |
| 100 | 65 | 6.50 | aborted | failed:slow_convergence | - | - | 4.253 | 10.346 | 11.205 | 0.949 | 18.2 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.35s |
| 100 | 70 | 7 | success | nonfinite_convergence | - | - | 4.942 | 13.703 | 34.383 | 1.500 | 18.5 | none | - |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 5.271 | 11.009 | 58.297 | 0.802 | 18.8 | slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.92s |
