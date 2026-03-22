# Control-Interval Sweep Summary for 3 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 11 / 10 / 7
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 40 ms / H=25
- Feasibility context: feasible
- Control interval: 40 ms, Horizon: 25 (1 s)
- Score: 0.150
- Convergence time: 1.800 s
- Avg / P95 / Max solve: 2.177 / 4.010 / 14.875 ms
- Cart max displacement: 1.169 m
- Max force: 60.6 N

## Why This Won

- Ranked from 7 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 50 ms / H=30 with max solve time 10.443 ms.
- Smallest cart displacement among converged rows: 50 ms / H=30 with cart max 0.846 m.
- Feasible coverage is 0.047 of the explored grid; relaxed-feasible coverage is 0.047.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 40 ms / H=25 | feasible | 0.150 | 1.800 | 2.177 | 4.010 | 14.875 | 1.169 | 60.6 |
| 2 | 30 ms / H=30 | feasible | 0.217 | 1.920 | 1.416 | 2.187 | 10.675 | 1.034 | 80 |
| 3 | 50 ms / H=25 | feasible | 0.233 | 2.350 | 1.886 | 3.104 | 23.697 | 1.047 | 50.0 |
| 4 | 20 ms / H=45 | feasible | 0.550 | 2.380 | 1.984 | 3.198 | 17.539 | 1.100 | 80.0 |
| 5 | 50 ms / H=30 | feasible | 0.633 | 2.650 | 2.120 | 3.162 | 10.443 | 0.846 | 43.5 |
| 6 | 30 ms / H=40 | feasible | 0.717 | 2.400 | 2.134 | 5.072 | 18.942 | 1.137 | 37.0 |
| 7 | 30 ms / H=65 | feasible | 1 | 2.670 | 3.051 | 5.278 | 23.251 | 1.011 | 54.4 |

## Failure / Exclusion Breakdown

- `failed_run`: 139
- `nonfinite_convergence`: 1
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 3
- `feasible`: 7

## Best By Specialty

- Fastest convergence: 40 ms / H=25 (1.800 s)
- Lowest P95 solve time: 30 ms / H=30 (2.187 ms)
- Smallest cart displacement: 50 ms / H=30 (0.846 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=45 | feasible | 0.550 | 2.380 | 3.198 | 1.100 |
| 30 | 30 ms / H=30 | feasible | 0.217 | 1.920 | 2.187 | 1.034 |
| 40 | 40 ms / H=25 | feasible | 0.150 | 1.800 | 4.010 | 1.169 |
| 50 | 50 ms / H=25 | feasible | 0.233 | 2.350 | 3.104 | 1.047 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 25 | 40 ms / H=25 | feasible | 0.150 | 1.800 | 4.010 | 1.169 |
| 30 | 30 ms / H=30 | feasible | 0.217 | 1.920 | 2.187 | 1.034 |
| 40 | 30 ms / H=40 | feasible | 0.717 | 2.400 | 5.072 | 1.137 |
| 45 | 20 ms / H=45 | feasible | 0.550 | 2.380 | 3.198 | 1.100 |
| 55 | 20 ms / H=55 | deadline_missed | - | 2.320 | 3.333 | 1.156 |
| 60 | 30 ms / H=60 | deadline_missed | - | 2.460 | 9.139 | 1.034 |
| 65 | 30 ms / H=65 | feasible | 1 | 2.670 | 5.278 | 1.011 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:unexpected_error | - | - | 0.370 | 0.564 | 7.946 | 1.200 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 10 | 10 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 0.693 | 1.413 | 10.407 | 1.189 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.47s exceeded cutoff=3.46s |
| 10 | 15 | 0.15 | aborted | failed:unexpected_error | - | - | 1.953 | 7.097 | 20.732 | 1.200 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 10 | 20 | 0.20 | aborted | failed:unexpected_error | - | - | 1.912 | 4.131 | 39.472 | 1.200 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 10 | 25 | 0.25 | aborted | failed:unexpected_error | - | - | 1.055 | 2.045 | 2.768 | 1.200 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 10 | 30 | 0.30 | aborted | failed:unexpected_error | - | - | 1.765 | 2.853 | 8.275 | 1.200 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 10 | 35 | 0.35 | aborted | failed:unexpected_error | - | - | 3.024 | 5.986 | 18.954 | 1.200 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 10 | 40 | 0.40 | aborted | failed:unexpected_error | - | - | 1.996 | 4.127 | 5.373 | 1.228 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.228m exceeded limit=1.200m |
| 10 | 45 | 0.45 | aborted | failed:unexpected_error | - | - | 4.743 | 9.108 | 30.928 | 1.208 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.208m exceeded limit=1.200m |
| 10 | 50 | 0.50 | aborted | failed:unexpected_error | - | - | 4.724 | 10.445 | 18.734 | 1.206 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.206m exceeded limit=1.200m |
| 10 | 55 | 0.55 | aborted | failed:unexpected_error | - | - | 4.272 | 8.917 | 22.691 | 1.203 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.203m exceeded limit=1.200m |
| 10 | 60 | 0.60 | aborted | failed:unexpected_error | - | - | 5.235 | 9.035 | 33.131 | 1.256 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.256m exceeded limit=1.200m |
| 10 | 65 | 0.65 | aborted | failed:unexpected_error | - | - | 9.006 | 19.601 | 34.301 | 1.201 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.201m exceeded limit=1.200m |
| 10 | 70 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 2.988 | 4.617 | 7.603 | 0.697 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 75 | 0.75 | aborted | failed:unexpected_error | - | - | 4.252 | 7.782 | 10.482 | 1.217 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.217m exceeded limit=1.200m |
| 20 | 5 | 0.10 | aborted | failed:unexpected_error | - | - | 0.352 | 0.532 | 2.328 | 1.200 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 20 | 10 | 0.20 | aborted | failed:unexpected_error | - | - | 0.884 | 2.078 | 2.371 | 1.253 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.253m exceeded limit=1.200m |
| 20 | 15 | 0.30 | aborted | failed:unexpected_error | - | - | 1.219 | 1.981 | 4.883 | 1.367 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.367m exceeded limit=1.200m |
| 20 | 20 | 0.40 | aborted | failed:unexpected_error | - | - | 1.993 | 2.971 | 22.276 | 1.200 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 20 | 25 | 0.50 | aborted | failed:unexpected_error | - | - | 1.970 | 4.151 | 8.105 | 1.282 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.282m exceeded limit=1.200m |
| 20 | 30 | 0.60 | aborted | failed:unexpected_error | - | - | 3.554 | 7.195 | 15.046 | 1.248 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.248m exceeded limit=1.200m |
| 20 | 35 | 0.70 | aborted | failed:unexpected_error | - | - | 3.635 | 10.488 | 14.703 | 1.236 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.236m exceeded limit=1.200m |
| 20 | 40 | 0.80 | aborted | failed:unexpected_error | - | - | 5.232 | 12.213 | 29.853 | 1.249 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.249m exceeded limit=1.200m |
| 20 | 45 | 0.90 | success | feasible | 0.550 | 2.380 | 1.984 | 3.198 | 17.539 | 1.100 | 80.0 | none | - |
| 20 | 50 | 1 | aborted | failed:unexpected_error | - | - | 3.789 | 7.718 | 10.897 | 1.208 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.208m exceeded limit=1.200m |
| 20 | 55 | 1.10 | success | deadline_missed | - | 2.320 | 2.194 | 3.333 | 34.555 | 1.156 | 41.5 | none | - |
| 20 | 60 | 1.20 | aborted | failed:unexpected_error | - | - | 6.481 | 17.987 | 44.396 | 1.213 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.213m exceeded limit=1.200m |
| 20 | 65 | 1.30 | success | deadline_missed | - | 2.640 | 3.266 | 7.994 | 20.480 | 0.967 | 50.9 | none | - |
| 20 | 70 | 1.40 | aborted | failed:early_abort_slow_convergence | - | - | 3.377 | 5.566 | 12.610 | 1.199 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 20 | 75 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 5.467 | 10.613 | 21.380 | 1.139 | 62.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 30 | 5 | 0.15 | aborted | failed:unexpected_error | - | - | 0.382 | 0.594 | 2.121 | 1.200 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 30 | 10 | 0.30 | aborted | failed:unexpected_error | - | - | 0.676 | 1.044 | 1.603 | 1.200 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 30 | 15 | 0.45 | aborted | failed:unexpected_error | - | - | 1.592 | 3.951 | 6.600 | 1.324 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.324m exceeded limit=1.200m |
| 30 | 20 | 0.60 | aborted | failed:unexpected_error | - | - | 1.332 | 2.797 | 3.473 | 1.252 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.252m exceeded limit=1.200m |
| 30 | 25 | 0.75 | aborted | failed:unexpected_error | - | - | 2.195 | 4.794 | 8.683 | 1.245 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.245m exceeded limit=1.200m |
| 30 | 30 | 0.90 | success | feasible | 0.217 | 1.920 | 1.416 | 2.187 | 10.675 | 1.034 | 80 | none | - |
| 30 | 35 | 1.05 | aborted | failed:unexpected_error | - | - | 2.447 | 4.599 | 5.974 | 1.226 | 61.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.226m exceeded limit=1.200m |
| 30 | 40 | 1.20 | success | feasible | 0.717 | 2.400 | 2.134 | 5.072 | 18.942 | 1.137 | 37.0 | none | - |
| 30 | 45 | 1.35 | aborted | failed:unexpected_error | - | - | 3.989 | 7.872 | 13.521 | 1.420 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.420m exceeded limit=1.200m |
| 30 | 50 | 1.50 | aborted | failed:unexpected_error | - | - | 4.162 | 7.673 | 19.125 | 1.236 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.236m exceeded limit=1.200m |
| 30 | 55 | 1.65 | aborted | failed:early_abort_slow_convergence | - | - | 6.033 | 18.500 | 42.985 | 1.200 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 30 | 60 | 1.80 | success | deadline_missed | - | 2.460 | 3.360 | 9.139 | 31.827 | 1.034 | 54.4 | none | - |
| 30 | 65 | 1.95 | success | feasible | 1 | 2.670 | 3.051 | 5.278 | 23.251 | 1.011 | 54.4 | none | - |
| 30 | 70 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 5.500 | 9.715 | 19.977 | 1.146 | 51.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 30 | 75 | 2.25 | aborted | failed:unexpected_error | - | - | 11.083 | 26.580 | 60.981 | 1.447 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.447m exceeded limit=1.200m |
| 40 | 5 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 0.467 | 0.798 | 1.263 | 1.167 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 10 | 0.40 | aborted | failed:unexpected_error | - | - | 1.245 | 1.884 | 2.160 | 1.293 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.293m exceeded limit=1.200m |
| 40 | 15 | 0.60 | aborted | failed:unexpected_error | - | - | 1.474 | 2.436 | 3.061 | 1.518 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.518m exceeded limit=1.200m |
| 40 | 20 | 0.80 | aborted | failed:unexpected_error | - | - | 3.190 | 7.555 | 8.723 | 1.234 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.234m exceeded limit=1.200m |
| 40 | 25 | 1 | success | feasible | 0.150 | 1.800 | 2.177 | 4.010 | 14.875 | 1.169 | 60.6 | none | - |
| 40 | 30 | 1.20 | aborted | failed:unexpected_error | - | - | 1.334 | 1.805 | 2.111 | 1.200 | 28.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 40 | 35 | 1.40 | aborted | failed:early_abort_slow_convergence | - | - | 2.635 | 4.112 | 8.330 | 1.157 | 46.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.36s exceeded cutoff=3.35s |
| 40 | 40 | 1.60 | aborted | failed:unexpected_error | - | - | 2.759 | 3.501 | 3.536 | 1.200 | 49.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 40 | 45 | 1.80 | aborted | failed:unexpected_error | - | - | 4.016 | 6.522 | 12.818 | 1.200 | 48.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 40 | 50 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 4.689 | 11.173 | 15.828 | 1.176 | 48.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.36s exceeded cutoff=3.35s |
| 40 | 55 | 2.20 | aborted | failed:early_abort_slow_convergence | - | - | 5.888 | 12.844 | 32.273 | 1.156 | 35.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.36s exceeded cutoff=3.35s |
| 40 | 60 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 5.283 | 9.037 | 24.546 | 1.175 | 45.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.36s exceeded cutoff=3.35s |
| 40 | 65 | 2.60 | success | nonfinite_convergence | - | - | 6.061 | 14.375 | 22.061 | 1.143 | 50.7 | none | - |
| 40 | 70 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 8.099 | 17.492 | 34.586 | 1.200 | 21.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.36s exceeded cutoff=3.35s |
| 40 | 75 | 3 | aborted | failed:unexpected_error | - | - | 9.177 | 20.527 | 25.261 | 1.200 | 19.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 50 | 5 | 0.25 | aborted | failed:unexpected_error | - | - | 0.579 | 0.771 | 1.230 | 1.250 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.250m exceeded limit=1.200m |
| 50 | 10 | 0.50 | aborted | failed:unexpected_error | - | - | 1.649 | 3.081 | 5.119 | 1.224 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.224m exceeded limit=1.200m |
| 50 | 15 | 0.75 | aborted | failed:unexpected_error | - | - | 1.911 | 3.105 | 9.077 | 1.246 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.246m exceeded limit=1.200m |
| 50 | 20 | 1 | aborted | failed:unexpected_error | - | - | 2.454 | 5.492 | 14.217 | 1.723 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.723m exceeded limit=1.200m |
| 50 | 25 | 1.25 | success | feasible | 0.233 | 2.350 | 1.886 | 3.104 | 23.697 | 1.047 | 50.0 | none | - |
| 50 | 30 | 1.50 | success | feasible | 0.633 | 2.650 | 2.120 | 3.162 | 10.443 | 0.846 | 43.5 | none | - |
| 50 | 35 | 1.75 | aborted | failed:early_abort_slow_convergence | - | - | 4.140 | 11.262 | 20.783 | 1.199 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.35s |
| 50 | 40 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 2.764 | 4.007 | 4.888 | 1.199 | 56.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 45 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 3.272 | 5.407 | 9.752 | 1.196 | 30.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.35s |
| 50 | 50 | 2.50 | aborted | failed:early_abort_slow_convergence | - | - | 3.433 | 4.624 | 7.057 | 1.200 | 73.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.35s |
| 50 | 55 | 2.75 | aborted | failed:unexpected_error | - | - | 2.870 | 5.984 | 7.812 | 1.455 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.455m exceeded limit=1.200m |
| 50 | 60 | 3 | aborted | failed:unexpected_error | - | - | 4.316 | 5.682 | 8.739 | 1.200 | 17.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 50 | 65 | 3.25 | aborted | failed:unexpected_error | - | - | 8.164 | 18.366 | 39.734 | 1.200 | 19.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 50 | 70 | 3.50 | aborted | failed:unexpected_error | - | - | 5.485 | 7.691 | 8.905 | 1.200 | 18.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 50 | 75 | 3.75 | aborted | failed:early_abort_slow_convergence | - | - | 7.074 | 14.775 | 28.750 | 1.200 | 32.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 60 | 5 | 0.30 | aborted | failed:unexpected_error | - | - | 0.576 | 1.104 | 1.137 | 1.306 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.306m exceeded limit=1.200m |
| 60 | 10 | 0.60 | aborted | failed:unexpected_error | - | - | 1.083 | 2.296 | 2.585 | 1.206 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.206m exceeded limit=1.200m |
| 60 | 15 | 0.90 | aborted | failed:unexpected_error | - | - | 1.657 | 2.440 | 7.347 | 1.437 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.437m exceeded limit=1.200m |
| 60 | 20 | 1.20 | aborted | failed:unexpected_error | - | - | 2.172 | 3.686 | 3.948 | 1.288 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.288m exceeded limit=1.200m |
| 60 | 25 | 1.50 | aborted | failed:unexpected_error | - | - | 2.578 | 3.765 | 11.334 | 1.247 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.247m exceeded limit=1.200m |
| 60 | 30 | 1.80 | aborted | failed:unexpected_error | - | - | 2.303 | 3.157 | 4.513 | 1.200 | 39.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 60 | 35 | 2.10 | aborted | failed:unexpected_error | - | - | 2.539 | 3.167 | 3.320 | 1.200 | 23.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 60 | 40 | 2.40 | aborted | failed:unexpected_error | - | - | 4.014 | 6.793 | 10.552 | 1.202 | 21.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.202m exceeded limit=1.200m |
| 60 | 45 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 5.129 | 8.754 | 13.375 | 0.966 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.36s exceeded cutoff=3.35s |
| 60 | 50 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 5.169 | 7.616 | 8.989 | 1.107 | 38.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.36s exceeded cutoff=3.35s |
| 60 | 55 | 3.30 | aborted | failed:unexpected_error | - | - | 3.831 | 5.204 | 5.694 | 1.200 | 19.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 60 | 60 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 4.816 | 7.962 | 18.549 | 1.140 | 21.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 65 | 3.90 | aborted | failed:unexpected_error | - | - | 7.979 | 13.118 | 14.313 | 1.200 | 17.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 60 | 70 | 4.20 | aborted | failed:unexpected_error | - | - | 7.317 | 10.517 | 13.461 | 1.200 | 16.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 60 | 75 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 12.700 | 22.289 | 25.968 | 0.999 | 30.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.48s exceeded cutoff=3.46s |
| 70 | 5 | 0.35 | aborted | failed:unexpected_error | - | - | 1.047 | 2.416 | 3.475 | 1.271 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.271m exceeded limit=1.200m |
| 70 | 10 | 0.70 | aborted | failed:unexpected_error | - | - | 1.430 | 2.039 | 2.183 | 1.267 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.267m exceeded limit=1.200m |
| 70 | 15 | 1.05 | aborted | failed:unexpected_error | - | - | 2.248 | 4.989 | 8.285 | 1.227 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.227m exceeded limit=1.200m |
| 70 | 20 | 1.40 | aborted | failed:unexpected_error | - | - | 2.265 | 3.632 | 4.849 | 1.202 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.202m exceeded limit=1.200m |
| 70 | 25 | 1.75 | aborted | failed:unexpected_error | - | - | 3.239 | 6.587 | 10.283 | 1.285 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.285m exceeded limit=1.200m |
| 70 | 30 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 3.386 | 4.905 | 5.732 | 1.200 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 70 | 35 | 2.45 | aborted | failed:unexpected_error | - | - | 4.115 | 8.128 | 8.841 | 1.200 | 20.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 70 | 40 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 7.566 | 10.618 | 15.872 | 0.833 | 64.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 70 | 45 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 7.307 | 12.939 | 33.308 | 1.189 | 78.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.36s exceeded cutoff=3.35s |
| 70 | 50 | 3.50 | aborted | failed:unexpected_error | - | - | 5.088 | 8.216 | 12.309 | 1.200 | 13.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 70 | 55 | 3.85 | aborted | failed:unexpected_error | - | - | 5.474 | 7.826 | 9.057 | 1.200 | 21.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 70 | 60 | 4.20 | aborted | failed:unexpected_error | - | - | 10.045 | 13.418 | 48.467 | 1.200 | 17.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 70 | 65 | 4.55 | aborted | failed:early_abort_slow_convergence | - | - | 9.041 | 15.845 | 18.708 | 1.200 | 26.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 70 | 4.90 | aborted | failed:unexpected_error | - | - | 6.875 | 10.692 | 11.728 | 1.200 | 20.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 70 | 75 | 5.25 | aborted | failed:unexpected_error | - | - | 10.526 | 25.321 | 46.292 | 1.200 | 17.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 80 | 5 | 0.40 | aborted | failed:unexpected_error | - | - | 0.672 | 0.939 | 0.972 | 1.201 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.201m exceeded limit=1.200m |
| 80 | 10 | 0.80 | aborted | failed:unexpected_error | - | - | 1.609 | 2.380 | 3.026 | 1.469 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.469m exceeded limit=1.200m |
| 80 | 15 | 1.20 | aborted | failed:unexpected_error | - | - | 2.720 | 7.596 | 12.297 | 1.349 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.349m exceeded limit=1.200m |
| 80 | 20 | 1.60 | aborted | failed:early_abort_slow_convergence | - | - | 3.153 | 7.087 | 11.965 | 0.795 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 25 | 2 | aborted | failed:unexpected_error | - | - | 3.177 | 6.996 | 8.715 | 1.279 | 58.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.279m exceeded limit=1.200m |
| 80 | 30 | 2.40 | aborted | failed:unexpected_error | - | - | 2.585 | 3.488 | 4.572 | 1.202 | 20.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.202m exceeded limit=1.200m |
| 80 | 35 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 5.535 | 12.854 | 15.179 | 1.045 | 55.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.52s exceeded cutoff=3.46s |
| 80 | 40 | 3.20 | aborted | failed:early_abort_slow_convergence | - | - | 5.375 | 8.511 | 10.047 | 1.125 | 40.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 45 | 3.60 | aborted | failed:unexpected_error | - | - | 3.840 | 4.536 | 4.628 | 1.200 | 18.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 80 | 50 | 4 | aborted | failed:unexpected_error | - | - | 7.003 | 11.617 | 12.130 | 1.200 | 15.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 80 | 55 | 4.40 | aborted | failed:unexpected_error | - | - | 10.671 | 19.706 | 25.754 | 1.200 | 16.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 80 | 60 | 4.80 | aborted | failed:unexpected_error | - | - | 12.852 | 25.735 | 40.098 | 1.200 | 20.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 80 | 65 | 5.20 | aborted | failed:unexpected_error | - | - | 6.949 | 11.230 | 15.403 | 1.200 | 19.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 80 | 70 | 5.60 | aborted | failed:unexpected_error | - | - | 6.879 | 11.962 | 15.110 | 1.200 | 19.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 80 | 75 | 6 | aborted | failed:unexpected_error | - | - | 7.513 | 10.145 | 10.827 | 1.200 | 14.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 5 | 0.45 | aborted | failed:unexpected_error | - | - | 0.859 | 1.347 | 1.727 | 1.499 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.499m exceeded limit=1.200m |
| 90 | 10 | 0.90 | aborted | failed:unexpected_error | - | - | 1.822 | 2.886 | 3.946 | 1.280 | 74.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.280m exceeded limit=1.200m |
| 90 | 15 | 1.35 | aborted | failed:unexpected_error | - | - | 1.936 | 3.256 | 3.496 | 1.233 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.233m exceeded limit=1.200m |
| 90 | 20 | 1.80 | aborted | failed:unexpected_error | - | - | 2.460 | 3.632 | 4.150 | 1.342 | 78.1 | unexpected_error | early_abort_cart_limit: cart_pos=1.342m exceeded limit=1.200m |
| 90 | 25 | 2.25 | aborted | failed:unexpected_error | - | - | 4.516 | 11.033 | 13.404 | 1.200 | 11.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 30 | 2.70 | aborted | failed:unexpected_error | - | - | 5.304 | 9.031 | 15.454 | 1.244 | 41.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.244m exceeded limit=1.200m |
| 90 | 35 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 5.892 | 10.871 | 10.990 | 1.170 | 67.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.92s |
| 90 | 40 | 3.60 | aborted | failed:unexpected_error | - | - | 6.303 | 13.771 | 15.672 | 1.200 | 14.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 90 | 45 | 4.05 | aborted | failed:unexpected_error | - | - | 4.905 | 6.128 | 6.133 | 1.200 | 20.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 90 | 50 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 9.285 | 24.754 | 43.894 | 1.200 | 23.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 55 | 4.95 | aborted | failed:early_abort_slow_convergence | - | - | 8.882 | 13.830 | 15.289 | 1.200 | 30.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.35s |
| 90 | 60 | 5.40 | aborted | failed:unexpected_error | - | - | 3.468 | 5.331 | 5.803 | 1.200 | 21.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 65 | 5.85 | aborted | failed:unexpected_error | - | - | 8.326 | 10.667 | 10.686 | 1.200 | 11.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 70 | 6.30 | aborted | failed:unexpected_error | - | - | 8.273 | 10.256 | 11.001 | 1.200 | 21.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 75 | 6.75 | aborted | failed:unexpected_error | - | - | 8.454 | 9.925 | 10.271 | 1.200 | 17.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 5 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.726 | 1.158 | 1.673 | 0.904 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 10 | 1 | aborted | failed:unexpected_error | - | - | 1.353 | 2.076 | 2.272 | 1.373 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.373m exceeded limit=1.200m |
| 100 | 15 | 1.50 | aborted | failed:unexpected_error | - | - | 5.072 | 17.914 | 29.977 | 1.475 | 65.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.475m exceeded limit=1.200m |
| 100 | 20 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 2.462 | 4.065 | 4.975 | 1.195 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.35s |
| 100 | 25 | 2.50 | aborted | failed:unexpected_error | - | - | 2.153 | 2.763 | 2.800 | 1.231 | 15.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.231m exceeded limit=1.200m |
| 100 | 30 | 3 | aborted | failed:unexpected_error | - | - | 5.284 | 8.572 | 10.701 | 1.237 | 21.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.237m exceeded limit=1.200m |
| 100 | 35 | 3.50 | aborted | failed:unexpected_error | - | - | 3.935 | 4.987 | 4.995 | 1.200 | 13.1 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 100 | 40 | 4 | aborted | failed:unexpected_error | - | - | 5.201 | 8.165 | 8.503 | 1.200 | 22.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 100 | 45 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 5.687 | 8.859 | 9.415 | 0.726 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 50 | 5 | aborted | failed:unexpected_error | - | - | 9.252 | 21.745 | 29.934 | 1.200 | 16.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 55 | 5.50 | aborted | failed:unexpected_error | - | - | 9.642 | 21.346 | 32.003 | 1.200 | 20.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 60 | 6 | aborted | failed:unexpected_error | - | - | 2.850 | 4.902 | 4.970 | 1.200 | 10.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 65 | 6.50 | aborted | failed:unexpected_error | - | - | 17.286 | 46.630 | 71.909 | 1.200 | 22.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 70 | 7 | aborted | failed:unexpected_error | - | - | 9.984 | 15.039 | 16.223 | 1.200 | 19.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 75 | 7.50 | aborted | failed:unexpected_error | - | - | 16.278 | 42.051 | 44.569 | 1.200 | 15.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
