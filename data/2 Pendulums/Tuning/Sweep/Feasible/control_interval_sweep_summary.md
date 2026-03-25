# Control-Interval Sweep Summary for 2 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 36 / 36 / 27
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 70 ms / H=10
- Feasibility context: feasible
- Control interval: 70 ms, Horizon: 10 (0.70 s)
- Score: 0
- Convergence time: 1.820 s
- Avg / P95 / Max solve: 0.284 / 0.349 / 0.582 ms
- Cart max displacement: 0.532 m
- Max force: 50.3 N

## Why This Won

- Ranked from 27 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 60 ms / H=15 with max solve time 0.557 ms.
- Smallest cart displacement among converged rows: 90 ms / H=15 with cart max 0.432 m.
- Feasible coverage is 0.180 of the explored grid; relaxed-feasible coverage is 0.180.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms / H=10 | feasible | 0 | 1.820 | 0.284 | 0.349 | 0.582 | 0.532 | 50.3 |
| 2 | 70 ms / H=20 | feasible | 0.062 | 2.100 | 0.507 | 0.588 | 0.681 | 0.645 | 22.5 |
| 3 | 60 ms / H=15 | feasible | 0.106 | 2.400 | 0.357 | 0.445 | 0.557 | 0.950 | 44.1 |
| 4 | 40 ms / H=35 | feasible | 0.135 | 2.120 | 0.708 | 0.821 | 0.991 | 0.760 | 28.7 |
| 5 | 60 ms / H=25 | feasible | 0.140 | 2.400 | 0.491 | 0.615 | 0.804 | 0.872 | 28.6 |
| 6 | 50 ms / H=30 | feasible | 0.192 | 2.450 | 0.533 | 0.641 | 0.910 | 0.885 | 28.1 |
| 7 | 80 ms / H=10 | feasible | 0.212 | 2.560 | 0.382 | 0.623 | 1.358 | 0.808 | 45.4 |
| 8 | 30 ms / H=40 | feasible | 0.285 | 2.610 | 0.488 | 0.589 | 0.878 | 0.627 | 32.9 |

## Failure / Exclusion Breakdown

- `failed_run`: 114
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 9
- `feasible`: 27

## Best By Specialty

- Fastest convergence: 70 ms / H=10 (1.820 s)
- Lowest P95 solve time: 70 ms / H=10 (0.349 ms)
- Smallest cart displacement: 90 ms / H=15 (0.432 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=75 | deadline_missed | - | 2.780 | 5.422 | 0.965 |
| 20 | 20 ms / H=45 | feasible | 0.300 | 2.480 | 0.660 | 0.895 |
| 30 | 30 ms / H=40 | feasible | 0.285 | 2.610 | 0.589 | 0.627 |
| 40 | 40 ms / H=35 | feasible | 0.135 | 2.120 | 0.821 | 0.760 |
| 50 | 50 ms / H=30 | feasible | 0.192 | 2.450 | 0.641 | 0.885 |
| 60 | 60 ms / H=15 | feasible | 0.106 | 2.400 | 0.445 | 0.950 |
| 70 | 70 ms / H=10 | feasible | 0 | 1.820 | 0.349 | 0.532 |
| 80 | 80 ms / H=10 | feasible | 0.212 | 2.560 | 0.623 | 0.808 |
| 90 | 90 ms / H=15 | feasible | 0.442 | 2.700 | 1.942 | 0.432 |
| 100 | 100 ms / H=10 | feasible | 0.815 | 3 | 2.723 | 0.960 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 70 ms / H=10 | feasible | 0 | 1.820 | 0.349 | 0.532 |
| 15 | 60 ms / H=15 | feasible | 0.106 | 2.400 | 0.445 | 0.950 |
| 20 | 70 ms / H=20 | feasible | 0.062 | 2.100 | 0.588 | 0.645 |
| 25 | 60 ms / H=25 | feasible | 0.140 | 2.400 | 0.615 | 0.872 |
| 30 | 50 ms / H=30 | feasible | 0.192 | 2.450 | 0.641 | 0.885 |
| 35 | 40 ms / H=35 | feasible | 0.135 | 2.120 | 0.821 | 0.760 |
| 40 | 30 ms / H=40 | feasible | 0.285 | 2.610 | 0.589 | 0.627 |
| 45 | 20 ms / H=45 | feasible | 0.300 | 2.480 | 0.660 | 0.895 |
| 50 | 40 ms / H=50 | feasible | 0.912 | 2.880 | 4.473 | 0.986 |
| 55 | 20 ms / H=55 | feasible | 0.892 | 2.840 | 3.132 | 0.918 |
| 60 | 30 ms / H=60 | feasible | 0.688 | 2.730 | 2.869 | 0.980 |
| 65 | 30 ms / H=65 | feasible | 0.908 | 2.850 | 4.363 | 0.999 |
| 70 | 20 ms / H=70 | deadline_missed | - | 2.520 | 4.165 | 1 |
| 75 | 20 ms / H=75 | deadline_missed | - | 2.480 | 6.860 | 1.000 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 0.265 | 0.479 | 2.357 | 1.000 | 77.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 0.435 | 0.755 | 1.154 | 0.900 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 0.784 | 1.876 | 12.722 | 0.994 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.11s exceeded cutoff=3.10s |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 0.736 | 1.245 | 3.253 | 1 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 1.328 | 3.434 | 11.143 | 1.024 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.024m exceeded limit=1.000m |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.199 | 2.687 | 11.088 | 1 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 35 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 1.425 | 1.908 | 34.109 | 1.000 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 40 | 0.40 | aborted | failed:slow_convergence | - | - | 1.661 | 3.960 | 18.530 | 0.885 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 45 | 0.45 | aborted | failed:slow_convergence | - | - | 1.886 | 5.999 | 24.109 | 0.843 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.11s exceeded cutoff=3.10s |
| 10 | 50 | 0.50 | aborted | failed:slow_convergence | - | - | 1.896 | 4.777 | 12.038 | 0.972 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.11s exceeded cutoff=3.10s |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 3.379 | 8.612 | 13.950 | 1.040 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.040m exceeded limit=1.000m |
| 10 | 60 | 0.60 | aborted | failed:slow_convergence | - | - | 1.929 | 4.308 | 14.564 | 0.995 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.11s exceeded cutoff=3.10s |
| 10 | 65 | 0.65 | aborted | failed:slow_convergence | - | - | 2.380 | 6.340 | 26.491 | 0.981 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 70 | 0.70 | success | deadline_missed | - | 2.890 | 2.401 | 6.044 | 29.872 | 0.943 | 80 | none | - |
| 10 | 75 | 0.75 | success | deadline_missed | - | 2.780 | 2.373 | 5.422 | 37.035 | 0.965 | 80.0 | none | - |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 0.381 | 0.954 | 3.333 | 0.904 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 0.632 | 0.764 | 9.035 | 1.000 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.862 | 1.419 | 2.399 | 1.056 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.056m exceeded limit=1.000m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 0.808 | 1.234 | 2.226 | 1 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 25 | 0.50 | aborted | failed:slow_convergence | - | - | 0.741 | 1.253 | 5.865 | 0.877 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 20 | 30 | 0.60 | aborted | failed:slow_convergence | - | - | 0.950 | 1.664 | 6.846 | 0.990 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 20 | 35 | 0.70 | success | feasible | 0.927 | 2.980 | 1.167 | 2.134 | 15.757 | 0.959 | 71.9 | none | - |
| 20 | 40 | 0.80 | success | deadline_missed | - | 2.600 | 1.493 | 3.478 | 35.519 | 0.910 | 80.0 | none | - |
| 20 | 45 | 0.90 | success | feasible | 0.300 | 2.480 | 0.530 | 0.660 | 1.496 | 0.895 | 73.8 | none | - |
| 20 | 50 | 1 | success | deadline_missed | - | 2.680 | 2.239 | 6.511 | 55.634 | 1.000 | 42.8 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.892 | 2.840 | 1.639 | 3.132 | 19.075 | 0.918 | 36.6 | none | - |
| 20 | 60 | 1.20 | success | deadline_missed | - | 2.200 | 1.945 | 4.726 | 20.926 | 0.809 | 37.0 | none | - |
| 20 | 65 | 1.30 | aborted | failed:track_limit_exceeded | - | - | 2.310 | 4.200 | 7.001 | 1.000 | 33.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 20 | 70 | 1.40 | success | deadline_missed | - | 2.520 | 2.099 | 4.165 | 20.279 | 1 | 49.6 | none | - |
| 20 | 75 | 1.50 | success | deadline_missed | - | 2.480 | 2.562 | 6.860 | 23.587 | 1.000 | 53.1 | none | - |
| 30 | 5 | 0.15 | aborted | failed:slow_convergence | - | - | 0.370 | 0.675 | 3.448 | 0.909 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 30 | 10 | 0.30 | aborted | failed:slow_convergence | - | - | 0.526 | 0.884 | 3.060 | 0.932 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 0.713 | 1.824 | 6.414 | 1 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 30 | 20 | 0.60 | aborted | failed:slow_convergence | - | - | 0.788 | 1.877 | 4.741 | 0.732 | 43.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 30 | 25 | 0.75 | success | feasible | 0.700 | 2.790 | 0.786 | 1.405 | 5.562 | 0.952 | 60.3 | none | - |
| 30 | 30 | 0.90 | success | deadline_missed | - | 2.490 | 0.684 | 0.895 | 48.449 | 0.917 | 51.3 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.481 | 2.670 | 1.072 | 1.785 | 21.774 | 0.958 | 39.9 | none | - |
| 30 | 40 | 1.20 | success | feasible | 0.285 | 2.610 | 0.488 | 0.589 | 0.878 | 0.627 | 32.9 | none | - |
| 30 | 45 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 1.203 | 1.852 | 1.902 | 1.000 | 23.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 30 | 50 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 1.875 | 2.874 | 6.290 | 1.000 | 33.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 30 | 55 | 1.65 | aborted | failed:track_limit_exceeded | - | - | 1.098 | 1.639 | 1.811 | 1.000 | 37.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 30 | 60 | 1.80 | success | feasible | 0.688 | 2.730 | 1.713 | 2.869 | 19.051 | 0.980 | 32.3 | none | - |
| 30 | 65 | 1.95 | success | feasible | 0.908 | 2.850 | 2.106 | 4.363 | 22.081 | 0.999 | 36.2 | none | - |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 1.988 | 3.594 | 4.526 | 1.000 | 67.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 1.801 | 2.841 | 3.397 | 1.000 | 35.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 40 | 5 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 0.325 | 0.473 | 0.500 | 1.000 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 1.004 | 2.905 | 4.639 | 1.091 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.091m exceeded limit=1.000m |
| 40 | 15 | 0.60 | aborted | failed:slow_convergence | - | - | 0.677 | 0.971 | 2.067 | 0.624 | 60.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 40 | 20 | 0.80 | success | feasible | 0.719 | 2.760 | 1.079 | 2.690 | 10.739 | 0.967 | 38.5 | none | - |
| 40 | 25 | 1 | aborted | failed:track_limit_exceeded | - | - | 1.104 | 1.612 | 1.789 | 1.000 | 37.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 40 | 30 | 1.20 | success | feasible | 0.462 | 2.640 | 1.487 | 3.788 | 16.647 | 0.754 | 35.3 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.135 | 2.120 | 0.708 | 0.821 | 0.991 | 0.760 | 28.7 | none | - |
| 40 | 40 | 1.60 | success | feasible | 0.565 | 2.680 | 1.925 | 4.237 | 19.509 | 1.000 | 34.9 | none | - |
| 40 | 45 | 1.80 | success | deadline_missed | - | 2.600 | 2.407 | 6.776 | 76.960 | 0.916 | 28.7 | none | - |
| 40 | 50 | 2 | success | feasible | 0.912 | 2.880 | 2.221 | 4.473 | 23.389 | 0.986 | 33.9 | none | - |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 3.522 | 11.475 | 21.599 | 0.999 | 36.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 2.514 | 4.055 | 4.858 | 1.000 | 72.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 1.490 | 1.720 | 2.469 | 0.832 | 47.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 2.515 | 3.760 | 6.557 | 0.847 | 50.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 3.462 | 7.114 | 16.380 | 1 | 51.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 0.444 | 0.728 | 1.139 | 1.057 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.057m exceeded limit=1.000m |
| 50 | 10 | 0.50 | aborted | failed:slow_convergence | - | - | 1.063 | 1.009 | 29.231 | 0.918 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 15 | 0.75 | aborted | failed:slow_convergence | - | - | 0.818 | 1.131 | 8.365 | 0.918 | 67.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.10s |
| 50 | 20 | 1 | success | feasible | 0.504 | 2.700 | 0.909 | 1.486 | 7.072 | 0.981 | 31.0 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.465 | 2.650 | 1.328 | 3.195 | 18.031 | 0.604 | 33.7 | none | - |
| 50 | 30 | 1.50 | success | feasible | 0.192 | 2.450 | 0.533 | 0.641 | 0.910 | 0.885 | 28.1 | none | - |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 3.469 | 9.843 | 12.261 | 1.131 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.131m exceeded limit=1.000m |
| 50 | 40 | 2 | aborted | failed:track_limit_exceeded | - | - | 2.031 | 2.889 | 4.344 | 1.000 | 49.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 45 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 2.292 | 3.373 | 4.018 | 1.000 | 32.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 50 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 2.563 | 4.669 | 5.306 | 1.000 | 25.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 2.212 | 4.047 | 5.784 | 0.758 | 45.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.10s |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 2.260 | 3.586 | 4.990 | 1.000 | 36.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.10s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 2.957 | 5.132 | 9.762 | 1.000 | 33.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.10s |
| 50 | 70 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 2.620 | 3.275 | 3.616 | 1.000 | 15.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 50 | 75 | 3.75 | aborted | failed:track_limit_exceeded | - | - | 2.957 | 4.274 | 4.415 | 1.000 | 41.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.589 | 0.654 | 6.584 | 1.008 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.008m exceeded limit=1.000m |
| 60 | 10 | 0.60 | aborted | failed:slow_convergence | - | - | 0.601 | 0.857 | 4.973 | 0.973 | 54.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 60 | 15 | 0.90 | success | feasible | 0.106 | 2.400 | 0.357 | 0.445 | 0.557 | 0.950 | 44.1 | none | - |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 1.068 | 2.389 | 2.569 | 1.001 | 66.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.001m exceeded limit=1.000m |
| 60 | 25 | 1.50 | success | feasible | 0.140 | 2.400 | 0.491 | 0.615 | 0.804 | 0.872 | 28.6 | none | - |
| 60 | 30 | 1.80 | success | feasible | 0.842 | 2.820 | 2.226 | 7.339 | 23.973 | 0.987 | 33.7 | none | - |
| 60 | 35 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 1.260 | 1.916 | 1.990 | 1.000 | 11.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 1.594 | 2.346 | 6.809 | 0.996 | 41.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 2.243 | 3.842 | 8.725 | 1.000 | 60.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 2.149 | 3.265 | 6.013 | 1.000 | 27.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 60 | 55 | 3.30 | aborted | failed:track_limit_exceeded | - | - | 2.429 | 3.450 | 4.412 | 1.000 | 21.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 60 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 2.962 | 5.855 | 6.141 | 1.000 | 37.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 65 | 3.90 | aborted | failed:track_limit_exceeded | - | - | 2.795 | 4.173 | 4.870 | 1.000 | 22.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 70 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 2.635 | 3.856 | 4.138 | 1.000 | 42.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 4.824 | 7.060 | 12.512 | 1.000 | 28.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 0.638 | 1.710 | 2.688 | 1.000 | 41.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 10 | 0.70 | success | feasible | 0 | 1.820 | 0.284 | 0.349 | 0.582 | 0.532 | 50.3 | none | - |
| 70 | 15 | 1.05 | success | feasible | 0.658 | 2.730 | 1.335 | 3.816 | 13.677 | 0.985 | 49.0 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.062 | 2.100 | 0.507 | 0.588 | 0.681 | 0.645 | 22.5 | none | - |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 1.220 | 1.727 | 1.890 | 1.000 | 24.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 30 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 1.981 | 4.018 | 4.132 | 1 | 11.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 1.900 | 2.782 | 2.878 | 1.000 | 31.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 40 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 3.042 | 8.029 | 9.348 | 1.000 | 22.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 45 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 2.250 | 3.504 | 3.687 | 1.000 | 25.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 50 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 3.337 | 5.810 | 8.257 | 1.000 | 20.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 3.675 | 6.978 | 16.052 | 1.000 | 28.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.10s |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 3.520 | 5.594 | 6.149 | 1.000 | 42.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 4.574 | 8.381 | 19.339 | 0.993 | 38.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.10s |
| 70 | 70 | 4.90 | aborted | failed:track_limit_exceeded | - | - | 4.128 | 7.889 | 13.829 | 1.000 | 27.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 75 | 5.25 | aborted | failed:track_limit_exceeded | - | - | 4.123 | 7.023 | 11.162 | 1.000 | 27.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 5 | 0.40 | aborted | failed:slow_convergence | - | - | 0.528 | 0.826 | 2.633 | 0.991 | 73.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 80 | 10 | 0.80 | success | feasible | 0.212 | 2.560 | 0.382 | 0.623 | 1.358 | 0.808 | 45.4 | none | - |
| 80 | 15 | 1.20 | success | feasible | 0.521 | 2.720 | 1.020 | 1.862 | 7.617 | 0.865 | 28.6 | none | - |
| 80 | 20 | 1.60 | success | feasible | 0.567 | 2.720 | 1.381 | 2.799 | 12.681 | 0.982 | 43.6 | none | - |
| 80 | 25 | 2 | aborted | failed:track_limit_exceeded | - | - | 3.611 | 12.273 | 19.594 | 1.190 | 63.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.190m exceeded limit=1.000m |
| 80 | 30 | 2.40 | aborted | failed:slow_convergence | - | - | 1.787 | 4.160 | 4.277 | 0.894 | 50.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 2.177 | 5.552 | 8.889 | 1.000 | 53.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 2.158 | 2.764 | 4.788 | 1.000 | 37.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 3.064 | 4.973 | 6.210 | 1.000 | 25.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 50 | 4 | aborted | failed:track_limit_exceeded | - | - | 3.129 | 4.995 | 5.045 | 1.000 | 15.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 5.760 | 12.705 | 14.810 | 1.000 | 42.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 80 | 60 | 4.80 | aborted | failed:track_limit_exceeded | - | - | 2.968 | 3.788 | 4.317 | 1.000 | 27.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 80 | 65 | 5.20 | aborted | failed:track_limit_exceeded | - | - | 3.621 | 5.789 | 7.357 | 1.000 | 19.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 70 | 5.60 | aborted | failed:track_limit_exceeded | - | - | 4.135 | 5.978 | 6.347 | 1.000 | 48.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 80 | 75 | 6 | aborted | failed:track_limit_exceeded | - | - | 7.178 | 11.671 | 13.601 | 1.001 | 40.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.001m exceeded limit=1.000m |
| 90 | 5 | 0.45 | aborted | failed:slow_convergence | - | - | 0.475 | 0.648 | 0.753 | 0.413 | 13.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.10s |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 1.513 | 4.989 | 6.700 | 1.000 | 34.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 90 | 15 | 1.35 | success | feasible | 0.442 | 2.700 | 1.139 | 1.942 | 6.821 | 0.432 | 27.3 | none | - |
| 90 | 20 | 1.80 | aborted | failed:slow_convergence | - | - | 2.329 | 6.380 | 11.984 | 1.000 | 46.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.10s |
| 90 | 25 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 2.374 | 3.004 | 3.118 | 1.000 | 10.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 4.592 | 12.064 | 15.596 | 0.957 | 58.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.10s |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 4.407 | 9.254 | 20.627 | 0.960 | 48.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 3.943 | 8.188 | 27.491 | 1.000 | 24.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 3.091 | 4.782 | 5.589 | 1.000 | 19.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 4.589 | 8.093 | 10.406 | 1.000 | 39.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 90 | 55 | 4.95 | aborted | failed:track_limit_exceeded | - | - | 3.251 | 4.678 | 5.496 | 1.000 | 20.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 60 | 5.40 | aborted | failed:track_limit_exceeded | - | - | 3.884 | 4.670 | 4.902 | 1.000 | 26.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 3.003 | 5.060 | 6.060 | 1.000 | 42.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 90 | 70 | 6.30 | aborted | failed:slow_convergence | - | - | 5.456 | 9.134 | 10.789 | 0.987 | 39.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.10s |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 6.756 | 10.543 | 12.092 | 0.996 | 36.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 0.840 | 1.575 | 3.281 | 1.407 | 66.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.407m exceeded limit=1.000m |
| 100 | 10 | 1 | success | feasible | 0.815 | 3 | 1.212 | 2.723 | 15.444 | 0.960 | 42.0 | none | - |
| 100 | 15 | 1.50 | aborted | failed:slow_convergence | - | - | 1.040 | 1.584 | 4.479 | 0.802 | 26.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 1.648 | 2.495 | 3.220 | 0.975 | 63.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.10s |
| 100 | 25 | 2.50 | aborted | failed:slow_convergence | - | - | 2.256 | 3.606 | 4.657 | 0.983 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.10s |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 3.232 | 7.163 | 7.946 | 0.770 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.10s |
| 100 | 35 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 2.560 | 3.912 | 4.204 | 1.000 | 25.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 2.789 | 5.645 | 7.844 | 1.000 | 18.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 3.531 | 7.537 | 7.782 | 0.961 | 36.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.10s |
| 100 | 50 | 5 | aborted | failed:track_limit_exceeded | - | - | 4.888 | 8.205 | 8.576 | 1.000 | 26.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 7.652 | 15.612 | 15.986 | 1.000 | 35.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 100 | 60 | 6 | aborted | failed:track_limit_exceeded | - | - | 4.850 | 9.682 | 16.103 | 1.000 | 33.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 3.708 | 4.831 | 4.877 | 1.000 | 15.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 70 | 7 | aborted | failed:slow_convergence | - | - | 5.196 | 9.697 | 11.410 | 0.996 | 37.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.10s |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 6.798 | 18.693 | 31.517 | 0.996 | 32.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.10s |
