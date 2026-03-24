# Control-Interval Sweep Summary for 2 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 45 / 45 / 30
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 50 ms / H=15
- Feasibility context: feasible
- Control interval: 50 ms, Horizon: 15 (0.75 s)
- Score: 0.024
- Convergence time: 1.700 s
- Avg / P95 / Max solve: 0.376 / 0.680 / 1.390 ms
- Cart max displacement: 0.432 m
- Max force: 43.3 N

## Why This Won

- Ranked from 30 scoreable candidates after `strict` filtering.
- It offers the best conservative tradeoff between convergence speed and P95 solve time.

## Landscape Insights

- Best latency headroom row: 20 ms / H=30 with max solve time 0.848 ms.
- Smallest cart displacement among converged rows: 50 ms / H=15 with cart max 0.432 m.
- Feasible coverage is 0.200 of the explored grid; relaxed-feasible coverage is 0.200.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 ms / H=15 | feasible | 0.024 | 1.700 | 0.376 | 0.680 | 1.390 | 0.432 | 43.3 |
| 2 | 20 ms / H=30 | feasible | 0.083 | 1.680 | 0.376 | 0.535 | 0.848 | 0.586 | 80.0 |
| 3 | 40 ms / H=20 | feasible | 0.093 | 2 | 0.394 | 0.575 | 1.700 | 0.620 | 45.2 |
| 4 | 40 ms / H=35 | feasible | 0.110 | 1.960 | 0.652 | 0.879 | 3.024 | 0.533 | 30.3 |
| 5 | 70 ms / H=20 | feasible | 0.128 | 2.030 | 0.716 | 1.036 | 10.678 | 0.435 | 31.3 |
| 6 | 60 ms / H=25 | feasible | 0.131 | 2.100 | 0.554 | 0.851 | 1.778 | 0.707 | 26.6 |
| 7 | 30 ms / H=30 | feasible | 0.233 | 2.130 | 0.463 | 0.610 | 9.351 | 0.866 | 34.9 |
| 8 | 40 ms / H=40 | feasible | 0.238 | 2.120 | 0.787 | 1.082 | 2.345 | 0.778 | 29.2 |

## Failure / Exclusion Breakdown

- `failed_run`: 105
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 15
- `feasible`: 30

## Best By Specialty

- Fastest convergence: 20 ms / H=30 (1.680 s)
- Lowest P95 solve time: 20 ms / H=30 (0.535 ms)
- Smallest cart displacement: 50 ms / H=15 (0.432 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=50 | deadline_missed | - | 1.580 | 3.203 | 0.974 |
| 20 | 20 ms / H=30 | feasible | 0.083 | 1.680 | 0.535 | 0.586 |
| 30 | 30 ms / H=30 | feasible | 0.233 | 2.130 | 0.610 | 0.866 |
| 40 | 40 ms / H=20 | feasible | 0.093 | 2 | 0.575 | 0.620 |
| 50 | 50 ms / H=15 | feasible | 0.024 | 1.700 | 0.680 | 0.432 |
| 60 | 60 ms / H=25 | feasible | 0.131 | 2.100 | 0.851 | 0.707 |
| 70 | 70 ms / H=20 | feasible | 0.128 | 2.030 | 1.036 | 0.435 |
| 80 | 80 ms / H=10 | feasible | 0.362 | 2.160 | 1.878 | 0.685 |
| 90 | 90 ms / H=35 | feasible | 0.903 | 5.490 | 7.840 | 1.405 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 90 ms / H=5 | failed:track_limit_exceeded | - | 2.430 | 0.678 | 1.500 |
| 10 | 80 ms / H=10 | feasible | 0.362 | 2.160 | 1.878 | 0.685 |
| 15 | 50 ms / H=15 | feasible | 0.024 | 1.700 | 0.680 | 0.432 |
| 20 | 40 ms / H=20 | feasible | 0.093 | 2 | 0.575 | 0.620 |
| 25 | 60 ms / H=25 | feasible | 0.131 | 2.100 | 0.851 | 0.707 |
| 30 | 20 ms / H=30 | feasible | 0.083 | 1.680 | 0.535 | 0.586 |
| 35 | 40 ms / H=35 | feasible | 0.110 | 1.960 | 0.879 | 0.533 |
| 40 | 40 ms / H=40 | feasible | 0.238 | 2.120 | 1.082 | 0.778 |
| 45 | 30 ms / H=45 | deadline_missed | - | 1.920 | 5.320 | 0.456 |
| 50 | 30 ms / H=50 | feasible | 0.764 | 2.340 | 5.040 | 0.748 |
| 55 | 20 ms / H=55 | feasible | 0.414 | 2.140 | 1.175 | 0.769 |
| 60 | 30 ms / H=60 | feasible | 0.917 | 2.610 | 5.262 | 0.839 |
| 65 | 70 ms / H=65 | feasible | 0.938 | 6.650 | 8.971 | 1.112 |
| 70 | 10 ms / H=70 | deadline_missed | - | 2.270 | 5.281 | 0.811 |
| 75 | 30 ms / H=75 | feasible | 0.952 | 3.030 | 9.731 | 0.858 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 0.311 | 0.546 | 3.312 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 0.428 | 0.735 | 6.083 | 1.313 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.62s exceeded cutoff=2.61s |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 0.661 | 1.244 | 7.877 | 1.369 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.78s exceeded cutoff=2.77s |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 1.031 | 1.932 | 29.000 | 1.504 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.504m exceeded limit=1.500m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 0.939 | 2.069 | 11.739 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 30 | 0.30 | aborted | failed:slow_convergence | - | - | 1.072 | 2.035 | 13.853 | 1.466 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 35 | 0.35 | aborted | failed:slow_convergence | - | - | 1.157 | 2.973 | 11.363 | 1.423 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.68s exceeded cutoff=2.68s |
| 10 | 40 | 0.40 | aborted | failed:slow_convergence | - | - | 1.589 | 5.220 | 16.661 | 1.248 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.71s exceeded cutoff=2.70s |
| 10 | 45 | 0.45 | aborted | failed:slow_convergence | - | - | 1.459 | 3.824 | 13.584 | 1.018 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.62s exceeded cutoff=2.61s |
| 10 | 50 | 0.50 | success | deadline_missed | - | 1.580 | 1.467 | 3.203 | 50.884 | 0.974 | 80 | none | - |
| 10 | 55 | 0.55 | success | deadline_missed | - | 1.610 | 1.735 | 4.086 | 41.453 | 0.820 | 80 | none | - |
| 10 | 60 | 0.60 | success | deadline_missed | - | 1.770 | 2.207 | 6.394 | 74.241 | 0.569 | 80.0 | none | - |
| 10 | 65 | 0.65 | success | deadline_missed | - | 2.350 | 1.782 | 3.998 | 15.925 | 0.791 | 65.3 | none | - |
| 10 | 70 | 0.70 | success | deadline_missed | - | 2.270 | 2.329 | 5.281 | 69.614 | 0.811 | 65.0 | none | - |
| 10 | 75 | 0.75 | success | deadline_missed | - | 2.160 | 2.200 | 5.353 | 53.565 | 0.793 | 72.6 | none | - |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 0.314 | 0.515 | 2.983 | 1.416 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.68s exceeded cutoff=2.68s |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 0.618 | 0.622 | 30.525 | 1.504 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.504m exceeded limit=1.500m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.904 | 1.801 | 4.781 | 1.513 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.513m exceeded limit=1.500m |
| 20 | 20 | 0.40 | aborted | failed:slow_convergence | - | - | 0.704 | 1.158 | 7.384 | 1.350 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.68s exceeded cutoff=2.68s |
| 20 | 25 | 0.50 | aborted | failed:slow_convergence | - | - | 1.456 | 4.164 | 13.230 | 0.718 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.68s exceeded cutoff=2.68s |
| 20 | 30 | 0.60 | success | feasible | 0.083 | 1.680 | 0.376 | 0.535 | 0.848 | 0.586 | 80.0 | none | - |
| 20 | 35 | 0.70 | success | feasible | 0.810 | 2.380 | 1.213 | 3.384 | 14.224 | 0.830 | 54.8 | none | - |
| 20 | 40 | 0.80 | success | feasible | 0.497 | 2.160 | 0.880 | 1.466 | 4.689 | 0.804 | 60.2 | none | - |
| 20 | 45 | 0.90 | success | deadline_missed | - | 2.040 | 1.360 | 3.409 | 20.438 | 0.773 | 37.3 | none | - |
| 20 | 50 | 1 | success | deadline_missed | - | 2.040 | 1.404 | 2.397 | 34.395 | 0.757 | 32.5 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.414 | 2.140 | 0.772 | 1.175 | 2.621 | 0.769 | 32.6 | none | - |
| 20 | 60 | 1.20 | success | deadline_missed | - | 2.220 | 1.779 | 3.582 | 21.770 | 0.687 | 33.7 | none | - |
| 20 | 65 | 1.30 | success | deadline_missed | - | 1.920 | 1.803 | 3.556 | 35.339 | 0.437 | 31.0 | none | - |
| 20 | 70 | 1.40 | aborted | failed:slow_convergence | - | - | 2.373 | 4.368 | 11.206 | 0.887 | 41.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.70s |
| 20 | 75 | 1.50 | aborted | failed:slow_convergence | - | - | 2.255 | 4.189 | 9.769 | 0.748 | 33.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 0.516 | 1.696 | 8.068 | 1.502 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.502m exceeded limit=1.500m |
| 30 | 10 | 0.30 | aborted | failed:slow_convergence | - | - | 0.508 | 1.030 | 6.119 | 1.438 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.79s exceeded cutoff=2.77s |
| 30 | 15 | 0.45 | aborted | failed:slow_convergence | - | - | 0.828 | 1.179 | 13.826 | 1.295 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.73s exceeded cutoff=2.70s |
| 30 | 20 | 0.60 | success | deadline_missed | - | 1.800 | 1.705 | 5.916 | 34.373 | 0.630 | 56.8 | none | - |
| 30 | 25 | 0.75 | success | feasible | 0.621 | 2.220 | 1.165 | 4.351 | 24.561 | 0.813 | 53.7 | none | - |
| 30 | 30 | 0.90 | success | feasible | 0.233 | 2.130 | 0.463 | 0.610 | 9.351 | 0.866 | 34.9 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.336 | 2.130 | 0.617 | 1.122 | 2.524 | 0.798 | 33.4 | none | - |
| 30 | 40 | 1.20 | success | feasible | 0.572 | 2.250 | 0.931 | 1.604 | 4.809 | 0.715 | 32.3 | none | - |
| 30 | 45 | 1.35 | success | deadline_missed | - | 1.920 | 1.845 | 5.320 | 30.577 | 0.456 | 31.4 | none | - |
| 30 | 50 | 1.50 | success | feasible | 0.764 | 2.340 | 1.793 | 5.040 | 18.071 | 0.748 | 33.3 | none | - |
| 30 | 55 | 1.65 | aborted | failed:slow_convergence | - | - | 2.589 | 6.162 | 14.569 | 0.771 | 33.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.64s exceeded cutoff=2.61s |
| 30 | 60 | 1.80 | success | feasible | 0.917 | 2.610 | 2.213 | 5.262 | 20.657 | 0.839 | 34.0 | none | - |
| 30 | 65 | 1.95 | aborted | failed:slow_convergence | - | - | 1.793 | 2.635 | 4.679 | 0.903 | 27.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.79s exceeded cutoff=2.77s |
| 30 | 70 | 2.10 | success | deadline_missed | - | 2.700 | 2.398 | 5.576 | 57.275 | 0.791 | 28.8 | none | - |
| 30 | 75 | 2.25 | success | feasible | 0.952 | 3.030 | 2.679 | 9.731 | 18.820 | 0.858 | 29.1 | none | - |
| 40 | 5 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 0.459 | 0.615 | 0.724 | 1.501 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.501m exceeded limit=1.500m |
| 40 | 10 | 0.40 | aborted | failed:slow_convergence | - | - | 0.618 | 0.856 | 5.573 | 1.456 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 15 | 0.60 | aborted | failed:slow_convergence | - | - | 1.045 | 4.146 | 6.325 | 0.703 | 52.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.64s exceeded cutoff=2.61s |
| 40 | 20 | 0.80 | success | feasible | 0.093 | 2 | 0.394 | 0.575 | 1.700 | 0.620 | 45.2 | none | - |
| 40 | 25 | 1 | success | feasible | 0.586 | 2.200 | 1.635 | 5.251 | 28.193 | 0.831 | 34.3 | none | - |
| 40 | 30 | 1.20 | success | feasible | 0.555 | 2.280 | 0.797 | 1.448 | 2.561 | 0.743 | 33.6 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.110 | 1.960 | 0.652 | 0.879 | 3.024 | 0.533 | 30.3 | none | - |
| 40 | 40 | 1.60 | success | feasible | 0.238 | 2.120 | 0.787 | 1.082 | 2.345 | 0.778 | 29.2 | none | - |
| 40 | 45 | 1.80 | success | deadline_missed | - | 2.560 | 2.308 | 6.107 | 43.582 | 0.922 | 29.9 | none | - |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 1.376 | 2.343 | 2.786 | 1.039 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.60s exceeded cutoff=2.58s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 2.842 | 5.586 | 14.064 | 0.984 | 28.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.77s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 3.583 | 9.796 | 18.427 | 1.026 | 29.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.70s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 2.303 | 3.887 | 5.470 | 0.986 | 28.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.70s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 3.523 | 5.658 | 32.185 | 0.497 | 26.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.64s exceeded cutoff=2.61s |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 2.766 | 4.072 | 5.575 | 0.798 | 28.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 0.333 | 0.513 | 0.706 | 1.504 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.504m exceeded limit=1.500m |
| 50 | 10 | 0.50 | aborted | failed:slow_convergence | - | - | 0.872 | 2.364 | 5.461 | 1.076 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.75s exceeded cutoff=2.70s |
| 50 | 15 | 0.75 | success | feasible | 0.024 | 1.700 | 0.376 | 0.680 | 1.390 | 0.432 | 43.3 | none | - |
| 50 | 20 | 1 | success | feasible | 0.417 | 2.150 | 0.970 | 2.584 | 11.919 | 0.855 | 34.4 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.600 | 2.300 | 1.299 | 2.292 | 36.432 | 0.665 | 32.7 | none | - |
| 50 | 30 | 1.50 | aborted | failed:slow_convergence | - | - | 1.988 | 5.393 | 21.683 | 1.446 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 35 | 1.75 | success | feasible | 0.821 | 2.600 | 1.651 | 4.335 | 10.726 | 0.918 | 27.6 | none | - |
| 50 | 40 | 2 | aborted | failed:slow_convergence | - | - | 1.588 | 2.910 | 7.811 | 1.167 | 30.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.75s exceeded cutoff=2.70s |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 2.025 | 3.350 | 11.581 | 1.158 | 31.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.65s exceeded cutoff=2.61s |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 1.983 | 3.604 | 5.047 | 1.185 | 28.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.77s |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 3.175 | 10.206 | 13.912 | 1.074 | 29.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.75s exceeded cutoff=2.70s |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 2.953 | 7.820 | 14.165 | 0.753 | 26.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.77s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 2.688 | 5.118 | 7.754 | 1.199 | 38.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.77s |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 3.548 | 7.078 | 12.516 | 1.230 | 41.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.68s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 6.817 | 12.516 | 37.605 | 1.185 | 31.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.77s |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.372 | 0.579 | 2.360 | 1.722 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.722m exceeded limit=1.500m |
| 60 | 10 | 0.60 | aborted | failed:slow_convergence | - | - | 0.596 | 0.760 | 5.585 | 0.864 | 55.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 15 | 0.90 | success | feasible | 0.683 | 2.580 | 0.832 | 1.811 | 7.932 | 0.945 | 31.8 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.629 | 2.340 | 1.113 | 2.154 | 13.921 | 0.733 | 32.9 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0.131 | 2.100 | 0.554 | 0.851 | 1.778 | 0.707 | 26.6 | none | - |
| 60 | 30 | 1.80 | aborted | failed:slow_convergence | - | - | 1.199 | 2.064 | 2.842 | 1.082 | 29.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.76s exceeded cutoff=2.70s |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 1.227 | 1.661 | 1.734 | 1.341 | 30.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.76s exceeded cutoff=2.70s |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 1.635 | 2.664 | 7.706 | 1.306 | 28.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.77s |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 5.287 | 13.116 | 71.925 | 1.482 | 32.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.77s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 1.570 | 2.209 | 3.258 | 0.828 | 33.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 2.063 | 3.337 | 4.322 | 1.117 | 31.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.76s exceeded cutoff=2.70s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 4.387 | 11.169 | 15.847 | 1.102 | 31.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.76s exceeded cutoff=2.70s |
| 60 | 65 | 3.90 | aborted | failed:slow_convergence | - | - | 2.172 | 3.705 | 5.213 | 1.210 | 33.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 70 | 4.20 | aborted | failed:slow_convergence | - | - | 2.922 | 6.662 | 11.598 | 1.127 | 29.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 3.332 | 7.872 | 11.385 | 0.936 | 28.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.64s exceeded cutoff=2.61s |
| 70 | 5 | 0.35 | aborted | failed:slow_convergence | - | - | 0.626 | 1.611 | 2.344 | 1.351 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.77s |
| 70 | 10 | 0.70 | aborted | failed:slow_convergence | - | - | 0.654 | 1.138 | 2.082 | 0.586 | 41.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.77s |
| 70 | 15 | 1.05 | success | feasible | 0.679 | 2.380 | 1.096 | 2.285 | 8.496 | 0.941 | 31.0 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.128 | 2.030 | 0.716 | 1.036 | 10.678 | 0.435 | 31.3 | none | - |
| 70 | 25 | 1.75 | aborted | failed:slow_convergence | - | - | 1.189 | 1.701 | 4.593 | 1.058 | 31.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 2.697 | 5.295 | 14.654 | 1.300 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.66s exceeded cutoff=2.61s |
| 70 | 35 | 2.45 | success | deadline_missed | - | 4.340 | 2.774 | 8.265 | 78.542 | 1.353 | 30.5 | none | - |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 2.406 | 4.613 | 11.021 | 1.496 | 31.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.77s |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 2.810 | 4.983 | 11.745 | 0.850 | 28.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.77s |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 3.390 | 7.483 | 11.332 | 1.169 | 29.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 2.783 | 4.692 | 8.883 | 1.250 | 33.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.73s exceeded cutoff=2.68s |
| 70 | 60 | 4.20 | aborted | failed:slow_convergence | - | - | 4.563 | 10.986 | 13.795 | 1.292 | 26.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 65 | 4.55 | success | feasible | 0.938 | 6.650 | 3.457 | 8.971 | 24.471 | 1.112 | 33.2 | none | - |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 3.791 | 6.178 | 10.138 | 0.986 | 34.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.73s exceeded cutoff=2.68s |
| 70 | 75 | 5.25 | aborted | failed:slow_convergence | - | - | 4.590 | 9.766 | 13.790 | 1.098 | 33.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.73s exceeded cutoff=2.70s |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 1.328 | 2.697 | 29.658 | 2.698 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.698m exceeded limit=1.500m |
| 80 | 10 | 0.80 | success | feasible | 0.362 | 2.160 | 0.821 | 1.878 | 5.743 | 0.685 | 34.2 | none | - |
| 80 | 15 | 1.20 | success | feasible | 0.500 | 2.320 | 0.911 | 1.572 | 4.881 | 0.604 | 30.1 | none | - |
| 80 | 20 | 1.60 | success | feasible | 0.403 | 2.160 | 1.412 | 2.518 | 16.171 | 0.862 | 33.9 | none | - |
| 80 | 25 | 2 | aborted | failed:slow_convergence | - | - | 1.103 | 1.639 | 1.698 | 1.485 | 37.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.70s |
| 80 | 30 | 2.40 | aborted | failed:slow_convergence | - | - | 1.870 | 3.241 | 4.847 | 1.485 | 28.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.70s |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 2.611 | 5.831 | 7.012 | 1.126 | 25.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.77s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 1.818 | 2.855 | 3.389 | 0.758 | 30.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.70s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 2.438 | 3.477 | 10.952 | 1.201 | 30.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.70s |
| 80 | 50 | 4 | aborted | failed:slow_convergence | - | - | 4.045 | 7.551 | 9.335 | 1.431 | 28.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.77s |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 5.049 | 8.956 | 13.643 | 1.278 | 31.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.70s |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 3.204 | 5.225 | 8.613 | 1.144 | 32.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.68s |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 3.579 | 6.250 | 7.019 | 1.080 | 27.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.64s exceeded cutoff=2.61s |
| 80 | 70 | 5.60 | aborted | failed:slow_convergence | - | - | 12.672 | 49.947 | 62.702 | 1.279 | 28.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.77s |
| 80 | 75 | 6 | aborted | failed:slow_convergence | - | - | 3.321 | 4.553 | 4.688 | 1.148 | 32.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.70s |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | 2.430 | 0.553 | 0.678 | 11.810 | 1.500 | 53.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 2.648 | 2.544 | 37.496 | 1.523 | 75.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.523m exceeded limit=1.500m |
| 90 | 15 | 1.35 | aborted | failed:slow_convergence | - | - | 0.869 | 1.152 | 1.595 | 1.205 | 43.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.61s exceeded cutoff=2.58s |
| 90 | 20 | 1.80 | aborted | failed:slow_convergence | - | - | 1.917 | 3.104 | 6.774 | 1.224 | 48.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.79s exceeded cutoff=2.70s |
| 90 | 25 | 2.25 | aborted | failed:slow_convergence | - | - | 1.943 | 3.013 | 3.597 | 1.496 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.79s exceeded cutoff=2.70s |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 3.513 | 7.789 | 35.352 | 1.224 | 36.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.79s exceeded cutoff=2.77s |
| 90 | 35 | 3.15 | success | feasible | 0.903 | 5.490 | 2.218 | 7.840 | 24.903 | 1.405 | 29.6 | none | - |
| 90 | 40 | 3.60 | aborted | failed:slow_convergence | - | - | 2.758 | 4.490 | 7.121 | 1.173 | 23.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.68s |
| 90 | 45 | 4.05 | aborted | failed:slow_convergence | - | - | 3.047 | 5.406 | 6.984 | 1.420 | 35.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.61s |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 3.685 | 5.414 | 8.315 | 1.500 | 18.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 55 | 4.95 | aborted | failed:track_limit_exceeded | - | - | 4.729 | 9.493 | 9.929 | 1.500 | 18.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 5.370 | 13.031 | 13.288 | 1.197 | 25.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 65 | 5.85 | aborted | failed:slow_convergence | - | - | 3.654 | 5.432 | 5.748 | 1.076 | 25.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.61s |
| 90 | 70 | 6.30 | aborted | failed:slow_convergence | - | - | 8.318 | 18.310 | 22.732 | 1.457 | 39.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.79s exceeded cutoff=2.77s |
| 90 | 75 | 6.75 | aborted | failed:track_limit_exceeded | - | - | 4.452 | 5.204 | 5.308 | 1.500 | 13.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 1.075 | 3.948 | 6.670 | 2.074 | 64.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.074m exceeded limit=1.500m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 1.261 | 3.277 | 5.707 | 1.949 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.949m exceeded limit=1.500m |
| 100 | 15 | 1.50 | aborted | failed:slow_convergence | - | - | 2.936 | 9.394 | 31.201 | 1.346 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.70s |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 1.265 | 1.655 | 1.997 | 1.450 | 71.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.70s |
| 100 | 25 | 2.50 | aborted | failed:slow_convergence | - | - | 3.638 | 8.094 | 11.030 | 1.500 | 53.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.70s |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 2.175 | 5.417 | 6.837 | 1.188 | 24.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 2.894 | 6.551 | 10.896 | 1.219 | 23.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.70s |
| 100 | 40 | 4 | aborted | failed:slow_convergence | - | - | 3.631 | 10.561 | 20.614 | 1.412 | 24.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 2.242 | 2.956 | 2.973 | 1.357 | 25.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.68s |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 3.889 | 8.627 | 10.544 | 1.294 | 33.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.68s |
| 100 | 55 | 5.50 | aborted | failed:slow_convergence | - | - | 5.564 | 10.137 | 13.578 | 1.385 | 23.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.68s |
| 100 | 60 | 6 | aborted | failed:slow_convergence | - | - | 5.313 | 13.026 | 20.039 | 1.141 | 28.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.77s |
| 100 | 65 | 6.50 | aborted | failed:slow_convergence | - | - | 7.249 | 16.278 | 21.211 | 1.483 | 30.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.77s |
| 100 | 70 | 7 | aborted | failed:slow_convergence | - | - | 7.121 | 12.854 | 14.665 | 1.500 | 27.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.68s |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 9.718 | 23.641 | 34.844 | 1.405 | 23.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.68s |
