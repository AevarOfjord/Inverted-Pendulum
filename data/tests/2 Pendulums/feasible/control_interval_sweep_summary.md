# Control-Interval Sweep Summary for 2 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 39 / 39 / 32
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 70 ms / H=10
- Feasibility context: feasible
- Control interval: 70 ms, Horizon: 10 (0.70 s)
- Score: 0.048
- Convergence time: 1.820 s
- Avg / P95 / Max solve: 0.748 / 1.381 / 4.662 ms
- Cart max displacement: 0.532 m
- Max force: 50.3 N

## Why This Won

- Ranked from 32 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 60 ms / H=45 with max solve time 1.230 ms.
- Smallest cart displacement among converged rows: 90 ms / H=15 with cart max 0.432 m.
- Feasible coverage is 0.213 of the explored grid; relaxed-feasible coverage is 0.213.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms / H=10 | feasible | 0.048 | 1.820 | 0.748 | 1.381 | 4.662 | 0.532 | 50.3 |
| 2 | 70 ms / H=20 | feasible | 0.139 | 2.100 | 1.338 | 2.763 | 15.478 | 0.645 | 22.5 |
| 3 | 60 ms / H=15 | feasible | 0.147 | 2.400 | 0.854 | 1.812 | 7.063 | 0.950 | 44.1 |
| 4 | 80 ms / H=10 | feasible | 0.158 | 2.560 | 0.656 | 0.918 | 3.127 | 0.808 | 45.4 |
| 5 | 40 ms / H=35 | feasible | 0.258 | 2.120 | 1.538 | 3.440 | 10.643 | 0.760 | 28.7 |
| 6 | 50 ms / H=30 | feasible | 0.268 | 2.450 | 1.290 | 2.606 | 9.603 | 0.885 | 28.1 |
| 7 | 30 ms / H=30 | feasible | 0.271 | 2.490 | 0.939 | 1.424 | 13.568 | 0.917 | 51.3 |
| 8 | 60 ms / H=25 | feasible | 0.321 | 2.400 | 2.323 | 6.369 | 13.647 | 0.872 | 28.6 |

## Failure / Exclusion Breakdown

- `failed_run`: 111
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 7
- `feasible`: 32

## Best By Specialty

- Fastest convergence: 70 ms / H=10 (1.820 s)
- Lowest P95 solve time: 80 ms / H=10 (0.918 ms)
- Smallest cart displacement: 90 ms / H=15 (0.432 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=75 | deadline_missed | - | 2.760 | 5.123 | 0.944 |
| 20 | 20 ms / H=40 | feasible | 0.473 | 2.600 | 2.426 | 0.910 |
| 30 | 30 ms / H=30 | feasible | 0.271 | 2.490 | 1.424 | 0.917 |
| 40 | 40 ms / H=35 | feasible | 0.258 | 2.120 | 3.440 | 0.760 |
| 50 | 50 ms / H=30 | feasible | 0.268 | 2.450 | 2.606 | 0.885 |
| 60 | 60 ms / H=15 | feasible | 0.147 | 2.400 | 1.812 | 0.950 |
| 70 | 70 ms / H=10 | feasible | 0.048 | 1.820 | 1.381 | 0.532 |
| 80 | 80 ms / H=10 | feasible | 0.158 | 2.560 | 0.918 | 0.808 |
| 90 | 90 ms / H=15 | feasible | 0.371 | 2.700 | 1.382 | 0.432 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 70 ms / H=10 | feasible | 0.048 | 1.820 | 1.381 | 0.532 |
| 15 | 60 ms / H=15 | feasible | 0.147 | 2.400 | 1.812 | 0.950 |
| 20 | 70 ms / H=20 | feasible | 0.139 | 2.100 | 2.763 | 0.645 |
| 25 | 60 ms / H=25 | feasible | 0.321 | 2.400 | 6.369 | 0.872 |
| 30 | 50 ms / H=30 | feasible | 0.268 | 2.450 | 2.606 | 0.885 |
| 35 | 40 ms / H=35 | feasible | 0.258 | 2.120 | 3.440 | 0.760 |
| 40 | 30 ms / H=40 | feasible | 0.419 | 2.610 | 2.011 | 0.627 |
| 45 | 40 ms / H=45 | feasible | 0.424 | 2.600 | 4.146 | 0.916 |
| 50 | 20 ms / H=50 | feasible | 0.627 | 2.680 | 3.571 | 0.998 |
| 55 | 40 ms / H=55 | feasible | 0.871 | 3.080 | 4.602 | 0.999 |
| 60 | 20 ms / H=60 | deadline_missed | - | 2.200 | 3.266 | 0.809 |
| 65 | 30 ms / H=65 | feasible | 0.619 | 2.850 | 0.943 | 0.999 |
| 70 | 40 ms / H=70 | feasible | 0.945 | 3.200 | 5.287 | 0.847 |
| 75 | 20 ms / H=75 | deadline_missed | - | 2.480 | 4.424 | 1.000 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:unexpected_error | - | - | 0.263 | 0.474 | 1.432 | 1.000 | 77.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 10 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 0.361 | 0.595 | 0.899 | 0.900 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 15 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 0.663 | 1.191 | 8.232 | 1.000 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 20 | 0.20 | aborted | failed:unexpected_error | - | - | 0.668 | 1.107 | 1.608 | 1 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 25 | 0.25 | aborted | failed:unexpected_error | - | - | 0.816 | 1.463 | 7.219 | 1 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 30 | 0.30 | aborted | failed:unexpected_error | - | - | 0.966 | 1.544 | 2.699 | 1.000 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 35 | 0.35 | aborted | failed:unexpected_error | - | - | 1.663 | 2.170 | 39.493 | 1.000 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 40 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 1.543 | 3.835 | 10.132 | 1 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.11s exceeded cutoff=3.10s |
| 10 | 45 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 1.320 | 2.101 | 9.401 | 0.843 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.11s exceeded cutoff=3.10s |
| 10 | 50 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 1.462 | 2.642 | 11.459 | 0.972 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.41s exceeded cutoff=3.40s |
| 10 | 55 | 0.55 | aborted | failed:early_abort_slow_convergence | - | - | 1.557 | 2.731 | 5.677 | 0.940 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 60 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 1.982 | 5.009 | 14.371 | 0.995 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.11s exceeded cutoff=3.10s |
| 10 | 65 | 0.65 | aborted | failed:early_abort_slow_convergence | - | - | 1.915 | 3.630 | 13.947 | 0.981 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.11s exceeded cutoff=3.10s |
| 10 | 70 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 2.234 | 4.234 | 39.938 | 0.943 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 75 | 0.75 | success | deadline_missed | - | 2.760 | 1.743 | 5.123 | 24.491 | 0.944 | 80.0 | none | - |
| 20 | 5 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 0.274 | 0.498 | 2.315 | 0.904 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 20 | 10 | 0.20 | aborted | failed:unexpected_error | - | - | 0.525 | 0.743 | 7.141 | 1.000 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 15 | 0.30 | aborted | failed:unexpected_error | - | - | 0.680 | 1.170 | 2.101 | 1.056 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.056m exceeded limit=1.000m |
| 20 | 20 | 0.40 | aborted | failed:unexpected_error | - | - | 0.761 | 1.427 | 5.129 | 1 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 25 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.826 | 1.621 | 5.589 | 0.877 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 20 | 30 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 0.932 | 1.288 | 6.995 | 0.990 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 20 | 35 | 0.70 | success | feasible | 0.839 | 2.980 | 1.072 | 2.135 | 6.285 | 0.959 | 71.9 | none | - |
| 20 | 40 | 0.80 | success | feasible | 0.473 | 2.600 | 1.230 | 2.426 | 12.241 | 0.910 | 80.0 | none | - |
| 20 | 45 | 0.90 | success | deadline_missed | - | 2.480 | 1.407 | 2.983 | 30.982 | 0.895 | 73.8 | none | - |
| 20 | 50 | 1 | success | feasible | 0.627 | 2.680 | 1.517 | 3.571 | 15.524 | 0.998 | 42.6 | none | - |
| 20 | 55 | 1.10 | success | deadline_missed | - | 2.840 | 1.690 | 3.664 | 39.424 | 0.918 | 36.6 | none | - |
| 20 | 60 | 1.20 | success | deadline_missed | - | 2.200 | 1.700 | 3.266 | 20.497 | 0.809 | 37.0 | none | - |
| 20 | 65 | 1.30 | aborted | failed:unexpected_error | - | - | 1.636 | 2.434 | 2.645 | 1.000 | 33.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 20 | 70 | 1.40 | success | deadline_missed | - | 2.520 | 2.025 | 3.766 | 26.077 | 1 | 49.6 | none | - |
| 20 | 75 | 1.50 | success | deadline_missed | - | 2.480 | 2.206 | 4.424 | 27.512 | 1.000 | 53.1 | none | - |
| 30 | 5 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 0.325 | 0.531 | 0.833 | 0.909 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 30 | 10 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 0.509 | 0.762 | 2.524 | 0.932 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 30 | 15 | 0.45 | aborted | failed:unexpected_error | - | - | 0.527 | 0.888 | 1.188 | 1 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 30 | 20 | 0.60 | success | feasible | 0.729 | 3.180 | 0.625 | 1.010 | 6.848 | 0.732 | 43.1 | none | - |
| 30 | 25 | 0.75 | success | feasible | 0.700 | 2.790 | 0.984 | 2.136 | 15.634 | 0.952 | 60.3 | none | - |
| 30 | 30 | 0.90 | success | feasible | 0.271 | 2.490 | 0.939 | 1.424 | 13.568 | 0.917 | 51.3 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.468 | 2.670 | 1.017 | 1.571 | 12.858 | 0.958 | 39.9 | none | - |
| 30 | 40 | 1.20 | success | feasible | 0.419 | 2.610 | 1.150 | 2.011 | 11.157 | 0.627 | 32.9 | none | - |
| 30 | 45 | 1.35 | aborted | failed:unexpected_error | - | - | 2.110 | 6.385 | 9.629 | 1.000 | 23.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 30 | 50 | 1.50 | aborted | failed:unexpected_error | - | - | 1.568 | 2.446 | 2.558 | 1.000 | 33.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 30 | 55 | 1.65 | aborted | failed:unexpected_error | - | - | 1.454 | 2.056 | 2.740 | 1.000 | 37.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 30 | 60 | 1.80 | success | deadline_missed | - | 2.730 | 1.917 | 4.082 | 37.596 | 0.980 | 32.3 | none | - |
| 30 | 65 | 1.95 | success | feasible | 0.619 | 2.850 | 0.792 | 0.943 | 7.927 | 0.999 | 36.2 | none | - |
| 30 | 70 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 2.121 | 3.503 | 11.449 | 1.000 | 67.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 30 | 75 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 2.570 | 5.624 | 8.682 | 1.000 | 35.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 40 | 5 | 0.20 | aborted | failed:unexpected_error | - | - | 0.253 | 0.493 | 0.505 | 1.000 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 40 | 10 | 0.40 | aborted | failed:unexpected_error | - | - | 0.927 | 2.669 | 4.583 | 1.091 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.091m exceeded limit=1.000m |
| 40 | 15 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 0.785 | 1.643 | 3.093 | 0.624 | 60.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 40 | 20 | 0.80 | success | feasible | 0.581 | 2.760 | 0.909 | 1.409 | 9.051 | 0.967 | 38.5 | none | - |
| 40 | 25 | 1 | aborted | failed:unexpected_error | - | - | 1.580 | 2.984 | 4.058 | 1.000 | 37.1 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 40 | 30 | 1.20 | success | feasible | 0.394 | 2.640 | 1.292 | 2.037 | 13.981 | 0.754 | 35.3 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.258 | 2.120 | 1.538 | 3.440 | 10.643 | 0.760 | 28.7 | none | - |
| 40 | 40 | 1.60 | success | feasible | 0.550 | 2.680 | 2.009 | 4.096 | 38.672 | 1.000 | 34.9 | none | - |
| 40 | 45 | 1.80 | success | feasible | 0.424 | 2.600 | 2.120 | 4.146 | 28.143 | 0.916 | 28.7 | none | - |
| 40 | 50 | 2 | success | feasible | 0.835 | 2.880 | 2.107 | 4.809 | 25.260 | 0.986 | 33.9 | none | - |
| 40 | 55 | 2.20 | success | feasible | 0.871 | 3.080 | 2.249 | 4.602 | 12.089 | 0.999 | 36.4 | none | - |
| 40 | 60 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 3.081 | 5.920 | 28.710 | 1.000 | 72.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 40 | 65 | 2.60 | aborted | failed:early_abort_slow_convergence | - | - | 2.293 | 3.641 | 4.783 | 0.832 | 47.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 40 | 70 | 2.80 | success | feasible | 0.945 | 3.200 | 2.787 | 5.287 | 32.693 | 0.847 | 50.2 | none | - |
| 40 | 75 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 2.496 | 3.558 | 4.055 | 1 | 51.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.40s |
| 50 | 5 | 0.25 | aborted | failed:unexpected_error | - | - | 0.366 | 0.526 | 0.612 | 1.057 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.057m exceeded limit=1.000m |
| 50 | 10 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.610 | 0.843 | 2.656 | 0.918 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 15 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 0.604 | 0.959 | 1.237 | 0.918 | 67.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.40s |
| 50 | 20 | 1 | success | feasible | 0.510 | 2.700 | 1.041 | 2.219 | 15.967 | 0.981 | 31.0 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.455 | 2.650 | 1.400 | 2.864 | 24.675 | 0.604 | 33.7 | none | - |
| 50 | 30 | 1.50 | success | feasible | 0.268 | 2.450 | 1.290 | 2.606 | 9.603 | 0.885 | 28.1 | none | - |
| 50 | 35 | 1.75 | aborted | failed:unexpected_error | - | - | 2.172 | 3.644 | 5.176 | 1.131 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.131m exceeded limit=1.000m |
| 50 | 40 | 2 | aborted | failed:unexpected_error | - | - | 0.979 | 1.140 | 1.208 | 1.000 | 49.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 45 | 2.25 | aborted | failed:unexpected_error | - | - | 1.639 | 2.427 | 2.513 | 1.000 | 32.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 50 | 2.50 | aborted | failed:unexpected_error | - | - | 2.011 | 3.419 | 5.939 | 1.000 | 25.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 55 | 2.75 | aborted | failed:early_abort_slow_convergence | - | - | 2.278 | 3.654 | 7.410 | 0.758 | 45.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 60 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 3.689 | 8.635 | 29.045 | 1.000 | 36.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 65 | 3.25 | aborted | failed:early_abort_slow_convergence | - | - | 2.855 | 6.349 | 13.689 | 1.000 | 33.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 70 | 3.50 | aborted | failed:unexpected_error | - | - | 3.018 | 4.246 | 5.438 | 1.000 | 15.1 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 50 | 75 | 3.75 | aborted | failed:unexpected_error | - | - | 3.257 | 4.753 | 5.959 | 1.000 | 41.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 5 | 0.30 | aborted | failed:unexpected_error | - | - | 0.390 | 0.520 | 0.733 | 1.008 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.008m exceeded limit=1.000m |
| 60 | 10 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 0.618 | 0.987 | 3.128 | 0.973 | 54.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 60 | 15 | 0.90 | success | feasible | 0.147 | 2.400 | 0.854 | 1.812 | 7.063 | 0.950 | 44.1 | none | - |
| 60 | 20 | 1.20 | aborted | failed:unexpected_error | - | - | 0.789 | 1.102 | 1.616 | 1.001 | 66.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.001m exceeded limit=1.000m |
| 60 | 25 | 1.50 | success | feasible | 0.321 | 2.400 | 2.323 | 6.369 | 13.647 | 0.872 | 28.6 | none | - |
| 60 | 30 | 1.80 | success | feasible | 0.606 | 2.820 | 1.237 | 1.951 | 6.739 | 0.987 | 33.7 | none | - |
| 60 | 35 | 2.10 | aborted | failed:unexpected_error | - | - | 1.825 | 5.473 | 5.504 | 1.000 | 11.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 60 | 40 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 1.656 | 2.458 | 6.731 | 0.996 | 41.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 60 | 45 | 2.70 | success | feasible | 0.697 | 3.600 | 0.649 | 0.950 | 1.230 | 1.000 | 60.7 | none | - |
| 60 | 50 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 1.507 | 2.276 | 2.536 | 1.000 | 27.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 60 | 55 | 3.30 | aborted | failed:unexpected_error | - | - | 2.607 | 3.664 | 5.131 | 1.000 | 21.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 60 | 3.60 | aborted | failed:unexpected_error | - | - | 2.039 | 2.888 | 3.014 | 1.000 | 37.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 65 | 3.90 | aborted | failed:unexpected_error | - | - | 2.423 | 3.170 | 3.599 | 1.000 | 22.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 70 | 4.20 | aborted | failed:unexpected_error | - | - | 3.042 | 4.881 | 11.971 | 1.000 | 42.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 75 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 6.301 | 13.516 | 15.598 | 1.000 | 28.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 70 | 5 | 0.35 | aborted | failed:unexpected_error | - | - | 0.436 | 0.572 | 0.658 | 1.000 | 41.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 10 | 0.70 | success | feasible | 0.048 | 1.820 | 0.748 | 1.381 | 4.662 | 0.532 | 50.3 | none | - |
| 70 | 15 | 1.05 | success | feasible | 0.490 | 2.730 | 0.960 | 1.369 | 11.453 | 0.985 | 49.0 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.139 | 2.100 | 1.338 | 2.763 | 15.478 | 0.645 | 22.5 | none | - |
| 70 | 25 | 1.75 | aborted | failed:unexpected_error | - | - | 1.321 | 1.734 | 1.797 | 1.000 | 24.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 30 | 2.10 | aborted | failed:unexpected_error | - | - | 2.063 | 3.808 | 4.120 | 1 | 11.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 35 | 2.45 | aborted | failed:unexpected_error | - | - | 1.880 | 2.212 | 4.886 | 1.000 | 31.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 40 | 2.80 | aborted | failed:unexpected_error | - | - | 2.214 | 3.746 | 7.818 | 1.000 | 22.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 45 | 3.15 | aborted | failed:unexpected_error | - | - | 2.204 | 2.657 | 2.729 | 1.000 | 25.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 50 | 3.50 | aborted | failed:unexpected_error | - | - | 2.300 | 3.236 | 3.858 | 1.000 | 20.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 55 | 3.85 | aborted | failed:early_abort_slow_convergence | - | - | 3.995 | 7.970 | 12.470 | 1.000 | 28.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.87s exceeded cutoff=2.82s |
| 70 | 60 | 4.20 | aborted | failed:unexpected_error | - | - | 2.919 | 4.227 | 4.310 | 1.000 | 42.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 65 | 4.55 | aborted | failed:early_abort_slow_convergence | - | - | 4.864 | 11.996 | 18.094 | 0.993 | 38.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.87s exceeded cutoff=2.82s |
| 70 | 70 | 4.90 | aborted | failed:unexpected_error | - | - | 3.655 | 5.848 | 9.406 | 1.000 | 27.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 75 | 5.25 | aborted | failed:unexpected_error | - | - | 4.861 | 8.115 | 13.523 | 1.000 | 27.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 5 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 0.399 | 0.592 | 0.807 | 0.991 | 52.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 10 | 0.80 | success | feasible | 0.158 | 2.560 | 0.656 | 0.918 | 3.127 | 0.808 | 45.4 | none | - |
| 80 | 15 | 1.20 | success | feasible | 0.447 | 2.720 | 0.951 | 1.364 | 9.119 | 0.865 | 28.6 | none | - |
| 80 | 20 | 1.60 | success | feasible | 0.476 | 2.720 | 1.181 | 2.095 | 9.772 | 0.982 | 43.6 | none | - |
| 80 | 25 | 2 | aborted | failed:unexpected_error | - | - | 1.514 | 2.384 | 2.827 | 1.190 | 63.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.190m exceeded limit=1.000m |
| 80 | 30 | 2.40 | success | feasible | 0.865 | 4.640 | 1.423 | 4.179 | 8.494 | 0.894 | 50.1 | none | - |
| 80 | 35 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 1.768 | 2.162 | 4.637 | 1.000 | 53.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 40 | 3.20 | aborted | failed:early_abort_slow_convergence | - | - | 1.825 | 2.475 | 2.855 | 1.000 | 37.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.40s |
| 80 | 45 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 4.067 | 9.597 | 12.718 | 1.000 | 25.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 80 | 50 | 4 | aborted | failed:unexpected_error | - | - | 3.245 | 6.285 | 13.175 | 1.000 | 15.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 80 | 55 | 4.40 | aborted | failed:unexpected_error | - | - | 4.885 | 7.978 | 20.237 | 1.000 | 42.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 60 | 4.80 | aborted | failed:unexpected_error | - | - | 3.001 | 4.146 | 4.953 | 1.000 | 27.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 80 | 65 | 5.20 | aborted | failed:unexpected_error | - | - | 3.950 | 7.233 | 8.194 | 1.000 | 19.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 70 | 5.60 | aborted | failed:unexpected_error | - | - | 5.676 | 12.480 | 16.105 | 1.000 | 48.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 80 | 75 | 6 | aborted | failed:unexpected_error | - | - | 7.544 | 19.659 | 22.449 | 1.001 | 40.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.001m exceeded limit=1.000m |
| 90 | 5 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 0.525 | 0.862 | 2.831 | 0.413 | 13.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 90 | 10 | 0.90 | aborted | failed:unexpected_error | - | - | 0.830 | 1.104 | 1.177 | 1.000 | 34.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 90 | 15 | 1.35 | success | feasible | 0.371 | 2.700 | 1.015 | 1.382 | 2.833 | 0.432 | 27.3 | none | - |
| 90 | 20 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 2.188 | 3.719 | 5.950 | 1.000 | 46.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 25 | 2.25 | aborted | failed:unexpected_error | - | - | 1.591 | 1.973 | 1.977 | 1.000 | 10.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 30 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 2.207 | 3.516 | 4.664 | 0.957 | 58.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 90 | 35 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 3.690 | 6.027 | 8.434 | 0.960 | 48.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 40 | 3.60 | aborted | failed:unexpected_error | - | - | 3.664 | 5.707 | 12.114 | 1.000 | 24.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 45 | 4.05 | aborted | failed:unexpected_error | - | - | 4.150 | 9.915 | 10.982 | 1.000 | 19.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 90 | 50 | 4.50 | aborted | failed:unexpected_error | - | - | 3.602 | 5.088 | 5.983 | 1.000 | 39.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 90 | 55 | 4.95 | aborted | failed:unexpected_error | - | - | 3.022 | 3.659 | 3.697 | 1.000 | 20.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 60 | 5.40 | aborted | failed:unexpected_error | - | - | 4.543 | 6.876 | 7.446 | 1.000 | 26.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 65 | 5.85 | aborted | failed:unexpected_error | - | - | 4.743 | 7.322 | 9.477 | 1.000 | 42.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 90 | 70 | 6.30 | aborted | failed:early_abort_slow_convergence | - | - | 6.554 | 14.000 | 34.583 | 0.987 | 39.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 90 | 75 | 6.75 | aborted | failed:early_abort_slow_convergence | - | - | 6.710 | 12.311 | 13.341 | 0.996 | 36.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 100 | 5 | 0.50 | aborted | failed:unexpected_error | - | - | 0.667 | 1.120 | 1.771 | 1.407 | 66.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.407m exceeded limit=1.000m |
| 100 | 10 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 0.787 | 1.143 | 1.157 | 0.960 | 42.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 15 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 1.024 | 1.508 | 2.286 | 0.802 | 26.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.40s |
| 100 | 20 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 1.563 | 2.351 | 2.584 | 0.975 | 59.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 25 | 2.50 | aborted | failed:unexpected_error | - | - | 2.081 | 2.947 | 7.735 | 1.145 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.145m exceeded limit=1.000m |
| 100 | 30 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 3.809 | 8.328 | 11.656 | 0.770 | 59.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 35 | 3.50 | aborted | failed:unexpected_error | - | - | 2.581 | 4.328 | 4.883 | 1.000 | 25.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 40 | 4 | aborted | failed:unexpected_error | - | - | 2.579 | 3.430 | 3.554 | 1.000 | 18.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 100 | 45 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 2.527 | 3.373 | 3.704 | 0.961 | 36.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.40s |
| 100 | 50 | 5 | aborted | failed:unexpected_error | - | - | 3.139 | 4.487 | 4.964 | 1.000 | 26.1 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 100 | 55 | 5.50 | aborted | failed:unexpected_error | - | - | 5.271 | 10.051 | 14.548 | 1.000 | 35.9 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 100 | 60 | 6 | aborted | failed:unexpected_error | - | - | 3.282 | 3.982 | 4.015 | 1.000 | 33.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 65 | 6.50 | aborted | failed:unexpected_error | - | - | 4.333 | 6.574 | 6.598 | 1.000 | 15.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 70 | 7 | aborted | failed:early_abort_slow_convergence | - | - | 2.585 | 2.777 | 2.894 | 0.996 | 36.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 75 | 7.50 | aborted | failed:early_abort_slow_convergence | - | - | 6.271 | 13.146 | 17.601 | 0.996 | 32.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
