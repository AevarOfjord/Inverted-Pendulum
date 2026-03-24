# Control-Interval Sweep Summary for 1 Pendulum (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 42 / 30 / 30
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 70 ms / H=15
- Feasibility context: feasible
- Control interval: 70 ms, Horizon: 15 (1.05 s)
- Score: 0
- Convergence time: 4.130 s
- Avg / P95 / Max solve: 0.401 / 0.660 / 2.163 ms
- Cart max displacement: 0.757 m
- Max force: 50 N

## Why This Won

- Ranked from 30 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 50 ms / H=20 with max solve time 1.227 ms.
- Smallest cart displacement among converged rows: 70 ms / H=20 with cart max 0.682 m.
- Feasible coverage is 0.200 of the explored grid; relaxed-feasible coverage is 0.200.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms / H=15 | feasible | 0 | 4.130 | 0.401 | 0.660 | 2.163 | 0.757 | 50 |
| 2 | 70 ms / H=10 | feasible | 0.059 | 4.270 | 0.390 | 0.695 | 4.799 | 1 | 50 |
| 3 | 70 ms / H=20 | feasible | 0.076 | 4.200 | 0.674 | 1.324 | 8.198 | 0.682 | 50 |
| 4 | 60 ms / H=15 | feasible | 0.114 | 4.380 | 0.411 | 0.813 | 8.045 | 1 | 50.0 |
| 5 | 50 ms / H=20 | feasible | 0.140 | 4.400 | 0.379 | 0.663 | 1.227 | 0.940 | 50.0 |
| 6 | 50 ms / H=25 | feasible | 0.181 | 4.400 | 0.593 | 1.140 | 3.954 | 0.687 | 50 |
| 7 | 60 ms / H=20 | feasible | 0.226 | 4.560 | 0.404 | 0.654 | 2.033 | 0.814 | 50 |
| 8 | 40 ms / H=25 | feasible | 0.348 | 4.600 | 0.524 | 0.924 | 3.075 | 1 | 50.0 |

## Failure / Exclusion Breakdown

- `failed_run`: 108
- `nonfinite_convergence`: 12
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 30

## Best By Specialty

- Fastest convergence: 70 ms / H=15 (4.130 s)
- Lowest P95 solve time: 60 ms / H=20 (0.654 ms)
- Smallest cart displacement: 70 ms / H=20 (0.682 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=15 | nonfinite_convergence | - | - | 0.492 | 0.968 |
| 20 | 20 ms / H=45 | feasible | 0.407 | 4.540 | 1.063 | 1 |
| 30 | 30 ms / H=30 | feasible | 0.362 | 4.470 | 1.493 | 1 |
| 40 | 40 ms / H=25 | feasible | 0.348 | 4.600 | 0.924 | 1 |
| 50 | 50 ms / H=20 | feasible | 0.140 | 4.400 | 0.663 | 0.940 |
| 60 | 60 ms / H=15 | feasible | 0.114 | 4.380 | 0.813 | 1 |
| 70 | 70 ms / H=15 | feasible | 0 | 4.130 | 0.660 | 0.757 |
| 80 | 80 ms / H=25 | nonfinite_convergence | - | - | 0.969 | 0.885 |
| 90 | 90 ms / H=5 | nonfinite_convergence | - | - | 1.987 | 1.000 |
| 100 | 100 ms / H=10 | nonfinite_convergence | - | - | 0.861 | 0.459 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 30 ms / H=5 | nonfinite_convergence | - | - | 0.306 | 0.990 |
| 10 | 70 ms / H=10 | feasible | 0.059 | 4.270 | 0.695 | 1 |
| 15 | 70 ms / H=15 | feasible | 0 | 4.130 | 0.660 | 0.757 |
| 20 | 70 ms / H=20 | feasible | 0.076 | 4.200 | 1.324 | 0.682 |
| 25 | 50 ms / H=25 | feasible | 0.181 | 4.400 | 1.140 | 0.687 |
| 30 | 30 ms / H=30 | feasible | 0.362 | 4.470 | 1.493 | 1 |
| 35 | 30 ms / H=35 | feasible | 0.440 | 4.680 | 0.835 | 1 |
| 40 | 40 ms / H=40 | feasible | 0.533 | 4.800 | 1.244 | 0.899 |
| 45 | 20 ms / H=45 | feasible | 0.407 | 4.540 | 1.063 | 1 |
| 50 | 20 ms / H=50 | feasible | 0.524 | 4.600 | 1.183 | 1 |
| 55 | 20 ms / H=55 | feasible | 0.652 | 4.740 | 1.637 | 1 |
| 60 | 20 ms / H=60 | feasible | 0.667 | 4.800 | 1.373 | 0.924 |
| 65 | 20 ms / H=65 | feasible | 0.762 | 4.840 | 1.496 | 0.842 |
| 70 | 20 ms / H=70 | feasible | 0.714 | 4.900 | 0.917 | 0.767 |
| 75 | 20 ms / H=75 | feasible | 0.855 | 4.960 | 1.785 | 0.796 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:early_abort_slow_convergence | - | - | 0.165 | 0.309 | 11.577 | 0.991 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.27s exceeded cutoff=5.27s |
| 10 | 10 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 0.201 | 0.378 | 2.759 | 0.983 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.96s exceeded cutoff=5.95s |
| 10 | 15 | 0.15 | success | nonfinite_convergence | - | - | 0.274 | 0.492 | 4.339 | 0.968 | 50 | none | - |
| 10 | 20 | 0.20 | aborted | failed:unexpected_error | - | - | 0.416 | 0.801 | 2.956 | 1.000 | 34.9 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 25 | 0.25 | success | nonfinite_convergence | - | - | 0.451 | 0.803 | 2.497 | 1 | 50 | none | - |
| 10 | 30 | 0.30 | aborted | failed:unexpected_error | - | - | 0.642 | 1.161 | 4.558 | 1 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 35 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 0.595 | 0.977 | 3.160 | 0.986 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.14s exceeded cutoff=5.13s |
| 10 | 40 | 0.40 | aborted | failed:unexpected_error | - | - | 0.999 | 1.405 | 13.233 | 1 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 45 | 0.45 | aborted | failed:unexpected_error | - | - | 0.804 | 1.590 | 2.762 | 1 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 50 | 0.50 | aborted | failed:unexpected_error | - | - | 1.015 | 1.825 | 6.550 | 1.000 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 55 | 0.55 | aborted | failed:unexpected_error | - | - | 1.226 | 3.025 | 11.991 | 1 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 60 | 0.60 | aborted | failed:unexpected_error | - | - | 1.005 | 1.699 | 3.296 | 1 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 65 | 0.65 | aborted | failed:unexpected_error | - | - | 1.505 | 3.564 | 8.109 | 1.006 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.006m exceeded limit=1.000m |
| 10 | 70 | 0.70 | aborted | failed:unexpected_error | - | - | 2.720 | 10.810 | 22.837 | 1 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 75 | 0.75 | aborted | failed:unexpected_error | - | - | 2.849 | 6.926 | 35.238 | 1.001 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.001m exceeded limit=1.000m |
| 20 | 5 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 0.165 | 0.289 | 4.364 | 0.986 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.96s exceeded cutoff=5.95s |
| 20 | 10 | 0.20 | aborted | failed:unexpected_error | - | - | 0.223 | 0.351 | 0.992 | 1.000 | 15.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 15 | 0.30 | aborted | failed:unexpected_error | - | - | 0.496 | 1.500 | 5.875 | 1 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 20 | 0.40 | aborted | failed:unexpected_error | - | - | 0.301 | 0.491 | 0.814 | 1.000 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 25 | 0.50 | aborted | failed:unexpected_error | - | - | 0.521 | 0.949 | 2.695 | 1.000 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 30 | 0.60 | aborted | failed:unexpected_error | - | - | 0.577 | 0.913 | 2.022 | 1 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 35 | 0.70 | aborted | failed:unexpected_error | - | - | 0.976 | 1.032 | 11.876 | 1.000 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 40 | 0.80 | aborted | failed:unexpected_error | - | - | 0.998 | 1.981 | 7.445 | 1 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 45 | 0.90 | success | feasible | 0.407 | 4.540 | 0.655 | 1.063 | 34.135 | 1 | 50 | none | - |
| 20 | 50 | 1 | success | feasible | 0.524 | 4.600 | 0.651 | 1.183 | 9.436 | 1 | 50 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.652 | 4.740 | 0.829 | 1.637 | 12.733 | 1 | 50 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.667 | 4.800 | 0.738 | 1.373 | 3.830 | 0.924 | 50 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.762 | 4.840 | 0.872 | 1.496 | 34.939 | 0.842 | 50 | none | - |
| 20 | 70 | 1.40 | success | feasible | 0.714 | 4.900 | 0.519 | 0.917 | 3.319 | 0.767 | 50 | none | - |
| 20 | 75 | 1.50 | success | feasible | 0.855 | 4.960 | 0.947 | 1.785 | 4.940 | 0.796 | 50 | none | - |
| 30 | 5 | 0.15 | success | nonfinite_convergence | - | - | 0.157 | 0.306 | 1.474 | 0.990 | 50 | none | - |
| 30 | 10 | 0.30 | aborted | failed:unexpected_error | - | - | 0.345 | 0.535 | 0.994 | 1 | 50.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 30 | 15 | 0.45 | aborted | failed:unexpected_error | - | - | 0.516 | 0.816 | 4.798 | 1.000 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 30 | 20 | 0.60 | aborted | failed:unexpected_error | - | - | 0.323 | 0.602 | 0.997 | 1.000 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 30 | 25 | 0.75 | aborted | failed:unexpected_error | - | - | 1.874 | 6.909 | 8.769 | 1.000 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 30 | 30 | 0.90 | success | feasible | 0.362 | 4.470 | 0.604 | 1.493 | 14.089 | 1 | 50 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.440 | 4.680 | 0.480 | 0.835 | 1.566 | 1 | 50 | none | - |
| 30 | 40 | 1.20 | success | feasible | 0.574 | 4.680 | 0.666 | 1.624 | 13.210 | 0.864 | 50 | none | - |
| 30 | 45 | 1.35 | success | feasible | 0.676 | 4.950 | 0.575 | 0.952 | 12.753 | 0.821 | 50 | none | - |
| 30 | 50 | 1.50 | success | feasible | 0.645 | 4.830 | 0.673 | 1.210 | 6.376 | 0.795 | 50 | none | - |
| 30 | 55 | 1.65 | success | feasible | 0.831 | 5.130 | 0.774 | 1.533 | 6.966 | 0.926 | 50 | none | - |
| 30 | 60 | 1.80 | aborted | failed:unexpected_error | - | - | 1.127 | 2.021 | 4.030 | 1.000 | 28.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 30 | 65 | 1.95 | aborted | failed:unexpected_error | - | - | 0.910 | 1.518 | 2.609 | 1.000 | 30.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 30 | 70 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 1.088 | 1.986 | 25.584 | 1.000 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.13s |
| 30 | 75 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 0.994 | 1.689 | 2.619 | 0.895 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.13s |
| 40 | 5 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 0.293 | 0.728 | 4.809 | 1.000 | 41.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.28s exceeded cutoff=5.27s |
| 40 | 10 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 0.300 | 0.480 | 3.010 | 0.981 | 50.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.40s |
| 40 | 15 | 0.60 | aborted | failed:unexpected_error | - | - | 0.419 | 0.649 | 0.663 | 1 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 40 | 20 | 0.80 | aborted | failed:unexpected_error | - | - | 0.512 | 0.736 | 2.302 | 1 | 50.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 40 | 25 | 1 | success | feasible | 0.348 | 4.600 | 0.524 | 0.924 | 3.075 | 1 | 50.0 | none | - |
| 40 | 30 | 1.20 | success | feasible | 0.369 | 4.600 | 0.649 | 1.074 | 3.593 | 0.857 | 50.0 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.776 | 5 | 0.755 | 1.648 | 13.414 | 0.816 | 50 | none | - |
| 40 | 40 | 1.60 | success | feasible | 0.533 | 4.800 | 0.775 | 1.244 | 3.211 | 0.899 | 50.0 | none | - |
| 40 | 45 | 1.80 | aborted | failed:unexpected_error | - | - | 0.872 | 1.647 | 1.818 | 1.000 | 38.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 40 | 50 | 2 | aborted | failed:unexpected_error | - | - | 1.144 | 2.120 | 3.691 | 1.000 | 39.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 40 | 55 | 2.20 | aborted | failed:early_abort_slow_convergence | - | - | 1.019 | 1.805 | 3.278 | 0.882 | 50.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.56s exceeded cutoff=5.56s |
| 40 | 60 | 2.40 | aborted | failed:unexpected_error | - | - | 1.271 | 2.021 | 2.621 | 1.000 | 37.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 40 | 65 | 2.60 | aborted | failed:early_abort_slow_convergence | - | - | 1.210 | 1.866 | 3.190 | 0.937 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.13s |
| 40 | 70 | 2.80 | aborted | failed:unexpected_error | - | - | 1.425 | 2.316 | 5.331 | 1.000 | 36.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 40 | 75 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 1.380 | 2.161 | 5.839 | 1.000 | 50.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.13s |
| 50 | 5 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 0.187 | 0.372 | 0.937 | 0.866 | 7.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.60s exceeded cutoff=5.56s |
| 50 | 10 | 0.50 | success | nonfinite_convergence | - | - | 0.292 | 0.571 | 1.133 | 0.937 | 22.0 | none | - |
| 50 | 15 | 0.75 | aborted | failed:unexpected_error | - | - | 0.448 | 0.640 | 0.658 | 1.000 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 50 | 20 | 1 | success | feasible | 0.140 | 4.400 | 0.379 | 0.663 | 1.227 | 0.940 | 50.0 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.181 | 4.400 | 0.593 | 1.140 | 3.954 | 0.687 | 50 | none | - |
| 50 | 30 | 1.50 | success | feasible | 0.497 | 4.800 | 0.609 | 1.087 | 3.721 | 0.808 | 50.0 | none | - |
| 50 | 35 | 1.75 | aborted | failed:unexpected_error | - | - | 0.753 | 1.094 | 1.486 | 1.000 | 34.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 40 | 2 | aborted | failed:unexpected_error | - | - | 0.913 | 1.998 | 2.508 | 1.000 | 37.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 45 | 2.25 | success | feasible | 0.752 | 5.650 | 0.829 | 1.405 | 7.394 | 0.939 | 50.0 | none | - |
| 50 | 50 | 2.50 | aborted | failed:unexpected_error | - | - | 1.022 | 1.444 | 2.770 | 1.000 | 32.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 55 | 2.75 | aborted | failed:unexpected_error | - | - | 1.176 | 1.709 | 2.599 | 1.000 | 37.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 60 | 3 | success | feasible | 0.876 | 6.850 | 1.038 | 1.891 | 6.902 | 1.000 | 50.0 | none | - |
| 50 | 65 | 3.25 | success | feasible | 0.841 | 6.800 | 0.998 | 1.733 | 3.753 | 0.984 | 50.0 | none | - |
| 50 | 70 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 1.297 | 2.127 | 6.761 | 0.975 | 50.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.45s exceeded cutoff=5.40s |
| 50 | 75 | 3.75 | aborted | failed:early_abort_slow_convergence | - | - | 2.526 | 7.748 | 28.789 | 0.972 | 50.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.30s exceeded cutoff=5.27s |
| 60 | 5 | 0.30 | aborted | failed:unexpected_error | - | - | 0.207 | 0.333 | 0.427 | 1.000 | 37.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 10 | 0.60 | aborted | failed:unexpected_error | - | - | 0.416 | 1.191 | 2.949 | 1 | 50 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 15 | 0.90 | success | feasible | 0.114 | 4.380 | 0.411 | 0.813 | 8.045 | 1 | 50.0 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.226 | 4.560 | 0.404 | 0.654 | 2.033 | 0.814 | 50 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0.360 | 4.560 | 0.751 | 2.063 | 15.276 | 0.768 | 50 | none | - |
| 60 | 30 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 0.760 | 1.500 | 4.153 | 0.964 | 24.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.20s |
| 60 | 35 | 2.10 | success | nonfinite_convergence | - | - | 0.636 | 1.162 | 3.065 | 0.999 | 50 | none | - |
| 60 | 40 | 2.40 | success | feasible | 0.745 | 6.480 | 0.918 | 1.433 | 33.350 | 1.000 | 50 | none | - |
| 60 | 45 | 2.70 | aborted | failed:unexpected_error | - | - | 1.938 | 3.620 | 5.847 | 1 | 19.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 60 | 50 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 0.965 | 1.644 | 2.227 | 0.878 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.13s |
| 60 | 55 | 3.30 | aborted | failed:early_abort_slow_convergence | - | - | 1.071 | 1.732 | 4.290 | 0.913 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.13s |
| 60 | 60 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 1.064 | 1.857 | 2.782 | 0.889 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.13s |
| 60 | 65 | 3.90 | aborted | failed:early_abort_slow_convergence | - | - | 1.377 | 2.273 | 7.637 | 1.000 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.00s exceeded cutoff=5.95s |
| 60 | 70 | 4.20 | aborted | failed:unexpected_error | - | - | 1.571 | 3.046 | 5.595 | 1 | 9.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 75 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 1.369 | 2.302 | 3.550 | 0.922 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.13s |
| 70 | 5 | 0.35 | aborted | failed:unexpected_error | - | - | 0.315 | 0.809 | 1.441 | 1.000 | 23.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 10 | 0.70 | success | feasible | 0.059 | 4.270 | 0.390 | 0.695 | 4.799 | 1 | 50 | none | - |
| 70 | 15 | 1.05 | success | feasible | 0 | 4.130 | 0.401 | 0.660 | 2.163 | 0.757 | 50 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.076 | 4.200 | 0.674 | 1.324 | 8.198 | 0.682 | 50 | none | - |
| 70 | 25 | 1.75 | aborted | failed:unexpected_error | - | - | 0.632 | 0.955 | 1.028 | 1.000 | 21.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 30 | 2.10 | success | nonfinite_convergence | - | - | 1.349 | 3.524 | 6.733 | 0.955 | 50 | none | - |
| 70 | 35 | 2.45 | aborted | failed:unexpected_error | - | - | 0.968 | 1.608 | 1.849 | 1.000 | 20.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 40 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 0.932 | 1.445 | 2.633 | 1.000 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.40s |
| 70 | 45 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 1.045 | 1.763 | 2.292 | 1.000 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.25s exceeded cutoff=5.20s |
| 70 | 50 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 1.301 | 2.050 | 3.204 | 1.000 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.18s exceeded cutoff=5.13s |
| 70 | 55 | 3.85 | aborted | failed:unexpected_error | - | - | 1.818 | 4.203 | 5.217 | 1.000 | 20.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 60 | 4.20 | aborted | failed:unexpected_error | - | - | 1.541 | 2.876 | 5.284 | 1.000 | 23.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 65 | 4.55 | success | nonfinite_convergence | - | - | 1.838 | 4.359 | 5.523 | 0.997 | 50 | none | - |
| 70 | 70 | 4.90 | aborted | failed:early_abort_slow_convergence | - | - | 2.197 | 4.892 | 8.008 | 1.000 | 24.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.32s exceeded cutoff=5.27s |
| 70 | 75 | 5.25 | success | nonfinite_convergence | - | - | 1.632 | 2.557 | 6.053 | 0.999 | 50 | none | - |
| 80 | 5 | 0.40 | aborted | failed:unexpected_error | - | - | 0.234 | 0.322 | 0.327 | 1.000 | 29.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 80 | 10 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 0.410 | 0.641 | 2.016 | 0.616 | 10.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.00s exceeded cutoff=5.95s |
| 80 | 15 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 0.383 | 0.646 | 0.707 | 0.480 | 20.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.40s |
| 80 | 20 | 1.60 | aborted | failed:early_abort_slow_convergence | - | - | 0.648 | 1.059 | 4.459 | 0.741 | 20.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
| 80 | 25 | 2 | success | nonfinite_convergence | - | - | 0.641 | 0.969 | 2.090 | 0.885 | 21.0 | none | - |
| 80 | 30 | 2.40 | aborted | failed:unexpected_error | - | - | 0.771 | 1.134 | 1.265 | 1.000 | 13.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 35 | 2.80 | aborted | failed:unexpected_error | - | - | 1.437 | 2.755 | 4.902 | 1.000 | 19.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 40 | 3.20 | aborted | failed:unexpected_error | - | - | 0.886 | 1.365 | 1.609 | 1.000 | 21.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 45 | 3.60 | aborted | failed:unexpected_error | - | - | 1.035 | 1.578 | 1.848 | 1.000 | 20.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 50 | 4 | aborted | failed:unexpected_error | - | - | 1.866 | 4.634 | 7.508 | 1.000 | 18.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 55 | 4.40 | aborted | failed:unexpected_error | - | - | 1.302 | 1.928 | 2.113 | 1.000 | 20.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 60 | 4.80 | aborted | failed:unexpected_error | - | - | 1.460 | 2.624 | 6.309 | 1.000 | 21.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 65 | 5.20 | aborted | failed:unexpected_error | - | - | 2.194 | 4.706 | 9.195 | 1.000 | 21.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 70 | 5.60 | aborted | failed:early_abort_slow_convergence | - | - | 1.757 | 3.362 | 6.476 | 1.000 | 21.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.40s |
| 80 | 75 | 6 | success | nonfinite_convergence | - | - | 1.767 | 2.934 | 4.786 | 1 | 21.4 | none | - |
| 90 | 5 | 0.45 | success | nonfinite_convergence | - | - | 0.827 | 1.987 | 3.304 | 1.000 | 23.4 | none | - |
| 90 | 10 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 0.402 | 0.594 | 0.662 | 0.577 | 11.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.13s |
| 90 | 15 | 1.35 | aborted | failed:early_abort_slow_convergence | - | - | 0.683 | 1.158 | 4.493 | 0.565 | 19.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.13s |
| 90 | 20 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 0.689 | 1.153 | 2.101 | 0.838 | 19.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.20s |
| 90 | 25 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 0.758 | 1.183 | 2.114 | 1.000 | 18.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.49s exceeded cutoff=5.40s |
| 90 | 30 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 0.951 | 1.677 | 3.609 | 1 | 17.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.20s |
| 90 | 35 | 3.15 | aborted | failed:unexpected_error | - | - | 0.933 | 1.702 | 2.104 | 1.000 | 19.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 40 | 3.60 | aborted | failed:unexpected_error | - | - | 1.298 | 2.201 | 4.353 | 1.000 | 19.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 45 | 4.05 | aborted | failed:unexpected_error | - | - | 1.444 | 2.549 | 4.633 | 1.000 | 19.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 50 | 4.50 | aborted | failed:unexpected_error | - | - | 1.662 | 2.833 | 4.694 | 1.000 | 18.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 55 | 4.95 | aborted | failed:unexpected_error | - | - | 1.616 | 2.510 | 3.285 | 1.000 | 19.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 60 | 5.40 | aborted | failed:unexpected_error | - | - | 1.881 | 3.192 | 4.314 | 1.000 | 19.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 65 | 5.85 | aborted | failed:early_abort_slow_convergence | - | - | 1.840 | 2.937 | 3.052 | 1.000 | 20.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.03s exceeded cutoff=5.95s |
| 90 | 70 | 6.30 | aborted | failed:early_abort_slow_convergence | - | - | 2.145 | 3.512 | 4.120 | 1.000 | 19.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.13s |
| 90 | 75 | 6.75 | aborted | failed:early_abort_slow_convergence | - | - | 2.046 | 3.220 | 4.412 | 1 | 20.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.03s exceeded cutoff=5.95s |
| 100 | 5 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.252 | 0.379 | 0.715 | 1.000 | 20.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
| 100 | 10 | 1 | success | nonfinite_convergence | - | - | 0.426 | 0.861 | 2.334 | 0.459 | 13.4 | none | - |
| 100 | 15 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.656 | 0.886 | 5.889 | 0.650 | 18.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.60s exceeded cutoff=5.56s |
| 100 | 20 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 0.809 | 1.531 | 4.055 | 0.930 | 18.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
| 100 | 25 | 2.50 | aborted | failed:unexpected_error | - | - | 0.887 | 2.034 | 2.594 | 1.000 | 17.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 30 | 3 | aborted | failed:unexpected_error | - | - | 0.903 | 1.424 | 1.430 | 1.000 | 17.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 35 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 1.158 | 1.694 | 3.219 | 1.000 | 18.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
| 100 | 40 | 4 | aborted | failed:unexpected_error | - | - | 1.535 | 2.943 | 3.203 | 1.000 | 17.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 45 | 4.50 | aborted | failed:unexpected_error | - | - | 1.242 | 2.991 | 4.716 | 1.000 | 17.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 50 | 5 | aborted | failed:unexpected_error | - | - | 1.869 | 4.128 | 6.545 | 1.000 | 18.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 55 | 5.50 | aborted | failed:unexpected_error | - | - | 1.671 | 2.570 | 3.459 | 1.000 | 18.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 60 | 6 | aborted | failed:early_abort_slow_convergence | - | - | 1.641 | 2.461 | 4.199 | 1.000 | 18.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.00s exceeded cutoff=5.95s |
| 100 | 65 | 6.50 | aborted | failed:unexpected_error | - | - | 1.870 | 3.103 | 3.855 | 1 | 15.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 100 | 70 | 7 | aborted | failed:unexpected_error | - | - | 1.844 | 3.166 | 3.883 | 1.000 | 17.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 75 | 7.50 | aborted | failed:early_abort_slow_convergence | - | - | 2.134 | 3.654 | 4.716 | 0.894 | 18.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
