# Control-Interval Sweep Summary for 2 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 41 / 41 / 41
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 70 ms / H=10
- Feasibility context: feasible
- Control interval: 70 ms, Horizon: 10 (0.70 s)
- Score: 0
- Convergence time: 1.820 s
- Avg / P95 / Max solve: 0.608 / 0.820 / 5.432 ms
- Cart max displacement: 0.532 m
- Max force: 50.3 N

## Why This Won

- Ranked from 41 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 90 ms / H=15 with max solve time 1.774 ms.
- Smallest cart displacement among converged rows: 90 ms / H=15 with cart max 0.432 m.
- Feasible coverage is 0.273 of the explored grid; relaxed-feasible coverage is 0.273.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms / H=10 | feasible | 0 | 1.820 | 0.608 | 0.820 | 5.432 | 0.532 | 50.3 |
| 2 | 70 ms / H=20 | feasible | 0.062 | 2.100 | 1.022 | 1.348 | 7.546 | 0.645 | 22.5 |
| 3 | 60 ms / H=15 | feasible | 0.109 | 2.400 | 0.709 | 0.969 | 8.780 | 0.950 | 44.1 |
| 4 | 40 ms / H=35 | feasible | 0.177 | 2.120 | 1.409 | 2.535 | 7.506 | 0.760 | 28.7 |
| 5 | 50 ms / H=30 | feasible | 0.195 | 2.450 | 1.214 | 1.749 | 8.570 | 0.885 | 28.1 |
| 6 | 80 ms / H=10 | feasible | 0.215 | 2.560 | 0.612 | 1.214 | 4.383 | 0.808 | 45.4 |
| 7 | 60 ms / H=25 | feasible | 0.281 | 2.400 | 1.484 | 4.958 | 15.529 | 0.872 | 28.6 |
| 8 | 20 ms / H=60 | feasible | 0.315 | 2.200 | 1.557 | 2.861 | 11.015 | 0.809 | 37.0 |

## Failure / Exclusion Breakdown

- `failed_run`: 109
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 41

## Best By Specialty

- Fastest convergence: 70 ms / H=10 (1.820 s)
- Lowest P95 solve time: 70 ms / H=10 (0.820 ms)
- Smallest cart displacement: 90 ms / H=15 (0.432 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=75 | feasible | 0.764 | 2.760 | 4.804 | 0.944 |
| 20 | 20 ms / H=60 | feasible | 0.315 | 2.200 | 2.861 | 0.809 |
| 30 | 30 ms / H=30 | feasible | 0.323 | 2.490 | 2.058 | 0.917 |
| 40 | 40 ms / H=35 | feasible | 0.177 | 2.120 | 2.535 | 0.760 |
| 50 | 50 ms / H=30 | feasible | 0.195 | 2.450 | 1.749 | 0.885 |
| 60 | 60 ms / H=15 | feasible | 0.109 | 2.400 | 0.969 | 0.950 |
| 70 | 70 ms / H=10 | feasible | 0 | 1.820 | 0.820 | 0.532 |
| 80 | 80 ms / H=10 | feasible | 0.215 | 2.560 | 1.214 | 0.808 |
| 90 | 90 ms / H=15 | feasible | 0.357 | 2.700 | 1.209 | 0.432 |
| 100 | 100 ms / H=15 | feasible | 0.720 | 3.700 | 1.689 | 0.802 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 70 ms / H=10 | feasible | 0 | 1.820 | 0.820 | 0.532 |
| 15 | 60 ms / H=15 | feasible | 0.109 | 2.400 | 0.969 | 0.950 |
| 20 | 70 ms / H=20 | feasible | 0.062 | 2.100 | 1.348 | 0.645 |
| 25 | 60 ms / H=25 | feasible | 0.281 | 2.400 | 4.958 | 0.872 |
| 30 | 50 ms / H=30 | feasible | 0.195 | 2.450 | 1.749 | 0.885 |
| 35 | 40 ms / H=35 | feasible | 0.177 | 2.120 | 2.535 | 0.760 |
| 40 | 30 ms / H=40 | feasible | 0.417 | 2.610 | 2.240 | 0.627 |
| 45 | 20 ms / H=45 | feasible | 0.356 | 2.480 | 2.248 | 0.895 |
| 50 | 20 ms / H=50 | feasible | 0.556 | 2.680 | 2.262 | 0.998 |
| 55 | 20 ms / H=55 | feasible | 0.802 | 2.840 | 3.084 | 0.918 |
| 60 | 20 ms / H=60 | feasible | 0.315 | 2.200 | 2.861 | 0.809 |
| 65 | 30 ms / H=65 | feasible | 0.693 | 2.850 | 1.904 | 0.999 |
| 70 | 20 ms / H=70 | feasible | 0.460 | 2.520 | 3.775 | 1 |
| 75 | 20 ms / H=75 | feasible | 0.424 | 2.480 | 4.282 | 1.000 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:unexpected_error | - | - | 0.247 | 0.346 | 3.365 | 1.000 | 77.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 10 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 0.433 | 0.629 | 4.904 | 0.900 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 15 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 0.622 | 1.012 | 5.961 | 1.000 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 20 | 0.20 | aborted | failed:unexpected_error | - | - | 1.079 | 3.214 | 12.160 | 1 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 25 | 0.25 | aborted | failed:unexpected_error | - | - | 1.163 | 2.230 | 15.297 | 1 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 30 | 0.30 | aborted | failed:unexpected_error | - | - | 0.986 | 1.476 | 9.664 | 1.000 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 35 | 0.35 | aborted | failed:unexpected_error | - | - | 2.215 | 8.929 | 30.197 | 1.000 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 40 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 1.280 | 2.472 | 7.890 | 1 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.11s exceeded cutoff=3.10s |
| 10 | 45 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 1.204 | 1.738 | 8.441 | 0.843 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.11s exceeded cutoff=3.10s |
| 10 | 50 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 1.389 | 2.366 | 10.221 | 0.972 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.41s exceeded cutoff=3.40s |
| 10 | 55 | 0.55 | aborted | failed:early_abort_slow_convergence | - | - | 1.690 | 3.290 | 12.253 | 0.940 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 60 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 1.637 | 3.017 | 9.176 | 0.995 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.11s exceeded cutoff=3.10s |
| 10 | 65 | 0.65 | aborted | failed:early_abort_slow_convergence | - | - | 1.783 | 3.136 | 17.511 | 0.981 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.11s exceeded cutoff=3.10s |
| 10 | 70 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 1.873 | 4.091 | 9.872 | 0.943 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 75 | 0.75 | success | feasible | 0.764 | 2.760 | 1.756 | 4.804 | 34.728 | 0.944 | 80.0 | none | - |
| 20 | 5 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 0.313 | 0.468 | 6.423 | 0.904 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 20 | 10 | 0.20 | aborted | failed:unexpected_error | - | - | 0.610 | 0.692 | 10.167 | 1.000 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 15 | 0.30 | aborted | failed:unexpected_error | - | - | 0.861 | 1.772 | 3.898 | 1.056 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.056m exceeded limit=1.000m |
| 20 | 20 | 0.40 | aborted | failed:unexpected_error | - | - | 0.810 | 1.229 | 13.077 | 1 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 25 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.773 | 1.451 | 6.231 | 0.877 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 20 | 30 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 1.025 | 2.072 | 8.462 | 0.990 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 20 | 35 | 0.70 | success | feasible | 0.772 | 2.980 | 0.984 | 1.647 | 8.744 | 0.959 | 71.9 | none | - |
| 20 | 40 | 0.80 | success | feasible | 0.436 | 2.600 | 1.113 | 1.921 | 11.262 | 0.910 | 80.0 | none | - |
| 20 | 45 | 0.90 | success | feasible | 0.356 | 2.480 | 1.199 | 2.248 | 10.235 | 0.895 | 73.8 | none | - |
| 20 | 50 | 1 | success | feasible | 0.556 | 2.680 | 1.275 | 2.262 | 10.412 | 0.998 | 42.6 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.802 | 2.840 | 1.440 | 3.084 | 15.565 | 0.918 | 36.6 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.315 | 2.200 | 1.557 | 2.861 | 11.015 | 0.809 | 37.0 | none | - |
| 20 | 65 | 1.30 | aborted | failed:unexpected_error | - | - | 2.117 | 3.155 | 10.433 | 1.000 | 33.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 20 | 70 | 1.40 | success | feasible | 0.460 | 2.520 | 1.810 | 3.775 | 16.881 | 1 | 49.6 | none | - |
| 20 | 75 | 1.50 | success | feasible | 0.424 | 2.480 | 1.965 | 4.282 | 11.476 | 1.000 | 53.1 | none | - |
| 30 | 5 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 0.269 | 0.403 | 1.305 | 0.909 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 30 | 10 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 0.600 | 0.878 | 6.723 | 0.932 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 30 | 15 | 0.45 | aborted | failed:unexpected_error | - | - | 0.473 | 0.767 | 0.996 | 1 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 30 | 20 | 0.60 | success | feasible | 0.710 | 3.180 | 0.674 | 1.145 | 7.798 | 0.732 | 43.1 | none | - |
| 30 | 25 | 0.75 | success | feasible | 0.572 | 2.790 | 0.714 | 1.028 | 9.219 | 0.952 | 60.3 | none | - |
| 30 | 30 | 0.90 | success | feasible | 0.323 | 2.490 | 0.930 | 2.058 | 8.260 | 0.917 | 51.3 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.417 | 2.670 | 0.809 | 1.242 | 8.662 | 0.958 | 39.9 | none | - |
| 30 | 40 | 1.20 | success | feasible | 0.417 | 2.610 | 1.123 | 2.240 | 9.323 | 0.627 | 32.9 | none | - |
| 30 | 45 | 1.35 | aborted | failed:unexpected_error | - | - | 1.232 | 1.554 | 1.644 | 1.000 | 23.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 30 | 50 | 1.50 | aborted | failed:unexpected_error | - | - | 1.709 | 2.415 | 7.342 | 1.000 | 33.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 30 | 55 | 1.65 | aborted | failed:unexpected_error | - | - | 1.683 | 2.197 | 4.676 | 1.000 | 37.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 30 | 60 | 1.80 | success | feasible | 0.667 | 2.730 | 1.622 | 3.792 | 11.014 | 0.980 | 32.3 | none | - |
| 30 | 65 | 1.95 | success | feasible | 0.693 | 2.850 | 0.983 | 1.904 | 5.542 | 0.999 | 36.2 | none | - |
| 30 | 70 | 2.10 | success | feasible | 0.917 | 3.420 | 1.803 | 4.420 | 10.022 | 1.000 | 67.0 | none | - |
| 30 | 75 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 2.221 | 4.565 | 8.542 | 1.000 | 35.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 40 | 5 | 0.20 | aborted | failed:unexpected_error | - | - | 0.321 | 0.540 | 0.912 | 1.000 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 40 | 10 | 0.40 | aborted | failed:unexpected_error | - | - | 0.632 | 1.019 | 1.179 | 1.091 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.091m exceeded limit=1.000m |
| 40 | 15 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 0.668 | 0.952 | 5.859 | 0.624 | 60.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 40 | 20 | 0.80 | success | feasible | 0.531 | 2.760 | 0.683 | 0.958 | 3.370 | 0.967 | 38.5 | none | - |
| 40 | 25 | 1 | aborted | failed:unexpected_error | - | - | 1.294 | 2.337 | 4.385 | 1.000 | 37.1 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 40 | 30 | 1.20 | success | feasible | 0.397 | 2.640 | 1.160 | 2.157 | 7.366 | 0.754 | 35.3 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.177 | 2.120 | 1.409 | 2.535 | 7.506 | 0.760 | 28.7 | none | - |
| 40 | 40 | 1.60 | success | feasible | 0.481 | 2.680 | 1.526 | 2.724 | 7.006 | 1.000 | 34.9 | none | - |
| 40 | 45 | 1.80 | success | feasible | 0.406 | 2.600 | 1.704 | 3.289 | 8.096 | 0.916 | 28.7 | none | - |
| 40 | 50 | 2 | success | feasible | 0.740 | 2.880 | 1.819 | 3.286 | 9.806 | 0.986 | 33.9 | none | - |
| 40 | 55 | 2.20 | success | feasible | 0.835 | 3.080 | 2.169 | 4.623 | 15.406 | 0.999 | 36.4 | none | - |
| 40 | 60 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 2.245 | 3.671 | 10.568 | 1.000 | 72.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 40 | 65 | 2.60 | aborted | failed:early_abort_slow_convergence | - | - | 3.606 | 8.675 | 30.492 | 0.832 | 47.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 40 | 70 | 2.80 | success | feasible | 0.885 | 3.200 | 2.603 | 5.228 | 14.267 | 0.847 | 50.2 | none | - |
| 40 | 75 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 3.372 | 6.314 | 12.004 | 1 | 51.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.40s |
| 50 | 5 | 0.25 | aborted | failed:unexpected_error | - | - | 0.408 | 0.560 | 4.343 | 1.057 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.057m exceeded limit=1.000m |
| 50 | 10 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.601 | 0.758 | 5.062 | 0.918 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 15 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 0.627 | 0.806 | 2.668 | 0.918 | 67.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.40s |
| 50 | 20 | 1 | success | feasible | 0.472 | 2.700 | 0.870 | 1.926 | 4.458 | 0.981 | 31.0 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.392 | 2.650 | 1.064 | 2.018 | 7.963 | 0.604 | 33.7 | none | - |
| 50 | 30 | 1.50 | success | feasible | 0.195 | 2.450 | 1.214 | 1.749 | 8.570 | 0.885 | 28.1 | none | - |
| 50 | 35 | 1.75 | aborted | failed:unexpected_error | - | - | 2.740 | 5.745 | 7.855 | 1.131 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.131m exceeded limit=1.000m |
| 50 | 40 | 2 | aborted | failed:unexpected_error | - | - | 2.619 | 4.491 | 5.839 | 1.000 | 49.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 45 | 2.25 | aborted | failed:unexpected_error | - | - | 2.288 | 6.451 | 7.357 | 1.000 | 32.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 50 | 2.50 | aborted | failed:unexpected_error | - | - | 2.059 | 3.201 | 3.603 | 1.000 | 25.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 55 | 2.75 | aborted | failed:early_abort_slow_convergence | - | - | 2.310 | 4.532 | 7.896 | 0.758 | 45.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 60 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 2.276 | 3.833 | 6.258 | 1.000 | 36.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 65 | 3.25 | aborted | failed:early_abort_slow_convergence | - | - | 2.695 | 5.394 | 7.704 | 1.000 | 33.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 70 | 3.50 | aborted | failed:unexpected_error | - | - | 2.783 | 4.494 | 5.325 | 1.000 | 15.1 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 50 | 75 | 3.75 | aborted | failed:unexpected_error | - | - | 3.457 | 6.253 | 6.388 | 1.000 | 41.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 5 | 0.30 | aborted | failed:unexpected_error | - | - | 0.374 | 0.572 | 1.284 | 1.008 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.008m exceeded limit=1.000m |
| 60 | 10 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 0.503 | 0.746 | 1.443 | 0.973 | 54.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 60 | 15 | 0.90 | success | feasible | 0.109 | 2.400 | 0.709 | 0.969 | 8.780 | 0.950 | 44.1 | none | - |
| 60 | 20 | 1.20 | aborted | failed:unexpected_error | - | - | 1.070 | 1.672 | 3.347 | 1.001 | 66.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.001m exceeded limit=1.000m |
| 60 | 25 | 1.50 | success | feasible | 0.281 | 2.400 | 1.484 | 4.958 | 15.529 | 0.872 | 28.6 | none | - |
| 60 | 30 | 1.80 | success | feasible | 0.582 | 2.820 | 1.268 | 1.889 | 8.384 | 0.987 | 33.7 | none | - |
| 60 | 35 | 2.10 | aborted | failed:unexpected_error | - | - | 1.812 | 3.603 | 5.798 | 1.000 | 11.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 60 | 40 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 1.700 | 4.227 | 6.072 | 0.996 | 41.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 60 | 45 | 2.70 | success | feasible | 0.875 | 3.600 | 1.864 | 5.412 | 15.051 | 1.000 | 60.7 | none | - |
| 60 | 50 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 2.071 | 4.572 | 7.555 | 1.000 | 27.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 60 | 55 | 3.30 | aborted | failed:unexpected_error | - | - | 2.200 | 2.513 | 2.564 | 1.000 | 21.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 60 | 3.60 | aborted | failed:unexpected_error | - | - | 2.217 | 2.918 | 2.944 | 1.000 | 37.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 65 | 3.90 | aborted | failed:unexpected_error | - | - | 2.946 | 4.310 | 9.753 | 1.000 | 22.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 70 | 4.20 | aborted | failed:unexpected_error | - | - | 2.670 | 3.548 | 4.823 | 1.000 | 42.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 75 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 5.178 | 10.183 | 13.871 | 1.000 | 28.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 70 | 5 | 0.35 | aborted | failed:unexpected_error | - | - | 0.375 | 0.451 | 0.535 | 1.000 | 41.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 10 | 0.70 | success | feasible | 0 | 1.820 | 0.608 | 0.820 | 5.432 | 0.532 | 50.3 | none | - |
| 70 | 15 | 1.05 | success | feasible | 0.453 | 2.730 | 0.825 | 1.057 | 3.738 | 0.985 | 49.0 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.062 | 2.100 | 1.022 | 1.348 | 7.546 | 0.645 | 22.5 | none | - |
| 70 | 25 | 1.75 | aborted | failed:unexpected_error | - | - | 1.506 | 3.397 | 4.960 | 1.000 | 24.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 30 | 2.10 | aborted | failed:unexpected_error | - | - | 1.517 | 1.914 | 2.113 | 1 | 11.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 35 | 2.45 | aborted | failed:unexpected_error | - | - | 1.761 | 2.358 | 3.077 | 1.000 | 31.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 40 | 2.80 | aborted | failed:unexpected_error | - | - | 2.132 | 2.665 | 5.869 | 1.000 | 22.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 45 | 3.15 | aborted | failed:unexpected_error | - | - | 2.380 | 3.845 | 3.873 | 1.000 | 25.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 50 | 3.50 | aborted | failed:unexpected_error | - | - | 3.397 | 5.759 | 8.018 | 1.000 | 20.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 55 | 3.85 | aborted | failed:early_abort_slow_convergence | - | - | 3.072 | 5.566 | 10.870 | 1.000 | 28.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.87s exceeded cutoff=2.82s |
| 70 | 60 | 4.20 | aborted | failed:unexpected_error | - | - | 3.536 | 6.020 | 6.954 | 1.000 | 42.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 65 | 4.55 | aborted | failed:early_abort_slow_convergence | - | - | 4.297 | 6.980 | 15.150 | 0.993 | 38.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.87s exceeded cutoff=2.82s |
| 70 | 70 | 4.90 | aborted | failed:unexpected_error | - | - | 4.682 | 12.910 | 15.442 | 1.000 | 27.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 75 | 5.25 | aborted | failed:unexpected_error | - | - | 4.499 | 10.563 | 11.786 | 1.000 | 27.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 5 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 0.374 | 0.480 | 0.629 | 0.991 | 52.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 10 | 0.80 | success | feasible | 0.215 | 2.560 | 0.612 | 1.214 | 4.383 | 0.808 | 45.4 | none | - |
| 80 | 15 | 1.20 | success | feasible | 0.446 | 2.720 | 0.905 | 1.618 | 6.817 | 0.865 | 28.6 | none | - |
| 80 | 20 | 1.60 | success | feasible | 0.454 | 2.720 | 1.009 | 1.641 | 10.446 | 0.982 | 43.6 | none | - |
| 80 | 25 | 2 | aborted | failed:unexpected_error | - | - | 1.614 | 2.783 | 4.579 | 1.190 | 63.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.190m exceeded limit=1.000m |
| 80 | 30 | 2.40 | success | feasible | 0.827 | 4.640 | 1.491 | 3.818 | 5.994 | 0.894 | 50.1 | none | - |
| 80 | 35 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 2.042 | 5.238 | 7.228 | 1.000 | 53.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 40 | 3.20 | aborted | failed:early_abort_slow_convergence | - | - | 2.018 | 2.579 | 4.471 | 1.000 | 37.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.40s |
| 80 | 45 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 3.464 | 5.865 | 11.491 | 1.000 | 25.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 80 | 50 | 4 | aborted | failed:unexpected_error | - | - | 3.275 | 4.835 | 5.918 | 1.000 | 15.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 80 | 55 | 4.40 | aborted | failed:unexpected_error | - | - | 4.949 | 7.664 | 10.345 | 1.000 | 42.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 60 | 4.80 | aborted | failed:unexpected_error | - | - | 3.162 | 5.215 | 8.815 | 1.000 | 27.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 80 | 65 | 5.20 | aborted | failed:unexpected_error | - | - | 3.768 | 5.593 | 6.346 | 1.000 | 19.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 70 | 5.60 | aborted | failed:unexpected_error | - | - | 4.715 | 8.974 | 10.784 | 1.000 | 48.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 80 | 75 | 6 | aborted | failed:unexpected_error | - | - | 7.154 | 12.764 | 13.651 | 1.001 | 40.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.001m exceeded limit=1.000m |
| 90 | 5 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 0.439 | 0.728 | 1.385 | 0.413 | 13.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 90 | 10 | 0.90 | aborted | failed:unexpected_error | - | - | 1.116 | 3.117 | 4.366 | 1.000 | 34.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 90 | 15 | 1.35 | success | feasible | 0.357 | 2.700 | 0.907 | 1.209 | 1.774 | 0.432 | 27.3 | none | - |
| 90 | 20 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 1.953 | 4.643 | 6.637 | 1.000 | 46.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 25 | 2.25 | aborted | failed:unexpected_error | - | - | 2.168 | 4.139 | 5.783 | 1.000 | 10.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 30 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 3.106 | 6.736 | 10.369 | 0.957 | 58.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 90 | 35 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 3.562 | 6.114 | 11.532 | 0.960 | 48.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 40 | 3.60 | aborted | failed:unexpected_error | - | - | 3.261 | 6.937 | 8.610 | 1.000 | 24.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 45 | 4.05 | aborted | failed:unexpected_error | - | - | 2.964 | 4.536 | 5.040 | 1.000 | 19.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 90 | 50 | 4.50 | aborted | failed:unexpected_error | - | - | 4.530 | 9.949 | 10.171 | 1.000 | 39.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 90 | 55 | 4.95 | aborted | failed:unexpected_error | - | - | 3.405 | 3.874 | 3.927 | 1.000 | 20.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 60 | 5.40 | aborted | failed:unexpected_error | - | - | 6.326 | 15.733 | 16.530 | 1.000 | 26.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 65 | 5.85 | aborted | failed:unexpected_error | - | - | 4.537 | 8.175 | 9.733 | 1.000 | 42.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 90 | 70 | 6.30 | aborted | failed:early_abort_slow_convergence | - | - | 5.075 | 8.283 | 9.575 | 0.987 | 39.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 90 | 75 | 6.75 | aborted | failed:early_abort_slow_convergence | - | - | 6.995 | 10.120 | 15.150 | 0.996 | 36.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 100 | 5 | 0.50 | aborted | failed:unexpected_error | - | - | 0.705 | 1.647 | 4.232 | 1.407 | 66.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.407m exceeded limit=1.000m |
| 100 | 10 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 0.710 | 0.852 | 2.529 | 0.960 | 42.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 15 | 1.50 | success | feasible | 0.720 | 3.700 | 0.951 | 1.689 | 5.003 | 0.802 | 26.6 | none | - |
| 100 | 20 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 1.790 | 2.791 | 7.793 | 0.975 | 59.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 25 | 2.50 | aborted | failed:unexpected_error | - | - | 3.619 | 9.224 | 14.272 | 1.145 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.145m exceeded limit=1.000m |
| 100 | 30 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 3.325 | 5.897 | 9.982 | 0.770 | 59.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 35 | 3.50 | aborted | failed:unexpected_error | - | - | 2.906 | 6.878 | 9.325 | 1.000 | 25.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 40 | 4 | aborted | failed:unexpected_error | - | - | 2.346 | 3.625 | 4.210 | 1.000 | 18.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 100 | 45 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 2.737 | 3.975 | 4.298 | 0.961 | 36.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.40s |
| 100 | 50 | 5 | aborted | failed:unexpected_error | - | - | 4.180 | 6.867 | 7.563 | 1.000 | 26.1 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 100 | 55 | 5.50 | aborted | failed:unexpected_error | - | - | 5.922 | 10.407 | 13.250 | 1.000 | 35.9 | unexpected_error | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 100 | 60 | 6 | aborted | failed:unexpected_error | - | - | 3.982 | 5.461 | 5.851 | 1.000 | 33.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 65 | 6.50 | aborted | failed:unexpected_error | - | - | 7.161 | 15.008 | 17.779 | 1.000 | 15.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 70 | 7 | aborted | failed:early_abort_slow_convergence | - | - | 3.789 | 4.940 | 6.792 | 0.996 | 36.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 75 | 7.50 | aborted | failed:early_abort_slow_convergence | - | - | 4.823 | 7.320 | 8.938 | 0.996 | 32.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
