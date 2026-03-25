# Control-Interval Sweep Summary for 2 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 51 / 51 / 49
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 60 ms / H=15
- Feasibility context: feasible
- Control interval: 60 ms, Horizon: 15 (0.90 s)
- Score: 0.064
- Convergence time: 1.440 s
- Avg / P95 / Max solve: 0.696 / 1.013 / 10.415 ms
- Cart max displacement: 0.609 m
- Max force: 29.2 N

## Why This Won

- Ranked from 49 scoreable candidates after `strict` filtering.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 100 ms / H=10 with max solve time 1.284 ms.
- Smallest cart displacement among converged rows: 30 ms / H=25 with cart max 0.394 m.
- Feasible coverage is 0.327 of the explored grid; relaxed-feasible coverage is 0.327.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 60 ms / H=15 | feasible | 0.064 | 1.440 | 0.696 | 1.013 | 10.415 | 0.609 | 29.2 |
| 2 | 30 ms / H=30 | feasible | 0.076 | 1.440 | 0.836 | 1.119 | 11.668 | 0.576 | 36.1 |
| 3 | 40 ms / H=25 | feasible | 0.089 | 1.440 | 1.125 | 1.575 | 22.147 | 0.708 | 30.4 |
| 4 | 20 ms / H=45 | feasible | 0.096 | 1.420 | 1.127 | 1.349 | 47.787 | 0.605 | 33.9 |
| 5 | 20 ms / H=40 | feasible | 0.106 | 1.380 | 1.077 | 1.512 | 23.110 | 0.485 | 68.3 |
| 6 | 50 ms / H=20 | feasible | 0.106 | 1.500 | 0.996 | 1.353 | 22.586 | 0.733 | 30.0 |
| 7 | 90 ms / H=10 | feasible | 0.108 | 1.530 | 0.759 | 1.192 | 1.549 | 0.676 | 30.8 |
| 8 | 100 ms / H=10 | feasible | 0.117 | 1.600 | 0.740 | 1.160 | 1.284 | 0.731 | 27.8 |

## Failure / Exclusion Breakdown

- `failed_run`: 99
- `nonfinite_convergence`: 0
- `incomplete_hold`: 2
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 49

## Best By Specialty

- Fastest convergence: 20 ms / H=40 (1.380 s)
- Lowest P95 solve time: 60 ms / H=15 (1.013 ms)
- Smallest cart displacement: 30 ms / H=25 (0.394 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=75 | feasible | 0.629 | 1.870 | 10.343 | 0.617 |
| 20 | 20 ms / H=45 | feasible | 0.096 | 1.420 | 1.349 | 0.605 |
| 30 | 30 ms / H=30 | feasible | 0.076 | 1.440 | 1.119 | 0.576 |
| 40 | 40 ms / H=25 | feasible | 0.089 | 1.440 | 1.575 | 0.708 |
| 50 | 50 ms / H=20 | feasible | 0.106 | 1.500 | 1.353 | 0.733 |
| 60 | 60 ms / H=15 | feasible | 0.064 | 1.440 | 1.013 | 0.609 |
| 70 | 70 ms / H=15 | feasible | 0.229 | 1.680 | 3.319 | 0.751 |
| 80 | 80 ms / H=10 | feasible | 0.228 | 1.760 | 3.015 | 0.683 |
| 90 | 90 ms / H=10 | feasible | 0.108 | 1.530 | 1.192 | 0.676 |
| 100 | 100 ms / H=10 | feasible | 0.117 | 1.600 | 1.160 | 0.731 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 90 ms / H=10 | feasible | 0.108 | 1.530 | 1.192 | 0.676 |
| 15 | 60 ms / H=15 | feasible | 0.064 | 1.440 | 1.013 | 0.609 |
| 20 | 50 ms / H=20 | feasible | 0.106 | 1.500 | 1.353 | 0.733 |
| 25 | 40 ms / H=25 | feasible | 0.089 | 1.440 | 1.575 | 0.708 |
| 30 | 30 ms / H=30 | feasible | 0.076 | 1.440 | 1.119 | 0.576 |
| 35 | 30 ms / H=35 | feasible | 0.175 | 1.620 | 1.268 | 0.801 |
| 40 | 20 ms / H=40 | feasible | 0.106 | 1.380 | 1.512 | 0.485 |
| 45 | 20 ms / H=45 | feasible | 0.096 | 1.420 | 1.349 | 0.605 |
| 50 | 20 ms / H=50 | feasible | 0.145 | 1.440 | 1.485 | 0.671 |
| 55 | 30 ms / H=55 | feasible | 0.691 | 1.980 | 9.477 | 0.547 |
| 60 | 20 ms / H=60 | feasible | 0.494 | 1.780 | 10.124 | 0.738 |
| 65 | 20 ms / H=65 | feasible | 0.635 | 1.900 | 8.439 | 0.659 |
| 70 | 10 ms / H=70 | feasible | 0.694 | 1.940 | 11.136 | 0.678 |
| 75 | 10 ms / H=75 | feasible | 0.629 | 1.870 | 10.343 | 0.617 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 0.592 | 1.204 | 14.096 | 1.522 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.522m exceeded limit=1.500m |
| 10 | 10 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 0.772 | 1.662 | 12.374 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 1.204 | 2.109 | 56.749 | 1.201 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.06s exceeded cutoff=2.05s |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 1.380 | 2.371 | 38.880 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 2.866 | 4.634 | 101.910 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 30 | 0.30 | aborted | failed:slow_convergence | - | - | 1.984 | 6.918 | 48.771 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.06s exceeded cutoff=2.05s |
| 10 | 35 | 0.35 | success | incomplete_hold | - | 1.050 | 2.543 | 7.325 | 67.311 | 1.500 | 80 | none | - |
| 10 | 40 | 0.40 | aborted | failed:slow_convergence | - | - | 1.942 | 6.349 | 39.567 | 1.043 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.06s exceeded cutoff=2.05s |
| 10 | 45 | 0.45 | aborted | failed:slow_convergence | - | - | 2.035 | 4.174 | 22.117 | 1.021 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.06s exceeded cutoff=2.05s |
| 10 | 50 | 0.50 | aborted | failed:slow_convergence | - | - | 2.116 | 4.976 | 23.932 | 0.877 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.06s exceeded cutoff=2.05s |
| 10 | 55 | 0.55 | success | feasible | 0.804 | 2.030 | 2.067 | 4.209 | 128.384 | 0.789 | 80 | none | - |
| 10 | 60 | 0.60 | success | feasible | 0.827 | 2.010 | 2.826 | 8.817 | 67.386 | 1.103 | 80 | none | - |
| 10 | 65 | 0.65 | success | feasible | 0.777 | 1.990 | 2.649 | 7.230 | 52.936 | 0.534 | 80 | none | - |
| 10 | 70 | 0.70 | success | feasible | 0.694 | 1.940 | 3.783 | 11.136 | 100.127 | 0.678 | 80 | none | - |
| 10 | 75 | 0.75 | success | feasible | 0.629 | 1.870 | 3.521 | 10.343 | 63.252 | 0.617 | 77.4 | none | - |
| 20 | 5 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 1.286 | 3.159 | 28.781 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 10 | 0.20 | aborted | failed:slow_convergence | - | - | 1.353 | 3.124 | 32.915 | 1.488 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.06s exceeded cutoff=2.05s |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.092 | 1.496 | 20.790 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 20 | 20 | 0.40 | aborted | failed:slow_convergence | - | - | 1.396 | 2.757 | 47.711 | 1.148 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.06s exceeded cutoff=2.05s |
| 20 | 25 | 0.50 | aborted | failed:slow_convergence | - | - | 1.482 | 5.095 | 22.201 | 0.778 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.06s exceeded cutoff=2.05s |
| 20 | 30 | 0.60 | success | feasible | 0.900 | 2.900 | 2.696 | 8.041 | 95.847 | 0.800 | 80 | none | - |
| 20 | 35 | 0.70 | success | feasible | 0.653 | 1.980 | 1.795 | 4.323 | 53.707 | 0.688 | 80.0 | none | - |
| 20 | 40 | 0.80 | success | feasible | 0.106 | 1.380 | 1.077 | 1.512 | 23.110 | 0.485 | 68.3 | none | - |
| 20 | 45 | 0.90 | success | feasible | 0.096 | 1.420 | 1.127 | 1.349 | 47.787 | 0.605 | 33.9 | none | - |
| 20 | 50 | 1 | success | feasible | 0.145 | 1.440 | 1.152 | 1.485 | 31.168 | 0.671 | 37.1 | none | - |
| 20 | 55 | 1.10 | aborted | failed:slow_convergence | - | - | 2.692 | 8.912 | 14.647 | 0.470 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.06s exceeded cutoff=2.05s |
| 20 | 60 | 1.20 | success | feasible | 0.494 | 1.780 | 2.959 | 10.124 | 78.275 | 0.738 | 31.6 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.635 | 1.900 | 3.072 | 8.439 | 58.316 | 0.659 | 30.6 | none | - |
| 20 | 70 | 1.40 | success | feasible | 0.786 | 2 | 3.166 | 9.660 | 53.888 | 0.647 | 30.7 | none | - |
| 20 | 75 | 1.50 | success | feasible | 0.722 | 1.980 | 3.407 | 8.933 | 71.738 | 0.533 | 33.4 | none | - |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 0.426 | 1.059 | 1.174 | 1.503 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.503m exceeded limit=1.500m |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 4.008 | 0.840 | 120.328 | 1.570 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.570m exceeded limit=1.500m |
| 30 | 15 | 0.45 | aborted | failed:slow_convergence | - | - | 0.830 | 1.646 | 6.773 | 1.031 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=2.05s |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 2.477 | 7.329 | 29.362 | 1.895 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.895m exceeded limit=1.500m |
| 30 | 25 | 0.75 | success | feasible | 0.358 | 1.800 | 1.463 | 2.913 | 44.398 | 0.394 | 56.9 | none | - |
| 30 | 30 | 0.90 | success | feasible | 0.076 | 1.440 | 0.836 | 1.119 | 11.668 | 0.576 | 36.1 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.175 | 1.620 | 0.881 | 1.268 | 16.248 | 0.801 | 34.7 | none | - |
| 30 | 40 | 1.20 | success | feasible | 0.394 | 1.710 | 2.257 | 7.444 | 62.281 | 0.691 | 32.0 | none | - |
| 30 | 45 | 1.35 | success | feasible | 0.458 | 1.830 | 2.166 | 6.068 | 63.760 | 0.585 | 31.0 | none | - |
| 30 | 50 | 1.50 | success | feasible | 0.490 | 1.860 | 2.426 | 5.550 | 63.977 | 0.477 | 32.3 | none | - |
| 30 | 55 | 1.65 | success | feasible | 0.691 | 1.980 | 2.713 | 9.477 | 27.869 | 0.547 | 32.4 | none | - |
| 30 | 60 | 1.80 | success | feasible | 0.781 | 2.040 | 2.695 | 7.348 | 31.602 | 0.664 | 27.1 | none | - |
| 30 | 65 | 1.95 | success | feasible | 0.837 | 2.160 | 3.040 | 9.439 | 34.966 | 0.656 | 27.0 | none | - |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 4.043 | 10.385 | 70.765 | 0.589 | 27.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=2.05s |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 3.385 | 9.981 | 14.762 | 0.462 | 27.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=2.05s |
| 40 | 5 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 0.513 | 0.764 | 1.173 | 1.505 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.505m exceeded limit=1.500m |
| 40 | 10 | 0.40 | success | incomplete_hold | - | 1.360 | 1.241 | 3.776 | 50.391 | 1.262 | 80.0 | none | - |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 1.936 | 5.250 | 9.103 | 1.533 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.533m exceeded limit=1.500m |
| 40 | 20 | 0.80 | success | feasible | 0.297 | 1.760 | 1.524 | 2.996 | 39.307 | 0.448 | 34.2 | none | - |
| 40 | 25 | 1 | success | feasible | 0.089 | 1.440 | 1.125 | 1.575 | 22.147 | 0.708 | 30.4 | none | - |
| 40 | 30 | 1.20 | success | feasible | 0.550 | 1.880 | 2.465 | 9.602 | 58.505 | 0.746 | 30.6 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.443 | 1.840 | 2.434 | 4.833 | 133.291 | 0.480 | 30.2 | none | - |
| 40 | 40 | 1.60 | success | feasible | 0.693 | 2 | 2.625 | 7.817 | 29.269 | 0.524 | 32.0 | none | - |
| 40 | 45 | 1.80 | aborted | failed:slow_convergence | - | - | 2.934 | 5.448 | 26.055 | 0.731 | 26.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.08s exceeded cutoff=2.05s |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 3.608 | 15.378 | 19.017 | 0.709 | 26.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.08s exceeded cutoff=2.05s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 2.530 | 4.899 | 14.068 | 0.544 | 27.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.08s exceeded cutoff=2.05s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 3.474 | 8.581 | 22.506 | 0.412 | 25.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.08s exceeded cutoff=2.05s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 3.429 | 6.988 | 11.969 | 0.638 | 25.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.08s exceeded cutoff=2.05s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 5.051 | 17.663 | 21.624 | 0.706 | 17.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.08s exceeded cutoff=2.05s |
| 40 | 75 | 3 | success | feasible | 0.908 | 4.320 | 4.718 | 15.528 | 107.744 | 0.749 | 25.7 | none | - |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 1.323 | 5.493 | 7.130 | 1.508 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.508m exceeded limit=1.500m |
| 50 | 10 | 0.50 | aborted | failed:slow_convergence | - | - | 2.523 | 7.919 | 56.691 | 0.869 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.05s exceeded cutoff=2.05s |
| 50 | 15 | 0.75 | success | feasible | 0.318 | 1.800 | 1.227 | 2.252 | 33.754 | 0.450 | 52.9 | none | - |
| 50 | 20 | 1 | success | feasible | 0.106 | 1.500 | 0.996 | 1.353 | 22.586 | 0.733 | 30.0 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.418 | 1.800 | 2.663 | 8.440 | 69.161 | 0.640 | 29.5 | none | - |
| 50 | 30 | 1.50 | success | feasible | 0.565 | 1.950 | 2.403 | 7.171 | 65.686 | 0.456 | 29.8 | none | - |
| 50 | 35 | 1.75 | success | feasible | 0.833 | 2.300 | 3.637 | 12.095 | 77.270 | 0.750 | 25.9 | none | - |
| 50 | 40 | 2 | aborted | failed:slow_convergence | - | - | 1.876 | 2.920 | 7.853 | 0.768 | 26.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.05s exceeded cutoff=2.05s |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 3.086 | 13.195 | 16.252 | 0.499 | 25.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.05s exceeded cutoff=2.05s |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 5.515 | 20.233 | 57.547 | 0.556 | 24.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.05s exceeded cutoff=2.05s |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 4.688 | 5.090 | 71.451 | 0.730 | 17.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.05s exceeded cutoff=2.05s |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 4.357 | 9.308 | 52.903 | 0.791 | 18.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.05s exceeded cutoff=2.05s |
| 50 | 65 | 3.25 | success | feasible | 0.873 | 5.200 | 4.339 | 10.542 | 127.861 | 1.447 | 27.4 | none | - |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 4.605 | 13.328 | 27.803 | 0.966 | 15.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.05s exceeded cutoff=2.05s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 4.149 | 9.884 | 13.606 | 1.040 | 16.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.05s exceeded cutoff=2.05s |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.528 | 1.361 | 1.796 | 1.501 | 69.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.501m exceeded limit=1.500m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 1.552 | 3.301 | 9.057 | 1.749 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.749m exceeded limit=1.500m |
| 60 | 15 | 0.90 | success | feasible | 0.064 | 1.440 | 0.696 | 1.013 | 10.415 | 0.609 | 29.2 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.258 | 1.680 | 1.669 | 5.131 | 29.626 | 0.662 | 29.1 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0.591 | 1.980 | 2.004 | 6.310 | 56.364 | 0.467 | 28.5 | none | - |
| 60 | 30 | 1.80 | aborted | failed:slow_convergence | - | - | 2.911 | 6.861 | 42.432 | 0.848 | 25.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 2.818 | 11.615 | 14.884 | 0.735 | 25.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 3.019 | 8.440 | 20.266 | 0.398 | 25.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 3.125 | 6.847 | 32.603 | 0.731 | 18.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 3.659 | 9.705 | 20.909 | 0.857 | 18.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 3.365 | 8.953 | 18.129 | 0.828 | 22.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 4.374 | 13.818 | 19.454 | 0.995 | 15.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 60 | 65 | 3.90 | aborted | failed:slow_convergence | - | - | 6.697 | 29.958 | 53.708 | 1.174 | 17.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 60 | 70 | 4.20 | aborted | failed:slow_convergence | - | - | 4.645 | 15.798 | 30.006 | 1.404 | 18.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 6.422 | 16.709 | 25.055 | 1.461 | 18.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 0.550 | 0.955 | 1.126 | 1.857 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.857m exceeded limit=1.500m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 1.461 | 2.580 | 11.862 | 1.739 | 57.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.739m exceeded limit=1.500m |
| 70 | 15 | 1.05 | success | feasible | 0.229 | 1.680 | 1.343 | 3.319 | 14.218 | 0.751 | 31.8 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.510 | 1.960 | 1.934 | 5.061 | 45.963 | 0.421 | 29.7 | none | - |
| 70 | 25 | 1.75 | success | feasible | 0.792 | 2.590 | 3.786 | 8.819 | 87.115 | 0.831 | 23.3 | none | - |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 3.599 | 6.919 | 48.154 | 0.766 | 24.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 70 | 35 | 2.45 | aborted | failed:slow_convergence | - | - | 2.999 | 6.153 | 18.768 | 0.461 | 26.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 4.735 | 16.974 | 39.175 | 0.789 | 18.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 3.906 | 7.473 | 32.116 | 1.173 | 20.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 4.027 | 8.248 | 15.962 | 0.945 | 14.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 7.018 | 25.653 | 71.251 | 1.141 | 27.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.36s exceeded cutoff=3.30s |
| 70 | 60 | 4.20 | aborted | failed:slow_convergence | - | - | 5.833 | 13.692 | 23.850 | 1.424 | 17.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 6.404 | 15.400 | 43.710 | 1.470 | 18.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 7.292 | 23.609 | 29.051 | 1.446 | 18.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 70 | 75 | 5.25 | aborted | failed:slow_convergence | - | - | 6.499 | 20.677 | 26.813 | 1.362 | 12.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 1.059 | 2.698 | 9.511 | 1.502 | 78.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.502m exceeded limit=1.500m |
| 80 | 10 | 0.80 | success | feasible | 0.228 | 1.760 | 1.594 | 3.015 | 48.396 | 0.683 | 29.0 | none | - |
| 80 | 15 | 1.20 | success | feasible | 0.349 | 1.840 | 1.261 | 3.426 | 11.998 | 0.691 | 29.4 | none | - |
| 80 | 20 | 1.60 | success | feasible | 0.702 | 2.080 | 2.331 | 7.661 | 52.371 | 0.659 | 27.4 | none | - |
| 80 | 25 | 2 | aborted | failed:slow_convergence | - | - | 1.896 | 4.514 | 7.261 | 0.918 | 26.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.08s exceeded cutoff=2.05s |
| 80 | 30 | 2.40 | aborted | failed:slow_convergence | - | - | 2.352 | 6.246 | 12.782 | 0.399 | 23.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.08s exceeded cutoff=2.05s |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 2.560 | 3.879 | 12.150 | 0.794 | 18.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.08s exceeded cutoff=2.05s |
| 80 | 40 | 3.20 | success | feasible | 0.837 | 5.280 | 4.344 | 9.618 | 112.245 | 1.328 | 26.8 | none | - |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 5.348 | 23.661 | 39.105 | 1.006 | 15.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.08s exceeded cutoff=2.05s |
| 80 | 50 | 4 | aborted | failed:slow_convergence | - | - | 3.346 | 4.304 | 18.269 | 1.350 | 17.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.08s exceeded cutoff=2.05s |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 6.952 | 21.939 | 52.197 | 1.485 | 17.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.08s exceeded cutoff=2.05s |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 5.625 | 14.144 | 24.622 | 1.471 | 18.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.08s exceeded cutoff=2.05s |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 5.224 | 9.414 | 25.465 | 1.439 | 10.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.08s exceeded cutoff=2.05s |
| 80 | 70 | 5.60 | aborted | failed:slow_convergence | - | - | 8.675 | 17.033 | 79.978 | 0.856 | 17.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.08s exceeded cutoff=2.05s |
| 80 | 75 | 6 | aborted | failed:slow_convergence | - | - | 6.835 | 13.054 | 23.438 | 1.249 | 14.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.08s exceeded cutoff=2.05s |
| 90 | 5 | 0.45 | aborted | failed:slow_convergence | - | - | 0.565 | 0.713 | 0.738 | 1.349 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=2.05s |
| 90 | 10 | 0.90 | success | feasible | 0.108 | 1.530 | 0.759 | 1.192 | 1.549 | 0.676 | 30.8 | none | - |
| 90 | 15 | 1.35 | success | feasible | 0.440 | 1.890 | 2.136 | 6.065 | 49.260 | 0.504 | 26.0 | none | - |
| 90 | 20 | 1.80 | aborted | failed:slow_convergence | - | - | 1.700 | 4.341 | 4.872 | 0.920 | 25.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=2.05s |
| 90 | 25 | 2.25 | aborted | failed:slow_convergence | - | - | 2.627 | 3.531 | 19.551 | 0.541 | 22.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=2.05s |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 3.051 | 7.552 | 11.580 | 0.847 | 18.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=2.05s |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 3.789 | 5.732 | 37.334 | 1.426 | 25.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.33s exceeded cutoff=3.30s |
| 90 | 40 | 3.60 | aborted | failed:slow_convergence | - | - | 5.443 | 20.130 | 39.064 | 1.086 | 14.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=2.05s |
| 90 | 45 | 4.05 | aborted | failed:slow_convergence | - | - | 4.375 | 14.951 | 17.074 | 1.440 | 17.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=2.05s |
| 90 | 50 | 4.50 | aborted | failed:slow_convergence | - | - | 5.118 | 15.288 | 17.501 | 1.496 | 18.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=2.05s |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 5.050 | 13.265 | 19.141 | 1.489 | 18.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=2.05s |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 7.856 | 21.128 | 66.231 | 1.500 | 15.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.33s exceeded cutoff=3.30s |
| 90 | 65 | 5.85 | aborted | failed:slow_convergence | - | - | 5.162 | 10.039 | 15.309 | 1.115 | 17.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=2.05s |
| 90 | 70 | 6.30 | aborted | failed:slow_convergence | - | - | 9.437 | 21.874 | 40.817 | 1.500 | 12.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=2.05s |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 8.874 | 23.965 | 53.504 | 1.500 | 11.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=2.05s |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 3.458 | 9.440 | 50.634 | 1.947 | 66.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.947m exceeded limit=1.500m |
| 100 | 10 | 1 | success | feasible | 0.117 | 1.600 | 0.740 | 1.160 | 1.284 | 0.731 | 27.8 | none | - |
| 100 | 15 | 1.50 | success | feasible | 0.654 | 2.100 | 2.206 | 4.329 | 55.011 | 0.529 | 27.2 | none | - |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 3.851 | 8.731 | 32.587 | 0.920 | 26.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 100 | 25 | 2.50 | aborted | failed:slow_convergence | - | - | 2.511 | 8.635 | 9.540 | 1.068 | 26.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 2.918 | 9.391 | 10.584 | 0.916 | 21.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 4.027 | 12.210 | 21.803 | 1.148 | 12.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 100 | 40 | 4 | aborted | failed:slow_convergence | - | - | 4.309 | 5.970 | 23.927 | 1.488 | 15.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 5.629 | 14.686 | 34.057 | 1.500 | 13.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 100 | 50 | 5 | aborted | failed:track_limit_exceeded | - | - | 5.547 | 14.429 | 16.424 | 1.500 | 10.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 55 | 5.50 | aborted | failed:slow_convergence | - | - | 4.527 | 9.095 | 16.258 | 0.969 | 11.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 100 | 60 | 6 | aborted | failed:slow_convergence | - | - | 7.027 | 18.265 | 46.259 | 1.037 | 18.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 100 | 65 | 6.50 | aborted | failed:slow_convergence | - | - | 5.626 | 10.079 | 15.891 | 1.500 | 12.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
| 100 | 70 | 7 | aborted | failed:track_limit_exceeded | - | - | 12.439 | 36.294 | 67.764 | 1.500 | 10.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 8.309 | 21.304 | 27.987 | 1.494 | 15.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.05s |
