# Control-Interval Sweep Summary for 3 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 33 / 33 / 10
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 60 ms / H=15
- Feasibility context: feasible
- Control interval: 60 ms, Horizon: 15 (0.90 s)
- Score: 0.078
- Convergence time: 2.100 s
- Avg / P95 / Max solve: 1.077 / 1.406 / 15.234 ms
- Cart max displacement: 0.642 m
- Max force: 40.4 N

## Why This Won

- Ranked from 10 scoreable candidates after `strict` filtering.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 60 ms / H=25 with max solve time 4.067 ms.
- Smallest cart displacement among converged rows: 80 ms / H=20 with cart max 0.482 m.
- Feasible coverage is 0.067 of the explored grid; relaxed-feasible coverage is 0.067.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 60 ms / H=15 | feasible | 0.078 | 2.100 | 1.077 | 1.406 | 15.234 | 0.642 | 40.4 |
| 2 | 100 ms / H=10 | feasible | 0.300 | 2 | 2.989 | 11.702 | 31.679 | 0.948 | 36.9 |
| 3 | 60 ms / H=25 | feasible | 0.322 | 2.220 | 1.531 | 1.910 | 4.067 | 0.724 | 32.6 |
| 4 | 60 ms / H=20 | feasible | 0.333 | 2.280 | 1.298 | 1.685 | 11.914 | 1.011 | 34.4 |
| 5 | 80 ms / H=20 | feasible | 0.422 | 2.400 | 1.877 | 1.964 | 31.687 | 0.482 | 31.6 |
| 6 | 70 ms / H=20 | feasible | 0.444 | 2.380 | 1.619 | 2.197 | 4.764 | 0.833 | 27.5 |
| 7 | 100 ms / H=15 | feasible | 0.533 | 2.400 | 1.830 | 2.739 | 13.030 | 0.550 | 31.1 |
| 8 | 60 ms / H=30 | feasible | 0.744 | 2.520 | 1.806 | 2.169 | 15.708 | 0.745 | 34.0 |

## Failure / Exclusion Breakdown

- `failed_run`: 117
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 23
- `feasible`: 10

## Best By Specialty

- Fastest convergence: 100 ms / H=10 (2 s)
- Lowest P95 solve time: 60 ms / H=15 (1.406 ms)
- Smallest cart displacement: 80 ms / H=20 (0.482 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=40 | failed:track_limit_exceeded | - | 1.070 | 13.472 | 1.500 |
| 20 | 20 ms / H=20 | failed:track_limit_exceeded | - | 1.220 | 7.714 | 1.500 |
| 30 | 30 ms / H=30 | deadline_missed | - | 1.740 | 18.121 | 0.762 |
| 40 | 40 ms / H=25 | deadline_missed | - | 1.840 | 7.434 | 0.832 |
| 50 | 50 ms / H=20 | deadline_missed | - | 1.900 | 7.895 | 0.872 |
| 60 | 60 ms / H=15 | feasible | 0.078 | 2.100 | 1.406 | 0.642 |
| 70 | 70 ms / H=20 | feasible | 0.444 | 2.380 | 2.197 | 0.833 |
| 80 | 80 ms / H=20 | feasible | 0.422 | 2.400 | 1.964 | 0.482 |
| 100 | 100 ms / H=10 | feasible | 0.300 | 2 | 11.702 | 0.948 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 100 ms / H=10 | feasible | 0.300 | 2 | 11.702 | 0.948 |
| 15 | 60 ms / H=15 | feasible | 0.078 | 2.100 | 1.406 | 0.642 |
| 20 | 60 ms / H=20 | feasible | 0.333 | 2.280 | 1.685 | 1.011 |
| 25 | 60 ms / H=25 | feasible | 0.322 | 2.220 | 1.910 | 0.724 |
| 30 | 60 ms / H=30 | feasible | 0.744 | 2.520 | 2.169 | 0.745 |
| 35 | 30 ms / H=35 | deadline_missed | - | 1.860 | 10.568 | 0.865 |
| 40 | 10 ms / H=40 | failed:track_limit_exceeded | - | 1.070 | 13.472 | 1.500 |
| 45 | 10 ms / H=45 | failed:track_limit_exceeded | - | 1.160 | 20.899 | 1.512 |
| 50 | 20 ms / H=50 | deadline_missed | - | 1.780 | 17.936 | 0.777 |
| 55 | 20 ms / H=55 | deadline_missed | - | 1.880 | 18.546 | 0.890 |
| 60 | 20 ms / H=60 | deadline_missed | - | 1.960 | 16.548 | 0.916 |
| 65 | 20 ms / H=65 | deadline_missed | - | 1.960 | 17.963 | 0.934 |
| 70 | 20 ms / H=70 | deadline_missed | - | 2.140 | 20.006 | 0.902 |
| 75 | 20 ms / H=75 | deadline_missed | - | 2.220 | 15.831 | 0.739 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:slow_convergence | - | - | 0.922 | 1.669 | 64.732 | 0.243 | 16.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 0.955 | 1.939 | 12.937 | 0.508 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.75s exceeded cutoff=2.74s |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 1.904 | 3.834 | 81.045 | 0.824 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 2.558 | 5.790 | 69.484 | 1.513 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.513m exceeded limit=1.500m |
| 10 | 25 | 0.25 | aborted | failed:slow_convergence | - | - | 3.023 | 6.925 | 63.201 | 1.335 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 3.129 | 11.849 | 53.898 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 35 | 0.35 | aborted | failed:slow_convergence | - | - | 3.825 | 13.383 | 75.877 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | 1.070 | 4.671 | 13.472 | 97.673 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 45 | 0.45 | aborted | failed:track_limit_exceeded | - | 1.160 | 5.550 | 20.899 | 98.353 | 1.512 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.512m exceeded limit=1.500m |
| 10 | 50 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 10.959 | 38.579 | 76.986 | 1.542 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.542m exceeded limit=1.500m |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 8.058 | 22.030 | 128.226 | 1.523 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.523m exceeded limit=1.500m |
| 10 | 60 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 7.679 | 15.712 | 77.973 | 1.534 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.534m exceeded limit=1.500m |
| 10 | 65 | 0.65 | aborted | failed:track_limit_exceeded | - | - | 13.158 | 55.393 | 118.517 | 1.508 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.508m exceeded limit=1.500m |
| 10 | 70 | 0.70 | aborted | failed:slow_convergence | - | - | 6.833 | 24.344 | 62.991 | 0.956 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 10 | 75 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 13.424 | 42.732 | 134.058 | 1.620 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.620m exceeded limit=1.500m |
| 20 | 5 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 0.719 | 1.628 | 10.055 | 1.589 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.589m exceeded limit=1.500m |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 1.004 | 1.499 | 21.376 | 1.503 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.503m exceeded limit=1.500m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 2.259 | 4.468 | 35.021 | 1.542 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.542m exceeded limit=1.500m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | 1.220 | 2.900 | 7.714 | 50.355 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 2.744 | 6.970 | 39.511 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 20 | 30 | 0.60 | aborted | failed:slow_convergence | - | - | 3.139 | 10.226 | 53.938 | 0.716 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 5.787 | 15.391 | 55.793 | 1.592 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.592m exceeded limit=1.500m |
| 20 | 40 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 6.626 | 15.070 | 61.680 | 1.560 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.560m exceeded limit=1.500m |
| 20 | 45 | 0.90 | success | deadline_missed | - | 1.720 | 5.142 | 16.633 | 122.326 | 0.769 | 80 | none | - |
| 20 | 50 | 1 | success | deadline_missed | - | 1.780 | 5.327 | 17.936 | 88.831 | 0.777 | 70.4 | none | - |
| 20 | 55 | 1.10 | success | deadline_missed | - | 1.880 | 5.551 | 18.546 | 115.035 | 0.890 | 36.1 | none | - |
| 20 | 60 | 1.20 | success | deadline_missed | - | 1.960 | 4.931 | 16.548 | 72.287 | 0.916 | 36.4 | none | - |
| 20 | 65 | 1.30 | success | deadline_missed | - | 1.960 | 5.736 | 17.963 | 70.466 | 0.934 | 40.8 | none | - |
| 20 | 70 | 1.40 | success | deadline_missed | - | 2.140 | 6.670 | 20.006 | 94.156 | 0.902 | 40.3 | none | - |
| 20 | 75 | 1.50 | success | deadline_missed | - | 2.220 | 5.578 | 15.831 | 70.807 | 0.739 | 45.3 | none | - |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 1.855 | 2.644 | 51.176 | 1.527 | 70.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.527m exceeded limit=1.500m |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.337 | 2.799 | 12.717 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 2.719 | 9.952 | 36.793 | 1.511 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.511m exceeded limit=1.500m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 4.377 | 12.927 | 54.467 | 1.593 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.593m exceeded limit=1.500m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 4.607 | 28.386 | 39.633 | 1.566 | 77.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.566m exceeded limit=1.500m |
| 30 | 30 | 0.90 | success | deadline_missed | - | 1.740 | 4.503 | 18.121 | 72.934 | 0.762 | 80 | none | - |
| 30 | 35 | 1.05 | success | deadline_missed | - | 1.860 | 3.536 | 10.568 | 49.888 | 0.865 | 36.5 | none | - |
| 30 | 40 | 1.20 | success | deadline_missed | - | 1.980 | 4.172 | 12.933 | 73.345 | 0.921 | 36.6 | none | - |
| 30 | 45 | 1.35 | success | deadline_missed | - | 2.100 | 4.230 | 11.811 | 62.791 | 0.917 | 34.3 | none | - |
| 30 | 50 | 1.50 | success | deadline_missed | - | 2.280 | 3.629 | 7.867 | 54.494 | 0.636 | 41.9 | none | - |
| 30 | 55 | 1.65 | success | deadline_missed | - | 2.370 | 5.434 | 19.474 | 59.452 | 0.556 | 44.6 | none | - |
| 30 | 60 | 1.80 | success | deadline_missed | - | 2.490 | 5.258 | 15.512 | 57.927 | 0.722 | 42.5 | none | - |
| 30 | 65 | 1.95 | aborted | failed:slow_convergence | - | - | 5.178 | 16.854 | 21.506 | 0.979 | 31.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.73s exceeded cutoff=2.72s |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 9.519 | 36.164 | 55.417 | 1.170 | 35.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.73s exceeded cutoff=2.72s |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 8.680 | 28.813 | 127.124 | 1.308 | 36.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.73s exceeded cutoff=2.72s |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 2.518 | 9.362 | 25.833 | 1.310 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.76s exceeded cutoff=2.74s |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 1.371 | 3.102 | 3.534 | 1.584 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.584m exceeded limit=1.500m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 7.456 | 15.163 | 174.284 | 1.684 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.684m exceeded limit=1.500m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 2.605 | 4.290 | 6.476 | 1.730 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.730m exceeded limit=1.500m |
| 40 | 25 | 1 | success | deadline_missed | - | 1.840 | 3.451 | 7.434 | 73.942 | 0.832 | 69.5 | none | - |
| 40 | 30 | 1.20 | success | deadline_missed | - | 2.040 | 3.778 | 9.033 | 58.945 | 0.937 | 38.6 | none | - |
| 40 | 35 | 1.40 | success | deadline_missed | - | 2.200 | 5.835 | 20.378 | 99.204 | 0.800 | 33.9 | none | - |
| 40 | 40 | 1.60 | success | deadline_missed | - | 2.360 | 3.448 | 5.672 | 51.167 | 0.497 | 40.7 | none | - |
| 40 | 45 | 1.80 | success | deadline_missed | - | 2.520 | 6.381 | 20.411 | 81.428 | 0.747 | 39.5 | none | - |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 7.224 | 24.110 | 55.443 | 1.108 | 29.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 4.298 | 6.252 | 13.818 | 1.303 | 31.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 9.389 | 26.292 | 118.512 | 1.487 | 34.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 8.912 | 27.501 | 64.252 | 1.499 | 43.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 10.424 | 31.104 | 83.813 | 1.488 | 32.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 9.284 | 24.886 | 37.638 | 0.892 | 26.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 0.983 | 2.447 | 3.245 | 1.516 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.516m exceeded limit=1.500m |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 2.370 | 6.820 | 23.410 | 1.998 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.998m exceeded limit=1.500m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 4.354 | 16.068 | 45.160 | 1.552 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.552m exceeded limit=1.500m |
| 50 | 20 | 1 | success | deadline_missed | - | 1.900 | 3.017 | 7.895 | 54.384 | 0.872 | 37.0 | none | - |
| 50 | 25 | 1.25 | aborted | failed:track_limit_exceeded | - | - | 5.546 | 20.496 | 79.431 | 1.575 | 36.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.575m exceeded limit=1.500m |
| 50 | 30 | 1.50 | success | deadline_missed | - | 2.500 | 4.827 | 19.470 | 65.860 | 0.767 | 46.3 | none | - |
| 50 | 35 | 1.75 | success | deadline_missed | - | 2.450 | 4.934 | 11.255 | 128.707 | 0.595 | 37.6 | none | - |
| 50 | 40 | 2 | aborted | failed:slow_convergence | - | - | 4.328 | 7.305 | 18.245 | 1.113 | 33.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.75s exceeded cutoff=2.72s |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 5.867 | 12.464 | 77.349 | 1.420 | 30.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.75s exceeded cutoff=2.72s |
| 50 | 50 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 6.171 | 13.820 | 24.829 | 1.500 | 15.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 5.891 | 11.488 | 25.302 | 1.500 | 33.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.75s exceeded cutoff=2.74s |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 8.801 | 26.534 | 55.017 | 0.862 | 28.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.75s exceeded cutoff=2.74s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 4.921 | 8.506 | 57.567 | 1.500 | 16.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.75s exceeded cutoff=2.72s |
| 50 | 70 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 12.486 | 46.433 | 55.610 | 1.500 | 13.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 14.674 | 32.899 | 164.569 | 1.500 | 17.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.75s exceeded cutoff=2.74s |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.010 | 2.367 | 2.479 | 1.827 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.827m exceeded limit=1.500m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 2.344 | 7.059 | 18.141 | 1.529 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.529m exceeded limit=1.500m |
| 60 | 15 | 0.90 | success | feasible | 0.078 | 2.100 | 1.077 | 1.406 | 15.234 | 0.642 | 40.4 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.333 | 2.280 | 1.298 | 1.685 | 11.914 | 1.011 | 34.4 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0.322 | 2.220 | 1.531 | 1.910 | 4.067 | 0.724 | 32.6 | none | - |
| 60 | 30 | 1.80 | success | feasible | 0.744 | 2.520 | 1.806 | 2.169 | 15.708 | 0.745 | 34.0 | none | - |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 4.332 | 10.968 | 23.911 | 1.283 | 31.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.76s exceeded cutoff=2.72s |
| 60 | 40 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 6.512 | 15.434 | 45.379 | 1.500 | 15.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 6.838 | 15.886 | 81.682 | 1.500 | 31.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.76s exceeded cutoff=2.72s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 12.528 | 44.917 | 188.286 | 0.844 | 28.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.76s exceeded cutoff=2.74s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 7.996 | 19.447 | 70.249 | 1.500 | 17.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.76s exceeded cutoff=2.72s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 8.327 | 24.469 | 69.334 | 1.500 | 18.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.76s exceeded cutoff=2.72s |
| 60 | 65 | 3.90 | aborted | failed:slow_convergence | - | - | 9.945 | 36.671 | 73.107 | 1.500 | 13.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.76s exceeded cutoff=2.72s |
| 60 | 70 | 4.20 | aborted | failed:slow_convergence | - | - | 8.476 | 17.948 | 31.210 | 1.500 | 14.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.76s exceeded cutoff=2.74s |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 12.373 | 40.710 | 55.862 | 1.500 | 9.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.76s exceeded cutoff=2.72s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 0.971 | 1.452 | 1.601 | 1.648 | 57.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.648m exceeded limit=1.500m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 4.031 | 4.698 | 50.781 | 1.633 | 64.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.633m exceeded limit=1.500m |
| 70 | 15 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 2.860 | 6.852 | 13.751 | 1.738 | 68.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.738m exceeded limit=1.500m |
| 70 | 20 | 1.40 | success | feasible | 0.444 | 2.380 | 1.619 | 2.197 | 4.764 | 0.833 | 27.5 | none | - |
| 70 | 25 | 1.75 | success | feasible | 0.856 | 2.660 | 2.582 | 3.208 | 64.019 | 0.899 | 32.9 | none | - |
| 70 | 30 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 4.159 | 8.881 | 12.993 | 1.500 | 15.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 10.089 | 44.222 | 58.540 | 1.500 | 14.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 70 | 40 | 2.80 | success | deadline_missed | - | 4.620 | 10.218 | 36.493 | 93.269 | 1.500 | 32.7 | none | - |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 7.015 | 17.638 | 45.146 | 1.254 | 14.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.73s exceeded cutoff=2.72s |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 10.216 | 23.537 | 96.607 | 1.500 | 18.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.73s exceeded cutoff=2.72s |
| 70 | 55 | 3.85 | aborted | failed:track_limit_exceeded | - | - | 10.346 | 31.009 | 49.915 | 1.500 | 13.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 10.519 | 28.701 | 45.544 | 1.500 | 14.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 8.578 | 16.845 | 26.358 | 1.333 | 15.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.73s exceeded cutoff=2.72s |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 12.358 | 21.809 | 87.175 | 0.982 | 15.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.73s exceeded cutoff=2.72s |
| 70 | 75 | 5.25 | aborted | failed:slow_convergence | - | - | 8.922 | 14.505 | 36.180 | 1.500 | 15.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.73s exceeded cutoff=2.72s |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 2.644 | 5.131 | 30.756 | 1.837 | 75.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.837m exceeded limit=1.500m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 1.660 | 2.783 | 4.061 | 1.781 | 74.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.781m exceeded limit=1.500m |
| 80 | 15 | 1.20 | aborted | failed:slow_convergence | - | - | 3.216 | 11.906 | 13.695 | 1.500 | 55.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 80 | 20 | 1.60 | success | feasible | 0.422 | 2.400 | 1.877 | 1.964 | 31.687 | 0.482 | 31.6 | none | - |
| 80 | 25 | 2 | success | feasible | 0.967 | 2.960 | 2.352 | 3.891 | 17.552 | 1.433 | 33.3 | none | - |
| 80 | 30 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 3.257 | 4.495 | 6.448 | 1.500 | 15.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 11.889 | 45.082 | 102.748 | 1.500 | 28.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 6.170 | 15.670 | 33.007 | 1.171 | 15.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 8.042 | 14.627 | 46.767 | 1.500 | 18.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.74s |
| 80 | 50 | 4 | aborted | failed:track_limit_exceeded | - | - | 5.343 | 6.834 | 12.463 | 1.500 | 11.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 80 | 55 | 4.40 | aborted | failed:track_limit_exceeded | - | - | 10.744 | 30.680 | 35.497 | 1.500 | 11.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 11.599 | 25.254 | 106.313 | 1.091 | 15.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 80 | 65 | 5.20 | aborted | failed:track_limit_exceeded | - | - | 7.398 | 18.979 | 50.653 | 1.500 | 14.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 80 | 70 | 5.60 | aborted | failed:track_limit_exceeded | - | - | 13.257 | 25.166 | 94.858 | 1.500 | 9.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 80 | 75 | 6 | aborted | failed:slow_convergence | - | - | 12.376 | 32.103 | 54.742 | 1.500 | 9.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 1.534 | 3.432 | 5.804 | 1.809 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.809m exceeded limit=1.500m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 6.946 | 21.672 | 49.680 | 1.978 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.978m exceeded limit=1.500m |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 4.619 | 10.203 | 28.225 | 1.637 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.637m exceeded limit=1.500m |
| 90 | 20 | 1.80 | aborted | failed:slow_convergence | - | - | 4.588 | 12.283 | 41.921 | 1.388 | 29.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.79s exceeded cutoff=2.72s |
| 90 | 25 | 2.25 | aborted | failed:slow_convergence | - | - | 6.002 | 15.045 | 47.245 | 1.495 | 32.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.79s exceeded cutoff=2.74s |
| 90 | 30 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 5.797 | 8.277 | 14.514 | 1.500 | 16.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 11.361 | 33.819 | 121.954 | 1.500 | 17.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.79s exceeded cutoff=2.72s |
| 90 | 40 | 3.60 | aborted | failed:slow_convergence | - | - | 7.554 | 18.460 | 36.279 | 1.500 | 19.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.79s exceeded cutoff=2.72s |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 6.892 | 14.856 | 16.205 | 1.500 | 11.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 50 | 4.50 | aborted | failed:slow_convergence | - | - | 10.118 | 25.280 | 31.759 | 1.500 | 13.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.79s exceeded cutoff=2.72s |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 10.102 | 31.383 | 33.003 | 0.847 | 15.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.79s exceeded cutoff=2.74s |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 11.654 | 23.433 | 32.840 | 1.500 | 15.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.79s exceeded cutoff=2.74s |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 13.371 | 27.202 | 34.296 | 1.500 | 8.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 70 | 6.30 | aborted | failed:track_limit_exceeded | - | - | 23.184 | 70.860 | 70.865 | 1.500 | 8.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 75 | 6.75 | aborted | failed:track_limit_exceeded | - | - | 29.573 | 84.508 | 96.137 | 1.500 | 8.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 1.850 | 4.228 | 12.076 | 1.517 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.517m exceeded limit=1.500m |
| 100 | 10 | 1 | success | feasible | 0.300 | 2 | 2.989 | 11.702 | 31.679 | 0.948 | 36.9 | none | - |
| 100 | 15 | 1.50 | success | feasible | 0.533 | 2.400 | 1.830 | 2.739 | 13.030 | 0.550 | 31.1 | none | - |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 6.878 | 19.579 | 66.714 | 1.394 | 35.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.72s |
| 100 | 25 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 8.847 | 32.532 | 46.464 | 1.500 | 15.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 6.600 | 19.322 | 34.750 | 1.500 | 26.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.72s |
| 100 | 35 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 7.752 | 22.568 | 35.209 | 1.500 | 12.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 8.216 | 16.105 | 16.191 | 1.500 | 9.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 8.067 | 14.957 | 26.584 | 1.500 | 13.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.74s |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 8.861 | 17.208 | 23.815 | 0.810 | 16.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.74s |
| 100 | 55 | 5.50 | aborted | failed:slow_convergence | - | - | 8.440 | 12.498 | 16.685 | 1.500 | 9.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.72s |
| 100 | 60 | 6 | aborted | failed:track_limit_exceeded | - | - | 18.692 | 59.255 | 76.619 | 1.500 | 8.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 13.001 | 26.206 | 27.206 | 1.500 | 8.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 70 | 7 | aborted | failed:track_limit_exceeded | - | - | 32.301 | 110.602 | 140.674 | 1.500 | 8.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 75 | 7.50 | aborted | failed:track_limit_exceeded | - | - | 33.981 | 84.857 | 123.467 | 1.500 | 12.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
