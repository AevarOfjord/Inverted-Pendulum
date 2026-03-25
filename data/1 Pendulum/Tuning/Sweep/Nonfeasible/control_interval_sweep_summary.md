# Control-Interval Sweep Summary for 1 Pendulum (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 32 / 28 / 28
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 60 ms / H=15
- Feasibility context: feasible
- Control interval: 60 ms, Horizon: 15 (0.90 s)
- Score: 0.037
- Convergence time: 3.960 s
- Avg / P95 / Max solve: 0.317 / 0.446 / 5.976 ms
- Cart max displacement: 0.800 m
- Max force: 55.4 N

## Why This Won

- Ranked from 28 scoreable candidates after `strict` filtering.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 50 ms / H=25 with max solve time 2.428 ms.
- Smallest cart displacement among converged rows: 50 ms / H=25 with cart max 0.572 m.
- Feasible coverage is 0.187 of the explored grid; relaxed-feasible coverage is 0.187.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 60 ms / H=15 | feasible | 0.037 | 3.960 | 0.317 | 0.446 | 5.976 | 0.800 | 55.4 |
| 2 | 70 ms / H=15 | feasible | 0.052 | 3.990 | 0.393 | 0.482 | 11.648 | 0.721 | 51.7 |
| 3 | 50 ms / H=25 | feasible | 0.056 | 3.900 | 0.359 | 0.552 | 2.428 | 0.572 | 63.1 |
| 4 | 70 ms / H=20 | feasible | 0.126 | 4.130 | 0.394 | 0.565 | 3.755 | 0.681 | 52.0 |
| 5 | 50 ms / H=20 | feasible | 0.144 | 4.050 | 0.352 | 0.556 | 3.885 | 0.800 | 62.7 |
| 6 | 60 ms / H=20 | feasible | 0.163 | 4.140 | 0.383 | 0.556 | 6.311 | 0.667 | 56.3 |
| 7 | 60 ms / H=25 | feasible | 0.226 | 4.200 | 0.365 | 0.631 | 3.022 | 0.771 | 56.5 |
| 8 | 30 ms / H=35 | feasible | 0.233 | 4.170 | 0.391 | 0.497 | 13.566 | 0.800 | 75.7 |

## Failure / Exclusion Breakdown

- `failed_run`: 118
- `nonfinite_convergence`: 4
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 28

## Best By Specialty

- Fastest convergence: 50 ms / H=25 (3.900 s)
- Lowest P95 solve time: 60 ms / H=15 (0.446 ms)
- Smallest cart displacement: 50 ms / H=25 (0.572 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=75 | feasible | 0.319 | 4.230 | 1.125 | 0.800 |
| 20 | 20 ms / H=50 | feasible | 0.322 | 4.240 | 0.904 | 0.800 |
| 30 | 30 ms / H=35 | feasible | 0.233 | 4.170 | 0.497 | 0.800 |
| 40 | 40 ms / H=30 | feasible | 0.372 | 4.320 | 4.393 | 0.753 |
| 50 | 50 ms / H=25 | feasible | 0.056 | 3.900 | 0.552 | 0.572 |
| 60 | 60 ms / H=15 | feasible | 0.037 | 3.960 | 0.446 | 0.800 |
| 70 | 70 ms / H=15 | feasible | 0.052 | 3.990 | 0.482 | 0.721 |
| 80 | 80 ms / H=50 | nonfinite_convergence | - | - | 7.946 | 0.800 |
| 90 | 90 ms / H=15 | nonfinite_convergence | - | - | 9.093 | 0.565 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 10 ms / H=5 | nonfinite_convergence | - | - | 0.932 | 0.791 |
| 15 | 60 ms / H=15 | feasible | 0.037 | 3.960 | 0.446 | 0.800 |
| 20 | 70 ms / H=20 | feasible | 0.126 | 4.130 | 0.565 | 0.681 |
| 25 | 50 ms / H=25 | feasible | 0.056 | 3.900 | 0.552 | 0.572 |
| 30 | 40 ms / H=30 | feasible | 0.372 | 4.320 | 4.393 | 0.753 |
| 35 | 30 ms / H=35 | feasible | 0.233 | 4.170 | 0.497 | 0.800 |
| 40 | 50 ms / H=40 | feasible | 0.744 | 5.200 | 6.093 | 0.788 |
| 45 | 30 ms / H=45 | feasible | 0.478 | 4.410 | 5.647 | 0.644 |
| 50 | 20 ms / H=50 | feasible | 0.322 | 4.240 | 0.904 | 0.800 |
| 55 | 20 ms / H=55 | feasible | 0.517 | 4.320 | 7.106 | 0.800 |
| 60 | 20 ms / H=60 | feasible | 0.670 | 4.500 | 7.663 | 0.800 |
| 65 | 20 ms / H=65 | feasible | 0.719 | 4.600 | 9.097 | 0.749 |
| 70 | 20 ms / H=70 | feasible | 0.726 | 4.660 | 6.698 | 0.711 |
| 75 | 10 ms / H=75 | feasible | 0.319 | 4.230 | 1.125 | 0.800 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | success | nonfinite_convergence | - | - | 0.593 | 0.932 | 61.967 | 0.791 | 65.6 | none | - |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 0.707 | 1.608 | 47.095 | 0.784 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.97s exceeded cutoff=4.96s |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 0.854 | 2.002 | 25.698 | 0.765 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=5.18s exceeded cutoff=5.17s |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 0.942 | 1.777 | 12.092 | 0.800 | 79.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 1.944 | 12.656 | 22.204 | 0.800 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 10 | 30 | 0.30 | aborted | failed:slow_convergence | - | - | 1.863 | 7.674 | 75.139 | 0.800 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.91s exceeded cutoff=4.90s |
| 10 | 35 | 0.35 | aborted | failed:slow_convergence | - | - | 1.691 | 5.650 | 43.872 | 0.786 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=5.18s exceeded cutoff=5.17s |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 2.309 | 9.549 | 29.596 | 0.808 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.808m exceeded limit=0.800m |
| 10 | 45 | 0.45 | success | feasible | 0.630 | 4.450 | 1.573 | 4.169 | 49.101 | 0.762 | 80 | none | - |
| 10 | 50 | 0.50 | aborted | failed:slow_convergence | - | - | 2.132 | 6.292 | 63.735 | 0.788 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.97s exceeded cutoff=4.96s |
| 10 | 55 | 0.55 | success | feasible | 0.896 | 5.020 | 1.963 | 5.728 | 81.894 | 0.790 | 80 | none | - |
| 10 | 60 | 0.60 | aborted | failed:slow_convergence | - | - | 2.680 | 9.233 | 65.102 | 0.800 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.91s exceeded cutoff=4.90s |
| 10 | 65 | 0.65 | aborted | failed:track_limit_exceeded | - | - | 2.949 | 13.248 | 21.579 | 0.800 | 64.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 10 | 70 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 5.195 | 16.038 | 53.379 | 0.801 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.801m exceeded limit=0.800m |
| 10 | 75 | 0.75 | success | feasible | 0.319 | 4.230 | 0.818 | 1.125 | 46.990 | 0.800 | 80 | none | - |
| 20 | 5 | 0.10 | success | nonfinite_convergence | - | - | 0.936 | 1.600 | 99.969 | 0.787 | 80 | none | - |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 0.640 | 1.159 | 16.599 | 0.800 | 32.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.736 | 1.319 | 16.172 | 0.800 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 2.775 | 17.498 | 48.527 | 0.800 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 0.823 | 2.284 | 2.900 | 0.800 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 1.973 | 10.771 | 21.232 | 0.800 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 1.628 | 6.853 | 12.515 | 0.800 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 40 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 2.781 | 10.774 | 27.150 | 0.803 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.803m exceeded limit=0.800m |
| 20 | 45 | 0.90 | success | feasible | 0.589 | 4.460 | 1.632 | 4.738 | 45.776 | 0.800 | 80.0 | none | - |
| 20 | 50 | 1 | success | feasible | 0.322 | 4.240 | 0.708 | 0.904 | 45.631 | 0.800 | 80.0 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.517 | 4.320 | 2.148 | 7.106 | 64.254 | 0.800 | 80 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.670 | 4.500 | 2.128 | 7.663 | 43.211 | 0.800 | 80 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.719 | 4.600 | 2.645 | 9.097 | 72.823 | 0.749 | 80 | none | - |
| 20 | 70 | 1.40 | success | feasible | 0.726 | 4.660 | 2.303 | 6.698 | 80.140 | 0.711 | 80.0 | none | - |
| 20 | 75 | 1.50 | success | feasible | 0.807 | 4.740 | 2.895 | 10.087 | 74.450 | 0.799 | 80 | none | - |
| 30 | 5 | 0.15 | aborted | failed:slow_convergence | - | - | 0.406 | 0.596 | 17.823 | 0.788 | 72.4 | slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.509 | 1.074 | 2.175 | 0.800 | 78.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 0.427 | 0.908 | 1.366 | 0.800 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 1.050 | 2.509 | 9.517 | 0.800 | 72.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 1.998 | 8.943 | 26.670 | 0.800 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 30 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 1.610 | 5.742 | 22.682 | 0.800 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 35 | 1.05 | success | feasible | 0.233 | 4.170 | 0.391 | 0.497 | 13.566 | 0.800 | 75.7 | none | - |
| 30 | 40 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 1.962 | 6.371 | 20.913 | 0.800 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 45 | 1.35 | success | feasible | 0.478 | 4.410 | 1.790 | 5.647 | 68.059 | 0.644 | 76.0 | none | - |
| 30 | 50 | 1.50 | success | feasible | 0.678 | 4.650 | 2.068 | 7.570 | 49.840 | 0.781 | 80 | none | - |
| 30 | 55 | 1.65 | success | feasible | 0.700 | 4.770 | 1.862 | 5.504 | 27.019 | 0.800 | 76.9 | none | - |
| 30 | 60 | 1.80 | aborted | failed:slow_convergence | - | - | 2.224 | 6.206 | 45.889 | 0.800 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 30 | 65 | 1.95 | aborted | failed:slow_convergence | - | - | 2.822 | 10.234 | 76.927 | 0.800 | 77.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.98s exceeded cutoff=4.96s |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 3.236 | 11.282 | 44.348 | 0.785 | 77.3 | slow_convergence | early_abort_slow_convergence: sim_time=5.34s exceeded cutoff=5.32s |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 2.918 | 11.896 | 32.965 | 0.699 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=5.34s exceeded cutoff=5.32s |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 0.735 | 1.647 | 22.509 | 0.793 | 67.6 | slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 0.423 | 0.660 | 0.964 | 0.800 | 36.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 1.155 | 5.845 | 7.843 | 0.800 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 1.787 | 1.658 | 33.602 | 0.800 | 67.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 40 | 25 | 1 | aborted | failed:track_limit_exceeded | - | - | 2.425 | 10.522 | 26.714 | 0.800 | 70.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 40 | 30 | 1.20 | success | feasible | 0.372 | 4.320 | 1.573 | 4.393 | 24.842 | 0.753 | 68.4 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.526 | 4.440 | 2.223 | 9.214 | 36.849 | 0.670 | 72.1 | none | - |
| 40 | 40 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 1.239 | 2.211 | 3.223 | 0.800 | 11.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 40 | 45 | 1.80 | success | feasible | 0.748 | 5 | 2.811 | 7.986 | 64.469 | 0.800 | 68.3 | none | - |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 1.463 | 2.385 | 8.337 | 0.798 | 70.4 | slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 2.529 | 5.980 | 46.333 | 0.745 | 68.4 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.17s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 3.144 | 6.534 | 57.846 | 0.785 | 69.8 | slow_convergence | early_abort_slow_convergence: sim_time=5.08s exceeded cutoff=5.05s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 3.531 | 13.037 | 46.377 | 0.800 | 68.2 | slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 40 | 70 | 2.80 | success | feasible | 0.922 | 6.680 | 3.430 | 11.233 | 49.172 | 0.799 | 69.5 | none | - |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 3.254 | 11.458 | 19.468 | 0.798 | 68.2 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.17s |
| 50 | 5 | 0.25 | aborted | failed:slow_convergence | - | - | 0.495 | 1.709 | 6.947 | 0.662 | 7.1 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.17s |
| 50 | 10 | 0.50 | aborted | failed:slow_convergence | - | - | 0.624 | 1.656 | 6.567 | 0.733 | 23.8 | slow_convergence | early_abort_slow_convergence: sim_time=5.05s exceeded cutoff=5.05s |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 0.811 | 1.960 | 4.594 | 0.800 | 62.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 50 | 20 | 1 | success | feasible | 0.144 | 4.050 | 0.352 | 0.556 | 3.885 | 0.800 | 62.7 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.056 | 3.900 | 0.359 | 0.552 | 2.428 | 0.572 | 63.1 | none | - |
| 50 | 30 | 1.50 | aborted | failed:slow_convergence | - | - | 2.833 | 8.365 | 37.090 | 0.719 | 62.9 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.17s |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 1.803 | 6.643 | 9.977 | 0.800 | 37.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 50 | 40 | 2 | success | feasible | 0.744 | 5.200 | 2.245 | 6.093 | 32.536 | 0.788 | 62.8 | none | - |
| 50 | 45 | 2.25 | success | feasible | 0.781 | 5.300 | 2.151 | 7.180 | 55.640 | 0.797 | 62.7 | none | - |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 3.315 | 15.194 | 59.714 | 0.800 | 62.7 | slow_convergence | early_abort_slow_convergence: sim_time=5.35s exceeded cutoff=5.32s |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 2.775 | 9.624 | 43.489 | 0.800 | 62.6 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.17s |
| 50 | 60 | 3 | aborted | failed:track_limit_exceeded | - | - | 2.162 | 6.616 | 9.652 | 0.800 | 36.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 50 | 65 | 3.25 | aborted | failed:track_limit_exceeded | - | - | 3.347 | 10.887 | 24.262 | 0.800 | 36.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 50 | 70 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 5.383 | 19.591 | 40.746 | 0.800 | 11.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 50 | 75 | 3.75 | aborted | failed:track_limit_exceeded | - | - | 7.388 | 3.996 | 124.480 | 0.800 | 14.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.318 | 0.527 | 0.662 | 0.800 | 32.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 0.898 | 2.949 | 5.368 | 0.827 | 53.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.827m exceeded limit=0.800m |
| 60 | 15 | 0.90 | success | feasible | 0.037 | 3.960 | 0.317 | 0.446 | 5.976 | 0.800 | 55.4 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.163 | 4.140 | 0.383 | 0.556 | 6.311 | 0.667 | 56.3 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0.226 | 4.200 | 0.365 | 0.631 | 3.022 | 0.771 | 56.5 | none | - |
| 60 | 30 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 3.451 | 15.500 | 30.428 | 0.800 | 23.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 60 | 35 | 2.10 | success | feasible | 0.819 | 6.120 | 2.572 | 10.297 | 94.402 | 0.800 | 55.9 | none | - |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 1.876 | 5.351 | 18.346 | 0.800 | 56.8 | slow_convergence | early_abort_slow_convergence: sim_time=5.34s exceeded cutoff=5.32s |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 3.110 | 8.107 | 42.279 | 0.800 | 56.6 | slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.17s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 2.410 | 7.579 | 23.005 | 0.796 | 56.1 | slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.17s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 2.581 | 7.964 | 24.725 | 0.793 | 56.6 | slow_convergence | early_abort_slow_convergence: sim_time=4.98s exceeded cutoff=4.96s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 3.147 | 10.920 | 25.256 | 0.795 | 56.1 | slow_convergence | early_abort_slow_convergence: sim_time=5.10s exceeded cutoff=5.05s |
| 60 | 65 | 3.90 | aborted | failed:track_limit_exceeded | - | - | 2.703 | 5.780 | 8.299 | 0.800 | 5.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 60 | 70 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 4.266 | 13.838 | 25.106 | 0.800 | 23.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 4.157 | 9.266 | 46.332 | 0.797 | 37.2 | slow_convergence | early_abort_slow_convergence: sim_time=4.98s exceeded cutoff=4.96s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 3.464 | 10.237 | 10.898 | 0.800 | 33.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 3.830 | 7.462 | 10.040 | 0.800 | 48.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 70 | 15 | 1.05 | success | feasible | 0.052 | 3.990 | 0.393 | 0.482 | 11.648 | 0.721 | 51.7 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.126 | 4.130 | 0.394 | 0.565 | 3.755 | 0.681 | 52.0 | none | - |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 1.879 | 3.405 | 18.811 | 0.800 | 23.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 3.231 | 14.868 | 41.627 | 0.800 | 52.2 | slow_convergence | early_abort_slow_convergence: sim_time=4.97s exceeded cutoff=4.96s |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 1.871 | 3.974 | 10.601 | 0.800 | 9.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 40 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 2.369 | 6.432 | 11.558 | 0.800 | 21.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 45 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 3.630 | 8.542 | 44.648 | 0.800 | 22.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 50 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 2.831 | 6.039 | 20.534 | 0.800 | 22.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 55 | 3.85 | aborted | failed:track_limit_exceeded | - | - | 2.458 | 4.866 | 6.211 | 0.800 | 5.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 5.625 | 19.402 | 69.313 | 0.800 | 21.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 65 | 4.55 | aborted | failed:track_limit_exceeded | - | - | 2.773 | 4.666 | 13.547 | 0.800 | 22.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 5.495 | 18.351 | 54.091 | 0.800 | 22.7 | slow_convergence | early_abort_slow_convergence: sim_time=5.18s exceeded cutoff=5.17s |
| 70 | 75 | 5.25 | aborted | failed:track_limit_exceeded | - | - | 5.039 | 14.118 | 21.464 | 0.800 | 23.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 0.391 | 0.613 | 0.810 | 0.800 | 21.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 80 | 10 | 0.80 | aborted | failed:slow_convergence | - | - | 0.972 | 1.651 | 12.492 | 0.410 | 11.7 | slow_convergence | early_abort_slow_convergence: sim_time=5.12s exceeded cutoff=5.05s |
| 80 | 15 | 1.20 | aborted | failed:slow_convergence | - | - | 0.925 | 1.929 | 5.715 | 0.431 | 20.5 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.17s |
| 80 | 20 | 1.60 | aborted | failed:slow_convergence | - | - | 2.177 | 8.890 | 44.948 | 0.741 | 20.5 | slow_convergence | early_abort_slow_convergence: sim_time=5.04s exceeded cutoff=4.96s |
| 80 | 25 | 2 | aborted | failed:track_limit_exceeded | - | - | 1.037 | 1.750 | 2.029 | 0.800 | 6.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 30 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 1.742 | 4.556 | 8.759 | 0.800 | 17.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 35 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 1.914 | 3.558 | 5.288 | 0.800 | 20.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 2.215 | 7.369 | 16.064 | 0.800 | 21.4 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.17s |
| 80 | 45 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 2.931 | 8.868 | 10.668 | 0.800 | 21.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 50 | 4 | success | nonfinite_convergence | - | - | 3.178 | 7.946 | 27.779 | 0.800 | 20.9 | none | - |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 3.340 | 11.805 | 25.170 | 0.800 | 21.3 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.17s |
| 80 | 60 | 4.80 | aborted | failed:track_limit_exceeded | - | - | 4.677 | 15.074 | 77.019 | 0.800 | 21.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 3.240 | 8.539 | 12.714 | 0.800 | 21.4 | slow_convergence | early_abort_slow_convergence: sim_time=4.96s exceeded cutoff=4.90s |
| 80 | 70 | 5.60 | aborted | failed:track_limit_exceeded | - | - | 4.348 | 11.095 | 30.351 | 0.800 | 21.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 80 | 75 | 6 | aborted | failed:track_limit_exceeded | - | - | 9.200 | 31.634 | 61.570 | 0.800 | 19.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 1.511 | 6.623 | 11.216 | 0.800 | 18.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 90 | 10 | 0.90 | aborted | failed:slow_convergence | - | - | 0.841 | 1.444 | 5.770 | 0.370 | 11.9 | slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 90 | 15 | 1.35 | success | nonfinite_convergence | - | - | 2.806 | 9.093 | 34.379 | 0.565 | 19.5 | none | - |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 1.409 | 3.873 | 4.401 | 0.800 | 7.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 25 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 2.926 | 8.722 | 12.592 | 0.800 | 17.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 30 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 2.019 | 3.377 | 11.227 | 0.800 | 17.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 35 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 3.843 | 6.322 | 7.581 | 0.800 | 20.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 2.890 | 8.442 | 10.086 | 0.800 | 19.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 4.656 | 12.918 | 13.568 | 0.800 | 6.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 4.873 | 17.554 | 24.437 | 0.800 | 19.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 5.124 | 15.790 | 22.574 | 0.800 | 20.0 | slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 90 | 60 | 5.40 | aborted | failed:track_limit_exceeded | - | - | 7.526 | 23.816 | 33.106 | 0.800 | 20.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 3.123 | 4.759 | 4.823 | 0.800 | 18.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 70 | 6.30 | aborted | failed:track_limit_exceeded | - | - | 4.204 | 11.811 | 17.131 | 0.800 | 7.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 75 | 6.75 | aborted | failed:track_limit_exceeded | - | - | 5.127 | 14.027 | 18.573 | 0.800 | 16.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 5 | 0.50 | aborted | failed:slow_convergence | - | - | 0.585 | 1.360 | 6.857 | 0.800 | 22.6 | slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
| 100 | 10 | 1 | aborted | failed:slow_convergence | - | - | 0.903 | 1.626 | 12.217 | 0.313 | 13.4 | slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.96s |
| 100 | 15 | 1.50 | aborted | failed:slow_convergence | - | - | 1.798 | 9.105 | 15.599 | 0.650 | 18.6 | slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
| 100 | 20 | 2 | aborted | failed:track_limit_exceeded | - | - | 4.072 | 17.700 | 33.477 | 0.800 | 11.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 25 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 2.451 | 7.338 | 18.962 | 0.800 | 15.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 30 | 3 | aborted | failed:track_limit_exceeded | - | - | 2.827 | 7.621 | 23.049 | 0.800 | 18.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 2.581 | 8.556 | 15.646 | 0.800 | 18.8 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.17s |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 3.051 | 10.322 | 19.865 | 0.800 | 18.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 8.043 | 36.176 | 69.753 | 0.800 | 18.7 | slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.96s |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 4.701 | 12.058 | 57.200 | 0.800 | 18.7 | slow_convergence | early_abort_slow_convergence: sim_time=5.10s exceeded cutoff=5.05s |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 3.162 | 5.426 | 8.447 | 0.800 | 18.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 100 | 60 | 6 | aborted | failed:track_limit_exceeded | - | - | 4.259 | 12.240 | 18.584 | 0.800 | 17.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 6.117 | 20.648 | 22.841 | 0.800 | 6.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 70 | 7 | aborted | failed:track_limit_exceeded | - | - | 8.873 | 29.823 | 99.387 | 0.800 | 18.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 6.160 | 20.468 | 28.298 | 0.800 | 18.6 | slow_convergence | early_abort_slow_convergence: sim_time=5.40s exceeded cutoff=5.32s |
