# Control-Interval Sweep Summary for 1 Pendulum (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 33 / 29 / 29
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 70 ms / H=15
- Feasibility context: feasible
- Control interval: 70 ms, Horizon: 15 (1.05 s)
- Score: 0.021
- Convergence time: 4.130 s
- Avg / P95 / Max solve: 0.688 / 0.921 / 6.938 ms
- Cart max displacement: 0.757 m
- Max force: 50 N

## Why This Won

- Ranked from 29 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 60 ms / H=15 with max solve time 3.492 ms.
- Smallest cart displacement among converged rows: 70 ms / H=20 with cart max 0.682 m.
- Feasible coverage is 0.193 of the explored grid; relaxed-feasible coverage is 0.193.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms / H=15 | feasible | 0.021 | 4.130 | 0.688 | 0.921 | 6.938 | 0.757 | 50 |
| 2 | 70 ms / H=10 | feasible | 0.050 | 4.270 | 0.520 | 0.779 | 7.102 | 1 | 50 |
| 3 | 70 ms / H=20 | feasible | 0.057 | 4.200 | 0.809 | 1.150 | 10.326 | 0.682 | 50 |
| 4 | 60 ms / H=15 | feasible | 0.086 | 4.380 | 0.507 | 0.781 | 3.492 | 1 | 50.0 |
| 5 | 50 ms / H=20 | feasible | 0.177 | 4.400 | 0.712 | 0.996 | 17.680 | 0.940 | 50.0 |
| 6 | 50 ms / H=25 | feasible | 0.188 | 4.400 | 0.903 | 1.355 | 32.834 | 0.687 | 50 |
| 7 | 30 ms / H=30 | feasible | 0.236 | 4.470 | 0.623 | 1.036 | 9 | 1 | 50 |
| 8 | 60 ms / H=20 | feasible | 0.255 | 4.560 | 0.943 | 1.114 | 36.017 | 0.814 | 50 |

## Failure / Exclusion Breakdown

- `failed_run`: 117
- `nonfinite_convergence`: 4
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 29

## Best By Specialty

- Fastest convergence: 70 ms / H=15 (4.130 s)
- Lowest P95 solve time: 70 ms / H=10 (0.779 ms)
- Smallest cart displacement: 70 ms / H=20 (0.682 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=45 | feasible | 0.368 | 4.540 | 1.505 | 1 |
| 30 | 30 ms / H=30 | feasible | 0.236 | 4.470 | 1.036 | 1 |
| 40 | 40 ms / H=25 | feasible | 0.414 | 4.600 | 2.279 | 1 |
| 50 | 50 ms / H=20 | feasible | 0.177 | 4.400 | 0.996 | 0.940 |
| 60 | 60 ms / H=15 | feasible | 0.086 | 4.380 | 0.781 | 1 |
| 70 | 70 ms / H=15 | feasible | 0.021 | 4.130 | 0.921 | 0.757 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 70 ms / H=10 | feasible | 0.050 | 4.270 | 0.779 | 1 |
| 15 | 70 ms / H=15 | feasible | 0.021 | 4.130 | 0.921 | 0.757 |
| 20 | 70 ms / H=20 | feasible | 0.057 | 4.200 | 1.150 | 0.682 |
| 25 | 50 ms / H=25 | feasible | 0.188 | 4.400 | 1.355 | 0.687 |
| 30 | 30 ms / H=30 | feasible | 0.236 | 4.470 | 1.036 | 1 |
| 35 | 30 ms / H=35 | feasible | 0.509 | 4.680 | 2.024 | 1 |
| 40 | 30 ms / H=40 | feasible | 0.455 | 4.680 | 1.552 | 0.864 |
| 45 | 20 ms / H=45 | feasible | 0.368 | 4.540 | 1.505 | 1 |
| 50 | 20 ms / H=50 | feasible | 0.457 | 4.600 | 1.400 | 1 |
| 55 | 20 ms / H=55 | feasible | 0.621 | 4.740 | 2.944 | 1 |
| 60 | 20 ms / H=60 | feasible | 0.691 | 4.800 | 3.598 | 0.924 |
| 65 | 20 ms / H=65 | feasible | 0.757 | 4.840 | 2.990 | 0.842 |
| 70 | 20 ms / H=70 | feasible | 0.825 | 4.900 | 4.117 | 0.767 |
| 75 | 20 ms / H=75 | feasible | 0.811 | 4.960 | 2.418 | 0.796 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:slow_convergence | - | - | 0.189 | 0.276 | 10.894 | 0.991 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.14s exceeded cutoff=5.13s |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 0.337 | 0.441 | 14.210 | 0.983 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.48s exceeded cutoff=5.47s |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 0.373 | 0.555 | 9.437 | 0.968 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=6.01s exceeded cutoff=6.00s |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 0.669 | 1.418 | 11.641 | 1.000 | 34.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 25 | 0.25 | aborted | failed:slow_convergence | - | - | 0.681 | 1.323 | 9.383 | 1 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.69s exceeded cutoff=5.68s |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.774 | 1.132 | 12.345 | 1 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 35 | 0.35 | aborted | failed:slow_convergence | - | - | 0.967 | 1.807 | 27.165 | 0.986 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.48s exceeded cutoff=5.47s |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 1.557 | 4.304 | 30.476 | 1 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 45 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 1.384 | 4.236 | 11.035 | 1 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 50 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 1.509 | 3.286 | 22.464 | 1.000 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 2.138 | 6.269 | 19.803 | 1 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 60 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 1.779 | 4.803 | 22.240 | 1 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 65 | 0.65 | aborted | failed:track_limit_exceeded | - | - | 2.528 | 7.460 | 25.568 | 1.006 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.006m exceeded limit=1.000m |
| 10 | 70 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 2.866 | 14.841 | 38.113 | 1 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 75 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 3.380 | 11.471 | 17.684 | 1.001 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.001m exceeded limit=1.000m |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 0.199 | 0.294 | 3.465 | 0.986 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.48s exceeded cutoff=5.47s |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 0.965 | 2.308 | 11.715 | 1.000 | 15.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.096 | 3.280 | 8.970 | 1 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 0.585 | 0.779 | 7.650 | 1.000 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 0.702 | 1.499 | 4.411 | 1.000 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 0.865 | 1.604 | 8.256 | 1 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 1.953 | 4.571 | 30.096 | 1.000 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 40 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 1.508 | 4.449 | 19.906 | 1 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 45 | 0.90 | success | feasible | 0.368 | 4.540 | 1.014 | 1.505 | 34.053 | 1 | 50 | none | - |
| 20 | 50 | 1 | success | feasible | 0.457 | 4.600 | 0.755 | 1.400 | 17.409 | 1 | 50 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.621 | 4.740 | 1.046 | 2.944 | 12.764 | 1 | 50 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.691 | 4.800 | 1.335 | 3.598 | 29.399 | 0.924 | 50 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.757 | 4.840 | 1.157 | 2.990 | 13.134 | 0.842 | 50 | none | - |
| 20 | 70 | 1.40 | success | feasible | 0.825 | 4.900 | 1.337 | 4.117 | 19.345 | 0.767 | 50 | none | - |
| 20 | 75 | 1.50 | success | feasible | 0.811 | 4.960 | 1.259 | 2.418 | 13.690 | 0.796 | 50 | none | - |
| 30 | 5 | 0.15 | aborted | failed:slow_convergence | - | - | 0.206 | 0.250 | 4.759 | 0.990 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.49s exceeded cutoff=5.47s |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.254 | 0.343 | 0.444 | 1 | 50.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 1.577 | 6.886 | 20.845 | 1.000 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 0.497 | 0.676 | 4.898 | 1.000 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 1.208 | 8.457 | 9.591 | 1.000 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 30 | 30 | 0.90 | success | feasible | 0.236 | 4.470 | 0.623 | 1.036 | 9 | 1 | 50 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.509 | 4.680 | 1.023 | 2.024 | 113.138 | 1 | 50 | none | - |
| 30 | 40 | 1.20 | success | feasible | 0.455 | 4.680 | 0.865 | 1.552 | 13.439 | 0.864 | 50 | none | - |
| 30 | 45 | 1.35 | success | feasible | 0.764 | 4.950 | 1.224 | 2.606 | 37.293 | 0.821 | 50 | none | - |
| 30 | 50 | 1.50 | success | feasible | 0.582 | 4.830 | 0.904 | 1.474 | 14.187 | 0.795 | 50 | none | - |
| 30 | 55 | 1.65 | success | feasible | 0.786 | 5.130 | 1.055 | 1.759 | 24.949 | 0.926 | 50 | none | - |
| 30 | 60 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 1.779 | 2.937 | 9.232 | 1.000 | 28.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 30 | 65 | 1.95 | aborted | failed:track_limit_exceeded | - | - | 1.519 | 3.289 | 10.090 | 1.000 | 30.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 30 | 70 | 2.10 | success | feasible | 0.875 | 5.610 | 1.233 | 2.942 | 14.569 | 1.000 | 50 | none | - |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 1.424 | 3.939 | 7.139 | 0.895 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.49s exceeded cutoff=5.47s |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 0.348 | 0.731 | 4.400 | 1.000 | 41.9 | slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.13s |
| 40 | 10 | 0.40 | aborted | failed:slow_convergence | - | - | 0.588 | 1.255 | 13.978 | 0.981 | 50.0 | slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.13s |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 0.411 | 0.550 | 0.584 | 1 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 0.815 | 0.882 | 10.153 | 1 | 50.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 40 | 25 | 1 | success | feasible | 0.414 | 4.600 | 0.969 | 2.279 | 11.074 | 1 | 50.0 | none | - |
| 40 | 30 | 1.20 | success | feasible | 0.425 | 4.600 | 0.921 | 2.306 | 15.378 | 0.857 | 50.0 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.889 | 5 | 1.838 | 8.211 | 76.098 | 0.816 | 50 | none | - |
| 40 | 40 | 1.60 | success | feasible | 0.541 | 4.800 | 1.015 | 2.197 | 12.023 | 0.899 | 50.0 | none | - |
| 40 | 45 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 1.452 | 4.312 | 8.352 | 1.000 | 38.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 40 | 50 | 2 | aborted | failed:track_limit_exceeded | - | - | 1.341 | 2.762 | 5.070 | 1.000 | 39.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 1.920 | 3.580 | 38.552 | 0.882 | 50.0 | slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.13s |
| 40 | 60 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 2.203 | 6.223 | 15.954 | 1.000 | 37.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 40 | 65 | 2.60 | success | feasible | 0.968 | 6.440 | 1.976 | 6.669 | 52.005 | 0.937 | 50 | none | - |
| 40 | 70 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 1.730 | 3.536 | 7.318 | 1.000 | 36.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 2.210 | 6.816 | 10.712 | 1.000 | 50.0 | slow_convergence | early_abort_slow_convergence: sim_time=5.84s exceeded cutoff=5.80s |
| 50 | 5 | 0.25 | aborted | failed:slow_convergence | - | - | 0.212 | 0.317 | 0.666 | 0.866 | 7.1 | slow_convergence | early_abort_slow_convergence: sim_time=5.50s exceeded cutoff=5.47s |
| 50 | 10 | 0.50 | aborted | failed:slow_convergence | - | - | 0.801 | 1.853 | 11.339 | 0.937 | 22.0 | slow_convergence | early_abort_slow_convergence: sim_time=5.15s exceeded cutoff=5.13s |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 0.766 | 1.707 | 6.078 | 1.000 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 50 | 20 | 1 | success | feasible | 0.177 | 4.400 | 0.712 | 0.996 | 17.680 | 0.940 | 50.0 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.188 | 4.400 | 0.903 | 1.355 | 32.834 | 0.687 | 50 | none | - |
| 50 | 30 | 1.50 | success | feasible | 0.546 | 4.800 | 0.834 | 1.854 | 8.413 | 0.808 | 50.0 | none | - |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 1.406 | 5.351 | 5.939 | 1.000 | 34.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 40 | 2 | aborted | failed:track_limit_exceeded | - | - | 1.468 | 4.227 | 6.336 | 1.000 | 37.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 45 | 2.25 | success | feasible | 0.879 | 5.650 | 1.279 | 4.147 | 11.315 | 0.939 | 50.0 | none | - |
| 50 | 50 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 1.788 | 4.877 | 11.052 | 1.000 | 32.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 55 | 2.75 | aborted | failed:track_limit_exceeded | - | - | 2.191 | 7.049 | 16.537 | 1.000 | 37.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 2.157 | 5.609 | 21.147 | 1.000 | 50.0 | slow_convergence | early_abort_slow_convergence: sim_time=5.15s exceeded cutoff=5.13s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 2.287 | 10.337 | 12.903 | 0.984 | 50.0 | slow_convergence | early_abort_slow_convergence: sim_time=5.15s exceeded cutoff=5.13s |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 1.977 | 5.383 | 11.756 | 0.975 | 50.0 | slow_convergence | early_abort_slow_convergence: sim_time=5.15s exceeded cutoff=5.13s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 2.317 | 6.553 | 11.951 | 0.972 | 50.0 | slow_convergence | early_abort_slow_convergence: sim_time=5.50s exceeded cutoff=5.47s |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.315 | 0.822 | 0.981 | 1.000 | 37.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 0.398 | 0.798 | 0.871 | 1 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 15 | 0.90 | success | feasible | 0.086 | 4.380 | 0.507 | 0.781 | 3.492 | 1 | 50.0 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.255 | 4.560 | 0.943 | 1.114 | 36.017 | 0.814 | 50 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0.266 | 4.560 | 0.879 | 1.191 | 23.352 | 0.768 | 50 | none | - |
| 60 | 30 | 1.80 | aborted | failed:slow_convergence | - | - | 1.023 | 1.442 | 13.773 | 0.964 | 33.1 | slow_convergence | early_abort_slow_convergence: sim_time=5.52s exceeded cutoff=5.47s |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 1.248 | 3.128 | 13.021 | 0.999 | 33.2 | slow_convergence | early_abort_slow_convergence: sim_time=5.52s exceeded cutoff=5.47s |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 1.453 | 2.354 | 42.728 | 1.000 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.52s exceeded cutoff=5.47s |
| 60 | 45 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 1.053 | 1.296 | 2.175 | 1 | 19.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 1.906 | 4.098 | 15.378 | 0.878 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.13s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 1.753 | 4.682 | 16.353 | 0.913 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.13s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 1.309 | 2.082 | 3.730 | 0.889 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.68s |
| 60 | 65 | 3.90 | success | nonfinite_convergence | - | - | 2.088 | 5.074 | 38.435 | 1.000 | 50 | none | - |
| 60 | 70 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 2.568 | 10.064 | 10.800 | 1 | 9.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 75 | 4.50 | success | nonfinite_convergence | - | - | 2.512 | 7.377 | 29.305 | 0.922 | 50 | none | - |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 0.751 | 2.860 | 6.827 | 1.000 | 23.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 10 | 0.70 | success | feasible | 0.050 | 4.270 | 0.520 | 0.779 | 7.102 | 1 | 50 | none | - |
| 70 | 15 | 1.05 | success | feasible | 0.021 | 4.130 | 0.688 | 0.921 | 6.938 | 0.757 | 50 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.057 | 4.200 | 0.809 | 1.150 | 10.326 | 0.682 | 50 | none | - |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 0.723 | 1.156 | 1.649 | 1.000 | 21.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 1.049 | 1.772 | 7.447 | 0.955 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.18s exceeded cutoff=5.13s |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 1.488 | 1.800 | 10.562 | 1.000 | 20.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 1.388 | 2.910 | 9.855 | 1.000 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.53s exceeded cutoff=5.47s |
| 70 | 45 | 3.15 | success | nonfinite_convergence | - | - | 3.540 | 16.119 | 65.477 | 1.000 | 50 | none | - |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 1.563 | 2.218 | 11.328 | 1.000 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.18s exceeded cutoff=5.13s |
| 70 | 55 | 3.85 | aborted | failed:track_limit_exceeded | - | - | 2.486 | 5.756 | 17.177 | 1.000 | 20.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 2.770 | 7.927 | 26.618 | 1.000 | 23.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 2.180 | 5.452 | 12.163 | 0.997 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=6.02s exceeded cutoff=6.00s |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 3.364 | 8.578 | 17.265 | 1.000 | 24.0 | slow_convergence | early_abort_slow_convergence: sim_time=5.18s exceeded cutoff=5.13s |
| 70 | 75 | 5.25 | success | nonfinite_convergence | - | - | 2.665 | 8.420 | 15.581 | 0.999 | 50 | none | - |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 0.261 | 0.356 | 0.376 | 1.000 | 29.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 80 | 10 | 0.80 | aborted | failed:slow_convergence | - | - | 0.658 | 1.015 | 8.875 | 0.616 | 10.5 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
| 80 | 15 | 1.20 | aborted | failed:slow_convergence | - | - | 0.912 | 1.429 | 16.561 | 0.480 | 20.5 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
| 80 | 20 | 1.60 | aborted | failed:slow_convergence | - | - | 0.829 | 0.990 | 8.693 | 0.741 | 20.7 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
| 80 | 25 | 2 | aborted | failed:slow_convergence | - | - | 1.305 | 4.991 | 14.045 | 0.885 | 20.3 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
| 80 | 30 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 0.977 | 1.485 | 2.290 | 1.000 | 13.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 35 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 1.011 | 1.335 | 1.831 | 1.000 | 19.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 40 | 3.20 | aborted | failed:track_limit_exceeded | - | - | 1.137 | 1.837 | 2.600 | 1.000 | 21.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 45 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 2.886 | 11.281 | 13.081 | 1.000 | 20.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 50 | 4 | aborted | failed:track_limit_exceeded | - | - | 2.085 | 7.495 | 10.667 | 1.000 | 18.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 55 | 4.40 | aborted | failed:track_limit_exceeded | - | - | 1.991 | 3.425 | 10.450 | 1.000 | 20.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 60 | 4.80 | aborted | failed:track_limit_exceeded | - | - | 2.772 | 8.318 | 12.297 | 1.000 | 21.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 65 | 5.20 | aborted | failed:track_limit_exceeded | - | - | 2.344 | 8.546 | 9.244 | 1.000 | 21.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 70 | 5.60 | aborted | failed:slow_convergence | - | - | 3.249 | 12.137 | 25.224 | 1.000 | 21.4 | slow_convergence | early_abort_slow_convergence: sim_time=5.52s exceeded cutoff=5.47s |
| 80 | 75 | 6 | aborted | failed:slow_convergence | - | - | 2.983 | 7.651 | 10.881 | 1 | 21.4 | slow_convergence | early_abort_slow_convergence: sim_time=5.68s exceeded cutoff=5.47s |
| 90 | 5 | 0.45 | aborted | failed:slow_convergence | - | - | 0.452 | 0.709 | 4.649 | 1.000 | 23.4 | slow_convergence | early_abort_slow_convergence: sim_time=5.49s exceeded cutoff=5.47s |
| 90 | 10 | 0.90 | aborted | failed:slow_convergence | - | - | 0.967 | 2.723 | 12.492 | 0.577 | 11.3 | slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.13s |
| 90 | 15 | 1.35 | aborted | failed:slow_convergence | - | - | 1.205 | 3.622 | 10.698 | 0.565 | 19.5 | slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.13s |
| 90 | 20 | 1.80 | aborted | failed:slow_convergence | - | - | 1.007 | 1.867 | 7.333 | 0.838 | 19.9 | slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.13s |
| 90 | 25 | 2.25 | aborted | failed:slow_convergence | - | - | 0.875 | 1.164 | 2.362 | 1.000 | 18.7 | slow_convergence | early_abort_slow_convergence: sim_time=5.49s exceeded cutoff=5.47s |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 1.785 | 5.503 | 14.717 | 1 | 17.3 | slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.13s |
| 90 | 35 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 1.695 | 3.590 | 4.476 | 1.000 | 19.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 1.528 | 2.634 | 5.758 | 1.000 | 19.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 2.010 | 6.580 | 7.614 | 1.000 | 19.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 2.419 | 9.309 | 12.951 | 1.000 | 18.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 55 | 4.95 | aborted | failed:track_limit_exceeded | - | - | 2.371 | 5.357 | 14.571 | 1.000 | 19.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 60 | 5.40 | aborted | failed:track_limit_exceeded | - | - | 2.906 | 10.413 | 20.943 | 1.000 | 19.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 65 | 5.85 | aborted | failed:slow_convergence | - | - | 2.872 | 8.342 | 12.590 | 1.000 | 20.0 | slow_convergence | early_abort_slow_convergence: sim_time=6.03s exceeded cutoff=6.00s |
| 90 | 70 | 6.30 | aborted | failed:slow_convergence | - | - | 2.998 | 8.387 | 13.906 | 1.000 | 19.2 | slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.13s |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 2.955 | 5.062 | 17.258 | 1 | 18.8 | slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.13s |
| 100 | 5 | 0.50 | aborted | failed:slow_convergence | - | - | 0.279 | 0.395 | 0.634 | 1.000 | 20.4 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
| 100 | 10 | 1 | aborted | failed:slow_convergence | - | - | 0.816 | 2.898 | 10.132 | 0.459 | 13.4 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
| 100 | 15 | 1.50 | aborted | failed:slow_convergence | - | - | 0.894 | 2.086 | 5.843 | 0.650 | 18.6 | slow_convergence | early_abort_slow_convergence: sim_time=6.10s exceeded cutoff=6.00s |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 1.006 | 1.567 | 7.808 | 0.930 | 18.1 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
| 100 | 25 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 1.569 | 4.153 | 6.140 | 1.000 | 17.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 30 | 3 | aborted | failed:track_limit_exceeded | - | - | 1.215 | 1.471 | 3.808 | 1.000 | 17.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 1.808 | 4.026 | 18.123 | 1.000 | 18.5 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 1.551 | 2.709 | 4.917 | 1.000 | 17.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 45 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 2.197 | 4.715 | 7.371 | 1.000 | 17.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 50 | 5 | aborted | failed:track_limit_exceeded | - | - | 2.597 | 9.043 | 12.795 | 1.000 | 18.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 1.989 | 2.308 | 11.327 | 1.000 | 18.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 60 | 6 | aborted | failed:slow_convergence | - | - | 2.967 | 6.391 | 15.044 | 0.994 | 18.6 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 2.257 | 3.059 | 3.590 | 1 | 15.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 100 | 70 | 7 | aborted | failed:track_limit_exceeded | - | - | 2.654 | 3.830 | 4.738 | 1.000 | 17.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 2.897 | 6.852 | 11.447 | 0.894 | 18.7 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
