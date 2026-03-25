# Control-Interval Sweep Summary for 2 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 34 / 34 / 12
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 70 ms / H=10
- Feasibility context: feasible
- Control interval: 70 ms, Horizon: 10 (0.70 s)
- Score: 0.027
- Convergence time: 1.820 s
- Avg / P95 / Max solve: 0.672 / 0.916 / 15.198 ms
- Cart max displacement: 0.532 m
- Max force: 50.3 N

## Why This Won

- Ranked from 12 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 60 ms / H=15 with max solve time 5.118 ms.
- Smallest cart displacement among converged rows: 90 ms / H=15 with cart max 0.432 m.
- Feasible coverage is 0.080 of the explored grid; relaxed-feasible coverage is 0.080.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms / H=10 | feasible | 0.027 | 1.820 | 0.672 | 0.916 | 15.198 | 0.532 | 50.3 |
| 2 | 70 ms / H=20 | feasible | 0.173 | 2.100 | 1.164 | 1.259 | 24.275 | 0.645 | 22.5 |
| 3 | 60 ms / H=15 | feasible | 0.241 | 2.400 | 0.652 | 0.905 | 5.118 | 0.950 | 44.1 |
| 4 | 80 ms / H=10 | feasible | 0.318 | 2.560 | 0.645 | 0.799 | 11.584 | 0.808 | 45.4 |
| 5 | 60 ms / H=25 | feasible | 0.323 | 2.400 | 1.164 | 1.209 | 52.699 | 0.872 | 28.6 |
| 6 | 50 ms / H=30 | feasible | 0.473 | 2.450 | 1.428 | 1.876 | 49.383 | 0.885 | 28.1 |
| 7 | 90 ms / H=15 | feasible | 0.500 | 2.700 | 1.176 | 1.196 | 33.743 | 0.432 | 27.3 |
| 8 | 40 ms / H=30 | feasible | 0.573 | 2.640 | 1.037 | 1.448 | 11.282 | 0.754 | 35.3 |

## Failure / Exclusion Breakdown

- `failed_run`: 116
- `nonfinite_convergence`: 0
- `incomplete_hold`: 1
- `track_limit_exceeded`: 0
- `deadline_missed`: 21
- `feasible`: 12

## Best By Specialty

- Fastest convergence: 70 ms / H=10 (1.820 s)
- Lowest P95 solve time: 80 ms / H=10 (0.799 ms)
- Smallest cart displacement: 90 ms / H=15 (0.432 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=40 | incomplete_hold | - | 1.850 | 11.554 | 0.883 |
| 20 | 20 ms / H=60 | deadline_missed | - | 2.200 | 11.321 | 0.803 |
| 30 | 30 ms / H=30 | deadline_missed | - | 2.490 | 4.296 | 0.917 |
| 40 | 40 ms / H=30 | feasible | 0.573 | 2.640 | 1.448 | 0.754 |
| 50 | 50 ms / H=30 | feasible | 0.473 | 2.450 | 1.876 | 0.885 |
| 60 | 60 ms / H=15 | feasible | 0.241 | 2.400 | 0.905 | 0.950 |
| 70 | 70 ms / H=10 | feasible | 0.027 | 1.820 | 0.916 | 0.532 |
| 80 | 80 ms / H=10 | feasible | 0.318 | 2.560 | 0.799 | 0.808 |
| 90 | 90 ms / H=15 | feasible | 0.500 | 2.700 | 1.196 | 0.432 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 70 ms / H=10 | feasible | 0.027 | 1.820 | 0.916 | 0.532 |
| 15 | 60 ms / H=15 | feasible | 0.241 | 2.400 | 0.905 | 0.950 |
| 20 | 70 ms / H=20 | feasible | 0.173 | 2.100 | 1.259 | 0.645 |
| 25 | 60 ms / H=25 | feasible | 0.323 | 2.400 | 1.209 | 0.872 |
| 30 | 50 ms / H=30 | feasible | 0.473 | 2.450 | 1.876 | 0.885 |
| 35 | 40 ms / H=35 | deadline_missed | - | 2.120 | 1.479 | 0.760 |
| 40 | 10 ms / H=40 | incomplete_hold | - | 1.850 | 11.554 | 0.883 |
| 45 | 20 ms / H=45 | deadline_missed | - | 2.480 | 9.271 | 0.895 |
| 50 | 20 ms / H=50 | deadline_missed | - | 2.680 | 7.278 | 0.998 |
| 55 | 20 ms / H=55 | deadline_missed | - | 2.860 | 8.831 | 0.918 |
| 60 | 20 ms / H=60 | deadline_missed | - | 2.200 | 11.321 | 0.803 |
| 70 | 20 ms / H=70 | deadline_missed | - | 2.520 | 9.183 | 1 |
| 75 | 20 ms / H=75 | deadline_missed | - | 2.480 | 9.133 | 1.000 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 0.502 | 1.115 | 15.647 | 1.000 | 77.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 1.343 | 3.910 | 85.265 | 0.900 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 1.413 | 2.955 | 23.238 | 0.979 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 1.551 | 3.934 | 15.473 | 1 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 2.513 | 10.153 | 33.244 | 1.006 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.006m exceeded limit=1.000m |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 3.438 | 5.164 | 136.899 | 1.067 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.067m exceeded limit=1.000m |
| 10 | 35 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 2.721 | 5.122 | 70.399 | 1.000 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 10 | 40 | 0.40 | success | incomplete_hold | - | 1.850 | 3.215 | 11.554 | 91.623 | 0.883 | 80 | none | - |
| 10 | 45 | 0.45 | aborted | failed:slow_convergence | - | - | 2.515 | 6.132 | 71.868 | 0.839 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 50 | 0.50 | aborted | failed:slow_convergence | - | - | 2.741 | 7.925 | 44.089 | 0.911 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 6.142 | 17.399 | 54.035 | 1.014 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.014m exceeded limit=1.000m |
| 10 | 60 | 0.60 | aborted | failed:slow_convergence | - | - | 3.488 | 11.397 | 51.089 | 0.998 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 65 | 0.65 | aborted | failed:slow_convergence | - | - | 3.638 | 9.523 | 79.999 | 0.972 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 70 | 0.70 | aborted | failed:slow_convergence | - | - | 2.330 | 3.344 | 54.928 | 0.933 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 75 | 0.75 | success | deadline_missed | - | 2.700 | 5.981 | 24.004 | 120.231 | 0.912 | 80.0 | none | - |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 0.512 | 1.680 | 4.996 | 0.904 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 1.051 | 3.514 | 13.117 | 1.000 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.789 | 4.260 | 15.175 | 1.056 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.056m exceeded limit=1.000m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 1.210 | 3.613 | 16.932 | 1 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 4.038 | 11.997 | 78.832 | 1.051 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.051m exceeded limit=1.000m |
| 20 | 30 | 0.60 | success | deadline_missed | - | 3.580 | 4.320 | 19.104 | 109.303 | 0.990 | 80 | none | - |
| 20 | 35 | 0.70 | aborted | failed:slow_convergence | - | - | 2.211 | 5.392 | 55.189 | 0.974 | 71.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 20 | 40 | 0.80 | success | deadline_missed | - | 2.620 | 2.729 | 8.480 | 128.866 | 0.926 | 80.0 | none | - |
| 20 | 45 | 0.90 | success | deadline_missed | - | 2.480 | 2.785 | 9.271 | 89.886 | 0.895 | 73.8 | none | - |
| 20 | 50 | 1 | success | deadline_missed | - | 2.680 | 2.890 | 7.278 | 101.957 | 0.998 | 42.5 | none | - |
| 20 | 55 | 1.10 | success | deadline_missed | - | 2.860 | 3.398 | 8.831 | 185.855 | 0.918 | 36.6 | none | - |
| 20 | 60 | 1.20 | success | deadline_missed | - | 2.200 | 3.509 | 11.321 | 63.486 | 0.803 | 36.9 | none | - |
| 20 | 65 | 1.30 | aborted | failed:track_limit_exceeded | - | - | 3.350 | 10.249 | 14.182 | 1.000 | 33.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 20 | 70 | 1.40 | success | deadline_missed | - | 2.520 | 3.750 | 9.183 | 85.871 | 1 | 49.6 | none | - |
| 20 | 75 | 1.50 | success | deadline_missed | - | 2.480 | 3.790 | 9.133 | 57.081 | 1.000 | 53.1 | none | - |
| 30 | 5 | 0.15 | aborted | failed:slow_convergence | - | - | 0.498 | 1.232 | 4.620 | 0.909 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 30 | 10 | 0.30 | aborted | failed:slow_convergence | - | - | 1.245 | 3.470 | 34.689 | 0.932 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 0.761 | 1.483 | 2.249 | 1 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 30 | 20 | 0.60 | aborted | failed:slow_convergence | - | - | 1.159 | 2.144 | 14.374 | 0.732 | 43.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 30 | 25 | 0.75 | success | deadline_missed | - | 2.790 | 1.914 | 4.700 | 60.535 | 0.946 | 60.3 | none | - |
| 30 | 30 | 0.90 | success | deadline_missed | - | 2.490 | 1.691 | 4.296 | 46.662 | 0.917 | 51.3 | none | - |
| 30 | 35 | 1.05 | success | deadline_missed | - | 2.670 | 1.881 | 4.379 | 34.932 | 0.958 | 39.9 | none | - |
| 30 | 40 | 1.20 | success | deadline_missed | - | 2.610 | 2.502 | 8.756 | 43.389 | 0.627 | 32.9 | none | - |
| 30 | 45 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 2.592 | 5.265 | 8.014 | 1.000 | 23.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 30 | 50 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 2.354 | 4.623 | 6.672 | 1.000 | 33.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 30 | 55 | 1.65 | aborted | failed:track_limit_exceeded | - | - | 4.192 | 15.437 | 18.887 | 1.000 | 37.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 30 | 60 | 1.80 | success | deadline_missed | - | 2.730 | 3.075 | 7.595 | 62.501 | 0.980 | 33.7 | none | - |
| 30 | 65 | 1.95 | aborted | failed:slow_convergence | - | - | 4.354 | 10.037 | 76.049 | 0.999 | 36.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 3.718 | 10.167 | 28.628 | 1.000 | 67.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 4.073 | 11.234 | 36.823 | 1.000 | 35.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 40 | 5 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 0.538 | 1.378 | 1.608 | 1.000 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 0.993 | 2.030 | 2.607 | 1.091 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.091m exceeded limit=1.000m |
| 40 | 15 | 0.60 | aborted | failed:slow_convergence | - | - | 1.019 | 1.938 | 6.688 | 0.624 | 60.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 40 | 20 | 0.80 | success | feasible | 1 | 2.760 | 1.705 | 4.702 | 32.690 | 0.967 | 38.5 | none | - |
| 40 | 25 | 1 | aborted | failed:track_limit_exceeded | - | - | 1.786 | 3.034 | 7.332 | 1.000 | 37.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 40 | 30 | 1.20 | success | feasible | 0.573 | 2.640 | 1.037 | 1.448 | 11.282 | 0.754 | 35.3 | none | - |
| 40 | 35 | 1.40 | success | deadline_missed | - | 2.120 | 1.329 | 1.479 | 41.952 | 0.760 | 28.7 | none | - |
| 40 | 40 | 1.60 | success | deadline_missed | - | 2.680 | 2.752 | 6.123 | 73.510 | 1.000 | 34.9 | none | - |
| 40 | 45 | 1.80 | success | deadline_missed | - | 2.600 | 3.408 | 7.719 | 64.537 | 0.916 | 28.7 | none | - |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 4.620 | 13.884 | 34.828 | 0.986 | 33.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 5.031 | 11.858 | 90.880 | 0.996 | 40.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 4.720 | 13.547 | 28.035 | 1.000 | 72.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 5.113 | 12.189 | 44.831 | 0.837 | 48.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 5.567 | 14.084 | 42.470 | 0.847 | 49.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 5.942 | 17.346 | 55.064 | 1 | 51.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 0.834 | 0.889 | 13.330 | 1.057 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.057m exceeded limit=1.000m |
| 50 | 10 | 0.50 | aborted | failed:slow_convergence | - | - | 1.159 | 2.385 | 16.879 | 0.918 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 15 | 0.75 | aborted | failed:slow_convergence | - | - | 0.964 | 1.367 | 4.567 | 0.918 | 67.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 20 | 1 | success | feasible | 0.645 | 2.700 | 0.750 | 0.952 | 7.541 | 0.981 | 31.0 | none | - |
| 50 | 25 | 1.25 | success | deadline_missed | - | 2.650 | 2.433 | 5.629 | 66.558 | 0.604 | 33.7 | none | - |
| 50 | 30 | 1.50 | success | feasible | 0.473 | 2.450 | 1.428 | 1.876 | 49.383 | 0.885 | 28.1 | none | - |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 3.433 | 5.473 | 9.825 | 1.131 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.131m exceeded limit=1.000m |
| 50 | 40 | 2 | aborted | failed:track_limit_exceeded | - | - | 5.663 | 16.472 | 53.393 | 1.004 | 11.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.004m exceeded limit=1.000m |
| 50 | 45 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 3.442 | 10.399 | 19.466 | 1.000 | 32.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 50 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 2.718 | 5.083 | 8.309 | 1.000 | 25.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 5.016 | 19.099 | 40.818 | 0.758 | 45.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 60 | 3 | success | deadline_missed | - | 3.450 | 4.625 | 11.852 | 79.877 | 1.000 | 36.4 | none | - |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 4.258 | 9.745 | 19.899 | 1.000 | 33.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 70 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 5.908 | 11.403 | 13.376 | 1.000 | 15.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 50 | 75 | 3.75 | aborted | failed:track_limit_exceeded | - | - | 7.657 | 7.685 | 69.724 | 1.000 | 41.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.519 | 0.882 | 0.984 | 1.008 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.008m exceeded limit=1.000m |
| 60 | 10 | 0.60 | aborted | failed:slow_convergence | - | - | 0.882 | 1.479 | 3.803 | 0.973 | 54.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 60 | 15 | 0.90 | success | feasible | 0.241 | 2.400 | 0.652 | 0.905 | 5.118 | 0.950 | 44.1 | none | - |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 1.453 | 2.321 | 2.321 | 1.001 | 66.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.001m exceeded limit=1.000m |
| 60 | 25 | 1.50 | success | feasible | 0.323 | 2.400 | 1.164 | 1.209 | 52.699 | 0.872 | 28.6 | none | - |
| 60 | 30 | 1.80 | success | deadline_missed | - | 2.820 | 3.056 | 8.457 | 65.548 | 0.987 | 33.7 | none | - |
| 60 | 35 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 2.101 | 3.261 | 4.042 | 1.000 | 11.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 3.498 | 6.186 | 45.967 | 0.996 | 41.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 1.993 | 2.621 | 3.742 | 1.000 | 60.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 5.555 | 21.351 | 34.107 | 1.000 | 27.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 60 | 55 | 3.30 | aborted | failed:track_limit_exceeded | - | - | 3.973 | 8.878 | 10.912 | 1.000 | 21.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 60 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 3.606 | 8.679 | 10.603 | 1.000 | 37.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 65 | 3.90 | aborted | failed:track_limit_exceeded | - | - | 5.305 | 7.840 | 22.843 | 1.000 | 22.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 70 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 5.166 | 7.259 | 42.740 | 1.000 | 42.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 60 | 75 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 13.173 | 33.034 | 80.537 | 1.005 | 28.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.005m exceeded limit=1.000m |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 0.708 | 1.827 | 2.269 | 1.000 | 41.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 10 | 0.70 | success | feasible | 0.027 | 1.820 | 0.672 | 0.916 | 15.198 | 0.532 | 50.3 | none | - |
| 70 | 15 | 1.05 | success | feasible | 0.882 | 2.730 | 1.535 | 3.583 | 14.071 | 0.985 | 49.0 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.173 | 2.100 | 1.164 | 1.259 | 24.275 | 0.645 | 22.5 | none | - |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 2.747 | 6.139 | 6.657 | 1.000 | 24.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 30 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 2.867 | 6.810 | 9.827 | 1 | 11.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 4.710 | 8.938 | 34.721 | 1.000 | 31.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 40 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 3.448 | 5.459 | 13.210 | 1.000 | 22.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 70 | 45 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 4.023 | 8.279 | 8.616 | 1.000 | 25.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 50 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 3.643 | 6.642 | 8.378 | 1.000 | 20.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 6.712 | 32.473 | 43.590 | 1.000 | 28.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.87s exceeded cutoff=2.82s |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 4.597 | 10.328 | 12.983 | 1.000 | 42.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 8.567 | 17.619 | 60.207 | 0.993 | 38.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.87s exceeded cutoff=2.82s |
| 70 | 70 | 4.90 | aborted | failed:track_limit_exceeded | - | - | 8.598 | 20.894 | 79.781 | 1.000 | 27.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 70 | 75 | 5.25 | aborted | failed:track_limit_exceeded | - | - | 6.576 | 12.656 | 17.486 | 1.000 | 27.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 5 | 0.40 | aborted | failed:slow_convergence | - | - | 0.944 | 1.135 | 15.113 | 0.991 | 52.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 10 | 0.80 | success | feasible | 0.318 | 2.560 | 0.645 | 0.799 | 11.584 | 0.808 | 45.4 | none | - |
| 80 | 15 | 1.20 | success | feasible | 0.845 | 2.720 | 1.738 | 4.863 | 23.948 | 0.865 | 28.6 | none | - |
| 80 | 20 | 1.60 | success | deadline_missed | - | 2.720 | 3.737 | 7.032 | 105.610 | 0.982 | 43.6 | none | - |
| 80 | 25 | 2 | aborted | failed:track_limit_exceeded | - | - | 4.421 | 10.859 | 33.694 | 1.190 | 63.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.190m exceeded limit=1.000m |
| 80 | 30 | 2.40 | aborted | failed:slow_convergence | - | - | 2.789 | 4.495 | 17.995 | 0.894 | 50.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 4.658 | 15.391 | 21.927 | 1.000 | 53.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 2.951 | 4.676 | 6.412 | 1.000 | 37.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 8.195 | 17.114 | 77.771 | 1.000 | 25.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 50 | 4 | aborted | failed:track_limit_exceeded | - | - | 4.873 | 9.209 | 11.802 | 1.000 | 15.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 11.349 | 28.947 | 65.160 | 1.000 | 42.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 60 | 4.80 | aborted | failed:track_limit_exceeded | - | - | 11.531 | 65.605 | 98.374 | 1.000 | 26.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 80 | 65 | 5.20 | aborted | failed:track_limit_exceeded | - | - | 4.387 | 6.299 | 6.359 | 1.000 | 19.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 80 | 70 | 5.60 | aborted | failed:track_limit_exceeded | - | - | 4.885 | 6.545 | 6.878 | 1.000 | 48.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 80 | 75 | 6 | aborted | failed:slow_convergence | - | - | 10.183 | 21.523 | 24.950 | 0.997 | 40.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 5 | 0.45 | aborted | failed:slow_convergence | - | - | 0.626 | 1.045 | 1.208 | 0.413 | 13.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 0.897 | 1.086 | 1.159 | 1.000 | 34.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 90 | 15 | 1.35 | success | feasible | 0.500 | 2.700 | 1.176 | 1.196 | 33.743 | 0.432 | 27.3 | none | - |
| 90 | 20 | 1.80 | aborted | failed:slow_convergence | - | - | 3.932 | 12.786 | 23.723 | 1.000 | 46.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 25 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 4.692 | 16.170 | 28.586 | 1.000 | 10.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 5.801 | 21.753 | 24.426 | 0.957 | 58.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 8.657 | 30.392 | 55.453 | 0.960 | 48.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 6.832 | 20.405 | 32.803 | 1.000 | 24.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 5.140 | 10.083 | 15.637 | 1.000 | 19.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 7.738 | 19.089 | 26.760 | 1.000 | 39.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 90 | 55 | 4.95 | aborted | failed:track_limit_exceeded | - | - | 4.408 | 6.255 | 6.259 | 1.000 | 20.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 60 | 5.40 | aborted | failed:track_limit_exceeded | - | - | 7.005 | 14.810 | 15.618 | 1.000 | 26.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 6.798 | 16.985 | 22.936 | 1.000 | 42.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 90 | 70 | 6.30 | aborted | failed:slow_convergence | - | - | 9.928 | 29.425 | 37.382 | 0.987 | 39.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 12.052 | 23.662 | 71.882 | 0.996 | 36.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 0.670 | 0.934 | 1.179 | 1.407 | 66.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.407m exceeded limit=1.000m |
| 100 | 10 | 1 | aborted | failed:slow_convergence | - | - | 3.625 | 8.147 | 65.745 | 0.960 | 42.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 15 | 1.50 | aborted | failed:slow_convergence | - | - | 1.637 | 3.881 | 4.092 | 0.802 | 26.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 2.011 | 3.109 | 4.019 | 0.975 | 59.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 25 | 2.50 | aborted | failed:slow_convergence | - | - | 5.148 | 16.036 | 32.372 | 0.983 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 4.799 | 9.798 | 14.442 | 0.770 | 59.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 35 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 3.859 | 6.986 | 12.403 | 1.000 | 25.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 5.700 | 14.946 | 26.623 | 1.000 | 18.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 7.065 | 19.837 | 67.961 | 0.812 | 36.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 50 | 5 | aborted | failed:track_limit_exceeded | - | - | 13.438 | 55.707 | 99.234 | 1.000 | 26.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 11.253 | 31.652 | 41.263 | 1.000 | 35.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.000m exceeded limit=1.000m |
| 100 | 60 | 6 | aborted | failed:track_limit_exceeded | - | - | 5.338 | 7.912 | 8.157 | 1.000 | 33.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 6.366 | 10.024 | 10.493 | 1.000 | 15.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.000m exceeded limit=1.000m |
| 100 | 70 | 7 | aborted | failed:slow_convergence | - | - | 8.815 | 19.722 | 54.531 | 0.996 | 36.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 8.716 | 21.059 | 34.548 | 0.996 | 32.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
