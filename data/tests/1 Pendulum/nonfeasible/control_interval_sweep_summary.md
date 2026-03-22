# Control-Interval Sweep Summary for 1 Pendulum (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 36 / 27 / 27
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 70 ms / H=15
- Feasibility context: feasible
- Control interval: 70 ms, Horizon: 15 (1.05 s)
- Score: 0.054
- Convergence time: 3.990 s
- Avg / P95 / Max solve: 0.645 / 1.014 / 12.568 ms
- Cart max displacement: 0.721 m
- Max force: 51.7 N

## Why This Won

- Ranked from 27 scoreable candidates after `strict` filtering.
- It offers the best conservative tradeoff between convergence speed and P95 solve time.

## Landscape Insights

- Best latency headroom row: 40 ms / H=30 with max solve time 5.343 ms.
- Smallest cart displacement among converged rows: 50 ms / H=25 with cart max 0.572 m.
- Feasible coverage is 0.180 of the explored grid; relaxed-feasible coverage is 0.180.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms / H=15 | feasible | 0.054 | 3.990 | 0.645 | 1.014 | 12.568 | 0.721 | 51.7 |
| 2 | 50 ms / H=25 | feasible | 0.069 | 3.900 | 0.744 | 1.412 | 6.373 | 0.572 | 63.1 |
| 3 | 60 ms / H=15 | feasible | 0.073 | 3.960 | 0.631 | 1.350 | 7.551 | 0.800 | 55.4 |
| 4 | 70 ms / H=20 | feasible | 0.131 | 4.130 | 0.811 | 1.536 | 9.150 | 0.681 | 52.0 |
| 5 | 50 ms / H=20 | feasible | 0.138 | 4.050 | 0.691 | 1.354 | 6.568 | 0.800 | 62.7 |
| 6 | 60 ms / H=20 | feasible | 0.169 | 4.140 | 0.652 | 1.328 | 6.324 | 0.667 | 56.3 |
| 7 | 60 ms / H=25 | feasible | 0.200 | 4.200 | 0.711 | 0.919 | 8.998 | 0.771 | 56.5 |
| 8 | 30 ms / H=35 | feasible | 0.265 | 4.170 | 0.714 | 1.283 | 7.598 | 0.800 | 75.7 |

## Failure / Exclusion Breakdown

- `failed_run`: 114
- `nonfinite_convergence`: 9
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 27

## Best By Specialty

- Fastest convergence: 50 ms / H=25 (3.900 s)
- Lowest P95 solve time: 60 ms / H=25 (0.919 ms)
- Smallest cart displacement: 50 ms / H=25 (0.572 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=75 | feasible | 0.504 | 4.230 | 3.079 | 0.800 |
| 20 | 20 ms / H=50 | feasible | 0.415 | 4.240 | 2.035 | 0.800 |
| 30 | 30 ms / H=35 | feasible | 0.265 | 4.170 | 1.283 | 0.800 |
| 40 | 40 ms / H=30 | feasible | 0.363 | 4.320 | 1.486 | 0.753 |
| 50 | 50 ms / H=25 | feasible | 0.069 | 3.900 | 1.412 | 0.572 |
| 60 | 60 ms / H=15 | feasible | 0.073 | 3.960 | 1.350 | 0.800 |
| 70 | 70 ms / H=15 | feasible | 0.054 | 3.990 | 1.014 | 0.721 |
| 80 | 80 ms / H=10 | nonfinite_convergence | - | - | 1.215 | 0.410 |
| 100 | 100 ms / H=10 | nonfinite_convergence | - | - | 3.084 | 0.313 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 50 ms / H=5 | nonfinite_convergence | - | - | 1.779 | 0.662 |
| 10 | 80 ms / H=10 | nonfinite_convergence | - | - | 1.215 | 0.410 |
| 15 | 70 ms / H=15 | feasible | 0.054 | 3.990 | 1.014 | 0.721 |
| 20 | 70 ms / H=20 | feasible | 0.131 | 4.130 | 1.536 | 0.681 |
| 25 | 50 ms / H=25 | feasible | 0.069 | 3.900 | 1.412 | 0.572 |
| 30 | 40 ms / H=30 | feasible | 0.363 | 4.320 | 1.486 | 0.753 |
| 35 | 30 ms / H=35 | feasible | 0.265 | 4.170 | 1.283 | 0.800 |
| 40 | 50 ms / H=40 | feasible | 0.738 | 5.200 | 1.878 | 0.788 |
| 45 | 30 ms / H=45 | feasible | 0.462 | 4.410 | 1.851 | 0.644 |
| 50 | 20 ms / H=50 | feasible | 0.415 | 4.240 | 2.035 | 0.800 |
| 55 | 20 ms / H=55 | feasible | 0.525 | 4.320 | 2.771 | 0.800 |
| 60 | 20 ms / H=60 | feasible | 0.685 | 4.500 | 2.835 | 0.800 |
| 65 | 20 ms / H=65 | feasible | 0.665 | 4.600 | 2.319 | 0.749 |
| 70 | 20 ms / H=70 | feasible | 0.777 | 4.660 | 3.267 | 0.711 |
| 75 | 10 ms / H=75 | feasible | 0.504 | 4.230 | 3.079 | 0.800 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:early_abort_slow_convergence | - | - | 0.256 | 0.365 | 6.275 | 0.791 | 65.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.91s exceeded cutoff=4.90s |
| 10 | 10 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 0.335 | 0.496 | 9.681 | 0.784 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.91s exceeded cutoff=4.90s |
| 10 | 15 | 0.15 | success | nonfinite_convergence | - | - | 0.797 | 1.976 | 15.799 | 0.766 | 80.0 | none | - |
| 10 | 20 | 0.20 | aborted | failed:unexpected_error | - | - | 0.569 | 1.116 | 7.781 | 0.800 | 79.2 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 10 | 25 | 0.25 | aborted | failed:unexpected_error | - | - | 0.600 | 1.060 | 3.298 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 10 | 30 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 1.061 | 2.326 | 19.768 | 0.800 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.91s exceeded cutoff=4.90s |
| 10 | 35 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 0.815 | 1.512 | 6.267 | 0.786 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.91s exceeded cutoff=4.90s |
| 10 | 40 | 0.40 | aborted | failed:unexpected_error | - | - | 1.371 | 3.945 | 21.535 | 0.808 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.808m exceeded limit=0.800m |
| 10 | 45 | 0.45 | success | feasible | 0.596 | 4.450 | 0.642 | 1.161 | 30.657 | 0.762 | 80 | none | - |
| 10 | 50 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.873 | 1.478 | 10.219 | 0.788 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.91s exceeded cutoff=4.90s |
| 10 | 55 | 0.55 | success | feasible | 0.919 | 5.020 | 1.316 | 3.252 | 64.087 | 0.790 | 80 | none | - |
| 10 | 60 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 1.462 | 3.033 | 9.746 | 0.800 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.91s exceeded cutoff=4.90s |
| 10 | 65 | 0.65 | aborted | failed:unexpected_error | - | - | 1.361 | 2.415 | 3.522 | 0.800 | 64.6 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 10 | 70 | 0.70 | aborted | failed:unexpected_error | - | - | 3.314 | 9.281 | 18.297 | 0.801 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.801m exceeded limit=0.800m |
| 10 | 75 | 0.75 | success | feasible | 0.504 | 4.230 | 1.474 | 3.079 | 31.764 | 0.800 | 80 | none | - |
| 20 | 5 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 0.238 | 0.392 | 3.087 | 0.787 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 20 | 10 | 0.20 | aborted | failed:unexpected_error | - | - | 0.343 | 0.494 | 2.810 | 0.800 | 32.4 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 15 | 0.30 | aborted | failed:unexpected_error | - | - | 0.418 | 0.646 | 1.356 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 20 | 0.40 | aborted | failed:unexpected_error | - | - | 1.193 | 4.908 | 10.883 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 25 | 0.50 | aborted | failed:unexpected_error | - | - | 0.502 | 0.769 | 1.785 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 30 | 0.60 | aborted | failed:unexpected_error | - | - | 1.209 | 1.599 | 15.570 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 35 | 0.70 | aborted | failed:unexpected_error | - | - | 0.976 | 1.525 | 7.156 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 40 | 0.80 | aborted | failed:unexpected_error | - | - | 1.380 | 2.843 | 4.799 | 0.803 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.803m exceeded limit=0.800m |
| 20 | 45 | 0.90 | success | feasible | 0.600 | 4.460 | 1.017 | 2.310 | 25.384 | 0.800 | 80.0 | none | - |
| 20 | 50 | 1 | success | feasible | 0.415 | 4.240 | 0.978 | 2.035 | 12.323 | 0.800 | 80.0 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.525 | 4.320 | 1.215 | 2.771 | 16.552 | 0.800 | 80 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.685 | 4.500 | 1.253 | 2.835 | 11.944 | 0.800 | 80 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.665 | 4.600 | 1.224 | 2.319 | 26.923 | 0.749 | 80 | none | - |
| 20 | 70 | 1.40 | success | feasible | 0.777 | 4.660 | 1.424 | 3.267 | 18.386 | 0.711 | 80.0 | none | - |
| 20 | 75 | 1.50 | success | feasible | 0.815 | 4.740 | 1.484 | 3.482 | 19.078 | 0.799 | 80 | none | - |
| 30 | 5 | 0.15 | success | nonfinite_convergence | - | - | 0.794 | 2.341 | 16.377 | 0.788 | 72.4 | none | - |
| 30 | 10 | 0.30 | aborted | failed:unexpected_error | - | - | 1.144 | 4.080 | 15.689 | 0.800 | 78.4 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 15 | 0.45 | aborted | failed:unexpected_error | - | - | 0.433 | 0.725 | 0.966 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 20 | 0.60 | aborted | failed:unexpected_error | - | - | 0.572 | 1.038 | 5.209 | 0.800 | 72.8 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 25 | 0.75 | aborted | failed:unexpected_error | - | - | 0.512 | 0.730 | 0.864 | 0.800 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 30 | 0.90 | aborted | failed:unexpected_error | - | - | 0.660 | 1.039 | 2.016 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 35 | 1.05 | success | feasible | 0.265 | 4.170 | 0.714 | 1.283 | 7.598 | 0.800 | 75.7 | none | - |
| 30 | 40 | 1.20 | aborted | failed:unexpected_error | - | - | 0.980 | 1.647 | 7.915 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 45 | 1.35 | success | feasible | 0.462 | 4.410 | 0.851 | 1.851 | 6.204 | 0.644 | 76.0 | none | - |
| 30 | 50 | 1.50 | success | feasible | 0.635 | 4.650 | 1.060 | 2.094 | 32.132 | 0.781 | 80 | none | - |
| 30 | 55 | 1.65 | success | feasible | 0.796 | 4.770 | 1.391 | 3.560 | 30.160 | 0.800 | 76.9 | none | - |
| 30 | 60 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 1.561 | 3.681 | 19.168 | 0.800 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 30 | 65 | 1.95 | aborted | failed:early_abort_slow_convergence | - | - | 1.022 | 1.557 | 4.546 | 0.800 | 77.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 30 | 70 | 2.10 | success | feasible | 0.858 | 5.580 | 1.382 | 3.131 | 12.797 | 0.785 | 77.3 | none | - |
| 30 | 75 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 1.448 | 2.558 | 6.704 | 0.699 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 40 | 5 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 0.264 | 0.398 | 5.187 | 0.793 | 71.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.80s exceeded cutoff=5.77s |
| 40 | 10 | 0.40 | aborted | failed:unexpected_error | - | - | 0.321 | 0.403 | 0.466 | 0.800 | 36.2 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 40 | 15 | 0.60 | aborted | failed:unexpected_error | - | - | 0.525 | 0.722 | 1.230 | 0.800 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 40 | 20 | 0.80 | aborted | failed:unexpected_error | - | - | 0.615 | 1.032 | 1.163 | 0.800 | 67.8 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 40 | 25 | 1 | aborted | failed:unexpected_error | - | - | 1.075 | 3.571 | 4.298 | 0.800 | 70.2 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 40 | 30 | 1.20 | success | feasible | 0.363 | 4.320 | 0.797 | 1.486 | 5.343 | 0.753 | 68.4 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.477 | 4.440 | 1.030 | 2.318 | 30.030 | 0.670 | 72.1 | none | - |
| 40 | 40 | 1.60 | aborted | failed:unexpected_error | - | - | 1.829 | 5.755 | 13.382 | 0.800 | 11.3 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 40 | 45 | 1.80 | success | feasible | 0.708 | 5 | 1.201 | 2.252 | 11.907 | 0.800 | 68.3 | none | - |
| 40 | 50 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 1.427 | 2.864 | 8.408 | 0.798 | 70.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 40 | 55 | 2.20 | aborted | failed:early_abort_slow_convergence | - | - | 1.444 | 2.864 | 6.970 | 0.745 | 68.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 40 | 60 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 1.615 | 2.862 | 9.268 | 0.785 | 69.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 40 | 65 | 2.60 | success | feasible | 0.862 | 6.360 | 1.703 | 3.933 | 20.774 | 0.800 | 68.2 | none | - |
| 40 | 70 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 1.796 | 4.062 | 5.357 | 0.799 | 69.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 40 | 75 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 1.993 | 3.537 | 9.342 | 0.798 | 68.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 50 | 5 | 0.25 | success | nonfinite_convergence | - | - | 0.977 | 1.779 | 26.308 | 0.662 | 7.1 | none | - |
| 50 | 10 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.438 | 0.693 | 3.058 | 0.733 | 23.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 50 | 15 | 0.75 | aborted | failed:unexpected_error | - | - | 0.450 | 0.677 | 0.918 | 0.800 | 62.7 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 50 | 20 | 1 | success | feasible | 0.138 | 4.050 | 0.691 | 1.354 | 6.568 | 0.800 | 62.7 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.069 | 3.900 | 0.744 | 1.412 | 6.373 | 0.572 | 63.1 | none | - |
| 50 | 30 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.929 | 2.233 | 7.880 | 0.719 | 62.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 50 | 35 | 1.75 | aborted | failed:unexpected_error | - | - | 1.129 | 2.287 | 4.165 | 0.800 | 37.8 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 50 | 40 | 2 | success | feasible | 0.738 | 5.200 | 1.091 | 1.878 | 13.375 | 0.788 | 62.8 | none | - |
| 50 | 45 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 1.392 | 3.923 | 7.695 | 0.797 | 62.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 50 | 50 | 2.50 | aborted | failed:early_abort_slow_convergence | - | - | 1.313 | 2.159 | 5.476 | 0.800 | 62.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 50 | 55 | 2.75 | aborted | failed:early_abort_slow_convergence | - | - | 1.939 | 3.383 | 48.695 | 0.800 | 62.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 50 | 60 | 3 | aborted | failed:unexpected_error | - | - | 1.734 | 3.340 | 6.190 | 0.800 | 36.9 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 50 | 65 | 3.25 | aborted | failed:unexpected_error | - | - | 1.946 | 4.483 | 7.469 | 0.800 | 36.8 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 50 | 70 | 3.50 | aborted | failed:unexpected_error | - | - | 2.238 | 6.280 | 9.630 | 0.800 | 11.1 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 50 | 75 | 3.75 | aborted | failed:unexpected_error | - | - | 2.238 | 3.825 | 4.215 | 0.800 | 14.7 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 60 | 5 | 0.30 | aborted | failed:unexpected_error | - | - | 0.250 | 0.481 | 0.675 | 0.800 | 32.5 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 60 | 10 | 0.60 | aborted | failed:unexpected_error | - | - | 0.473 | 0.700 | 0.762 | 0.827 | 53.2 | unexpected_error | early_abort_cart_limit: cart_pos=0.827m exceeded limit=0.800m |
| 60 | 15 | 0.90 | success | feasible | 0.073 | 3.960 | 0.631 | 1.350 | 7.551 | 0.800 | 55.4 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.169 | 4.140 | 0.652 | 1.328 | 6.324 | 0.667 | 56.3 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0.200 | 4.200 | 0.711 | 0.919 | 8.998 | 0.771 | 56.5 | none | - |
| 60 | 30 | 1.80 | aborted | failed:unexpected_error | - | - | 1.065 | 1.813 | 9.641 | 0.800 | 23.4 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 60 | 35 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 0.967 | 1.639 | 4.144 | 0.800 | 55.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 60 | 40 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 1.195 | 2.038 | 8.068 | 0.800 | 56.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 60 | 45 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 1.381 | 3.136 | 5.881 | 0.800 | 56.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 60 | 50 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 1.502 | 3.605 | 5.854 | 0.796 | 56.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.82s exceeded cutoff=5.77s |
| 60 | 55 | 3.30 | aborted | failed:early_abort_slow_convergence | - | - | 1.682 | 3.571 | 7.466 | 0.793 | 56.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 60 | 60 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 1.468 | 1.868 | 6.146 | 0.795 | 56.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 60 | 65 | 3.90 | aborted | failed:unexpected_error | - | - | 2.955 | 6.684 | 13.889 | 0.800 | 5.7 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 60 | 70 | 4.20 | aborted | failed:unexpected_error | - | - | 2.026 | 3.309 | 9.218 | 0.800 | 23.5 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 60 | 75 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 2.068 | 3.807 | 6.692 | 0.797 | 37.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 70 | 5 | 0.35 | aborted | failed:unexpected_error | - | - | 0.539 | 1.668 | 2.293 | 0.800 | 33.3 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 70 | 10 | 0.70 | aborted | failed:unexpected_error | - | - | 0.497 | 0.870 | 1.088 | 0.800 | 48.9 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 70 | 15 | 1.05 | success | feasible | 0.054 | 3.990 | 0.645 | 1.014 | 12.568 | 0.721 | 51.7 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.131 | 4.130 | 0.811 | 1.536 | 9.150 | 0.681 | 52.0 | none | - |
| 70 | 25 | 1.75 | aborted | failed:unexpected_error | - | - | 1.120 | 3.335 | 3.949 | 0.800 | 23.0 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 30 | 2.10 | success | nonfinite_convergence | - | - | 1.255 | 2.975 | 7.754 | 0.800 | 52.2 | none | - |
| 70 | 35 | 2.45 | aborted | failed:unexpected_error | - | - | 1.602 | 2.805 | 10.003 | 0.800 | 9.1 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 40 | 2.80 | aborted | failed:unexpected_error | - | - | 1.490 | 2.448 | 4.396 | 0.800 | 21.6 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 45 | 3.15 | aborted | failed:unexpected_error | - | - | 1.672 | 2.498 | 6.478 | 0.800 | 22.9 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 50 | 3.50 | aborted | failed:unexpected_error | - | - | 1.602 | 2.572 | 3.845 | 0.800 | 22.6 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 55 | 3.85 | aborted | failed:unexpected_error | - | - | 2.167 | 5.075 | 5.283 | 0.800 | 5.1 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 70 | 60 | 4.20 | aborted | failed:unexpected_error | - | - | 2.535 | 7.337 | 10.595 | 0.800 | 21.1 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 65 | 4.55 | aborted | failed:unexpected_error | - | - | 2.184 | 3.365 | 7.172 | 0.800 | 22.0 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 70 | 4.90 | aborted | failed:early_abort_slow_convergence | - | - | 3.021 | 4.799 | 47.155 | 0.800 | 22.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.97s exceeded cutoff=4.90s |
| 70 | 75 | 5.25 | aborted | failed:unexpected_error | - | - | 3.038 | 5.471 | 16.120 | 0.800 | 23.0 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 80 | 5 | 0.40 | aborted | failed:unexpected_error | - | - | 0.324 | 0.540 | 0.647 | 0.800 | 21.2 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 80 | 10 | 0.80 | success | nonfinite_convergence | - | - | 0.584 | 1.215 | 4.360 | 0.410 | 11.7 | none | - |
| 80 | 15 | 1.20 | success | nonfinite_convergence | - | - | 0.791 | 2.011 | 5.216 | 0.431 | 20.6 | none | - |
| 80 | 20 | 1.60 | aborted | failed:early_abort_slow_convergence | - | - | 1.160 | 4.701 | 9.243 | 0.741 | 20.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.96s exceeded cutoff=4.90s |
| 80 | 25 | 2 | aborted | failed:unexpected_error | - | - | 0.810 | 0.988 | 1.000 | 0.800 | 6.3 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 30 | 2.40 | aborted | failed:unexpected_error | - | - | 1.187 | 1.613 | 2.277 | 0.800 | 17.9 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 35 | 2.80 | aborted | failed:unexpected_error | - | - | 1.096 | 1.496 | 1.668 | 0.800 | 20.3 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 40 | 3.20 | aborted | failed:early_abort_slow_convergence | - | - | 1.579 | 2.920 | 5.248 | 0.800 | 21.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.96s exceeded cutoff=4.90s |
| 80 | 45 | 3.60 | aborted | failed:unexpected_error | - | - | 1.932 | 3.334 | 8.313 | 0.800 | 21.5 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 50 | 4 | success | nonfinite_convergence | - | - | 1.876 | 4.261 | 6.223 | 0.800 | 20.9 | none | - |
| 80 | 55 | 4.40 | aborted | failed:unexpected_error | - | - | 2.174 | 4.586 | 9.547 | 0.800 | 21.3 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 60 | 4.80 | aborted | failed:unexpected_error | - | - | 2.168 | 3.647 | 4.106 | 0.800 | 21.4 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 65 | 5.20 | aborted | failed:early_abort_slow_convergence | - | - | 2.737 | 6.882 | 13.494 | 0.800 | 21.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.84s exceeded cutoff=5.77s |
| 80 | 70 | 5.60 | aborted | failed:unexpected_error | - | - | 2.442 | 4.528 | 5.953 | 0.800 | 21.5 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 80 | 75 | 6 | aborted | failed:unexpected_error | - | - | 2.662 | 3.769 | 4.463 | 0.800 | 19.5 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 5 | 0.45 | aborted | failed:unexpected_error | - | - | 0.383 | 0.546 | 0.641 | 0.800 | 18.8 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 90 | 10 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 0.821 | 1.604 | 6.295 | 0.370 | 11.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 90 | 15 | 1.35 | aborted | failed:early_abort_slow_convergence | - | - | 0.789 | 1.083 | 3.399 | 0.565 | 19.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 90 | 20 | 1.80 | aborted | failed:unexpected_error | - | - | 1.332 | 3.929 | 6.515 | 0.800 | 7.8 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 25 | 2.25 | aborted | failed:unexpected_error | - | - | 1.383 | 2.437 | 2.779 | 0.800 | 17.5 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 30 | 2.70 | aborted | failed:unexpected_error | - | - | 1.329 | 1.972 | 2.372 | 0.800 | 17.3 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 35 | 3.15 | aborted | failed:unexpected_error | - | - | 2.077 | 4.924 | 10.321 | 0.800 | 20.0 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 40 | 3.60 | aborted | failed:unexpected_error | - | - | 1.859 | 3.415 | 7.716 | 0.800 | 19.5 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 45 | 4.05 | aborted | failed:unexpected_error | - | - | 1.751 | 2.298 | 3.087 | 0.800 | 6.4 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 90 | 50 | 4.50 | aborted | failed:unexpected_error | - | - | 2.046 | 2.902 | 4.032 | 0.800 | 19.7 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 55 | 4.95 | aborted | failed:early_abort_slow_convergence | - | - | 2.899 | 7.360 | 10.465 | 0.800 | 20.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 90 | 60 | 5.40 | aborted | failed:unexpected_error | - | - | 2.544 | 4.125 | 6.998 | 0.800 | 20.1 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 90 | 65 | 5.85 | aborted | failed:unexpected_error | - | - | 2.711 | 3.933 | 3.961 | 0.800 | 18.7 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 70 | 6.30 | aborted | failed:unexpected_error | - | - | 2.803 | 4.054 | 4.632 | 0.800 | 7.6 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 75 | 6.75 | aborted | failed:unexpected_error | - | - | 3.670 | 7.416 | 9.805 | 0.800 | 16.8 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 5 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.545 | 1.406 | 7.356 | 0.800 | 22.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
| 100 | 10 | 1 | success | nonfinite_convergence | - | - | 0.767 | 3.084 | 5.498 | 0.313 | 13.4 | none | - |
| 100 | 15 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.747 | 1.033 | 3.341 | 0.650 | 18.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
| 100 | 20 | 2 | aborted | failed:unexpected_error | - | - | 0.823 | 1.063 | 1.148 | 0.800 | 11.1 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 25 | 2.50 | aborted | failed:unexpected_error | - | - | 0.996 | 1.534 | 1.852 | 0.800 | 15.9 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 30 | 3 | aborted | failed:unexpected_error | - | - | 1.188 | 1.339 | 1.860 | 0.800 | 18.1 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 35 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 1.915 | 4.551 | 7.849 | 0.800 | 18.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
| 100 | 40 | 4 | aborted | failed:unexpected_error | - | - | 2.002 | 4.437 | 7.178 | 0.800 | 18.0 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 45 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 2.661 | 7.924 | 12.170 | 0.800 | 18.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
| 100 | 50 | 5 | success | nonfinite_convergence | - | - | 3.440 | 10.404 | 24.157 | 0.800 | 18.7 | none | - |
| 100 | 55 | 5.50 | aborted | failed:unexpected_error | - | - | 2.317 | 4.254 | 5.388 | 0.800 | 18.8 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 100 | 60 | 6 | aborted | failed:unexpected_error | - | - | 2.223 | 2.506 | 2.530 | 0.800 | 17.4 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 65 | 6.50 | aborted | failed:unexpected_error | - | - | 2.475 | 3.403 | 3.461 | 0.800 | 6.9 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 70 | 7 | aborted | failed:unexpected_error | - | - | 3.791 | 7.156 | 19.368 | 0.800 | 18.6 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 100 | 75 | 7.50 | aborted | failed:early_abort_slow_convergence | - | - | 3.899 | 8.423 | 9.988 | 0.800 | 18.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
