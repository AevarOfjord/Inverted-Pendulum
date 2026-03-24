# Control-Interval Sweep Summary for 1 Pendulum (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 37 / 28 / 27
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 70 ms / H=15
- Feasibility context: feasible
- Control interval: 70 ms, Horizon: 15 (1.05 s)
- Score: 0
- Convergence time: 4.130 s
- Avg / P95 / Max solve: 0.422 / 0.792 / 1.641 ms
- Cart max displacement: 0.757 m
- Max force: 50 N

## Why This Won

- Ranked from 27 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 70 ms / H=15 with max solve time 1.641 ms.
- Smallest cart displacement among converged rows: 70 ms / H=20 with cart max 0.682 m.
- Feasible coverage is 0.180 of the explored grid; relaxed-feasible coverage is 0.180.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms / H=15 | feasible | 0 | 4.130 | 0.422 | 0.792 | 1.641 | 0.757 | 50 |
| 2 | 70 ms / H=20 | feasible | 0.062 | 4.200 | 0.653 | 1.281 | 11.472 | 0.682 | 50 |
| 3 | 70 ms / H=10 | feasible | 0.135 | 4.270 | 0.591 | 1.807 | 13.906 | 1 | 50 |
| 4 | 50 ms / H=20 | feasible | 0.144 | 4.400 | 0.411 | 0.780 | 2.938 | 0.940 | 50.0 |
| 5 | 60 ms / H=25 | feasible | 0.240 | 4.560 | 0.482 | 0.819 | 7.302 | 0.768 | 50 |
| 6 | 50 ms / H=25 | feasible | 0.260 | 4.400 | 0.713 | 1.621 | 7.722 | 0.687 | 50 |
| 7 | 30 ms / H=30 | feasible | 0.265 | 4.470 | 0.477 | 0.888 | 6.017 | 1 | 50 |
| 8 | 60 ms / H=20 | feasible | 0.275 | 4.560 | 0.595 | 1.131 | 13.300 | 0.814 | 50 |

## Failure / Exclusion Breakdown

- `failed_run`: 113
- `nonfinite_convergence`: 9
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 1
- `feasible`: 27

## Best By Specialty

- Fastest convergence: 70 ms / H=15 (4.130 s)
- Lowest P95 solve time: 50 ms / H=20 (0.780 ms)
- Smallest cart displacement: 70 ms / H=20 (0.682 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=25 | nonfinite_convergence | - | - | 1.447 | 1 |
| 20 | 20 ms / H=45 | feasible | 0.465 | 4.540 | 1.453 | 1 |
| 30 | 30 ms / H=30 | feasible | 0.265 | 4.470 | 0.888 | 1 |
| 40 | 40 ms / H=25 | feasible | 0.365 | 4.600 | 1.010 | 1 |
| 50 | 50 ms / H=20 | feasible | 0.144 | 4.400 | 0.780 | 0.940 |
| 60 | 60 ms / H=25 | feasible | 0.240 | 4.560 | 0.819 | 0.768 |
| 70 | 70 ms / H=15 | feasible | 0 | 4.130 | 0.792 | 0.757 |
| 80 | 80 ms / H=75 | nonfinite_convergence | - | - | 2.831 | 1 |
| 90 | 90 ms / H=5 | nonfinite_convergence | - | - | 6.404 | 1.000 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 30 ms / H=5 | nonfinite_convergence | - | - | 0.395 | 0.990 |
| 10 | 70 ms / H=10 | feasible | 0.135 | 4.270 | 1.807 | 1 |
| 15 | 70 ms / H=15 | feasible | 0 | 4.130 | 0.792 | 0.757 |
| 20 | 70 ms / H=20 | feasible | 0.062 | 4.200 | 1.281 | 0.682 |
| 25 | 60 ms / H=25 | feasible | 0.240 | 4.560 | 0.819 | 0.768 |
| 30 | 30 ms / H=30 | feasible | 0.265 | 4.470 | 0.888 | 1 |
| 35 | 30 ms / H=35 | feasible | 0.560 | 4.680 | 1.194 | 1 |
| 40 | 30 ms / H=40 | feasible | 0.513 | 4.680 | 1.046 | 0.864 |
| 45 | 20 ms / H=45 | feasible | 0.465 | 4.540 | 1.453 | 1 |
| 50 | 20 ms / H=50 | feasible | 0.538 | 4.600 | 1.161 | 1 |
| 55 | 20 ms / H=55 | feasible | 0.669 | 4.740 | 1.423 | 1 |
| 60 | 20 ms / H=60 | feasible | 0.733 | 4.800 | 1.700 | 0.924 |
| 65 | 50 ms / H=65 | feasible | 0.892 | 6.800 | 2.415 | 0.984 |
| 70 | 20 ms / H=70 | feasible | 0.654 | 4.900 | 0.606 | 0.767 |
| 75 | 20 ms / H=75 | feasible | 0.892 | 4.960 | 1.953 | 0.796 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:early_abort_slow_convergence | - | - | 0.161 | 0.320 | 1.667 | 0.991 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.27s exceeded cutoff=5.27s |
| 10 | 10 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 0.288 | 0.538 | 19.007 | 0.983 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.96s exceeded cutoff=5.95s |
| 10 | 15 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 0.294 | 0.604 | 6.375 | 0.968 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.96s exceeded cutoff=5.95s |
| 10 | 20 | 0.20 | aborted | failed:unexpected_error | - | - | 0.349 | 0.695 | 1.411 | 1.000 | 34.9 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 25 | 0.25 | success | nonfinite_convergence | - | - | 0.567 | 1.447 | 8.577 | 1 | 50 | none | - |
| 10 | 30 | 0.30 | aborted | failed:unexpected_error | - | - | 0.372 | 0.783 | 1.054 | 1 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 35 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 0.822 | 1.590 | 32.133 | 0.986 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.14s exceeded cutoff=5.13s |
| 10 | 40 | 0.40 | aborted | failed:unexpected_error | - | - | 1.337 | 4.876 | 21.115 | 1 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 45 | 0.45 | aborted | failed:unexpected_error | - | - | 4.066 | 10.545 | 111.011 | 1.000 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 50 | 0.50 | aborted | failed:unexpected_error | - | - | 0.860 | 1.458 | 3.432 | 1.000 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 55 | 0.55 | aborted | failed:unexpected_error | - | - | 1.680 | 4.136 | 32.711 | 1 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 60 | 0.60 | aborted | failed:unexpected_error | - | - | 2.996 | 10.202 | 42.156 | 1.000 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 65 | 0.65 | aborted | failed:unexpected_error | - | - | 1.442 | 3.131 | 12.283 | 1.006 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.006m exceeded limit=1.000m |
| 10 | 70 | 0.70 | aborted | failed:unexpected_error | - | - | 2.004 | 6.464 | 22.093 | 1 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 75 | 0.75 | aborted | failed:unexpected_error | - | - | 1.907 | 4.664 | 11.670 | 1.000 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 5 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 0.204 | 0.456 | 1.863 | 0.986 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.42s exceeded cutoff=5.40s |
| 20 | 10 | 0.20 | aborted | failed:unexpected_error | - | - | 0.222 | 0.484 | 0.814 | 1.000 | 15.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 15 | 0.30 | aborted | failed:unexpected_error | - | - | 0.317 | 0.636 | 2.827 | 1 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 20 | 0.40 | aborted | failed:unexpected_error | - | - | 0.381 | 0.708 | 0.967 | 1.000 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 25 | 0.50 | aborted | failed:unexpected_error | - | - | 0.424 | 0.840 | 1.039 | 1.000 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 30 | 0.60 | aborted | failed:unexpected_error | - | - | 0.445 | 0.711 | 1.135 | 1 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 35 | 0.70 | aborted | failed:unexpected_error | - | - | 1.010 | 1.881 | 11.274 | 1.000 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 40 | 0.80 | aborted | failed:unexpected_error | - | - | 0.793 | 1.418 | 3.754 | 1 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 45 | 0.90 | success | feasible | 0.465 | 4.540 | 0.708 | 1.453 | 13.644 | 1 | 50 | none | - |
| 20 | 50 | 1 | success | feasible | 0.538 | 4.600 | 0.601 | 1.161 | 4.224 | 1 | 50 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.669 | 4.740 | 0.720 | 1.423 | 5.435 | 1 | 50 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.733 | 4.800 | 0.887 | 1.700 | 11.920 | 0.924 | 50 | none | - |
| 20 | 65 | 1.30 | success | deadline_missed | - | 5.060 | 1.572 | 5.116 | 27.350 | 0.932 | 50 | none | - |
| 20 | 70 | 1.40 | success | feasible | 0.654 | 4.900 | 0.447 | 0.606 | 2.836 | 0.767 | 50 | none | - |
| 20 | 75 | 1.50 | success | feasible | 0.892 | 4.960 | 1.007 | 1.953 | 10.201 | 0.796 | 50 | none | - |
| 30 | 5 | 0.15 | success | nonfinite_convergence | - | - | 0.205 | 0.395 | 4.319 | 0.990 | 50 | none | - |
| 30 | 10 | 0.30 | aborted | failed:unexpected_error | - | - | 0.354 | 0.615 | 2.077 | 1 | 50.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 30 | 15 | 0.45 | aborted | failed:unexpected_error | - | - | 0.372 | 0.853 | 1.154 | 1.000 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 30 | 20 | 0.60 | aborted | failed:unexpected_error | - | - | 0.349 | 0.695 | 0.824 | 1.000 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 30 | 25 | 0.75 | aborted | failed:unexpected_error | - | - | 0.829 | 1.154 | 8.592 | 1.000 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 30 | 30 | 0.90 | success | feasible | 0.265 | 4.470 | 0.477 | 0.888 | 6.017 | 1 | 50 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.560 | 4.680 | 0.609 | 1.194 | 4.169 | 1 | 50 | none | - |
| 30 | 40 | 1.20 | success | feasible | 0.513 | 4.680 | 0.573 | 1.046 | 8.985 | 0.864 | 50 | none | - |
| 30 | 45 | 1.35 | success | feasible | 0.750 | 4.950 | 0.562 | 1.137 | 4.532 | 0.821 | 50 | none | - |
| 30 | 50 | 1.50 | success | feasible | 0.765 | 4.830 | 0.903 | 1.950 | 25.424 | 0.795 | 50 | none | - |
| 30 | 55 | 1.65 | success | feasible | 0.854 | 5.130 | 0.724 | 1.441 | 4.833 | 0.926 | 50 | none | - |
| 30 | 60 | 1.80 | aborted | failed:unexpected_error | - | - | 2.674 | 10.969 | 17.688 | 1.000 | 28.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 30 | 65 | 1.95 | aborted | failed:unexpected_error | - | - | 1.259 | 2.867 | 6.780 | 1.000 | 30.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 30 | 70 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 3.157 | 10.628 | 57.387 | 1.000 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.13s |
| 30 | 75 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 1.150 | 2.102 | 24.949 | 0.895 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.13s |
| 40 | 5 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 0.207 | 0.367 | 1.589 | 1.000 | 41.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.28s exceeded cutoff=5.27s |
| 40 | 10 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 0.357 | 0.828 | 2.537 | 0.981 | 50.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.40s |
| 40 | 15 | 0.60 | aborted | failed:unexpected_error | - | - | 0.388 | 0.715 | 0.809 | 1 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 40 | 20 | 0.80 | aborted | failed:unexpected_error | - | - | 0.372 | 0.778 | 1.051 | 1 | 50.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 40 | 25 | 1 | success | feasible | 0.365 | 4.600 | 0.530 | 1.010 | 3.695 | 1 | 50.0 | none | - |
| 40 | 30 | 1.20 | success | feasible | 0.388 | 4.600 | 0.578 | 1.035 | 4.875 | 0.857 | 50.0 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.746 | 5 | 0.643 | 1.227 | 2.488 | 0.816 | 50 | none | - |
| 40 | 40 | 1.60 | success | feasible | 0.606 | 4.800 | 0.806 | 1.432 | 6.551 | 0.899 | 50.0 | none | - |
| 40 | 45 | 1.80 | aborted | failed:unexpected_error | - | - | 0.805 | 1.411 | 1.599 | 1.000 | 38.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 40 | 50 | 2 | aborted | failed:unexpected_error | - | - | 0.899 | 1.463 | 1.578 | 1.000 | 39.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 40 | 55 | 2.20 | aborted | failed:early_abort_slow_convergence | - | - | 0.842 | 1.529 | 3.263 | 0.882 | 50.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.56s exceeded cutoff=5.56s |
| 40 | 60 | 2.40 | aborted | failed:unexpected_error | - | - | 1.308 | 1.974 | 2.152 | 1.000 | 37.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 40 | 65 | 2.60 | aborted | failed:early_abort_slow_convergence | - | - | 0.963 | 1.420 | 2.185 | 0.937 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.13s |
| 40 | 70 | 2.80 | aborted | failed:unexpected_error | - | - | 3.618 | 16.834 | 20.760 | 1.000 | 36.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 40 | 75 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 0.762 | 0.891 | 1.686 | 1.000 | 50.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.13s |
| 50 | 5 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 0.274 | 0.435 | 5.401 | 0.866 | 7.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.45s exceeded cutoff=5.40s |
| 50 | 10 | 0.50 | success | nonfinite_convergence | - | - | 0.293 | 0.597 | 1.732 | 0.937 | 22.0 | none | - |
| 50 | 15 | 0.75 | aborted | failed:unexpected_error | - | - | 0.467 | 0.765 | 2.670 | 1.000 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 50 | 20 | 1 | success | feasible | 0.144 | 4.400 | 0.411 | 0.780 | 2.938 | 0.940 | 50.0 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.260 | 4.400 | 0.713 | 1.621 | 7.722 | 0.687 | 50 | none | - |
| 50 | 30 | 1.50 | success | feasible | 0.542 | 4.800 | 0.644 | 1.140 | 5.640 | 0.808 | 50.0 | none | - |
| 50 | 35 | 1.75 | aborted | failed:unexpected_error | - | - | 0.630 | 1.064 | 1.170 | 1.000 | 34.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 40 | 2 | aborted | failed:unexpected_error | - | - | 0.933 | 1.900 | 2.607 | 1.000 | 37.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 45 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 0.778 | 1.303 | 3.649 | 0.939 | 50.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.60s exceeded cutoff=5.56s |
| 50 | 50 | 2.50 | aborted | failed:unexpected_error | - | - | 0.969 | 1.696 | 2.432 | 1.000 | 32.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 55 | 2.75 | aborted | failed:unexpected_error | - | - | 1.075 | 1.694 | 2.965 | 1.000 | 37.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 60 | 3 | success | feasible | 0.873 | 6.850 | 1.018 | 1.842 | 5.006 | 1.000 | 50.0 | none | - |
| 50 | 65 | 3.25 | success | feasible | 0.892 | 6.800 | 1.317 | 2.415 | 32.019 | 0.984 | 50.0 | none | - |
| 50 | 70 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 1.477 | 2.583 | 11.621 | 0.975 | 50.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.45s exceeded cutoff=5.40s |
| 50 | 75 | 3.75 | aborted | failed:early_abort_slow_convergence | - | - | 1.451 | 2.341 | 3.423 | 0.972 | 50.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.30s exceeded cutoff=5.27s |
| 60 | 5 | 0.30 | aborted | failed:unexpected_error | - | - | 0.355 | 1.094 | 2.072 | 1.000 | 37.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 10 | 0.60 | aborted | failed:unexpected_error | - | - | 0.370 | 0.591 | 1.520 | 1 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 15 | 0.90 | success | feasible | 0.312 | 4.380 | 1.089 | 3.212 | 22.182 | 1 | 50.0 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.275 | 4.560 | 0.595 | 1.131 | 13.300 | 0.814 | 50 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0.240 | 4.560 | 0.482 | 0.819 | 7.302 | 0.768 | 50 | none | - |
| 60 | 30 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 0.632 | 1.154 | 1.660 | 0.964 | 24.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.20s |
| 60 | 35 | 2.10 | success | nonfinite_convergence | - | - | 0.836 | 1.468 | 7.004 | 0.999 | 50 | none | - |
| 60 | 40 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 1.274 | 2.685 | 13.837 | 1.000 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.00s exceeded cutoff=5.95s |
| 60 | 45 | 2.70 | aborted | failed:unexpected_error | - | - | 3.709 | 15.640 | 20.275 | 1 | 19.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 60 | 50 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 0.938 | 1.551 | 2.728 | 0.878 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.13s |
| 60 | 55 | 3.30 | aborted | failed:early_abort_slow_convergence | - | - | 1.855 | 3.978 | 18.769 | 0.913 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.13s |
| 60 | 60 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 1.109 | 1.895 | 2.306 | 0.889 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.13s |
| 60 | 65 | 3.90 | aborted | failed:early_abort_slow_convergence | - | - | 1.644 | 3.497 | 22.493 | 1.000 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.00s exceeded cutoff=5.95s |
| 60 | 70 | 4.20 | aborted | failed:unexpected_error | - | - | 1.315 | 2.087 | 2.363 | 1 | 9.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 75 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 3.732 | 12.902 | 57.167 | 0.922 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.13s |
| 70 | 5 | 0.35 | aborted | failed:unexpected_error | - | - | 0.256 | 0.431 | 0.457 | 1.000 | 23.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 10 | 0.70 | success | feasible | 0.135 | 4.270 | 0.591 | 1.807 | 13.906 | 1 | 50 | none | - |
| 70 | 15 | 1.05 | success | feasible | 0 | 4.130 | 0.422 | 0.792 | 1.641 | 0.757 | 50 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.062 | 4.200 | 0.653 | 1.281 | 11.472 | 0.682 | 50 | none | - |
| 70 | 25 | 1.75 | aborted | failed:unexpected_error | - | - | 0.682 | 1.519 | 1.685 | 1.000 | 21.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 30 | 2.10 | success | nonfinite_convergence | - | - | 0.724 | 1.310 | 1.772 | 0.955 | 50 | none | - |
| 70 | 35 | 2.45 | aborted | failed:unexpected_error | - | - | 0.912 | 1.625 | 2.116 | 1.000 | 20.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 40 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 0.967 | 1.741 | 3.713 | 1.000 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.40s |
| 70 | 45 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 1.114 | 2.217 | 3.125 | 1.000 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.25s exceeded cutoff=5.20s |
| 70 | 50 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 1.292 | 2.122 | 5.231 | 1.000 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.18s exceeded cutoff=5.13s |
| 70 | 55 | 3.85 | aborted | failed:unexpected_error | - | - | 2.425 | 9.561 | 15.600 | 1.000 | 20.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 60 | 4.20 | aborted | failed:unexpected_error | - | - | 1.573 | 2.540 | 4.891 | 1.000 | 23.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 65 | 4.55 | success | nonfinite_convergence | - | - | 3.370 | 9.555 | 34.530 | 0.997 | 50 | none | - |
| 70 | 70 | 4.90 | aborted | failed:early_abort_slow_convergence | - | - | 1.410 | 2.323 | 2.705 | 1.000 | 24.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.32s exceeded cutoff=5.27s |
| 70 | 75 | 5.25 | success | nonfinite_convergence | - | - | 1.649 | 2.656 | 7.501 | 0.999 | 50 | none | - |
| 80 | 5 | 0.40 | aborted | failed:unexpected_error | - | - | 1.105 | 4.332 | 5.928 | 1.000 | 29.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 80 | 10 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 0.548 | 1.151 | 7.020 | 0.616 | 10.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.00s exceeded cutoff=5.95s |
| 80 | 15 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 0.551 | 0.956 | 1.803 | 0.480 | 20.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.40s |
| 80 | 20 | 1.60 | aborted | failed:early_abort_slow_convergence | - | - | 0.309 | 0.363 | 0.395 | 0.741 | 20.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
| 80 | 25 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 0.567 | 1.081 | 1.697 | 0.885 | 20.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.00s exceeded cutoff=5.95s |
| 80 | 30 | 2.40 | aborted | failed:unexpected_error | - | - | 3.993 | 14.964 | 42.786 | 1.000 | 13.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 35 | 2.80 | aborted | failed:unexpected_error | - | - | 0.966 | 1.259 | 1.267 | 1.000 | 19.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 40 | 3.20 | aborted | failed:unexpected_error | - | - | 1.411 | 3.218 | 10.515 | 1.000 | 21.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 45 | 3.60 | aborted | failed:unexpected_error | - | - | 1.073 | 1.735 | 2.049 | 1.000 | 20.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 50 | 4 | aborted | failed:unexpected_error | - | - | 1.358 | 2.180 | 7.308 | 1.000 | 18.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 55 | 4.40 | aborted | failed:unexpected_error | - | - | 1.354 | 2.379 | 2.429 | 1.000 | 20.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 60 | 4.80 | aborted | failed:unexpected_error | - | - | 0.720 | 1.147 | 2.222 | 1.000 | 21.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 65 | 5.20 | aborted | failed:unexpected_error | - | - | 1.575 | 2.483 | 2.648 | 1.000 | 21.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 70 | 5.60 | aborted | failed:early_abort_slow_convergence | - | - | 2.482 | 5.950 | 13.712 | 1.000 | 21.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.40s |
| 80 | 75 | 6 | success | nonfinite_convergence | - | - | 1.611 | 2.831 | 3.896 | 1 | 21.4 | none | - |
| 90 | 5 | 0.45 | success | nonfinite_convergence | - | - | 2.287 | 6.404 | 35.127 | 1.000 | 23.4 | none | - |
| 90 | 10 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 0.415 | 0.816 | 1.069 | 0.577 | 11.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.13s |
| 90 | 15 | 1.35 | aborted | failed:early_abort_slow_convergence | - | - | 0.300 | 0.347 | 0.388 | 0.565 | 19.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.13s |
| 90 | 20 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 0.629 | 1.166 | 1.382 | 0.838 | 19.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.20s |
| 90 | 25 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 0.880 | 1.409 | 3.349 | 1.000 | 18.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.49s exceeded cutoff=5.40s |
| 90 | 30 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 2.684 | 8.292 | 48.862 | 1 | 17.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.13s |
| 90 | 35 | 3.15 | aborted | failed:unexpected_error | - | - | 1.054 | 2.134 | 2.430 | 1.000 | 19.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 40 | 3.60 | aborted | failed:unexpected_error | - | - | 1.013 | 1.732 | 1.840 | 1.000 | 19.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 45 | 4.05 | aborted | failed:unexpected_error | - | - | 2.197 | 5.840 | 12.733 | 1.000 | 19.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 50 | 4.50 | aborted | failed:unexpected_error | - | - | 1.887 | 3.090 | 13.895 | 1.000 | 18.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 55 | 4.95 | aborted | failed:unexpected_error | - | - | 2.089 | 4.996 | 6.107 | 1.000 | 19.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 60 | 5.40 | aborted | failed:unexpected_error | - | - | 2.342 | 5.192 | 8.438 | 1.000 | 19.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 65 | 5.85 | aborted | failed:early_abort_slow_convergence | - | - | 1.900 | 4.418 | 6.313 | 1.000 | 20.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.03s exceeded cutoff=5.95s |
| 90 | 70 | 6.30 | aborted | failed:early_abort_slow_convergence | - | - | 2.132 | 3.433 | 4.305 | 1.000 | 19.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.13s |
| 90 | 75 | 6.75 | aborted | failed:early_abort_slow_convergence | - | - | 1.897 | 2.957 | 3.617 | 1 | 18.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.58s exceeded cutoff=5.56s |
| 100 | 5 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.161 | 0.221 | 0.279 | 1.000 | 20.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
| 100 | 10 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 0.736 | 2.489 | 3.495 | 0.459 | 13.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.00s exceeded cutoff=5.95s |
| 100 | 15 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.597 | 0.962 | 2.534 | 0.650 | 18.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.50s exceeded cutoff=5.40s |
| 100 | 20 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 0.540 | 0.873 | 1.036 | 0.930 | 18.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
| 100 | 25 | 2.50 | aborted | failed:unexpected_error | - | - | 1.508 | 4.175 | 8.282 | 1.000 | 17.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 30 | 3 | aborted | failed:unexpected_error | - | - | 2.030 | 1.820 | 20.063 | 1.000 | 17.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 35 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.626 | 0.691 | 0.832 | 1.000 | 18.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
| 100 | 40 | 4 | aborted | failed:unexpected_error | - | - | 2.268 | 6.200 | 18.461 | 1.000 | 17.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 45 | 4.50 | aborted | failed:unexpected_error | - | - | 1.490 | 3.513 | 5.107 | 1.000 | 17.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 50 | 5 | aborted | failed:unexpected_error | - | - | 1.501 | 2.317 | 4.965 | 1.000 | 18.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 55 | 5.50 | aborted | failed:unexpected_error | - | - | 1.801 | 2.414 | 16.600 | 1.000 | 18.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 60 | 6 | aborted | failed:early_abort_slow_convergence | - | - | 1.821 | 5.343 | 8.165 | 1.000 | 18.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.00s exceeded cutoff=5.95s |
| 100 | 65 | 6.50 | aborted | failed:unexpected_error | - | - | 1.981 | 3.060 | 3.334 | 1 | 15.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 100 | 70 | 7 | aborted | failed:unexpected_error | - | - | 2.303 | 3.627 | 3.975 | 1.000 | 17.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 75 | 7.50 | aborted | failed:early_abort_slow_convergence | - | - | 3.712 | 12.632 | 24.389 | 0.894 | 18.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
