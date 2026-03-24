# Control-Interval Sweep Summary for 1 Pendulum (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 33 / 31 / 19
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 70 ms / H=15
- Feasibility context: feasible
- Control interval: 70 ms, Horizon: 15 (1.05 s)
- Score: 0
- Convergence time: 4.130 s
- Avg / P95 / Max solve: 0.286 / 0.378 / 2.898 ms
- Cart max displacement: 0.757 m
- Max force: 50 N

## Why This Won

- Ranked from 19 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 70 ms / H=20 with max solve time 0.562 ms.
- Smallest cart displacement among converged rows: 70 ms / H=20 with cart max 0.682 m.
- Feasible coverage is 0.127 of the explored grid; relaxed-feasible coverage is 0.127.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms / H=15 | feasible | 0 | 4.130 | 0.286 | 0.378 | 2.898 | 0.757 | 50 |
| 2 | 70 ms / H=20 | feasible | 0.089 | 4.200 | 0.372 | 0.447 | 0.562 | 0.682 | 50 |
| 3 | 70 ms / H=10 | feasible | 0.111 | 4.270 | 0.232 | 0.415 | 0.726 | 1 | 50 |
| 4 | 60 ms / H=15 | feasible | 0.133 | 4.380 | 0.259 | 0.340 | 2.602 | 1 | 50.0 |
| 5 | 50 ms / H=20 | feasible | 0.275 | 4.400 | 0.397 | 0.640 | 1.340 | 0.940 | 50.0 |
| 6 | 50 ms / H=25 | feasible | 0.292 | 4.400 | 0.450 | 0.799 | 1.336 | 0.687 | 50 |
| 7 | 60 ms / H=20 | feasible | 0.358 | 4.560 | 0.340 | 0.514 | 2.724 | 0.814 | 50 |
| 8 | 30 ms / H=30 | feasible | 0.367 | 4.470 | 0.314 | 0.594 | 1.046 | 1 | 50 |

## Failure / Exclusion Breakdown

- `failed_run`: 117
- `nonfinite_convergence`: 2
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 12
- `feasible`: 19

## Best By Specialty

- Fastest convergence: 70 ms / H=15 (4.130 s)
- Lowest P95 solve time: 60 ms / H=15 (0.340 ms)
- Smallest cart displacement: 70 ms / H=20 (0.682 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=65 | deadline_missed | - | 4.100 | 2.523 | 0.938 |
| 20 | 20 ms / H=50 | feasible | 0.500 | 4.600 | 0.704 | 1 |
| 30 | 30 ms / H=30 | feasible | 0.367 | 4.470 | 0.594 | 1 |
| 40 | 40 ms / H=40 | feasible | 0.700 | 4.800 | 3.889 | 0.899 |
| 50 | 50 ms / H=20 | feasible | 0.275 | 4.400 | 0.640 | 0.940 |
| 60 | 60 ms / H=15 | feasible | 0.133 | 4.380 | 0.340 | 1 |
| 70 | 70 ms / H=15 | feasible | 0 | 4.130 | 0.378 | 0.757 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 70 ms / H=10 | feasible | 0.111 | 4.270 | 0.415 | 1 |
| 15 | 70 ms / H=15 | feasible | 0 | 4.130 | 0.378 | 0.757 |
| 20 | 70 ms / H=20 | feasible | 0.089 | 4.200 | 0.447 | 0.682 |
| 25 | 50 ms / H=25 | feasible | 0.292 | 4.400 | 0.799 | 0.687 |
| 30 | 30 ms / H=30 | feasible | 0.367 | 4.470 | 0.594 | 1 |
| 35 | 30 ms / H=35 | feasible | 0.675 | 4.680 | 3.907 | 1 |
| 40 | 30 ms / H=40 | feasible | 0.625 | 4.680 | 2.470 | 0.864 |
| 45 | 30 ms / H=45 | feasible | 0.783 | 4.950 | 2.207 | 0.821 |
| 50 | 20 ms / H=50 | feasible | 0.500 | 4.600 | 0.704 | 1 |
| 55 | 30 ms / H=55 | feasible | 0.872 | 5.130 | 3.799 | 0.926 |
| 60 | 20 ms / H=60 | deadline_missed | - | 4.800 | 4.511 | 0.924 |
| 65 | 10 ms / H=65 | deadline_missed | - | 4.100 | 2.523 | 0.938 |
| 70 | 30 ms / H=70 | feasible | 0.944 | 5.610 | 4.384 | 1.000 |
| 75 | 20 ms / H=75 | deadline_missed | - | 4.960 | 4.104 | 0.796 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:slow_convergence | - | - | 0.291 | 0.813 | 8.578 | 0.991 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.14s exceeded cutoff=5.13s |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 0.531 | 1.290 | 21.591 | 0.983 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.48s exceeded cutoff=5.47s |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 0.480 | 1.326 | 5.286 | 0.968 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.81s exceeded cutoff=5.80s |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 1.218 | 3.335 | 40.139 | 1 | 34.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 1.271 | 4.282 | 30.707 | 1.000 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 30 | 0.30 | aborted | failed:slow_convergence | - | - | 1.245 | 3.512 | 19.459 | 1 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.48s exceeded cutoff=5.47s |
| 10 | 35 | 0.35 | aborted | failed:slow_convergence | - | - | 1.457 | 3.750 | 24.320 | 0.985 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.48s exceeded cutoff=5.47s |
| 10 | 40 | 0.40 | aborted | failed:slow_convergence | - | - | 1.829 | 4.600 | 90.254 | 1 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.48s exceeded cutoff=5.47s |
| 10 | 45 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 1.039 | 1.684 | 5.039 | 1 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 50 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 2.041 | 7.274 | 16.469 | 1 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 1.963 | 6.380 | 20.689 | 1 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 60 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 2.157 | 3.784 | 20.104 | 1.000 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 65 | 0.65 | success | deadline_missed | - | 4.100 | 1.199 | 2.523 | 33.136 | 0.938 | 50 | none | - |
| 10 | 70 | 0.70 | success | deadline_missed | - | 5.480 | 1.697 | 3.958 | 44.857 | 0.914 | 50 | none | - |
| 10 | 75 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 3.281 | 7.327 | 23.089 | 1.000 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 0.396 | 1.081 | 18.577 | 0.986 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.48s exceeded cutoff=5.47s |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 1.335 | 4.343 | 19.883 | 1.000 | 15.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.557 | 0.757 | 3.405 | 1 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 0.894 | 2.556 | 4.705 | 1.000 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 0.676 | 1.374 | 2.789 | 1.000 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 0.866 | 2.515 | 5.165 | 1 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 1.210 | 2.979 | 12.932 | 1.000 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 40 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 1.284 | 4.745 | 13.369 | 1 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 45 | 0.90 | success | deadline_missed | - | 4.540 | 1.633 | 5.153 | 26.192 | 1 | 50 | none | - |
| 20 | 50 | 1 | success | feasible | 0.500 | 4.600 | 0.450 | 0.704 | 2.733 | 1 | 50 | none | - |
| 20 | 55 | 1.10 | success | deadline_missed | - | 4.740 | 1.675 | 5.766 | 49.942 | 1 | 50 | none | - |
| 20 | 60 | 1.20 | success | deadline_missed | - | 4.800 | 1.767 | 4.511 | 69.341 | 0.924 | 50 | none | - |
| 20 | 65 | 1.30 | success | deadline_missed | - | 4.860 | 2.002 | 5.761 | 41.460 | 0.842 | 50 | none | - |
| 20 | 70 | 1.40 | success | deadline_missed | - | 4.900 | 1.740 | 4.564 | 31.174 | 0.766 | 50 | none | - |
| 20 | 75 | 1.50 | success | deadline_missed | - | 4.960 | 1.800 | 4.104 | 51.198 | 0.796 | 50 | none | - |
| 30 | 5 | 0.15 | aborted | failed:slow_convergence | - | - | 0.245 | 0.509 | 2.404 | 0.990 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.20s |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.574 | 1.463 | 3.112 | 1 | 50.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 0.495 | 0.657 | 5.703 | 1.000 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 1.111 | 3.044 | 8.318 | 1.000 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 1.899 | 10.084 | 19.072 | 1.000 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 30 | 30 | 0.90 | success | feasible | 0.367 | 4.470 | 0.314 | 0.594 | 1.046 | 1 | 50 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.675 | 4.680 | 1.251 | 3.907 | 25.317 | 1 | 50 | none | - |
| 30 | 40 | 1.20 | success | feasible | 0.625 | 4.680 | 1.008 | 2.470 | 16.907 | 0.864 | 50 | none | - |
| 30 | 45 | 1.35 | success | feasible | 0.783 | 4.950 | 1.012 | 2.207 | 18.736 | 0.821 | 50 | none | - |
| 30 | 50 | 1.50 | success | feasible | 0.844 | 4.830 | 1.649 | 4.838 | 28.713 | 0.795 | 50 | none | - |
| 30 | 55 | 1.65 | success | feasible | 0.872 | 5.130 | 1.509 | 3.799 | 28.293 | 0.926 | 50 | none | - |
| 30 | 60 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 1.033 | 1.565 | 4.224 | 1.000 | 28.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 30 | 65 | 1.95 | aborted | failed:track_limit_exceeded | - | - | 1.858 | 5.339 | 11.128 | 1.000 | 30.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 30 | 70 | 2.10 | success | feasible | 0.944 | 5.610 | 1.799 | 4.384 | 26.573 | 1.000 | 50 | none | - |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 2.311 | 6.693 | 34.075 | 0.895 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.20s |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 0.508 | 1.848 | 6.266 | 1.000 | 41.9 | slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.13s |
| 40 | 10 | 0.40 | aborted | failed:slow_convergence | - | - | 0.471 | 0.804 | 5.433 | 0.981 | 50.0 | slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.13s |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 0.715 | 1.609 | 2.341 | 1 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 0.602 | 1.241 | 1.641 | 1 | 50.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 40 | 25 | 1 | success | deadline_missed | - | 4.600 | 1.382 | 3.246 | 67.050 | 1 | 50.0 | none | - |
| 40 | 30 | 1.20 | success | deadline_missed | - | 4.600 | 1.757 | 4.434 | 56.658 | 0.858 | 50.0 | none | - |
| 40 | 35 | 1.40 | success | deadline_missed | - | 5 | 3.445 | 11.430 | 60.206 | 0.816 | 50 | none | - |
| 40 | 40 | 1.60 | success | feasible | 0.700 | 4.800 | 1.517 | 3.889 | 39.988 | 0.899 | 50.0 | none | - |
| 40 | 45 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 1.983 | 5.644 | 13.298 | 1.000 | 38.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 40 | 50 | 2 | aborted | failed:track_limit_exceeded | - | - | 1.051 | 1.631 | 2.637 | 1.000 | 39.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 2.860 | 8.836 | 27.190 | 0.882 | 50.0 | slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.13s |
| 40 | 60 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 3.166 | 11.228 | 14.027 | 1.000 | 37.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 40 | 65 | 2.60 | success | deadline_missed | - | 6.440 | 4.454 | 15.030 | 47.943 | 0.937 | 50.0 | none | - |
| 40 | 70 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 2.693 | 5.385 | 16.045 | 1.000 | 36.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 2.562 | 5.133 | 23.274 | 1.000 | 50.0 | slow_convergence | early_abort_slow_convergence: sim_time=5.84s exceeded cutoff=5.80s |
| 50 | 5 | 0.25 | aborted | failed:slow_convergence | - | - | 0.668 | 1.578 | 15.218 | 0.866 | 7.1 | slow_convergence | early_abort_slow_convergence: sim_time=5.50s exceeded cutoff=5.47s |
| 50 | 10 | 0.50 | aborted | failed:slow_convergence | - | - | 0.451 | 0.714 | 5.250 | 0.937 | 22.0 | slow_convergence | early_abort_slow_convergence: sim_time=5.15s exceeded cutoff=5.13s |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 0.780 | 1.492 | 6.794 | 1.000 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 50 | 20 | 1 | success | feasible | 0.275 | 4.400 | 0.397 | 0.640 | 1.340 | 0.940 | 50.0 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.292 | 4.400 | 0.450 | 0.799 | 1.336 | 0.687 | 50 | none | - |
| 50 | 30 | 1.50 | success | feasible | 0.672 | 4.800 | 1.139 | 2.662 | 16.510 | 0.808 | 50.0 | none | - |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 1.092 | 1.834 | 5.158 | 1.000 | 34.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 40 | 2 | aborted | failed:track_limit_exceeded | - | - | 1.732 | 2.234 | 10.733 | 1.000 | 37.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 45 | 2.25 | success | feasible | 0.883 | 5.650 | 1.296 | 2.944 | 11.436 | 0.939 | 50.0 | none | - |
| 50 | 50 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 1.341 | 2.873 | 3.276 | 1.000 | 32.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 55 | 2.75 | aborted | failed:track_limit_exceeded | - | - | 1.851 | 4.170 | 4.439 | 1.000 | 37.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 2.515 | 6.686 | 19.320 | 1.000 | 50.0 | slow_convergence | early_abort_slow_convergence: sim_time=5.15s exceeded cutoff=5.13s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 2.680 | 6.720 | 26.645 | 0.984 | 50.0 | slow_convergence | early_abort_slow_convergence: sim_time=5.15s exceeded cutoff=5.13s |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 3.623 | 11.004 | 28.384 | 0.975 | 50.0 | slow_convergence | early_abort_slow_convergence: sim_time=5.15s exceeded cutoff=5.13s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 2.759 | 8.190 | 25.000 | 0.972 | 50.0 | slow_convergence | early_abort_slow_convergence: sim_time=5.50s exceeded cutoff=5.47s |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.221 | 0.370 | 0.372 | 1.000 | 37.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 1.076 | 4.564 | 6.633 | 1 | 50 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 15 | 0.90 | success | feasible | 0.133 | 4.380 | 0.259 | 0.340 | 2.602 | 1 | 50.0 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.358 | 4.560 | 0.340 | 0.514 | 2.724 | 0.814 | 50 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0.375 | 4.560 | 0.381 | 0.680 | 0.901 | 0.768 | 50 | none | - |
| 60 | 30 | 1.80 | aborted | failed:slow_convergence | - | - | 1.380 | 3.349 | 20.031 | 0.964 | 33.1 | slow_convergence | early_abort_slow_convergence: sim_time=5.52s exceeded cutoff=5.47s |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 1.454 | 3.920 | 18.700 | 0.999 | 33.2 | slow_convergence | early_abort_slow_convergence: sim_time=5.52s exceeded cutoff=5.47s |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 1.447 | 3.784 | 10.019 | 1.000 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.52s exceeded cutoff=5.47s |
| 60 | 45 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 1.337 | 3.213 | 4.826 | 1 | 19.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 1.662 | 4.332 | 15.973 | 0.878 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.13s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 1.936 | 5.238 | 26.395 | 0.913 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.13s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 1.949 | 5.047 | 5.890 | 0.889 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.52s exceeded cutoff=5.47s |
| 60 | 65 | 3.90 | aborted | failed:track_limit_exceeded | - | - | 3.977 | 10.196 | 65.749 | 1.000 | 34.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 60 | 70 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 3.229 | 7.205 | 17.151 | 1 | 9.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 75 | 4.50 | success | nonfinite_convergence | - | - | 4.208 | 15.084 | 69.697 | 0.922 | 50 | none | - |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 0.367 | 0.470 | 0.534 | 1.000 | 23.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 10 | 0.70 | success | feasible | 0.111 | 4.270 | 0.232 | 0.415 | 0.726 | 1 | 50 | none | - |
| 70 | 15 | 1.05 | success | feasible | 0 | 4.130 | 0.286 | 0.378 | 2.898 | 0.757 | 50 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.089 | 4.200 | 0.372 | 0.447 | 0.562 | 0.682 | 50 | none | - |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 1.048 | 1.786 | 2.809 | 1.000 | 21.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 1.651 | 4.892 | 8.114 | 0.955 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.18s exceeded cutoff=5.13s |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 1.350 | 2.581 | 4.726 | 1.000 | 20.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 1.454 | 3.313 | 4.066 | 1.000 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.53s exceeded cutoff=5.47s |
| 70 | 45 | 3.15 | success | nonfinite_convergence | - | - | 2.182 | 6.103 | 15.413 | 1.000 | 50 | none | - |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 2.528 | 7.298 | 11.108 | 1.000 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=5.18s exceeded cutoff=5.13s |
| 70 | 55 | 3.85 | aborted | failed:track_limit_exceeded | - | - | 2.186 | 5.105 | 10.629 | 1.000 | 20.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 2.360 | 5.180 | 8.388 | 1.000 | 23.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 3.052 | 7.315 | 17.390 | 0.997 | 50 | slow_convergence | early_abort_slow_convergence: sim_time=6.02s exceeded cutoff=5.96s |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 2.748 | 6.585 | 21.439 | 1.000 | 24.0 | slow_convergence | early_abort_slow_convergence: sim_time=5.18s exceeded cutoff=5.13s |
| 70 | 75 | 5.25 | aborted | failed:slow_convergence | - | - | 2.937 | 5.881 | 11.515 | 0.999 | 33.2 | slow_convergence | early_abort_slow_convergence: sim_time=6.02s exceeded cutoff=6.00s |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 0.426 | 0.776 | 1.132 | 1.000 | 29.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 80 | 10 | 0.80 | aborted | failed:slow_convergence | - | - | 2.097 | 1.109 | 100.213 | 0.612 | 9.4 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
| 80 | 15 | 1.20 | aborted | failed:slow_convergence | - | - | 0.900 | 1.752 | 13.834 | 0.480 | 20.5 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
| 80 | 20 | 1.60 | aborted | failed:slow_convergence | - | - | 1.332 | 2.856 | 16.833 | 0.741 | 20.7 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
| 80 | 25 | 2 | aborted | failed:slow_convergence | - | - | 1.780 | 4.838 | 13.447 | 0.885 | 20.3 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
| 80 | 30 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 3.927 | 18.715 | 36.044 | 1.000 | 13.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 35 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 1.263 | 2.216 | 2.323 | 1.000 | 19.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 40 | 3.20 | aborted | failed:track_limit_exceeded | - | - | 1.999 | 4.249 | 12.216 | 1.000 | 21.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 45 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 2.270 | 5.662 | 7.828 | 1.000 | 20.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 50 | 4 | aborted | failed:track_limit_exceeded | - | - | 2.635 | 6.479 | 16.283 | 1.000 | 18.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 55 | 4.40 | aborted | failed:track_limit_exceeded | - | - | 3.398 | 10.811 | 44.653 | 1.000 | 20.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 60 | 4.80 | aborted | failed:track_limit_exceeded | - | - | 2.578 | 6.772 | 11.246 | 1.000 | 21.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 65 | 5.20 | aborted | failed:track_limit_exceeded | - | - | 4.157 | 7.656 | 71.698 | 1.000 | 21.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 70 | 5.60 | aborted | failed:slow_convergence | - | - | 3.364 | 7.045 | 25.816 | 1.000 | 21.4 | slow_convergence | early_abort_slow_convergence: sim_time=5.52s exceeded cutoff=5.47s |
| 80 | 75 | 6 | aborted | failed:slow_convergence | - | - | 4.138 | 8.744 | 48.054 | 1 | 21.4 | slow_convergence | early_abort_slow_convergence: sim_time=5.52s exceeded cutoff=5.47s |
| 90 | 5 | 0.45 | aborted | failed:slow_convergence | - | - | 0.480 | 1.432 | 2.862 | 1.000 | 23.4 | slow_convergence | early_abort_slow_convergence: sim_time=5.49s exceeded cutoff=5.47s |
| 90 | 10 | 0.90 | aborted | failed:slow_convergence | - | - | 0.925 | 2.691 | 5.611 | 0.577 | 11.3 | slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.13s |
| 90 | 15 | 1.35 | aborted | failed:slow_convergence | - | - | 0.820 | 1.377 | 3.776 | 0.565 | 19.5 | slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.13s |
| 90 | 20 | 1.80 | aborted | failed:slow_convergence | - | - | 1.360 | 3.329 | 11.555 | 0.838 | 19.9 | slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.13s |
| 90 | 25 | 2.25 | aborted | failed:slow_convergence | - | - | 2.829 | 11.586 | 31.346 | 1.000 | 18.7 | slow_convergence | early_abort_slow_convergence: sim_time=5.49s exceeded cutoff=5.47s |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 1.628 | 3.486 | 8.139 | 1 | 17.3 | slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.13s |
| 90 | 35 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 1.190 | 1.628 | 1.763 | 1.000 | 19.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 2.537 | 5.621 | 10.233 | 1.000 | 19.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 2.673 | 6.413 | 16.644 | 1.000 | 19.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 3.181 | 5.550 | 30.423 | 1.000 | 18.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 55 | 4.95 | aborted | failed:track_limit_exceeded | - | - | 3.856 | 5.526 | 52.022 | 1.000 | 19.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 60 | 5.40 | aborted | failed:track_limit_exceeded | - | - | 2.878 | 5.159 | 11.441 | 1.000 | 19.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 65 | 5.85 | aborted | failed:slow_convergence | - | - | 4.722 | 14.213 | 25.189 | 1.000 | 20.0 | slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 90 | 70 | 6.30 | aborted | failed:slow_convergence | - | - | 4.728 | 12.413 | 27.588 | 1.000 | 19.2 | slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.13s |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 3.901 | 8.947 | 18.273 | 1 | 18.8 | slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.13s |
| 100 | 5 | 0.50 | aborted | failed:slow_convergence | - | - | 0.547 | 1.330 | 1.741 | 1.000 | 20.4 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
| 100 | 10 | 1 | aborted | failed:slow_convergence | - | - | 1.009 | 1.874 | 14.231 | 0.459 | 13.4 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
| 100 | 15 | 1.50 | aborted | failed:slow_convergence | - | - | 0.922 | 2.381 | 3.586 | 0.650 | 18.6 | slow_convergence | early_abort_slow_convergence: sim_time=6.00s exceeded cutoff=5.96s |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 0.900 | 1.553 | 3.442 | 0.930 | 18.1 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
| 100 | 25 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 1.480 | 4.217 | 5.069 | 1.000 | 17.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 30 | 3 | aborted | failed:track_limit_exceeded | - | - | 1.722 | 4.130 | 4.722 | 1.000 | 17.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 2.038 | 5.775 | 9.170 | 1.000 | 18.5 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 1.749 | 3.249 | 6.921 | 1.000 | 17.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 45 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 1.621 | 2.409 | 2.658 | 1.000 | 17.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 50 | 5 | aborted | failed:track_limit_exceeded | - | - | 2.858 | 7.178 | 7.816 | 1.000 | 18.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 3.725 | 14.018 | 19.875 | 1.000 | 18.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 60 | 6 | aborted | failed:slow_convergence | - | - | 3.127 | 6.833 | 17.930 | 0.994 | 18.6 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 1.908 | 2.969 | 3.404 | 1 | 15.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 100 | 70 | 7 | aborted | failed:track_limit_exceeded | - | - | 3.507 | 7.318 | 8.755 | 1.000 | 17.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 4.062 | 10.808 | 21.995 | 0.894 | 18.7 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.13s |
