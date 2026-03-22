# Control-Interval Sweep Summary for 1 Pendulum (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 27 / 24 / 15
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 60 ms / H=15
- Feasibility context: feasible
- Control interval: 60 ms, Horizon: 15 (0.90 s)
- Score: 0.050
- Convergence time: 3.960 s
- Avg / P95 / Max solve: 0.597 / 1.032 / 3.593 ms
- Cart max displacement: 0.800 m
- Max force: 55.4 N

## Why This Won

- Ranked from 15 scoreable candidates after `strict` filtering.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 60 ms / H=15 with max solve time 3.593 ms.
- Smallest cart displacement among converged rows: 50 ms / H=25 with cart max 0.572 m.
- Feasible coverage is 0.100 of the explored grid; relaxed-feasible coverage is 0.100.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 60 ms / H=15 | feasible | 0.050 | 3.960 | 0.597 | 1.032 | 3.593 | 0.800 | 55.4 |
| 2 | 50 ms / H=25 | feasible | 0.129 | 3.900 | 1.177 | 2.514 | 19.773 | 0.572 | 63.1 |
| 3 | 70 ms / H=15 | feasible | 0.207 | 3.990 | 1.135 | 3.391 | 14.949 | 0.721 | 51.7 |
| 4 | 50 ms / H=20 | feasible | 0.214 | 4.050 | 0.953 | 1.767 | 28.402 | 0.800 | 62.7 |
| 5 | 70 ms / H=20 | feasible | 0.243 | 4.130 | 1.142 | 2.340 | 24.923 | 0.681 | 52.0 |
| 6 | 60 ms / H=20 | feasible | 0.271 | 4.140 | 0.835 | 1.972 | 5.882 | 0.667 | 56.3 |
| 7 | 60 ms / H=25 | feasible | 0.436 | 4.200 | 1.003 | 2.559 | 5.975 | 0.771 | 56.5 |
| 8 | 30 ms / H=35 | feasible | 0.493 | 4.170 | 0.970 | 2.157 | 12.012 | 0.800 | 75.7 |

## Failure / Exclusion Breakdown

- `failed_run`: 123
- `nonfinite_convergence`: 3
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 9
- `feasible`: 15

## Best By Specialty

- Fastest convergence: 50 ms / H=25 (3.900 s)
- Lowest P95 solve time: 60 ms / H=15 (1.032 ms)
- Smallest cart displacement: 50 ms / H=25 (0.572 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=55 | feasible | 0.682 | 4.320 | 3.024 | 0.800 |
| 30 | 30 ms / H=35 | feasible | 0.493 | 4.170 | 2.157 | 0.800 |
| 40 | 40 ms / H=30 | feasible | 0.596 | 4.320 | 2.197 | 0.753 |
| 50 | 50 ms / H=25 | feasible | 0.129 | 3.900 | 2.514 | 0.572 |
| 60 | 60 ms / H=15 | feasible | 0.050 | 3.960 | 1.032 | 0.800 |
| 70 | 70 ms / H=15 | feasible | 0.207 | 3.990 | 3.391 | 0.721 |
| 100 | 100 ms / H=50 | nonfinite_convergence | - | - | 12.963 | 0.800 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 30 ms / H=5 | nonfinite_convergence | - | - | 0.316 | 0.788 |
| 15 | 60 ms / H=15 | feasible | 0.050 | 3.960 | 1.032 | 0.800 |
| 20 | 50 ms / H=20 | feasible | 0.214 | 4.050 | 1.767 | 0.800 |
| 25 | 50 ms / H=25 | feasible | 0.129 | 3.900 | 2.514 | 0.572 |
| 30 | 40 ms / H=30 | feasible | 0.596 | 4.320 | 2.197 | 0.753 |
| 35 | 30 ms / H=35 | feasible | 0.493 | 4.170 | 2.157 | 0.800 |
| 40 | 50 ms / H=40 | deadline_missed | - | 5.200 | 5.837 | 0.788 |
| 45 | 30 ms / H=45 | feasible | 0.736 | 4.410 | 2.754 | 0.644 |
| 50 | 20 ms / H=50 | deadline_missed | - | 4.240 | 3.553 | 0.800 |
| 55 | 20 ms / H=55 | feasible | 0.682 | 4.320 | 3.024 | 0.800 |
| 60 | 20 ms / H=60 | deadline_missed | - | 4.500 | 2.986 | 0.800 |
| 65 | 40 ms / H=65 | feasible | 1 | 6.360 | 10.232 | 0.800 |
| 70 | 20 ms / H=70 | deadline_missed | - | 4.660 | 3.630 | 0.711 |
| 75 | 20 ms / H=75 | feasible | 0.879 | 4.740 | 3.622 | 0.799 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:early_abort_slow_convergence | - | - | 0.449 | 0.685 | 20.394 | 0.791 | 65.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.91s exceeded cutoff=4.90s |
| 10 | 10 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 0.351 | 0.571 | 15.629 | 0.784 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.91s exceeded cutoff=4.90s |
| 10 | 15 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 1.464 | 5.314 | 16.090 | 0.770 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.77s exceeded cutoff=5.77s |
| 10 | 20 | 0.20 | aborted | failed:unexpected_error | - | - | 0.719 | 1.216 | 8.921 | 0.800 | 79.2 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 10 | 25 | 0.25 | aborted | failed:unexpected_error | - | - | 0.752 | 1.356 | 7.276 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 10 | 30 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 2.088 | 7.502 | 69.686 | 0.800 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.91s exceeded cutoff=4.90s |
| 10 | 35 | 0.35 | aborted | failed:unexpected_error | - | - | 1.632 | 4.670 | 16.525 | 0.803 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.803m exceeded limit=0.800m |
| 10 | 40 | 0.40 | aborted | failed:unexpected_error | - | - | 1.682 | 5.700 | 25.809 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 10 | 45 | 0.45 | aborted | failed:unexpected_error | - | - | 1.369 | 2.781 | 12.600 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 10 | 50 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.723 | 1.227 | 2.850 | 0.788 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.91s exceeded cutoff=4.90s |
| 10 | 55 | 0.55 | aborted | failed:unexpected_error | - | - | 4.616 | 15.113 | 46.870 | 0.802 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.802m exceeded limit=0.800m |
| 10 | 60 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 1.961 | 4.949 | 31.190 | 0.800 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.91s exceeded cutoff=4.90s |
| 10 | 65 | 0.65 | aborted | failed:unexpected_error | - | - | 0.986 | 1.538 | 1.980 | 0.800 | 64.6 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 10 | 70 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 1.630 | 2.789 | 11.401 | 0.800 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.91s exceeded cutoff=4.90s |
| 10 | 75 | 0.75 | aborted | failed:unexpected_error | - | - | 3.059 | 5.561 | 15.519 | 0.803 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=0.803m exceeded limit=0.800m |
| 20 | 5 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 0.304 | 0.747 | 5.375 | 0.787 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 20 | 10 | 0.20 | aborted | failed:unexpected_error | - | - | 0.786 | 1.530 | 16.570 | 0.800 | 32.4 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 15 | 0.30 | aborted | failed:unexpected_error | - | - | 1.371 | 5.968 | 10.343 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 20 | 0.40 | aborted | failed:unexpected_error | - | - | 1.374 | 2.841 | 14.926 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 25 | 0.50 | aborted | failed:unexpected_error | - | - | 0.717 | 1.387 | 2.534 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 30 | 0.60 | aborted | failed:unexpected_error | - | - | 1.170 | 1.209 | 14.323 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 35 | 0.70 | aborted | failed:unexpected_error | - | - | 0.934 | 1.513 | 3.060 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 20 | 40 | 0.80 | aborted | failed:unexpected_error | - | - | 1.853 | 4.411 | 4.867 | 0.803 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.803m exceeded limit=0.800m |
| 20 | 45 | 0.90 | success | deadline_missed | - | 4.460 | 1.511 | 3.460 | 39.066 | 0.800 | 80.0 | none | - |
| 20 | 50 | 1 | success | deadline_missed | - | 4.240 | 1.526 | 3.553 | 55.400 | 0.800 | 80.0 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.682 | 4.320 | 1.383 | 3.024 | 13.332 | 0.800 | 80 | none | - |
| 20 | 60 | 1.20 | success | deadline_missed | - | 4.500 | 1.549 | 2.986 | 44.726 | 0.800 | 80 | none | - |
| 20 | 65 | 1.30 | success | deadline_missed | - | 4.600 | 2.135 | 4.605 | 60.284 | 0.749 | 80 | none | - |
| 20 | 70 | 1.40 | success | deadline_missed | - | 4.660 | 1.694 | 3.630 | 39.983 | 0.711 | 80.0 | none | - |
| 20 | 75 | 1.50 | success | feasible | 0.879 | 4.740 | 1.759 | 3.622 | 19.271 | 0.799 | 80 | none | - |
| 30 | 5 | 0.15 | success | nonfinite_convergence | - | - | 0.255 | 0.316 | 2.063 | 0.788 | 72.4 | none | - |
| 30 | 10 | 0.30 | aborted | failed:unexpected_error | - | - | 0.582 | 1.094 | 1.300 | 0.800 | 78.4 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 15 | 0.45 | aborted | failed:unexpected_error | - | - | 0.537 | 0.966 | 1.211 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 20 | 0.60 | aborted | failed:unexpected_error | - | - | 0.883 | 1.196 | 6.424 | 0.800 | 72.8 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 25 | 0.75 | aborted | failed:unexpected_error | - | - | 0.573 | 0.881 | 1.023 | 0.800 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 30 | 0.90 | aborted | failed:unexpected_error | - | - | 0.814 | 1.077 | 5.997 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 35 | 1.05 | success | feasible | 0.493 | 4.170 | 0.970 | 2.157 | 12.012 | 0.800 | 75.7 | none | - |
| 30 | 40 | 1.20 | aborted | failed:unexpected_error | - | - | 1.020 | 1.941 | 4.224 | 0.800 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 30 | 45 | 1.35 | success | feasible | 0.736 | 4.410 | 1.242 | 2.754 | 18.046 | 0.644 | 76.0 | none | - |
| 30 | 50 | 1.50 | success | deadline_missed | - | 4.650 | 1.736 | 4.841 | 61.374 | 0.781 | 80 | none | - |
| 30 | 55 | 1.65 | success | deadline_missed | - | 4.770 | 2.174 | 6.850 | 30.442 | 0.800 | 76.9 | none | - |
| 30 | 60 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 1.926 | 3.255 | 43.968 | 0.800 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 30 | 65 | 1.95 | aborted | failed:early_abort_slow_convergence | - | - | 0.658 | 0.823 | 1.140 | 0.800 | 77.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 30 | 70 | 2.10 | success | deadline_missed | - | 5.580 | 1.789 | 3.631 | 43.402 | 0.785 | 77.3 | none | - |
| 30 | 75 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 2.202 | 5.627 | 13.663 | 0.699 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 40 | 5 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 0.487 | 1.489 | 6.771 | 0.793 | 71.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.80s exceeded cutoff=5.77s |
| 40 | 10 | 0.40 | aborted | failed:unexpected_error | - | - | 0.542 | 0.834 | 1.213 | 0.800 | 36.2 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 40 | 15 | 0.60 | aborted | failed:unexpected_error | - | - | 0.639 | 0.973 | 1.246 | 0.800 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 40 | 20 | 0.80 | aborted | failed:unexpected_error | - | - | 0.824 | 1.319 | 1.520 | 0.800 | 67.8 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 40 | 25 | 1 | aborted | failed:unexpected_error | - | - | 1.047 | 1.939 | 4.335 | 0.800 | 70.2 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 40 | 30 | 1.20 | success | feasible | 0.596 | 4.320 | 1.126 | 2.197 | 19.029 | 0.753 | 68.4 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.700 | 4.440 | 1.144 | 2.095 | 11.584 | 0.670 | 72.1 | none | - |
| 40 | 40 | 1.60 | aborted | failed:unexpected_error | - | - | 1.907 | 5.256 | 11.583 | 0.800 | 11.3 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 40 | 45 | 1.80 | success | feasible | 0.864 | 5 | 1.612 | 3.364 | 20.519 | 0.800 | 68.3 | none | - |
| 40 | 50 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 1.544 | 3.047 | 6.522 | 0.798 | 70.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 40 | 55 | 2.20 | aborted | failed:early_abort_slow_convergence | - | - | 1.424 | 2.211 | 4.598 | 0.745 | 68.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 40 | 60 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 1.801 | 3.652 | 5.301 | 0.785 | 69.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 40 | 65 | 2.60 | success | feasible | 1 | 6.360 | 3.357 | 10.232 | 24.235 | 0.800 | 68.2 | none | - |
| 40 | 70 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 1.913 | 3.519 | 11.303 | 0.799 | 69.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 40 | 75 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 2.256 | 3.930 | 11.994 | 0.798 | 68.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 50 | 5 | 0.25 | success | nonfinite_convergence | - | - | 2.454 | 8.289 | 23.276 | 0.662 | 7.1 | none | - |
| 50 | 10 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.646 | 1.489 | 7.037 | 0.733 | 23.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 50 | 15 | 0.75 | aborted | failed:unexpected_error | - | - | 0.687 | 1.244 | 2.045 | 0.800 | 62.7 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 50 | 20 | 1 | success | feasible | 0.214 | 4.050 | 0.953 | 1.767 | 28.402 | 0.800 | 62.7 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.129 | 3.900 | 1.177 | 2.514 | 19.773 | 0.572 | 63.1 | none | - |
| 50 | 30 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 1.068 | 1.594 | 9.628 | 0.719 | 62.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 50 | 35 | 1.75 | aborted | failed:unexpected_error | - | - | 1.030 | 1.250 | 1.478 | 0.800 | 37.8 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 50 | 40 | 2 | success | deadline_missed | - | 5.200 | 2.132 | 5.837 | 65.617 | 0.788 | 62.8 | none | - |
| 50 | 45 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 1.994 | 4.723 | 10.206 | 0.797 | 62.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 50 | 50 | 2.50 | aborted | failed:early_abort_slow_convergence | - | - | 1.656 | 2.829 | 8.537 | 0.800 | 62.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 50 | 55 | 2.75 | aborted | failed:early_abort_slow_convergence | - | - | 1.579 | 2.660 | 4.589 | 0.800 | 62.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 50 | 60 | 3 | aborted | failed:unexpected_error | - | - | 2.172 | 4.262 | 5.574 | 0.800 | 36.9 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 50 | 65 | 3.25 | aborted | failed:unexpected_error | - | - | 1.429 | 2.157 | 2.236 | 0.800 | 36.8 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 50 | 70 | 3.50 | aborted | failed:unexpected_error | - | - | 2.475 | 3.978 | 5.932 | 0.800 | 11.1 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 50 | 75 | 3.75 | aborted | failed:unexpected_error | - | - | 3.268 | 5.736 | 12.411 | 0.800 | 14.7 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 60 | 5 | 0.30 | aborted | failed:unexpected_error | - | - | 0.353 | 0.453 | 0.485 | 0.800 | 32.5 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 60 | 10 | 0.60 | aborted | failed:unexpected_error | - | - | 0.759 | 1.482 | 2.871 | 0.827 | 53.2 | unexpected_error | early_abort_cart_limit: cart_pos=0.827m exceeded limit=0.800m |
| 60 | 15 | 0.90 | success | feasible | 0.050 | 3.960 | 0.597 | 1.032 | 3.593 | 0.800 | 55.4 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.271 | 4.140 | 0.835 | 1.972 | 5.882 | 0.667 | 56.3 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0.436 | 4.200 | 1.003 | 2.559 | 5.975 | 0.771 | 56.5 | none | - |
| 60 | 30 | 1.80 | aborted | failed:unexpected_error | - | - | 0.894 | 1.142 | 2.435 | 0.800 | 23.4 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 60 | 35 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 0.907 | 1.270 | 1.661 | 0.800 | 55.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 60 | 40 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 1.605 | 3.206 | 9.384 | 0.800 | 56.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 60 | 45 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 1.626 | 2.659 | 7.499 | 0.800 | 56.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 60 | 50 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 1.986 | 3.862 | 11.615 | 0.796 | 56.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.82s exceeded cutoff=5.77s |
| 60 | 55 | 3.30 | aborted | failed:early_abort_slow_convergence | - | - | 1.704 | 2.767 | 4.249 | 0.793 | 56.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 60 | 60 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 0.990 | 1.131 | 1.436 | 0.795 | 56.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 60 | 65 | 3.90 | aborted | failed:unexpected_error | - | - | 2.293 | 4.011 | 4.268 | 0.800 | 5.7 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 60 | 70 | 4.20 | aborted | failed:unexpected_error | - | - | 2.766 | 5.831 | 6.387 | 0.800 | 23.5 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 60 | 75 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 2.390 | 4.126 | 7.211 | 0.797 | 37.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.92s exceeded cutoff=4.90s |
| 70 | 5 | 0.35 | aborted | failed:unexpected_error | - | - | 0.407 | 0.538 | 0.576 | 0.800 | 33.3 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 70 | 10 | 0.70 | aborted | failed:unexpected_error | - | - | 0.727 | 1.018 | 3.505 | 0.800 | 48.9 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 70 | 15 | 1.05 | success | feasible | 0.207 | 3.990 | 1.135 | 3.391 | 14.949 | 0.721 | 51.7 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.243 | 4.130 | 1.142 | 2.340 | 24.923 | 0.681 | 52.0 | none | - |
| 70 | 25 | 1.75 | aborted | failed:unexpected_error | - | - | 1.083 | 1.679 | 2.666 | 0.800 | 23.0 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 30 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 1.635 | 3.691 | 6.955 | 0.800 | 52.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.81s exceeded cutoff=5.77s |
| 70 | 35 | 2.45 | aborted | failed:unexpected_error | - | - | 1.675 | 2.259 | 5.585 | 0.800 | 9.1 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 40 | 2.80 | aborted | failed:unexpected_error | - | - | 1.876 | 3.864 | 6.884 | 0.800 | 21.6 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 45 | 3.15 | aborted | failed:unexpected_error | - | - | 2.010 | 3.923 | 7.209 | 0.800 | 22.9 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 50 | 3.50 | aborted | failed:unexpected_error | - | - | 3.202 | 9.131 | 19.197 | 0.800 | 22.6 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 55 | 3.85 | aborted | failed:unexpected_error | - | - | 1.886 | 2.989 | 3.494 | 0.800 | 5.1 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 70 | 60 | 4.20 | aborted | failed:unexpected_error | - | - | 3.240 | 8.734 | 11.293 | 0.800 | 21.1 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 65 | 4.55 | aborted | failed:unexpected_error | - | - | 2.485 | 3.632 | 6.406 | 0.800 | 22.0 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 70 | 70 | 4.90 | aborted | failed:early_abort_slow_convergence | - | - | 3.778 | 8.118 | 20.369 | 0.800 | 22.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.97s exceeded cutoff=4.90s |
| 70 | 75 | 5.25 | aborted | failed:unexpected_error | - | - | 3.388 | 4.862 | 6.375 | 0.800 | 23.0 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 80 | 5 | 0.40 | aborted | failed:unexpected_error | - | - | 0.398 | 0.476 | 0.480 | 0.800 | 21.2 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 80 | 10 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 0.869 | 2.096 | 8.619 | 0.410 | 11.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.84s exceeded cutoff=5.77s |
| 80 | 15 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 0.870 | 1.504 | 3.882 | 0.431 | 20.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.84s exceeded cutoff=5.77s |
| 80 | 20 | 1.60 | aborted | failed:early_abort_slow_convergence | - | - | 1.095 | 2.171 | 3.643 | 0.741 | 20.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.96s exceeded cutoff=4.90s |
| 80 | 25 | 2 | aborted | failed:unexpected_error | - | - | 1.380 | 2.210 | 2.632 | 0.800 | 6.3 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 30 | 2.40 | aborted | failed:unexpected_error | - | - | 1.542 | 3.331 | 3.414 | 0.800 | 17.9 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 35 | 2.80 | aborted | failed:unexpected_error | - | - | 1.414 | 2.019 | 2.138 | 0.800 | 20.3 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 40 | 3.20 | aborted | failed:early_abort_slow_convergence | - | - | 1.598 | 2.363 | 3.121 | 0.800 | 21.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.96s exceeded cutoff=4.90s |
| 80 | 45 | 3.60 | aborted | failed:unexpected_error | - | - | 4.364 | 9.479 | 32.206 | 0.800 | 21.5 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 50 | 4 | aborted | failed:early_abort_slow_convergence | - | - | 3.162 | 7.489 | 29.630 | 0.800 | 20.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.84s exceeded cutoff=5.77s |
| 80 | 55 | 4.40 | aborted | failed:unexpected_error | - | - | 2.614 | 4.743 | 13.793 | 0.800 | 21.3 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 60 | 4.80 | aborted | failed:unexpected_error | - | - | 2.143 | 2.822 | 4.635 | 0.800 | 21.4 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 80 | 65 | 5.20 | aborted | failed:early_abort_slow_convergence | - | - | 4.230 | 10.144 | 26.088 | 0.800 | 21.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.84s exceeded cutoff=5.77s |
| 80 | 70 | 5.60 | aborted | failed:unexpected_error | - | - | 2.434 | 3.522 | 5.831 | 0.800 | 21.5 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 80 | 75 | 6 | aborted | failed:unexpected_error | - | - | 1.707 | 1.978 | 2.071 | 0.800 | 19.5 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 5 | 0.45 | aborted | failed:unexpected_error | - | - | 0.230 | 0.304 | 0.334 | 0.800 | 18.8 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 90 | 10 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 0.766 | 1.371 | 2.085 | 0.370 | 11.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 90 | 15 | 1.35 | aborted | failed:early_abort_slow_convergence | - | - | 0.894 | 1.796 | 2.813 | 0.565 | 19.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 90 | 20 | 1.80 | aborted | failed:unexpected_error | - | - | 1.017 | 1.665 | 2.052 | 0.800 | 7.8 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 25 | 2.25 | aborted | failed:unexpected_error | - | - | 1.405 | 2.521 | 2.968 | 0.800 | 17.5 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 30 | 2.70 | aborted | failed:unexpected_error | - | - | 1.284 | 2.038 | 2.356 | 0.800 | 17.3 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 35 | 3.15 | aborted | failed:unexpected_error | - | - | 2.205 | 3.969 | 10.226 | 0.800 | 20.0 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 40 | 3.60 | aborted | failed:unexpected_error | - | - | 1.796 | 2.190 | 2.793 | 0.800 | 19.5 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 45 | 4.05 | aborted | failed:unexpected_error | - | - | 2.257 | 3.914 | 4.117 | 0.800 | 6.4 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 90 | 50 | 4.50 | aborted | failed:unexpected_error | - | - | 2.484 | 4.587 | 4.799 | 0.800 | 19.7 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 55 | 4.95 | aborted | failed:early_abort_slow_convergence | - | - | 2.827 | 5.299 | 7.737 | 0.800 | 20.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.95s exceeded cutoff=4.90s |
| 90 | 60 | 5.40 | aborted | failed:unexpected_error | - | - | 2.421 | 3.529 | 3.832 | 0.800 | 20.1 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 90 | 65 | 5.85 | aborted | failed:unexpected_error | - | - | 3.218 | 5.309 | 5.949 | 0.800 | 18.7 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 70 | 6.30 | aborted | failed:unexpected_error | - | - | 3.130 | 5.150 | 6.166 | 0.800 | 7.6 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 90 | 75 | 6.75 | aborted | failed:unexpected_error | - | - | 3.568 | 6.080 | 7.838 | 0.800 | 16.8 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 5 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.683 | 1.476 | 8.416 | 0.800 | 22.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
| 100 | 10 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 1.377 | 3.627 | 13.425 | 0.313 | 13.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.80s exceeded cutoff=5.77s |
| 100 | 15 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.969 | 1.664 | 2.941 | 0.650 | 18.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
| 100 | 20 | 2 | aborted | failed:unexpected_error | - | - | 1.736 | 5.527 | 9.509 | 0.800 | 11.1 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 25 | 2.50 | aborted | failed:unexpected_error | - | - | 1.851 | 4.594 | 7.197 | 0.800 | 15.9 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 30 | 3 | aborted | failed:unexpected_error | - | - | 1.303 | 1.606 | 1.762 | 0.800 | 18.1 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 35 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 2.474 | 4.620 | 18.062 | 0.800 | 18.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
| 100 | 40 | 4 | aborted | failed:unexpected_error | - | - | 2.704 | 6.026 | 13.002 | 0.800 | 18.0 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 45 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 4.102 | 15.200 | 22.258 | 0.800 | 18.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
| 100 | 50 | 5 | success | nonfinite_convergence | - | - | 4.286 | 12.963 | 26.726 | 0.800 | 18.7 | none | - |
| 100 | 55 | 5.50 | aborted | failed:unexpected_error | - | - | 2.397 | 3.752 | 3.898 | 0.800 | 18.8 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 100 | 60 | 6 | aborted | failed:unexpected_error | - | - | 2.896 | 3.543 | 3.546 | 0.800 | 17.4 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 65 | 6.50 | aborted | failed:unexpected_error | - | - | 10.115 | 34.161 | 53.894 | 0.800 | 6.9 | unexpected_error | early_abort_cart_limit: cart_pos=-0.800m exceeded limit=0.800m |
| 100 | 70 | 7 | aborted | failed:unexpected_error | - | - | 7.765 | 24.621 | 28.181 | 0.800 | 18.6 | unexpected_error | early_abort_cart_limit: cart_pos=0.800m exceeded limit=0.800m |
| 100 | 75 | 7.50 | aborted | failed:early_abort_slow_convergence | - | - | 3.378 | 5.985 | 9.306 | 0.800 | 18.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.00s exceeded cutoff=4.90s |
