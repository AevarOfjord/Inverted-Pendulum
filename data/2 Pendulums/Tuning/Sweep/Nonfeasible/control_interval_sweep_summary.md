# Control-Interval Sweep Summary for 2 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 39 / 39 / 39
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 70 ms / H=10
- Feasibility context: feasible
- Control interval: 70 ms, Horizon: 10 (0.70 s)
- Score: 0
- Convergence time: 1.820 s
- Avg / P95 / Max solve: 0.391 / 0.478 / 0.593 ms
- Cart max displacement: 0.532 m
- Max force: 50.3 N

## Why This Won

- Ranked from 39 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 70 ms / H=10 with max solve time 0.593 ms.
- Smallest cart displacement among converged rows: 90 ms / H=15 with cart max 0.432 m.
- Feasible coverage is 0.260 of the explored grid; relaxed-feasible coverage is 0.260.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms / H=10 | feasible | 0 | 1.820 | 0.391 | 0.478 | 0.593 | 0.532 | 50.3 |
| 2 | 70 ms / H=20 | feasible | 0.042 | 2.100 | 0.762 | 0.948 | 3.813 | 0.645 | 22.5 |
| 3 | 60 ms / H=15 | feasible | 0.091 | 2.400 | 0.443 | 0.558 | 1.308 | 0.950 | 44.1 |
| 4 | 60 ms / H=25 | feasible | 0.099 | 2.400 | 0.619 | 0.771 | 1.708 | 0.872 | 28.6 |
| 5 | 40 ms / H=35 | feasible | 0.124 | 2.120 | 0.948 | 1.232 | 2.031 | 0.760 | 28.7 |
| 6 | 50 ms / H=30 | feasible | 0.158 | 2.450 | 0.831 | 1.073 | 9.773 | 0.885 | 28.1 |
| 7 | 20 ms / H=60 | feasible | 0.189 | 2.200 | 1.064 | 1.329 | 47.868 | 0.809 | 37.0 |
| 8 | 30 ms / H=30 | feasible | 0.237 | 2.490 | 0.540 | 0.813 | 1.468 | 0.917 | 51.3 |

## Failure / Exclusion Breakdown

- `failed_run`: 111
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 39

## Best By Specialty

- Fastest convergence: 70 ms / H=10 (1.820 s)
- Lowest P95 solve time: 70 ms / H=10 (0.478 ms)
- Smallest cart displacement: 90 ms / H=15 (0.432 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=75 | feasible | 0.780 | 2.760 | 5.453 | 0.944 |
| 20 | 20 ms / H=60 | feasible | 0.189 | 2.200 | 1.329 | 0.809 |
| 30 | 30 ms / H=30 | feasible | 0.237 | 2.490 | 0.813 | 0.917 |
| 40 | 40 ms / H=35 | feasible | 0.124 | 2.120 | 1.232 | 0.760 |
| 50 | 50 ms / H=30 | feasible | 0.158 | 2.450 | 1.073 | 0.885 |
| 60 | 60 ms / H=15 | feasible | 0.091 | 2.400 | 0.558 | 0.950 |
| 70 | 70 ms / H=10 | feasible | 0 | 1.820 | 0.478 | 0.532 |
| 80 | 80 ms / H=10 | feasible | 0.242 | 2.560 | 1.355 | 0.808 |
| 90 | 90 ms / H=15 | feasible | 0.400 | 2.700 | 1.483 | 0.432 |
| 100 | 100 ms / H=10 | feasible | 0.700 | 3 | 2.200 | 0.960 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 70 ms / H=10 | feasible | 0 | 1.820 | 0.478 | 0.532 |
| 15 | 60 ms / H=15 | feasible | 0.091 | 2.400 | 0.558 | 0.950 |
| 20 | 70 ms / H=20 | feasible | 0.042 | 2.100 | 0.948 | 0.645 |
| 25 | 60 ms / H=25 | feasible | 0.099 | 2.400 | 0.771 | 0.872 |
| 30 | 50 ms / H=30 | feasible | 0.158 | 2.450 | 1.073 | 0.885 |
| 35 | 40 ms / H=35 | feasible | 0.124 | 2.120 | 1.232 | 0.760 |
| 40 | 20 ms / H=40 | feasible | 0.436 | 2.600 | 2.191 | 0.910 |
| 45 | 20 ms / H=45 | feasible | 0.264 | 2.480 | 1.007 | 0.895 |
| 50 | 20 ms / H=50 | feasible | 0.601 | 2.680 | 3.949 | 0.998 |
| 55 | 20 ms / H=55 | feasible | 0.829 | 2.840 | 5.324 | 0.918 |
| 60 | 20 ms / H=60 | feasible | 0.189 | 2.200 | 1.329 | 0.809 |
| 65 | 30 ms / H=65 | feasible | 0.816 | 2.850 | 4.994 | 0.999 |
| 70 | 20 ms / H=70 | feasible | 0.468 | 2.520 | 6.699 | 1 |
| 75 | 20 ms / H=75 | feasible | 0.304 | 2.480 | 1.641 | 1.000 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 0.225 | 0.348 | 0.603 | 1.000 | 77.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 0.648 | 1.264 | 9.427 | 0.900 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 0.683 | 1.048 | 8.927 | 1.000 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.11s exceeded cutoff=3.10s |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 0.907 | 2.740 | 6.994 | 1 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 1.359 | 3.983 | 18.019 | 1 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.466 | 5.066 | 15.663 | 1.000 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 35 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 2.199 | 9.543 | 24.215 | 1.000 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 40 | 0.40 | aborted | failed:slow_convergence | - | - | 1.417 | 3.845 | 10.386 | 1 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 45 | 0.45 | aborted | failed:slow_convergence | - | - | 1.341 | 2.776 | 12.610 | 0.843 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.11s exceeded cutoff=3.10s |
| 10 | 50 | 0.50 | aborted | failed:slow_convergence | - | - | 1.247 | 2.130 | 7.768 | 0.972 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.11s exceeded cutoff=3.10s |
| 10 | 55 | 0.55 | aborted | failed:slow_convergence | - | - | 1.989 | 5.391 | 12.522 | 0.940 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.11s exceeded cutoff=3.10s |
| 10 | 60 | 0.60 | aborted | failed:slow_convergence | - | - | 1.997 | 4.821 | 23.393 | 0.995 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.11s exceeded cutoff=3.10s |
| 10 | 65 | 0.65 | aborted | failed:slow_convergence | - | - | 1.740 | 3.054 | 12.302 | 0.981 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 70 | 0.70 | success | feasible | 0.908 | 2.890 | 2.285 | 5.533 | 63.405 | 0.943 | 80 | none | - |
| 10 | 75 | 0.75 | success | feasible | 0.780 | 2.760 | 2.134 | 5.453 | 15.974 | 0.944 | 80.0 | none | - |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 0.271 | 0.421 | 1.992 | 0.904 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 0.672 | 0.750 | 7.430 | 1.000 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.944 | 2.177 | 6.344 | 1.056 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.056m exceeded limit=1.000m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 0.800 | 1.374 | 5.862 | 1 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 25 | 0.50 | aborted | failed:slow_convergence | - | - | 1.027 | 2.988 | 13.924 | 0.877 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 20 | 30 | 0.60 | aborted | failed:slow_convergence | - | - | 0.891 | 1.376 | 6.500 | 0.990 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 20 | 35 | 0.70 | success | feasible | 0.800 | 2.980 | 1.029 | 1.753 | 14.354 | 0.959 | 71.9 | none | - |
| 20 | 40 | 0.80 | success | feasible | 0.436 | 2.600 | 1.202 | 2.191 | 48.023 | 0.910 | 80.0 | none | - |
| 20 | 45 | 0.90 | success | feasible | 0.264 | 2.480 | 0.817 | 1.007 | 17.639 | 0.895 | 73.8 | none | - |
| 20 | 50 | 1 | success | feasible | 0.601 | 2.680 | 1.552 | 3.949 | 54.201 | 0.998 | 42.6 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.829 | 2.840 | 2.026 | 5.324 | 79.052 | 0.918 | 36.6 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.189 | 2.200 | 1.064 | 1.329 | 47.868 | 0.809 | 37.0 | none | - |
| 20 | 65 | 1.30 | aborted | failed:track_limit_exceeded | - | - | 2.063 | 4.397 | 5.793 | 1.000 | 33.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 20 | 70 | 1.40 | success | feasible | 0.468 | 2.520 | 2.524 | 6.699 | 57.167 | 1 | 49.6 | none | - |
| 20 | 75 | 1.50 | success | feasible | 0.304 | 2.480 | 1.170 | 1.641 | 2.603 | 1.000 | 53.1 | none | - |
| 30 | 5 | 0.15 | aborted | failed:slow_convergence | - | - | 0.303 | 0.357 | 3.599 | 0.909 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 30 | 10 | 0.30 | aborted | failed:slow_convergence | - | - | 0.566 | 0.767 | 11.504 | 0.932 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 1.141 | 4.921 | 16.932 | 1 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 30 | 20 | 0.60 | aborted | failed:slow_convergence | - | - | 0.586 | 0.854 | 3.760 | 0.732 | 43.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 30 | 25 | 0.75 | success | feasible | 0.611 | 2.790 | 0.772 | 1.171 | 8.946 | 0.952 | 60.3 | none | - |
| 30 | 30 | 0.90 | success | feasible | 0.237 | 2.490 | 0.540 | 0.813 | 1.468 | 0.917 | 51.3 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.416 | 2.670 | 0.980 | 1.283 | 12.210 | 0.958 | 39.9 | none | - |
| 30 | 40 | 1.20 | success | feasible | 0.479 | 2.610 | 1.349 | 3.895 | 20.979 | 0.627 | 32.9 | none | - |
| 30 | 45 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 1.362 | 1.990 | 2.856 | 1.000 | 23.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 30 | 50 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 2.489 | 5.639 | 19.546 | 1.000 | 33.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 30 | 55 | 1.65 | aborted | failed:track_limit_exceeded | - | - | 1.676 | 2.755 | 3.755 | 1.000 | 37.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 30 | 60 | 1.80 | success | feasible | 0.711 | 2.730 | 2.302 | 6.497 | 52.349 | 0.980 | 32.3 | none | - |
| 30 | 65 | 1.95 | success | feasible | 0.816 | 2.850 | 1.956 | 4.994 | 17.929 | 0.999 | 36.2 | none | - |
| 30 | 70 | 2.10 | success | feasible | 0.953 | 3.420 | 2.023 | 5.683 | 19.404 | 1.000 | 67.0 | none | - |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 1.917 | 3.484 | 9.036 | 1.000 | 35.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 40 | 5 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 0.324 | 0.430 | 0.859 | 1.000 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 0.872 | 1.477 | 7.282 | 1.091 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.091m exceeded limit=1.000m |
| 40 | 15 | 0.60 | aborted | failed:slow_convergence | - | - | 0.830 | 1.585 | 7.218 | 0.624 | 60.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 40 | 20 | 0.80 | success | feasible | 0.646 | 2.760 | 1.055 | 3.167 | 20.904 | 0.967 | 38.5 | none | - |
| 40 | 25 | 1 | aborted | failed:track_limit_exceeded | - | - | 1.073 | 1.573 | 1.584 | 1.000 | 37.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 40 | 30 | 1.20 | success | feasible | 0.418 | 2.640 | 1.394 | 2.784 | 33.608 | 0.754 | 35.3 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.124 | 2.120 | 0.948 | 1.232 | 2.031 | 0.760 | 28.7 | none | - |
| 40 | 40 | 1.60 | success | feasible | 0.554 | 2.680 | 1.821 | 5.137 | 14.689 | 1.000 | 34.9 | none | - |
| 40 | 45 | 1.80 | success | feasible | 0.459 | 2.600 | 2.090 | 5.299 | 56.352 | 0.916 | 28.7 | none | - |
| 40 | 50 | 2 | success | feasible | 0.779 | 2.880 | 2.049 | 4.130 | 18.102 | 0.986 | 33.9 | none | - |
| 40 | 55 | 2.20 | success | feasible | 0.900 | 3.080 | 2.269 | 5.610 | 13.175 | 0.999 | 36.4 | none | - |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 2.401 | 4.762 | 6.810 | 1.000 | 72.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 2.294 | 3.989 | 6.173 | 0.832 | 47.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 2.543 | 3.911 | 5.624 | 0.847 | 50.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 4.237 | 8.494 | 53.716 | 1 | 51.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 0.343 | 0.502 | 0.960 | 1.057 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.057m exceeded limit=1.000m |
| 50 | 10 | 0.50 | aborted | failed:slow_convergence | - | - | 0.884 | 4.522 | 7.780 | 0.918 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 15 | 0.75 | aborted | failed:slow_convergence | - | - | 1.380 | 1.862 | 29.539 | 0.918 | 67.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.10s |
| 50 | 20 | 1 | success | feasible | 0.497 | 2.700 | 1.111 | 2.276 | 9.765 | 0.981 | 31.0 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.413 | 2.650 | 1.127 | 2.323 | 10.614 | 0.604 | 33.7 | none | - |
| 50 | 30 | 1.50 | success | feasible | 0.158 | 2.450 | 0.831 | 1.073 | 9.773 | 0.885 | 28.1 | none | - |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 2.660 | 5.554 | 8.064 | 1.131 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.131m exceeded limit=1.000m |
| 50 | 40 | 2 | aborted | failed:track_limit_exceeded | - | - | 1.547 | 1.998 | 2.412 | 1.000 | 49.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 45 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 3.784 | 13.056 | 29.646 | 1.000 | 32.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 50 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 3.189 | 12.221 | 12.990 | 1.000 | 25.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 55 | 2.75 | success | feasible | 0.863 | 3.250 | 2.173 | 5.050 | 18.939 | 0.758 | 45.1 | none | - |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 3.040 | 9.506 | 12.747 | 1.000 | 36.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.10s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 2.626 | 4.933 | 10.614 | 1.000 | 33.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.10s |
| 50 | 70 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 3.873 | 7.457 | 19.468 | 1.000 | 15.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 50 | 75 | 3.75 | aborted | failed:track_limit_exceeded | - | - | 4.660 | 11.510 | 24.316 | 1.000 | 41.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.447 | 0.958 | 2.843 | 1.008 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.008m exceeded limit=1.000m |
| 60 | 10 | 0.60 | aborted | failed:slow_convergence | - | - | 1.340 | 6.520 | 15.050 | 0.973 | 54.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 60 | 15 | 0.90 | success | feasible | 0.091 | 2.400 | 0.443 | 0.558 | 1.308 | 0.950 | 44.1 | none | - |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 1.168 | 2.079 | 4.169 | 1.001 | 66.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.001m exceeded limit=1.000m |
| 60 | 25 | 1.50 | success | feasible | 0.099 | 2.400 | 0.619 | 0.771 | 1.708 | 0.872 | 28.6 | none | - |
| 60 | 30 | 1.80 | success | feasible | 0.732 | 2.820 | 2.275 | 6.280 | 67.518 | 0.987 | 33.7 | none | - |
| 60 | 35 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 2.099 | 5.491 | 6.707 | 1.000 | 11.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 1.590 | 2.948 | 6.570 | 0.996 | 41.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 2.144 | 5.315 | 8.570 | 1.000 | 60.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 2.053 | 4.085 | 5.906 | 1.000 | 27.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 60 | 55 | 3.30 | aborted | failed:track_limit_exceeded | - | - | 2.074 | 2.640 | 2.696 | 1.000 | 21.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 60 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 2.561 | 3.809 | 5.953 | 1.000 | 37.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 65 | 3.90 | aborted | failed:track_limit_exceeded | - | - | 3.024 | 6.368 | 8.701 | 1.000 | 22.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 70 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 2.963 | 4.397 | 8.709 | 1.000 | 42.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 6.307 | 17.142 | 18.399 | 1.000 | 28.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 0.518 | 1.048 | 2.783 | 1.000 | 41.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 10 | 0.70 | success | feasible | 0 | 1.820 | 0.391 | 0.478 | 0.593 | 0.532 | 50.3 | none | - |
| 70 | 15 | 1.05 | success | feasible | 0.611 | 2.730 | 1.553 | 5.043 | 32.611 | 0.985 | 49.0 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.042 | 2.100 | 0.762 | 0.948 | 3.813 | 0.645 | 22.5 | none | - |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 1.127 | 1.361 | 1.407 | 1.000 | 24.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 30 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 3.373 | 6.772 | 8.655 | 1 | 11.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 1.900 | 2.128 | 6.574 | 1.000 | 31.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 40 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 2.018 | 2.646 | 4.755 | 1.000 | 22.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 45 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 2.718 | 4.097 | 4.603 | 1.000 | 25.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 50 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 5.182 | 17.449 | 26.416 | 1.000 | 20.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 2.852 | 4.382 | 6.805 | 1.000 | 28.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.10s |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 3.164 | 4.780 | 6.197 | 1.000 | 42.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 3.822 | 5.710 | 8.921 | 0.993 | 38.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.10s |
| 70 | 70 | 4.90 | aborted | failed:track_limit_exceeded | - | - | 4.397 | 9.317 | 9.774 | 1.000 | 27.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 75 | 5.25 | aborted | failed:track_limit_exceeded | - | - | 7.267 | 15.803 | 33.965 | 1.000 | 27.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 5 | 0.40 | aborted | failed:slow_convergence | - | - | 0.568 | 2.500 | 4.376 | 0.991 | 73.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 80 | 10 | 0.80 | success | feasible | 0.242 | 2.560 | 0.818 | 1.355 | 18.409 | 0.808 | 45.4 | none | - |
| 80 | 15 | 1.20 | success | feasible | 0.493 | 2.720 | 1.006 | 2.285 | 11.877 | 0.865 | 28.6 | none | - |
| 80 | 20 | 1.60 | success | feasible | 0.478 | 2.720 | 1.106 | 2.042 | 8.265 | 0.982 | 43.6 | none | - |
| 80 | 25 | 2 | aborted | failed:track_limit_exceeded | - | - | 2.172 | 4.135 | 17.777 | 1.190 | 63.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.190m exceeded limit=1.000m |
| 80 | 30 | 2.40 | aborted | failed:slow_convergence | - | - | 2.165 | 6.964 | 10.066 | 0.894 | 50.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 2.278 | 5.661 | 9.595 | 1.000 | 53.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 1.931 | 2.664 | 4.536 | 1.000 | 37.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 5.124 | 11.725 | 33.155 | 1.000 | 25.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 50 | 4 | aborted | failed:track_limit_exceeded | - | - | 3.353 | 5.730 | 10.345 | 1.000 | 15.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 5.179 | 9.434 | 12.167 | 1.000 | 42.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.10s |
| 80 | 60 | 4.80 | aborted | failed:track_limit_exceeded | - | - | 3.590 | 8.079 | 11.141 | 1.000 | 27.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 80 | 65 | 5.20 | aborted | failed:track_limit_exceeded | - | - | 5.021 | 10.809 | 12.003 | 1.000 | 19.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 70 | 5.60 | aborted | failed:track_limit_exceeded | - | - | 10.121 | 43.282 | 90.659 | 1.000 | 48.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 80 | 75 | 6 | aborted | failed:track_limit_exceeded | - | - | 7.167 | 12.157 | 14.598 | 1.001 | 40.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.001m exceeded limit=1.000m |
| 90 | 5 | 0.45 | aborted | failed:slow_convergence | - | - | 0.404 | 0.535 | 0.728 | 0.413 | 13.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.10s |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 0.684 | 0.892 | 0.970 | 1.000 | 34.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 90 | 15 | 1.35 | success | feasible | 0.400 | 2.700 | 0.970 | 1.483 | 7.668 | 0.432 | 27.3 | none | - |
| 90 | 20 | 1.80 | aborted | failed:slow_convergence | - | - | 2.073 | 5.593 | 7.945 | 1.000 | 46.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.10s |
| 90 | 25 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 2.110 | 3.448 | 3.850 | 1.000 | 10.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 2.758 | 4.973 | 8.367 | 0.957 | 58.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.10s |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 3.784 | 6.958 | 10.420 | 0.960 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.10s |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 3.674 | 8.621 | 9.883 | 1.000 | 24.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 2.999 | 4.237 | 4.326 | 1.000 | 19.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 6.149 | 13.011 | 16.213 | 1.000 | 39.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 90 | 55 | 4.95 | aborted | failed:track_limit_exceeded | - | - | 3.828 | 6.465 | 6.607 | 1.000 | 20.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 60 | 5.40 | aborted | failed:track_limit_exceeded | - | - | 5.532 | 13.588 | 15.601 | 1.000 | 26.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 7.053 | 22.243 | 42.444 | 1.000 | 42.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 90 | 70 | 6.30 | aborted | failed:track_limit_exceeded | - | - | 6.878 | 15.205 | 18.068 | 1.000 | 39.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 6.893 | 12.966 | 14.490 | 0.996 | 36.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 0.519 | 0.845 | 0.926 | 1.407 | 66.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.407m exceeded limit=1.000m |
| 100 | 10 | 1 | success | feasible | 0.700 | 3 | 0.815 | 2.200 | 6.288 | 0.960 | 42.0 | none | - |
| 100 | 15 | 1.50 | aborted | failed:slow_convergence | - | - | 1.087 | 2.123 | 4.169 | 0.802 | 26.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 2.807 | 9.201 | 21.087 | 0.975 | 63.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.10s |
| 100 | 25 | 2.50 | aborted | failed:slow_convergence | - | - | 2.184 | 3.324 | 6.763 | 0.983 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.10s |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 2.790 | 4.197 | 8.150 | 0.770 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.10s |
| 100 | 35 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 3.783 | 11.334 | 15.239 | 1.000 | 25.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 6.060 | 12.841 | 16.439 | 1.000 | 18.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 3.414 | 7.357 | 8.721 | 0.961 | 36.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.10s |
| 100 | 50 | 5 | aborted | failed:track_limit_exceeded | - | - | 5.900 | 13.175 | 16.731 | 1.000 | 26.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 10.834 | 39.144 | 40.262 | 1.000 | 35.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 100 | 60 | 6 | aborted | failed:track_limit_exceeded | - | - | 3.776 | 4.951 | 5.517 | 1.000 | 33.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 4.949 | 8.249 | 9.457 | 1.000 | 15.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 70 | 7 | aborted | failed:slow_convergence | - | - | 5.085 | 8.925 | 11.814 | 0.996 | 37.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.10s |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 5.235 | 9.539 | 13.050 | 0.996 | 32.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.10s |
