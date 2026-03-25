# Control-Interval Sweep Summary for 7 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 27 / 15 / 15
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 30 ms / H=40
- Feasibility context: feasible
- Control interval: 30 ms, Horizon: 40 (1.20 s)
- Score: 0
- Convergence time: 2.340 s
- Avg / P95 / Max solve: 26.516 / 57.367 / 151.809 ms
- Cart max displacement: 1.245 m
- Max force: 80.0 N

## Why This Won

- Ranked from 15 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 30 ms / H=40 with max solve time 151.809 ms.
- Smallest cart displacement among converged rows: 40 ms / H=30 with cart max 1.187 m.
- Feasible coverage is 0.100 of the explored grid; relaxed-feasible coverage is 0.100.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 30 ms / H=40 | feasible | 0 | 2.340 | 26.516 | 57.367 | 151.809 | 1.245 | 80.0 |
| 2 | 40 ms / H=30 | feasible | 0.114 | 2.360 | 78.985 | 176.776 | 370.448 | 1.187 | 79.9 |
| 3 | 70 ms / H=20 | feasible | 0.143 | 2.380 | 95.843 | 304.303 | 423.429 | 1.324 | 80.0 |
| 4 | 40 ms / H=35 | feasible | 0.236 | 2.440 | 95.944 | 203.467 | 369.261 | 1.459 | 80.0 |
| 5 | 60 ms / H=25 | feasible | 0.321 | 2.520 | 81.811 | 206.480 | 344.436 | 1.485 | 60.1 |
| 6 | 20 ms / H=60 | feasible | 0.354 | 2.480 | 80.934 | 168.862 | 409.523 | 1.500 | 80.0 |
| 7 | 40 ms / H=40 | feasible | 0.375 | 2.480 | 186.279 | 362.432 | 598.425 | 1.352 | 80.0 |
| 8 | 20 ms / H=70 | feasible | 0.546 | 2.580 | 98.247 | 218.604 | 424.616 | 1.500 | 80.0 |

## Failure / Exclusion Breakdown

- `failed_run`: 123
- `nonfinite_convergence`: 12
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 15

## Best By Specialty

- Fastest convergence: 30 ms / H=40 (2.340 s)
- Lowest P95 solve time: 30 ms / H=40 (57.367 ms)
- Smallest cart displacement: 40 ms / H=30 (1.187 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=45 | nonfinite_convergence | - | - | 44.757 | 0.025 |
| 20 | 20 ms / H=60 | feasible | 0.354 | 2.480 | 168.862 | 1.500 |
| 30 | 30 ms / H=40 | feasible | 0 | 2.340 | 57.367 | 1.245 |
| 40 | 40 ms / H=30 | feasible | 0.114 | 2.360 | 176.776 | 1.187 |
| 50 | 50 ms / H=40 | feasible | 0.764 | 3.100 | 999.606 | 1.500 |
| 60 | 60 ms / H=25 | feasible | 0.321 | 2.520 | 206.480 | 1.485 |
| 70 | 70 ms / H=20 | feasible | 0.143 | 2.380 | 304.303 | 1.324 |
| 80 | 80 ms / H=30 | nonfinite_convergence | - | - | 73.919 | 0.025 |
| 100 | 100 ms / H=15 | nonfinite_convergence | - | - | 68.006 | 0.025 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=10 | nonfinite_convergence | - | - | 103.744 | 1.500 |
| 15 | 100 ms / H=15 | nonfinite_convergence | - | - | 68.006 | 0.025 |
| 20 | 70 ms / H=20 | feasible | 0.143 | 2.380 | 304.303 | 1.324 |
| 25 | 60 ms / H=25 | feasible | 0.321 | 2.520 | 206.480 | 1.485 |
| 30 | 40 ms / H=30 | feasible | 0.114 | 2.360 | 176.776 | 1.187 |
| 35 | 40 ms / H=35 | feasible | 0.236 | 2.440 | 203.467 | 1.459 |
| 40 | 30 ms / H=40 | feasible | 0 | 2.340 | 57.367 | 1.245 |
| 45 | 10 ms / H=45 | nonfinite_convergence | - | - | 44.757 | 0.025 |
| 50 | 30 ms / H=50 | feasible | 0.557 | 2.610 | 247.987 | 1.487 |
| 55 | 40 ms / H=55 | feasible | 1 | 3.440 | 2044.446 | 1.500 |
| 60 | 20 ms / H=60 | feasible | 0.354 | 2.480 | 168.862 | 1.500 |
| 65 | 80 ms / H=65 | nonfinite_convergence | - | - | 163.990 | 0.025 |
| 70 | 20 ms / H=70 | feasible | 0.546 | 2.580 | 218.604 | 1.500 |
| 75 | 20 ms / H=75 | feasible | 0.568 | 2.580 | 379.010 | 1.500 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:slow_convergence | - | - | 25.536 | 37.121 | 77.178 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.37s exceeded cutoff=3.36s |
| 10 | 10 | 0.10 | success | nonfinite_convergence | - | - | 51.092 | 103.744 | 180.166 | 1.500 | 80 | none | - |
| 10 | 15 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 65.042 | 149.852 | 229.885 | 1.506 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.506m exceeded limit=1.500m |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 141.344 | 219.030 | 361.334 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 162.529 | 269.368 | 439.972 | 1.561 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.561m exceeded limit=1.500m |
| 10 | 30 | 0.30 | aborted | failed:slow_convergence | - | - | 253.119 | 425.114 | 539.474 | 1.376 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.37s exceeded cutoff=3.36s |
| 10 | 35 | 0.35 | aborted | failed:slow_convergence | - | - | 22.108 | 31.893 | 84.617 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.37s exceeded cutoff=3.36s |
| 10 | 40 | 0.40 | aborted | failed:slow_convergence | - | - | 25.373 | 36.238 | 75.955 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.59s exceeded cutoff=3.58s |
| 10 | 45 | 0.45 | success | nonfinite_convergence | - | - | 30.566 | 44.757 | 139.783 | 0.025 | 0 | none | - |
| 10 | 50 | 0.50 | aborted | failed:slow_convergence | - | - | 410.467 | 686.239 | 857.654 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.59s exceeded cutoff=3.58s |
| 10 | 55 | 0.55 | aborted | failed:slow_convergence | - | - | 459.291 | 813.156 | 966.975 | 1.462 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.49s exceeded cutoff=3.48s |
| 10 | 60 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 631.127 | 887.328 | 1045.966 | 1.510 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.510m exceeded limit=1.500m |
| 10 | 65 | 0.65 | aborted | failed:slow_convergence | - | - | 539.728 | 910.805 | 1127.589 | 1.489 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.37s exceeded cutoff=3.36s |
| 10 | 70 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 508.981 | 970.302 | 1194.136 | 1.542 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.542m exceeded limit=1.500m |
| 10 | 75 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 630.505 | 1011.107 | 1455.491 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 29.847 | 47.164 | 83.423 | 1.013 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.62s exceeded cutoff=3.61s |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 67.406 | 105.698 | 117.015 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 15 | 0.30 | aborted | failed:slow_convergence | - | - | 7.020 | 9.763 | 33.494 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.38s exceeded cutoff=3.36s |
| 20 | 20 | 0.40 | aborted | failed:slow_convergence | - | - | 11.171 | 14.985 | 47.731 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.38s exceeded cutoff=3.36s |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 17.854 | 27.405 | 71.331 | 1.518 | 4.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.518m exceeded limit=1.500m |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 184.216 | 319.509 | 356.374 | 1.602 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.602m exceeded limit=1.500m |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 200.588 | 484.488 | 541.792 | 1.772 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.772m exceeded limit=1.500m |
| 20 | 40 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 355.483 | 579.786 | 664.803 | 1.528 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.528m exceeded limit=1.500m |
| 20 | 45 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 364.303 | 741.469 | 952.319 | 1.529 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.529m exceeded limit=1.500m |
| 20 | 50 | 1 | aborted | failed:track_limit_exceeded | - | - | 265.762 | 651.916 | 744.327 | 1.522 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.522m exceeded limit=1.500m |
| 20 | 55 | 1.10 | aborted | failed:track_limit_exceeded | - | - | 433.869 | 823.137 | 1032.712 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 60 | 1.20 | success | feasible | 0.354 | 2.480 | 80.934 | 168.862 | 409.523 | 1.500 | 80.0 | none | - |
| 20 | 65 | 1.30 | aborted | failed:track_limit_exceeded | - | - | 207.579 | 435.617 | 2835.549 | 1.614 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.614m exceeded limit=1.500m |
| 20 | 70 | 1.40 | success | feasible | 0.546 | 2.580 | 98.247 | 218.604 | 424.616 | 1.500 | 80.0 | none | - |
| 20 | 75 | 1.50 | success | feasible | 0.568 | 2.580 | 139.427 | 379.010 | 497.594 | 1.500 | 80.0 | none | - |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 19.752 | 32.701 | 41.227 | 1.528 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.528m exceeded limit=1.500m |
| 30 | 10 | 0.30 | aborted | failed:slow_convergence | - | - | 5.984 | 12.323 | 20.841 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.63s exceeded cutoff=3.61s |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 76.266 | 148.056 | 201.800 | 1.522 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.522m exceeded limit=1.500m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 94.037 | 273.686 | 336.682 | 1.621 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.621m exceeded limit=1.500m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 223.872 | 381.246 | 619.159 | 1.534 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.534m exceeded limit=1.500m |
| 30 | 30 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 217.951 | 499.104 | 562.489 | 1.722 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.722m exceeded limit=1.500m |
| 30 | 35 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 237.392 | 483.393 | 564.568 | 1.608 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.608m exceeded limit=1.500m |
| 30 | 40 | 1.20 | success | feasible | 0 | 2.340 | 26.516 | 57.367 | 151.809 | 1.245 | 80.0 | none | - |
| 30 | 45 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 154.455 | 477.215 | 508.673 | 1.525 | 79.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.525m exceeded limit=1.500m |
| 30 | 50 | 1.50 | success | feasible | 0.557 | 2.610 | 90.807 | 247.987 | 339.863 | 1.487 | 80.0 | none | - |
| 30 | 55 | 1.65 | aborted | failed:track_limit_exceeded | - | - | 300.058 | 434.360 | 589.823 | 1.500 | 26.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 30 | 60 | 1.80 | success | feasible | 0.736 | 2.790 | 321.975 | 835.288 | 1190.492 | 1.500 | 79.9 | none | - |
| 30 | 65 | 1.95 | aborted | failed:track_limit_exceeded | - | - | 82.929 | 304.292 | 498.750 | 1.568 | 29.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.568m exceeded limit=1.500m |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 585.412 | 1092.749 | 1199.038 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.39s exceeded cutoff=3.36s |
| 30 | 75 | 2.25 | success | feasible | 0.929 | 3.420 | 459.801 | 1525.298 | 3506.031 | 1.500 | 74.6 | none | - |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 47.751 | 65.081 | 99.952 | 1.486 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.36s |
| 40 | 10 | 0.40 | aborted | failed:slow_convergence | - | - | 11.606 | 16.946 | 44.471 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.58s |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 235.299 | 430.136 | 431.767 | 1.554 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.554m exceeded limit=1.500m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 218.522 | 570.664 | 620.900 | 1.708 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.708m exceeded limit=1.500m |
| 40 | 25 | 1 | aborted | failed:track_limit_exceeded | - | - | 323.480 | 588.855 | 595.954 | 1.699 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.699m exceeded limit=1.500m |
| 40 | 30 | 1.20 | success | feasible | 0.114 | 2.360 | 78.985 | 176.776 | 370.448 | 1.187 | 79.9 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.236 | 2.440 | 95.944 | 203.467 | 369.261 | 1.459 | 80.0 | none | - |
| 40 | 40 | 1.60 | success | feasible | 0.375 | 2.480 | 186.279 | 362.432 | 598.425 | 1.352 | 80.0 | none | - |
| 40 | 45 | 1.80 | aborted | failed:slow_convergence | - | - | 779.298 | 1567.957 | 2584.475 | 1.071 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.36s |
| 40 | 50 | 2 | success | feasible | 0.857 | 3.160 | 457.109 | 1320.449 | 1653.208 | 1.500 | 69.5 | none | - |
| 40 | 55 | 2.20 | success | feasible | 1 | 3.440 | 610.907 | 2044.446 | 3210.961 | 1.500 | 72.6 | none | - |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 2319.089 | 4170.031 | 4438.344 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.58s |
| 40 | 65 | 2.60 | aborted | failed:track_limit_exceeded | - | - | 1125.876 | 4677.480 | 4999.003 | 1.572 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.572m exceeded limit=1.500m |
| 40 | 70 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 990.488 | 1670.016 | 3740.534 | 1.500 | 43.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 40 | 75 | 3 | aborted | failed:deadline_exceeded | - | - | 1419.254 | 4815.576 | 5708.505 | 1.500 | 20.2 | deadline_exceeded | early_abort_max_solve_time: solve_time=5.71s exceeded cutoff=5.00s |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 55.187 | 106.327 | 131.449 | 1.655 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.655m exceeded limit=1.500m |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 86.321 | 153.474 | 173.676 | 1.880 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.880m exceeded limit=1.500m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 144.752 | 327.142 | 344.338 | 1.666 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.666m exceeded limit=1.500m |
| 50 | 20 | 1 | aborted | failed:track_limit_exceeded | - | - | 53.000 | 138.700 | 152.756 | 1.628 | 69.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.628m exceeded limit=1.500m |
| 50 | 25 | 1.25 | aborted | failed:slow_convergence | - | - | 35.440 | 54.372 | 228.190 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.65s exceeded cutoff=3.61s |
| 50 | 30 | 1.50 | success | nonfinite_convergence | - | - | 38.954 | 56.434 | 131.609 | 0.025 | 0 | none | - |
| 50 | 35 | 1.75 | aborted | failed:slow_convergence | - | - | 42.290 | 53.097 | 117.601 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.58s |
| 50 | 40 | 2 | success | feasible | 0.764 | 3.100 | 361.836 | 999.606 | 1398.207 | 1.500 | 61.6 | none | - |
| 50 | 45 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 704.732 | 2220.322 | 2923.184 | 1.583 | 51.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.583m exceeded limit=1.500m |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 61.125 | 66.365 | 299.944 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.36s |
| 50 | 55 | 2.75 | aborted | failed:track_limit_exceeded | - | - | 756.702 | 3717.229 | 4178.302 | 1.657 | 44.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.657m exceeded limit=1.500m |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 81.336 | 97.378 | 834.079 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.58s |
| 50 | 65 | 3.25 | aborted | failed:deadline_exceeded | - | - | 1467.906 | 4519.278 | 5454.089 | 0.826 | 33.0 | deadline_exceeded | early_abort_max_solve_time: solve_time=5.45s exceeded cutoff=5.00s |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 100.501 | 170.145 | 215.262 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.36s |
| 50 | 75 | 3.75 | aborted | failed:track_limit_exceeded | - | - | 1089.611 | 2032.236 | 2748.659 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 55.257 | 98.284 | 115.130 | 1.506 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.506m exceeded limit=1.500m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 75.628 | 212.729 | 238.836 | 1.749 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.749m exceeded limit=1.500m |
| 60 | 15 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 161.714 | 288.804 | 289.700 | 1.826 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.826m exceeded limit=1.500m |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 306.055 | 572.299 | 578.908 | 1.876 | 79.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.876m exceeded limit=1.500m |
| 60 | 25 | 1.50 | success | feasible | 0.321 | 2.520 | 81.811 | 206.480 | 344.436 | 1.485 | 60.1 | none | - |
| 60 | 30 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 187.645 | 398.169 | 535.378 | 1.809 | 59.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.809m exceeded limit=1.500m |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 45.678 | 72.637 | 266.918 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.58s |
| 60 | 40 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 365.282 | 1154.736 | 2629.929 | 1.519 | 50.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.519m exceeded limit=1.500m |
| 60 | 45 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 172.980 | 383.564 | 420.288 | 1.562 | 65.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.562m exceeded limit=1.500m |
| 60 | 50 | 3 | aborted | failed:track_limit_exceeded | - | - | 718.851 | 2000.225 | 3394.358 | 1.549 | 28.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.549m exceeded limit=1.500m |
| 60 | 55 | 3.30 | aborted | failed:track_limit_exceeded | - | - | 427.675 | 872.967 | 1320.890 | 1.512 | 23.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.512m exceeded limit=1.500m |
| 60 | 60 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 361.963 | 861.671 | 1029.294 | 1.656 | 51.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.656m exceeded limit=1.500m |
| 60 | 65 | 3.90 | aborted | failed:track_limit_exceeded | - | - | 1069.578 | 2729.200 | 4427.999 | 1.501 | 61.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.501m exceeded limit=1.500m |
| 60 | 70 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 595.885 | 1479.578 | 1958.349 | 1.609 | 54.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.609m exceeded limit=1.500m |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 741.130 | 1565.351 | 4110.367 | 0.736 | 25.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.36s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 76.503 | 119.671 | 131.523 | 1.500 | 28.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 193.532 | 354.858 | 377.043 | 1.693 | 59.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.693m exceeded limit=1.500m |
| 70 | 15 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 353.323 | 580.558 | 632.122 | 1.585 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.585m exceeded limit=1.500m |
| 70 | 20 | 1.40 | success | feasible | 0.143 | 2.380 | 95.843 | 304.303 | 423.429 | 1.324 | 80.0 | none | - |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 155.804 | 463.953 | 505.457 | 1.589 | 17.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.589m exceeded limit=1.500m |
| 70 | 30 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 247.575 | 676.620 | 709.629 | 1.629 | 33.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.629m exceeded limit=1.500m |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 406.465 | 1266.345 | 2368.115 | 1.607 | 50.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.607m exceeded limit=1.500m |
| 70 | 40 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 1220.226 | 3393.967 | 4012.927 | 1.507 | 23.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.507m exceeded limit=1.500m |
| 70 | 45 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 1138.504 | 3668.376 | 3920.270 | 1.597 | 22.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.597m exceeded limit=1.500m |
| 70 | 50 | 3.50 | aborted | failed:deadline_exceeded | - | - | 1198.495 | 3250.101 | 5184.546 | 1.500 | 36.0 | deadline_exceeded | early_abort_max_solve_time: solve_time=5.18s exceeded cutoff=5.00s |
| 70 | 55 | 3.85 | aborted | failed:track_limit_exceeded | - | - | 371.010 | 806.439 | 830.706 | 1.725 | 53.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.725m exceeded limit=1.500m |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 1043.874 | 1698.155 | 2358.870 | 1.509 | 43.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.509m exceeded limit=1.500m |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 1021.207 | 2424.560 | 4600.105 | 1.333 | 36.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.64s exceeded cutoff=3.58s |
| 70 | 70 | 4.90 | aborted | failed:deadline_exceeded | - | - | 1565.222 | 2854.056 | 5153.463 | 1.500 | 45.9 | deadline_exceeded | early_abort_max_solve_time: solve_time=5.15s exceeded cutoff=5.00s |
| 70 | 75 | 5.25 | aborted | failed:deadline_exceeded | - | - | 1792.256 | 3684.662 | 5481.144 | 1.331 | 44.6 | deadline_exceeded | early_abort_max_solve_time: solve_time=5.48s exceeded cutoff=5.00s |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 82.451 | 123.730 | 210.696 | 2.193 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.193m exceeded limit=1.500m |
| 80 | 10 | 0.80 | aborted | failed:slow_convergence | - | - | 19.349 | 26.414 | 62.108 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.68s exceeded cutoff=3.61s |
| 80 | 15 | 1.20 | aborted | failed:slow_convergence | - | - | 25.805 | 30.444 | 95.446 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.68s exceeded cutoff=3.61s |
| 80 | 20 | 1.60 | aborted | failed:slow_convergence | - | - | 39.851 | 52.491 | 149.936 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.36s |
| 80 | 25 | 2 | success | nonfinite_convergence | - | - | 52.614 | 90.102 | 155.659 | 0.025 | 0 | none | - |
| 80 | 30 | 2.40 | success | nonfinite_convergence | - | - | 56.027 | 73.919 | 205.354 | 0.025 | 0 | none | - |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 83.209 | 121.484 | 551.531 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.68s exceeded cutoff=3.61s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 80.457 | 109.000 | 206.995 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.52s exceeded cutoff=3.48s |
| 80 | 45 | 3.60 | success | nonfinite_convergence | - | - | 85.029 | 121.286 | 442.877 | 0.025 | 0 | none | - |
| 80 | 50 | 4 | aborted | failed:slow_convergence | - | - | 91.229 | 117.196 | 271.834 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.36s |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 95.503 | 117.137 | 287.205 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.58s |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 120.353 | 159.317 | 361.498 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.52s exceeded cutoff=3.48s |
| 80 | 65 | 5.20 | success | nonfinite_convergence | - | - | 120.535 | 163.990 | 382.125 | 0.025 | 0 | none | - |
| 80 | 70 | 5.60 | aborted | failed:slow_convergence | - | - | 132.582 | 190.632 | 484.081 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=6.40s exceeded cutoff=3.61s |
| 80 | 75 | 6 | success | nonfinite_convergence | - | - | 143.049 | 177.657 | 493.581 | 0.025 | 0 | none | - |
| 90 | 5 | 0.45 | aborted | failed:slow_convergence | - | - | 108.607 | 153.426 | 187.345 | 1.443 | 67.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.36s |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 268.240 | 529.489 | 600.169 | 2.205 | 79.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.205m exceeded limit=1.500m |
| 90 | 15 | 1.35 | aborted | failed:slow_convergence | - | - | 37.985 | 49.337 | 126.737 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.58s |
| 90 | 20 | 1.80 | aborted | failed:slow_convergence | - | - | 55.649 | 81.136 | 159.008 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.36s |
| 90 | 25 | 2.25 | aborted | failed:slow_convergence | - | - | 72.460 | 110.685 | 228.132 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.69s exceeded cutoff=3.61s |
| 90 | 30 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 689.680 | 1045.387 | 1093.170 | 1.541 | 43.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.541m exceeded limit=1.500m |
| 90 | 35 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 850.672 | 2599.671 | 2683.051 | 1.930 | 48.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.930m exceeded limit=1.500m |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 889.148 | 1759.324 | 1907.213 | 1.557 | 29.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.557m exceeded limit=1.500m |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 799.804 | 1919.931 | 2459.898 | 1.806 | 32.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.806m exceeded limit=1.500m |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 1022.606 | 2090.337 | 2629.793 | 1.619 | 34.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.619m exceeded limit=1.500m |
| 90 | 55 | 4.95 | aborted | failed:track_limit_exceeded | - | - | 917.065 | 2022.628 | 2607.472 | 2.136 | 39.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.136m exceeded limit=1.500m |
| 90 | 60 | 5.40 | aborted | failed:track_limit_exceeded | - | - | 1917.608 | 3334.752 | 3904.153 | 1.539 | 38.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.539m exceeded limit=1.500m |
| 90 | 65 | 5.85 | aborted | failed:deadline_exceeded | - | - | 1606.643 | 5328.287 | 6308.869 | 1.484 | 14.9 | deadline_exceeded | early_abort_max_solve_time: solve_time=6.31s exceeded cutoff=5.00s |
| 90 | 70 | 6.30 | aborted | failed:deadline_exceeded | - | - | 2140.463 | 4232.961 | 5126.912 | 0.378 | 13.8 | deadline_exceeded | early_abort_max_solve_time: solve_time=5.13s exceeded cutoff=5.00s |
| 90 | 75 | 6.75 | aborted | failed:track_limit_exceeded | - | - | 2047.282 | 3104.662 | 3131.694 | 1.502 | 27.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.502m exceeded limit=1.500m |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 74.541 | 122.552 | 192.606 | 2.127 | 51.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.127m exceeded limit=1.500m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 69.350 | 203.907 | 240.962 | 1.802 | 20.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.802m exceeded limit=1.500m |
| 100 | 15 | 1.50 | success | nonfinite_convergence | - | - | 40.379 | 68.006 | 114.840 | 0.025 | 0 | none | - |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 54.627 | 88.851 | 153.383 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.70s exceeded cutoff=3.61s |
| 100 | 25 | 2.50 | aborted | failed:slow_convergence | - | - | 66.466 | 89.493 | 220.549 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.70s exceeded cutoff=3.61s |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 75.779 | 108.864 | 227.637 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.58s |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 97.340 | 136.099 | 282.208 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.36s |
| 100 | 40 | 4 | aborted | failed:slow_convergence | - | - | 107.481 | 164.281 | 346.990 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.58s |
| 100 | 45 | 4.50 | success | nonfinite_convergence | - | - | 67.679 | 118.811 | 156.236 | 0.025 | 0 | none | - |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 121.443 | 144.072 | 439.906 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.58s |
| 100 | 55 | 5.50 | success | nonfinite_convergence | - | - | 70.117 | 113.532 | 175.258 | 0.025 | 0 | none | - |
| 100 | 60 | 6 | success | nonfinite_convergence | - | - | 69.350 | 120.406 | 153.719 | 0.025 | 0 | none | - |
| 100 | 65 | 6.50 | aborted | failed:slow_convergence | - | - | 156.014 | 183.295 | 703.719 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.36s |
| 100 | 70 | 7 | aborted | failed:slow_convergence | - | - | 197.305 | 318.180 | 619.655 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.50s exceeded cutoff=3.48s |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 222.163 | 301.795 | 639.443 | 0.025 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.70s exceeded cutoff=3.61s |
