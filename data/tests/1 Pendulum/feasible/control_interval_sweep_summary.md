# Control-Interval Sweep Summary for 1 Pendulum (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 28 / 22 / 12
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 50 ms / H=25
- Feasibility context: feasible
- Control interval: 50 ms, Horizon: 25 (1.25 s)
- Score: 0.055
- Convergence time: 3.900 s
- Avg / P95 / Max solve: 1.058 / 1.608 / 25.747 ms
- Cart max displacement: 0.572 m
- Max force: 63.1 N

## Why This Won

- Ranked from 12 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 70 ms / H=20 with max solve time 4.391 ms.
- Smallest cart displacement among converged rows: 50 ms / H=25 with cart max 0.572 m.
- Feasible coverage is 0.080 of the explored grid; relaxed-feasible coverage is 0.080.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 ms / H=25 | feasible | 0.055 | 3.900 | 1.058 | 1.608 | 25.747 | 0.572 | 63.1 |
| 2 | 70 ms / H=15 | feasible | 0.127 | 3.990 | 0.841 | 1.932 | 11.939 | 0.721 | 51.7 |
| 3 | 60 ms / H=15 | feasible | 0.227 | 3.960 | 1.143 | 3.030 | 36.735 | 0.800 | 55.4 |
| 4 | 50 ms / H=20 | feasible | 0.273 | 4.050 | 0.774 | 1.725 | 10.002 | 0.800 | 62.7 |
| 5 | 70 ms / H=20 | feasible | 0.282 | 4.130 | 0.968 | 2.001 | 4.391 | 0.681 | 52.0 |
| 6 | 60 ms / H=20 | feasible | 0.455 | 4.140 | 1.175 | 2.978 | 22.520 | 0.667 | 56.3 |
| 7 | 60 ms / H=25 | feasible | 0.491 | 4.200 | 1.025 | 2.332 | 12.912 | 0.771 | 56.5 |
| 8 | 40 ms / H=30 | feasible | 0.691 | 4.320 | 1.146 | 3.167 | 14.525 | 0.753 | 68.4 |

## Failure / Exclusion Breakdown

- `failed_run`: 122
- `nonfinite_convergence`: 6
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 10
- `feasible`: 12

## Best By Specialty

- Fastest convergence: 50 ms / H=25 (3.900 s)
- Lowest P95 solve time: 50 ms / H=25 (1.608 ms)
- Smallest cart displacement: 50 ms / H=25 (0.572 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=65 | feasible | 0.873 | 4.600 | 3.109 | 0.749 |
| 30 | 30 ms / H=45 | feasible | 0.727 | 4.410 | 2.046 | 0.644 |
| 40 | 40 ms / H=30 | feasible | 0.691 | 4.320 | 3.167 | 0.753 |
| 50 | 50 ms / H=25 | feasible | 0.055 | 3.900 | 1.608 | 0.572 |
| 60 | 60 ms / H=15 | feasible | 0.227 | 3.960 | 3.030 | 0.800 |
| 70 | 70 ms / H=15 | feasible | 0.127 | 3.990 | 1.932 | 0.721 |
| 80 | 80 ms / H=40 | nonfinite_convergence | - | - | 4.275 | 0.800 |
| 90 | 90 ms / H=55 | nonfinite_convergence | - | - | 21.728 | 0.800 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 40 ms / H=5 | nonfinite_convergence | - | - | 1.099 | 0.793 |
| 15 | 70 ms / H=15 | feasible | 0.127 | 3.990 | 1.932 | 0.721 |
| 20 | 50 ms / H=20 | feasible | 0.273 | 4.050 | 1.725 | 0.800 |
| 25 | 50 ms / H=25 | feasible | 0.055 | 3.900 | 1.608 | 0.572 |
| 30 | 40 ms / H=30 | feasible | 0.691 | 4.320 | 3.167 | 0.753 |
| 35 | 30 ms / H=35 | deadline_missed | - | 4.170 | 2.519 | 0.800 |
| 40 | 80 ms / H=40 | nonfinite_convergence | - | - | 4.275 | 0.800 |
| 45 | 30 ms / H=45 | feasible | 0.727 | 4.410 | 2.046 | 0.644 |
| 50 | 20 ms / H=50 | deadline_missed | - | 3.940 | 2.616 | 0.749 |
| 55 | 30 ms / H=55 | feasible | 0.909 | 4.770 | 3.542 | 0.800 |
| 60 | 20 ms / H=60 | deadline_missed | - | 4.500 | 3.364 | 0.800 |
| 65 | 20 ms / H=65 | feasible | 0.873 | 4.600 | 3.109 | 0.749 |
| 70 | 20 ms / H=70 | deadline_missed | - | 4.660 | 2.814 | 0.711 |
| 75 | 20 ms / H=75 | deadline_missed | - | 4.740 | 4.293 | 0.799 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:early_abort_slow_convergence | - | - | 0.508 | 1.165 | 20.961 | 0.791 | 69.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.99s |
| 10 | 10 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 0.701 | 1.927 | 24.455 | 0.784 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.99s |
| 10 | 15 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 0.610 | 1.369 | 12.873 | 0.765 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.99s |
| 10 | 20 | 0.20 | aborted | failed:unexpected_error | - | - | 0.421 | 0.638 | 1.389 | 0.800 | 79.2 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 10 | 25 | 0.25 | aborted | failed:unexpected_error | - | - | 0.566 | 0.952 | 2.774 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 10 | 30 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 1.409 | 4.918 | 19.637 | 0.800 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.91s exceeded cutoff=4.90s |
| 10 | 35 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 1.183 | 2.356 | 43.387 | 0.711 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.99s |
| 10 | 40 | 0.40 | aborted | failed:unexpected_error | - | - | 1.227 | 2.821 | 8.875 | 0.808 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.808m exceeded limit=0.800m |
| 10 | 45 | 0.45 | aborted | failed:unexpected_error | - | - | 2.021 | 5.258 | 16.606 | 0.801 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.801m exceeded limit=0.800m |
| 10 | 50 | 0.50 | aborted | failed:unexpected_error | - | - | 2.247 | 5.779 | 24.300 | 0.803 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=0.803m exceeded limit=0.800m |
| 10 | 55 | 0.55 | aborted | failed:unexpected_error | - | - | 2.881 | 7.903 | 23.926 | 0.806 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.806m exceeded limit=0.800m |
| 10 | 60 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 1.997 | 5.312 | 24.348 | 0.800 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.72s exceeded cutoff=4.99s |
| 10 | 65 | 0.65 | aborted | failed:unexpected_error | - | - | 1.234 | 2.125 | 2.454 | 0.800 | 64.6 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 10 | 70 | 0.70 | aborted | failed:unexpected_error | - | - | 2.324 | 5.384 | 9.138 | 0.801 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.801m exceeded limit=0.800m |
| 10 | 75 | 0.75 | aborted | failed:unexpected_error | - | - | 2.508 | 4.401 | 36.173 | 0.800 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 5 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 0.400 | 0.690 | 18.513 | 0.787 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.99s |
| 20 | 10 | 0.20 | aborted | failed:unexpected_error | - | - | 0.321 | 0.539 | 1.746 | 0.800 | 32.4 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 15 | 0.30 | aborted | failed:unexpected_error | - | - | 0.464 | 0.721 | 1.699 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 20 | 0.40 | aborted | failed:unexpected_error | - | - | 0.787 | 1.478 | 11.708 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 25 | 0.50 | aborted | failed:unexpected_error | - | - | 0.844 | 1.456 | 4.553 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 30 | 0.60 | aborted | failed:unexpected_error | - | - | 1.127 | 1.904 | 11.433 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 35 | 0.70 | success | deadline_missed | - | 5.180 | 1.192 | 3.457 | 26.578 | 0.791 | 80 | none | - |
| 20 | 40 | 0.80 | aborted | failed:unexpected_error | - | - | 2.327 | 5.776 | 22.264 | 0.806 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.806m exceeded limit=0.800m |
| 20 | 45 | 0.90 | success | deadline_missed | - | 4.460 | 1.254 | 3.242 | 20.703 | 0.800 | 80.0 | none | - |
| 20 | 50 | 1 | success | deadline_missed | - | 3.940 | 1.216 | 2.616 | 23.067 | 0.749 | 80.0 | none | - |
| 20 | 55 | 1.10 | success | deadline_missed | - | 4.320 | 1.545 | 3.724 | 20.704 | 0.800 | 80 | none | - |
| 20 | 60 | 1.20 | success | deadline_missed | - | 4.500 | 1.490 | 3.364 | 25.379 | 0.800 | 80 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.873 | 4.600 | 1.469 | 3.109 | 11.973 | 0.749 | 80 | none | - |
| 20 | 70 | 1.40 | success | deadline_missed | - | 4.660 | 1.480 | 2.814 | 24.390 | 0.711 | 80.0 | none | - |
| 20 | 75 | 1.50 | success | deadline_missed | - | 4.740 | 1.900 | 4.293 | 20.205 | 0.799 | 80 | none | - |
| 30 | 5 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 0.329 | 0.459 | 4.927 | 0.788 | 72.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 30 | 10 | 0.30 | aborted | failed:unexpected_error | - | - | 0.296 | 0.484 | 0.779 | 0.800 | 78.4 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 15 | 0.45 | aborted | failed:unexpected_error | - | - | 0.440 | 0.719 | 0.755 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 20 | 0.60 | aborted | failed:unexpected_error | - | - | 0.779 | 1.885 | 3.379 | 0.800 | 72.8 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 25 | 0.75 | aborted | failed:unexpected_error | - | - | 1.055 | 3.045 | 6.464 | 0.800 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 30 | 0.90 | aborted | failed:unexpected_error | - | - | 1.111 | 2.236 | 9.334 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 35 | 1.05 | success | deadline_missed | - | 4.170 | 1.111 | 2.519 | 39.639 | 0.800 | 75.7 | none | - |
| 30 | 40 | 1.20 | aborted | failed:unexpected_error | - | - | 0.827 | 1.306 | 1.616 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 45 | 1.35 | success | feasible | 0.727 | 4.410 | 0.958 | 2.046 | 7.158 | 0.644 | 76.0 | none | - |
| 30 | 50 | 1.50 | success | deadline_missed | - | 4.650 | 1.738 | 4.919 | 41.821 | 0.781 | 80 | none | - |
| 30 | 55 | 1.65 | success | feasible | 0.909 | 4.770 | 1.431 | 3.542 | 28.062 | 0.800 | 76.9 | none | - |
| 30 | 60 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 1.033 | 1.778 | 3.879 | 0.800 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 30 | 65 | 1.95 | aborted | failed:early_abort_slow_convergence | - | - | 1.857 | 4.720 | 16.733 | 0.800 | 77.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 30 | 70 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 1.655 | 2.896 | 17.838 | 0.785 | 77.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.01s exceeded cutoff=4.99s |
| 30 | 75 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 1.611 | 2.710 | 17.063 | 0.699 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 40 | 5 | 0.20 | success | nonfinite_convergence | - | - | 0.445 | 1.099 | 2.999 | 0.793 | 71.9 | none | - |
| 40 | 10 | 0.40 | aborted | failed:unexpected_error | - | - | 0.413 | 0.727 | 0.759 | 0.800 | 36.2 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 40 | 15 | 0.60 | aborted | failed:unexpected_error | - | - | 0.559 | 0.760 | 1.412 | 0.800 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 40 | 20 | 0.80 | aborted | failed:unexpected_error | - | - | 0.743 | 1.341 | 1.589 | 0.800 | 67.8 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 40 | 25 | 1 | aborted | failed:unexpected_error | - | - | 1.556 | 2.078 | 18.578 | 0.800 | 70.2 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 40 | 30 | 1.20 | success | feasible | 0.691 | 4.320 | 1.146 | 3.167 | 14.525 | 0.753 | 68.4 | none | - |
| 40 | 35 | 1.40 | success | deadline_missed | - | 4.440 | 1.553 | 3.181 | 87.249 | 0.670 | 72.1 | none | - |
| 40 | 40 | 1.60 | aborted | failed:unexpected_error | - | - | 0.990 | 1.319 | 1.384 | 0.800 | 11.3 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 40 | 45 | 1.80 | success | feasible | 0.891 | 5 | 1.399 | 2.723 | 15.148 | 0.800 | 68.3 | none | - |
| 40 | 50 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 1.785 | 4.531 | 18.483 | 0.798 | 70.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.99s |
| 40 | 55 | 2.20 | aborted | failed:early_abort_slow_convergence | - | - | 1.546 | 3.019 | 7.315 | 0.745 | 68.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.99s |
| 40 | 60 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 2.248 | 8.421 | 12.869 | 0.785 | 69.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 40 | 65 | 2.60 | aborted | failed:early_abort_slow_convergence | - | - | 1.901 | 3.527 | 6.705 | 0.800 | 68.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 40 | 70 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 1.366 | 2.277 | 2.855 | 0.799 | 69.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 40 | 75 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 2.454 | 6.133 | 12.162 | 0.798 | 68.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 50 | 5 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 0.327 | 0.554 | 2.366 | 0.662 | 7.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 50 | 10 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.539 | 1.268 | 1.864 | 0.733 | 23.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 50 | 15 | 0.75 | aborted | failed:unexpected_error | - | - | 0.667 | 1.418 | 1.788 | 0.800 | 62.7 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 50 | 20 | 1 | success | feasible | 0.273 | 4.050 | 0.774 | 1.725 | 10.002 | 0.800 | 62.7 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.055 | 3.900 | 1.058 | 1.608 | 25.747 | 0.572 | 63.1 | none | - |
| 50 | 30 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 1.052 | 1.652 | 10.064 | 0.719 | 62.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.99s |
| 50 | 35 | 1.75 | aborted | failed:unexpected_error | - | - | 1.341 | 2.227 | 2.782 | 0.800 | 37.8 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 50 | 40 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 1.199 | 2.192 | 6.131 | 0.788 | 62.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 50 | 45 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 1.765 | 4.944 | 11.873 | 0.797 | 62.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 50 | 50 | 2.50 | aborted | failed:early_abort_slow_convergence | - | - | 1.648 | 3.830 | 4.887 | 0.800 | 62.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 50 | 55 | 2.75 | aborted | failed:early_abort_slow_convergence | - | - | 1.929 | 6.115 | 7.123 | 0.800 | 62.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 50 | 60 | 3 | aborted | failed:unexpected_error | - | - | 2.860 | 9.496 | 12.177 | 0.800 | 36.9 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 50 | 65 | 3.25 | aborted | failed:unexpected_error | - | - | 1.930 | 3.184 | 4.079 | 0.800 | 36.8 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 50 | 70 | 3.50 | aborted | failed:unexpected_error | - | - | 1.872 | 2.876 | 3.207 | 0.800 | 11.1 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 50 | 75 | 3.75 | aborted | failed:unexpected_error | - | - | 1.281 | 1.973 | 2.364 | 0.800 | 14.7 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 60 | 5 | 0.30 | aborted | failed:unexpected_error | - | - | 0.673 | 2.328 | 4.187 | 0.800 | 32.5 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 60 | 10 | 0.60 | aborted | failed:unexpected_error | - | - | 0.647 | 1.311 | 1.800 | 0.827 | 53.2 | unexpected_error | early_abort_cart_limit: cart_pos=0.827m exceeded limit=0.800m |
| 60 | 15 | 0.90 | success | feasible | 0.227 | 3.960 | 1.143 | 3.030 | 36.735 | 0.800 | 55.4 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.455 | 4.140 | 1.175 | 2.978 | 22.520 | 0.667 | 56.3 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0.491 | 4.200 | 1.025 | 2.332 | 12.912 | 0.771 | 56.5 | none | - |
| 60 | 30 | 1.80 | aborted | failed:unexpected_error | - | - | 1.164 | 2.269 | 3.746 | 0.800 | 23.4 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 60 | 35 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 1.629 | 4.465 | 19.658 | 0.800 | 55.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 60 | 40 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 1.127 | 1.605 | 2.336 | 0.800 | 56.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 60 | 45 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 1.555 | 2.796 | 4.748 | 0.800 | 56.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.04s exceeded cutoff=4.99s |
| 60 | 50 | 3 | success | nonfinite_convergence | - | - | 3.870 | 6.301 | 144.210 | 0.796 | 56.1 | none | - |
| 60 | 55 | 3.30 | success | nonfinite_convergence | - | - | 3.332 | 9.993 | 48.818 | 0.793 | 56.6 | none | - |
| 60 | 60 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 2.060 | 4.310 | 20.005 | 0.795 | 56.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.24s exceeded cutoff=6.18s |
| 60 | 65 | 3.90 | aborted | failed:unexpected_error | - | - | 2.631 | 4.794 | 5.168 | 0.800 | 5.7 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 60 | 70 | 4.20 | aborted | failed:unexpected_error | - | - | 2.236 | 3.156 | 3.430 | 0.800 | 23.5 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 60 | 75 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 2.393 | 4.226 | 5.147 | 0.797 | 37.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.04s exceeded cutoff=4.99s |
| 70 | 5 | 0.35 | aborted | failed:unexpected_error | - | - | 0.354 | 0.506 | 0.543 | 0.800 | 33.3 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 70 | 10 | 0.70 | aborted | failed:unexpected_error | - | - | 0.737 | 1.404 | 1.781 | 0.800 | 48.9 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 70 | 15 | 1.05 | success | feasible | 0.127 | 3.990 | 0.841 | 1.932 | 11.939 | 0.721 | 51.7 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.282 | 4.130 | 0.968 | 2.001 | 4.391 | 0.681 | 52.0 | none | - |
| 70 | 25 | 1.75 | aborted | failed:unexpected_error | - | - | 1.433 | 2.667 | 6.195 | 0.800 | 23.0 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 30 | 2.10 | success | nonfinite_convergence | - | - | 1.792 | 4.306 | 11.314 | 0.800 | 52.2 | none | - |
| 70 | 35 | 2.45 | aborted | failed:unexpected_error | - | - | 1.226 | 1.939 | 2.131 | 0.800 | 9.1 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 40 | 2.80 | aborted | failed:unexpected_error | - | - | 1.561 | 3.193 | 3.470 | 0.800 | 21.6 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 45 | 3.15 | aborted | failed:unexpected_error | - | - | 1.653 | 2.632 | 4.406 | 0.800 | 22.9 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 50 | 3.50 | aborted | failed:unexpected_error | - | - | 3.428 | 10.612 | 28.330 | 0.800 | 22.6 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 55 | 3.85 | aborted | failed:unexpected_error | - | - | 1.663 | 2.172 | 2.211 | 0.800 | 5.1 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 70 | 60 | 4.20 | aborted | failed:unexpected_error | - | - | 2.836 | 6.701 | 9.327 | 0.800 | 21.1 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 65 | 4.55 | aborted | failed:unexpected_error | - | - | 3.154 | 6.141 | 13.804 | 0.800 | 22.0 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 70 | 4.90 | aborted | failed:early_abort_slow_convergence | - | - | 1.391 | 1.694 | 2.194 | 0.800 | 22.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.97s exceeded cutoff=4.90s |
| 70 | 75 | 5.25 | aborted | failed:unexpected_error | - | - | 3.595 | 6.888 | 22.314 | 0.800 | 23.0 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 80 | 5 | 0.40 | aborted | failed:unexpected_error | - | - | 0.602 | 1.134 | 1.317 | 0.800 | 21.2 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 80 | 10 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 1.023 | 2.848 | 12.045 | 0.410 | 11.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.96s exceeded cutoff=4.90s |
| 80 | 15 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 0.807 | 1.443 | 4.034 | 0.431 | 20.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.04s exceeded cutoff=4.99s |
| 80 | 20 | 1.60 | aborted | failed:early_abort_slow_convergence | - | - | 0.987 | 1.945 | 4.519 | 0.741 | 20.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.96s exceeded cutoff=4.90s |
| 80 | 25 | 2 | aborted | failed:unexpected_error | - | - | 0.800 | 1.191 | 1.313 | 0.800 | 6.3 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 30 | 2.40 | aborted | failed:unexpected_error | - | - | 1.507 | 3.377 | 7.621 | 0.800 | 17.9 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 35 | 2.80 | aborted | failed:unexpected_error | - | - | 1.696 | 3.839 | 4.263 | 0.800 | 20.3 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 40 | 3.20 | success | nonfinite_convergence | - | - | 1.903 | 4.275 | 16.022 | 0.800 | 21.4 | none | - |
| 80 | 45 | 3.60 | aborted | failed:unexpected_error | - | - | 1.432 | 1.916 | 2.306 | 0.800 | 21.5 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 50 | 4 | aborted | failed:early_abort_slow_convergence | - | - | 2.427 | 4.019 | 14.650 | 0.800 | 20.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.96s exceeded cutoff=4.90s |
| 80 | 55 | 4.40 | aborted | failed:early_abort_slow_convergence | - | - | 4.348 | 17.434 | 32.047 | 0.800 | 21.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.04s exceeded cutoff=4.99s |
| 80 | 60 | 4.80 | aborted | failed:unexpected_error | - | - | 2.784 | 4.988 | 15.254 | 0.800 | 21.4 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 65 | 5.20 | aborted | failed:early_abort_slow_convergence | - | - | 2.980 | 5.907 | 16.349 | 0.800 | 21.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.96s exceeded cutoff=4.90s |
| 80 | 70 | 5.60 | aborted | failed:unexpected_error | - | - | 2.389 | 3.650 | 4.529 | 0.800 | 21.5 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 80 | 75 | 6 | aborted | failed:unexpected_error | - | - | 3.405 | 5.280 | 5.465 | 0.800 | 19.5 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 5 | 0.45 | aborted | failed:unexpected_error | - | - | 0.396 | 0.593 | 0.640 | 0.800 | 18.8 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 90 | 10 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 1.202 | 3.691 | 10.125 | 0.370 | 11.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.04s exceeded cutoff=4.99s |
| 90 | 15 | 1.35 | aborted | failed:early_abort_slow_convergence | - | - | 0.859 | 1.259 | 4.289 | 0.565 | 19.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.85s exceeded cutoff=4.99s |
| 90 | 20 | 1.80 | aborted | failed:unexpected_error | - | - | 1.086 | 1.596 | 1.815 | 0.800 | 7.8 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 25 | 2.25 | aborted | failed:unexpected_error | - | - | 1.373 | 2.013 | 2.684 | 0.800 | 17.5 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 30 | 2.70 | aborted | failed:unexpected_error | - | - | 1.804 | 3.814 | 4.100 | 0.800 | 17.3 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 35 | 3.15 | aborted | failed:unexpected_error | - | - | 1.116 | 1.699 | 2.007 | 0.800 | 20.0 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 40 | 3.60 | aborted | failed:unexpected_error | - | - | 2.050 | 3.273 | 5.951 | 0.800 | 19.5 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 45 | 4.05 | aborted | failed:unexpected_error | - | - | 2.583 | 6.263 | 9.261 | 0.800 | 6.4 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 90 | 50 | 4.50 | aborted | failed:unexpected_error | - | - | 2.581 | 4.883 | 9.700 | 0.800 | 19.7 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 55 | 4.95 | success | nonfinite_convergence | - | - | 5.973 | 21.728 | 32.910 | 0.800 | 20.0 | none | - |
| 90 | 60 | 5.40 | aborted | failed:unexpected_error | - | - | 3.502 | 6.917 | 15.166 | 0.800 | 20.1 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 90 | 65 | 5.85 | aborted | failed:unexpected_error | - | - | 3.257 | 4.718 | 5.681 | 0.800 | 18.7 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 70 | 6.30 | aborted | failed:unexpected_error | - | - | 5.389 | 11.758 | 12.176 | 0.800 | 7.6 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 75 | 6.75 | aborted | failed:unexpected_error | - | - | 3.207 | 4.317 | 4.428 | 0.800 | 16.8 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 5 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.430 | 0.612 | 2.727 | 0.800 | 22.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.99s |
| 100 | 10 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 0.804 | 1.650 | 4.271 | 0.313 | 13.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
| 100 | 15 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.883 | 1.548 | 2.862 | 0.650 | 18.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
| 100 | 20 | 2 | aborted | failed:unexpected_error | - | - | 0.934 | 1.308 | 1.577 | 0.800 | 11.1 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 25 | 2.50 | aborted | failed:unexpected_error | - | - | 3.880 | 13.306 | 13.460 | 0.800 | 15.9 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 30 | 3 | aborted | failed:unexpected_error | - | - | 1.452 | 2.462 | 2.607 | 0.800 | 18.1 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 35 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 2.413 | 6.163 | 12.880 | 0.800 | 18.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
| 100 | 40 | 4 | aborted | failed:unexpected_error | - | - | 2.568 | 5.132 | 11.396 | 0.800 | 18.0 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 45 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 2.793 | 8.381 | 18.971 | 0.800 | 18.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
| 100 | 50 | 5 | aborted | failed:early_abort_slow_convergence | - | - | 2.252 | 3.776 | 6.243 | 0.800 | 18.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
| 100 | 55 | 5.50 | aborted | failed:unexpected_error | - | - | 2.586 | 3.371 | 8.351 | 0.800 | 18.8 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 100 | 60 | 6 | aborted | failed:unexpected_error | - | - | 2.627 | 4.043 | 4.249 | 0.800 | 17.4 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 65 | 6.50 | aborted | failed:unexpected_error | - | - | 2.470 | 3.045 | 3.064 | 0.800 | 6.9 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 70 | 7 | aborted | failed:unexpected_error | - | - | 6.221 | 20.279 | 23.845 | 0.800 | 18.6 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 100 | 75 | 7.50 | aborted | failed:early_abort_slow_convergence | - | - | 4.583 | 9.893 | 23.706 | 0.800 | 18.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
