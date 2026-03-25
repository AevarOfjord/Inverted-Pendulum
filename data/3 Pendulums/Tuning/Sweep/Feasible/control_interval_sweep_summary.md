# Control-Interval Sweep Summary for 3 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 11 / 11 / 10
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 40 ms / H=25
- Feasibility context: feasible
- Control interval: 40 ms, Horizon: 25 (1 s)
- Score: 0
- Convergence time: 1.800 s
- Avg / P95 / Max solve: 0.640 / 0.901 / 1.144 ms
- Cart max displacement: 1.169 m
- Max force: 60.6 N

## Why This Won

- Ranked from 10 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 40 ms / H=25 with max solve time 1.144 ms.
- Smallest cart displacement among converged rows: 20 ms / H=75 with cart max 0.555 m.
- Feasible coverage is 0.067 of the explored grid; relaxed-feasible coverage is 0.067.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 40 ms / H=25 | feasible | 0 | 1.800 | 0.640 | 0.901 | 1.144 | 1.169 | 60.6 |
| 2 | 30 ms / H=30 | feasible | 0.178 | 1.920 | 0.810 | 1.051 | 1.384 | 1.034 | 80 |
| 3 | 50 ms / H=25 | feasible | 0.267 | 2.350 | 1.034 | 1.182 | 1.297 | 1.047 | 50.0 |
| 4 | 20 ms / H=55 | feasible | 0.422 | 2.320 | 1.493 | 1.824 | 18.201 | 1.156 | 41.5 |
| 5 | 30 ms / H=40 | feasible | 0.522 | 2.400 | 1.100 | 1.313 | 1.951 | 1.137 | 37.0 |
| 6 | 20 ms / H=45 | feasible | 0.544 | 2.380 | 1.120 | 1.480 | 5.309 | 1.100 | 80.0 |
| 7 | 30 ms / H=60 | feasible | 0.633 | 2.460 | 1.581 | 1.878 | 2.928 | 1.034 | 54.4 |
| 8 | 50 ms / H=30 | feasible | 0.689 | 2.650 | 1.287 | 1.558 | 2.442 | 0.846 | 43.5 |

## Failure / Exclusion Breakdown

- `failed_run`: 139
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 1
- `feasible`: 10

## Best By Specialty

- Fastest convergence: 40 ms / H=25 (1.800 s)
- Lowest P95 solve time: 40 ms / H=25 (0.901 ms)
- Smallest cart displacement: 20 ms / H=75 (0.555 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=55 | feasible | 0.422 | 2.320 | 1.824 | 1.156 |
| 30 | 30 ms / H=30 | feasible | 0.178 | 1.920 | 1.051 | 1.034 |
| 40 | 40 ms / H=25 | feasible | 0 | 1.800 | 0.901 | 1.169 |
| 50 | 50 ms / H=25 | feasible | 0.267 | 2.350 | 1.182 | 1.047 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 25 | 40 ms / H=25 | feasible | 0 | 1.800 | 0.901 | 1.169 |
| 30 | 30 ms / H=30 | feasible | 0.178 | 1.920 | 1.051 | 1.034 |
| 40 | 30 ms / H=40 | feasible | 0.522 | 2.400 | 1.313 | 1.137 |
| 45 | 20 ms / H=45 | feasible | 0.544 | 2.380 | 1.480 | 1.100 |
| 55 | 20 ms / H=55 | feasible | 0.422 | 2.320 | 1.824 | 1.156 |
| 60 | 30 ms / H=60 | feasible | 0.633 | 2.460 | 1.878 | 1.034 |
| 65 | 20 ms / H=65 | feasible | 0.844 | 2.640 | 2.081 | 0.967 |
| 75 | 20 ms / H=75 | deadline_missed | - | 2.560 | 8.981 | 0.555 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 0.534 | 0.700 | 13.519 | 1.200 | 72.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 0.549 | 0.914 | 3.140 | 1.189 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 15 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 1.397 | 3.559 | 23.529 | 1.201 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.201m exceeded limit=1.200m |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 4.058 | 11.839 | 144.463 | 1.288 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.288m exceeded limit=1.200m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 1.236 | 1.838 | 6.425 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 2.265 | 5.192 | 11.382 | 1.212 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.212m exceeded limit=1.200m |
| 10 | 35 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 2.974 | 6.445 | 19.425 | 1.203 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.203m exceeded limit=1.200m |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 2.800 | 5.850 | 13.954 | 1.266 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.266m exceeded limit=1.200m |
| 10 | 45 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 5.282 | 15.467 | 59.991 | 1.219 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.219m exceeded limit=1.200m |
| 10 | 50 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 4.061 | 8.402 | 12.287 | 1.220 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.220m exceeded limit=1.200m |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 5.106 | 12.409 | 33.054 | 1.312 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.312m exceeded limit=1.200m |
| 10 | 60 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 8.283 | 24.837 | 47.255 | 1.221 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.221m exceeded limit=1.200m |
| 10 | 65 | 0.65 | aborted | failed:track_limit_exceeded | - | - | 10.247 | 18.609 | 63.954 | 1.262 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.262m exceeded limit=1.200m |
| 10 | 70 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 7.759 | 24.215 | 37.350 | 1.251 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.251m exceeded limit=1.200m |
| 10 | 75 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 5.255 | 9.166 | 27.040 | 1.307 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.307m exceeded limit=1.200m |
| 20 | 5 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 0.651 | 2.266 | 7.185 | 1.200 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 0.865 | 1.550 | 2.129 | 1.253 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.253m exceeded limit=1.200m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.290 | 2.433 | 5.289 | 1.367 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.367m exceeded limit=1.200m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 2.155 | 5.164 | 21.644 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 2.751 | 7.680 | 24.446 | 1.300 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.300m exceeded limit=1.200m |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 2.913 | 4.889 | 11.384 | 1.248 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.248m exceeded limit=1.200m |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 3.772 | 11.828 | 24.290 | 1.213 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.213m exceeded limit=1.200m |
| 20 | 40 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 2.660 | 5.504 | 8.712 | 1.419 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.419m exceeded limit=1.200m |
| 20 | 45 | 0.90 | success | feasible | 0.544 | 2.380 | 1.120 | 1.480 | 5.309 | 1.100 | 80.0 | none | - |
| 20 | 50 | 1 | aborted | failed:track_limit_exceeded | - | - | 4.363 | 8.674 | 14.132 | 1.208 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.208m exceeded limit=1.200m |
| 20 | 55 | 1.10 | success | feasible | 0.422 | 2.320 | 1.493 | 1.824 | 18.201 | 1.156 | 41.5 | none | - |
| 20 | 60 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 6.463 | 17.127 | 23.073 | 1.235 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.235m exceeded limit=1.200m |
| 20 | 65 | 1.30 | success | feasible | 0.844 | 2.640 | 1.707 | 2.081 | 14.643 | 0.967 | 50.9 | none | - |
| 20 | 70 | 1.40 | aborted | failed:slow_convergence | - | - | 4.109 | 9.612 | 15.283 | 1.199 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 20 | 75 | 1.50 | success | deadline_missed | - | 2.560 | 4.196 | 8.981 | 42.321 | 0.555 | 62.7 | none | - |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 0.543 | 0.540 | 5.447 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.678 | 0.971 | 2.079 | 1.200 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 1.468 | 3.061 | 4.704 | 1.324 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.324m exceeded limit=1.200m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 1.400 | 2.576 | 4.632 | 1.252 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.252m exceeded limit=1.200m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 2.294 | 4.491 | 4.942 | 1.245 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.245m exceeded limit=1.200m |
| 30 | 30 | 0.90 | success | feasible | 0.178 | 1.920 | 0.810 | 1.051 | 1.384 | 1.034 | 80 | none | - |
| 30 | 35 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 2.653 | 5.168 | 16.428 | 1.226 | 61.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.226m exceeded limit=1.200m |
| 30 | 40 | 1.20 | success | feasible | 0.522 | 2.400 | 1.100 | 1.313 | 1.951 | 1.137 | 37.0 | none | - |
| 30 | 45 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 5.669 | 18.822 | 39.173 | 1.374 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.374m exceeded limit=1.200m |
| 30 | 50 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 2.137 | 3.712 | 5.600 | 1.236 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.236m exceeded limit=1.200m |
| 30 | 55 | 1.65 | aborted | failed:slow_convergence | - | - | 3.425 | 7.010 | 32.523 | 1.200 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 60 | 1.80 | success | feasible | 0.633 | 2.460 | 1.581 | 1.878 | 2.928 | 1.034 | 54.4 | none | - |
| 30 | 65 | 1.95 | success | feasible | 0.900 | 2.670 | 1.839 | 2.202 | 12.904 | 1.011 | 54.4 | none | - |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 7.564 | 17.447 | 58.251 | 1.146 | 51.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 75 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 10.117 | 21.603 | 34.445 | 1.228 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.228m exceeded limit=1.200m |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 0.826 | 1.426 | 13.037 | 1.167 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.68s exceeded cutoff=3.65s |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 1.637 | 4.890 | 7.673 | 1.293 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.293m exceeded limit=1.200m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 1.665 | 3.502 | 5.574 | 1.518 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.518m exceeded limit=1.200m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 2.614 | 5.012 | 6.114 | 1.234 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.234m exceeded limit=1.200m |
| 40 | 25 | 1 | success | feasible | 0 | 1.800 | 0.640 | 0.901 | 1.144 | 1.169 | 60.6 | none | - |
| 40 | 30 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 3.577 | 8.152 | 15.040 | 1.200 | 28.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 40 | 35 | 1.40 | aborted | failed:slow_convergence | - | - | 3.408 | 5.739 | 15.603 | 1.157 | 46.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 40 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 3.936 | 7.767 | 10.956 | 1.200 | 49.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 40 | 45 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 3.917 | 6.719 | 11.346 | 1.200 | 48.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 4.336 | 7.450 | 15.791 | 1.176 | 48.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.92s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 5.558 | 11.058 | 18.103 | 1.137 | 17.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.92s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 6.435 | 14.652 | 25.877 | 1.175 | 45.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.68s exceeded cutoff=3.65s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 5.569 | 8.480 | 17.864 | 0.930 | 20.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.92s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 7.843 | 14.759 | 16.446 | 1.200 | 21.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 75 | 3 | aborted | failed:track_limit_exceeded | - | - | 6.481 | 10.322 | 11.475 | 1.200 | 19.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 0.889 | 1.675 | 6.913 | 1.250 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.250m exceeded limit=1.200m |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 2.197 | 6.140 | 10.876 | 1.224 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.224m exceeded limit=1.200m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 1.455 | 2.105 | 2.307 | 1.246 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.246m exceeded limit=1.200m |
| 50 | 20 | 1 | aborted | failed:track_limit_exceeded | - | - | 2.681 | 7.177 | 13.347 | 1.723 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.723m exceeded limit=1.200m |
| 50 | 25 | 1.25 | success | feasible | 0.267 | 2.350 | 1.034 | 1.182 | 1.297 | 1.047 | 50.0 | none | - |
| 50 | 30 | 1.50 | success | feasible | 0.689 | 2.650 | 1.287 | 1.558 | 2.442 | 0.846 | 43.5 | none | - |
| 50 | 35 | 1.75 | aborted | failed:slow_convergence | - | - | 5.905 | 14.102 | 64.029 | 1.199 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.65s exceeded cutoff=3.65s |
| 50 | 40 | 2 | aborted | failed:slow_convergence | - | - | 4.307 | 7.781 | 8.768 | 1.199 | 56.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.65s exceeded cutoff=3.65s |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 2.778 | 3.972 | 5.044 | 1.196 | 30.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.95s exceeded cutoff=2.92s |
| 50 | 50 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 5.702 | 15.185 | 30.090 | 1.374 | 73.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.374m exceeded limit=1.200m |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 6.956 | 14.431 | 30.892 | 1.117 | 45.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.65s exceeded cutoff=3.65s |
| 50 | 60 | 3 | aborted | failed:track_limit_exceeded | - | - | 4.559 | 7.550 | 9.759 | 1.200 | 17.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 50 | 65 | 3.25 | aborted | failed:track_limit_exceeded | - | - | 14.606 | 35.018 | 47.065 | 1.200 | 19.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 50 | 70 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 6.055 | 10.278 | 10.643 | 1.200 | 18.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 7.199 | 14.166 | 21.805 | 1.200 | 36.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.65s exceeded cutoff=3.65s |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.655 | 1.002 | 1.197 | 1.306 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.306m exceeded limit=1.200m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 1.356 | 2.992 | 4.886 | 1.206 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.206m exceeded limit=1.200m |
| 60 | 15 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 1.569 | 2.234 | 3.109 | 1.437 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.437m exceeded limit=1.200m |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 1.376 | 2.124 | 2.205 | 1.288 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.288m exceeded limit=1.200m |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 2.274 | 4.803 | 5.212 | 1.247 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.247m exceeded limit=1.200m |
| 60 | 30 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 2.848 | 5.145 | 9.398 | 1.200 | 39.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 60 | 35 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 4.155 | 6.991 | 7.189 | 1.200 | 23.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 60 | 40 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 4.344 | 7.651 | 8.239 | 1.202 | 21.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.202m exceeded limit=1.200m |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 4.718 | 7.444 | 8.083 | 0.966 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 60 | 50 | 3 | aborted | failed:track_limit_exceeded | - | - | 7.670 | 14.885 | 103.187 | 1.208 | 44.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.208m exceeded limit=1.200m |
| 60 | 55 | 3.30 | aborted | failed:track_limit_exceeded | - | - | 6.713 | 16.915 | 39.135 | 1.200 | 19.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 6.241 | 15.051 | 29.069 | 1.140 | 42.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.66s exceeded cutoff=3.65s |
| 60 | 65 | 3.90 | aborted | failed:track_limit_exceeded | - | - | 7.477 | 13.451 | 16.527 | 1.200 | 17.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 60 | 70 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 7.631 | 12.077 | 15.043 | 1.200 | 16.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 11.037 | 21.419 | 31.496 | 0.999 | 30.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 1.101 | 1.610 | 7.276 | 1.271 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.271m exceeded limit=1.200m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 2.498 | 9.178 | 12.391 | 1.267 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.267m exceeded limit=1.200m |
| 70 | 15 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 2.148 | 4.146 | 6.505 | 1.227 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.227m exceeded limit=1.200m |
| 70 | 20 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 2.041 | 3.893 | 4.190 | 1.202 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.202m exceeded limit=1.200m |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 3.568 | 6.312 | 8.578 | 1.285 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.285m exceeded limit=1.200m |
| 70 | 30 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 4.310 | 7.054 | 10.853 | 1.774 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.774m exceeded limit=1.200m |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 3.724 | 7.513 | 11.257 | 1.200 | 20.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 7.866 | 12.606 | 16.971 | 0.833 | 64.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 9.489 | 20.143 | 105.427 | 1.189 | 78.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.71s exceeded cutoff=3.65s |
| 70 | 50 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 6.257 | 12.033 | 12.334 | 1.200 | 13.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 70 | 55 | 3.85 | aborted | failed:track_limit_exceeded | - | - | 4.640 | 10.384 | 11.844 | 1.200 | 21.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 12.647 | 42.560 | 54.209 | 1.200 | 17.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 12.062 | 20.041 | 29.983 | 1.200 | 26.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 70 | 4.90 | aborted | failed:track_limit_exceeded | - | - | 7.695 | 14.546 | 15.352 | 1.200 | 20.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 70 | 75 | 5.25 | aborted | failed:track_limit_exceeded | - | - | 10.893 | 26.968 | 29.517 | 1.200 | 17.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 0.873 | 1.469 | 3.572 | 1.201 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.201m exceeded limit=1.200m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 2.137 | 4.343 | 10.591 | 1.469 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.469m exceeded limit=1.200m |
| 80 | 15 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 3.146 | 7.597 | 13.028 | 1.349 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.349m exceeded limit=1.200m |
| 80 | 20 | 1.60 | aborted | failed:slow_convergence | - | - | 3.985 | 10.187 | 22.703 | 0.795 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 25 | 2 | aborted | failed:track_limit_exceeded | - | - | 2.503 | 4.051 | 5.380 | 1.279 | 58.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.279m exceeded limit=1.200m |
| 80 | 30 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 2.945 | 4.523 | 4.549 | 1.202 | 20.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.202m exceeded limit=1.200m |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 7.062 | 18.046 | 38.744 | 1.045 | 39.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 6.242 | 10.329 | 21.601 | 1.125 | 40.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 45 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 4.278 | 5.530 | 5.670 | 1.200 | 18.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 80 | 50 | 4 | aborted | failed:track_limit_exceeded | - | - | 4.924 | 6.492 | 7.032 | 1.200 | 15.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 80 | 55 | 4.40 | aborted | failed:track_limit_exceeded | - | - | 11.639 | 22.908 | 25.395 | 1.200 | 16.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 80 | 60 | 4.80 | aborted | failed:track_limit_exceeded | - | - | 12.443 | 22.403 | 23.515 | 1.200 | 20.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 80 | 65 | 5.20 | aborted | failed:track_limit_exceeded | - | - | 8.181 | 12.776 | 14.162 | 1.200 | 19.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 80 | 70 | 5.60 | aborted | failed:track_limit_exceeded | - | - | 9.667 | 16.771 | 18.040 | 1.200 | 19.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 80 | 75 | 6 | aborted | failed:track_limit_exceeded | - | - | 7.714 | 9.412 | 9.662 | 1.200 | 14.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 1.398 | 4.147 | 7.497 | 1.499 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.499m exceeded limit=1.200m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 1.570 | 2.319 | 2.482 | 1.280 | 74.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.280m exceeded limit=1.200m |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 2.349 | 5.444 | 8.160 | 1.233 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.233m exceeded limit=1.200m |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 2.594 | 3.813 | 3.973 | 1.342 | 78.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.342m exceeded limit=1.200m |
| 90 | 25 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 3.774 | 6.794 | 7.854 | 1.200 | 11.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 30 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 5.091 | 7.422 | 14.408 | 1.244 | 41.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.244m exceeded limit=1.200m |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 5.595 | 8.493 | 16.788 | 1.170 | 67.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.69s exceeded cutoff=3.65s |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 4.777 | 7.132 | 7.362 | 1.200 | 14.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 5.546 | 8.929 | 10.361 | 1.200 | 20.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 90 | 50 | 4.50 | aborted | failed:slow_convergence | - | - | 6.911 | 15.160 | 19.849 | 1.200 | 23.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 13.815 | 30.150 | 44.627 | 1.200 | 30.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 60 | 5.40 | aborted | failed:track_limit_exceeded | - | - | 6.961 | 10.933 | 12.041 | 1.200 | 21.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 11.439 | 21.218 | 23.079 | 1.200 | 11.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 70 | 6.30 | aborted | failed:track_limit_exceeded | - | - | 19.612 | 60.959 | 96.506 | 1.200 | 22.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 90 | 75 | 6.75 | aborted | failed:track_limit_exceeded | - | - | 7.834 | 18.522 | 21.561 | 1.200 | 17.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 5 | 0.50 | aborted | failed:slow_convergence | - | - | 0.829 | 1.288 | 3.054 | 0.904 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 1.788 | 4.924 | 5.784 | 1.373 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.373m exceeded limit=1.200m |
| 100 | 15 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 2.440 | 4.238 | 4.243 | 1.475 | 65.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.475m exceeded limit=1.200m |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 2.362 | 3.972 | 4.724 | 1.162 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.00s exceeded cutoff=2.92s |
| 100 | 25 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 3.979 | 6.446 | 6.488 | 1.231 | 15.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.231m exceeded limit=1.200m |
| 100 | 30 | 3 | aborted | failed:track_limit_exceeded | - | - | 5.639 | 9.903 | 9.965 | 1.237 | 21.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.237m exceeded limit=1.200m |
| 100 | 35 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 4.279 | 6.261 | 6.910 | 1.200 | 13.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 5.509 | 8.077 | 9.606 | 1.200 | 22.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.200m exceeded limit=1.200m |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 5.024 | 7.891 | 10.611 | 0.726 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 50 | 5 | aborted | failed:track_limit_exceeded | - | - | 7.914 | 16.452 | 16.674 | 1.200 | 16.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 14.892 | 46.396 | 69.742 | 1.200 | 20.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 60 | 6 | aborted | failed:track_limit_exceeded | - | - | 8.064 | 11.507 | 11.564 | 1.200 | 10.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 11.582 | 21.860 | 25.036 | 1.200 | 22.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 70 | 7 | aborted | failed:track_limit_exceeded | - | - | 10.097 | 13.466 | 14.045 | 1.200 | 19.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
| 100 | 75 | 7.50 | aborted | failed:track_limit_exceeded | - | - | 12.661 | 25.626 | 35.474 | 1.200 | 15.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.200m exceeded limit=1.200m |
