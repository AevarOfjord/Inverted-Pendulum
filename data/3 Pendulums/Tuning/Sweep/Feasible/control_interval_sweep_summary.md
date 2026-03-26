# Control-Interval Sweep Summary for 3 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 12 / 11 / 6
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 30 ms / H=30
- Feasibility context: feasible
- Control interval: 30 ms, Horizon: 30 (0.90 s)
- Score: 0
- Convergence time: 1.920 s
- Avg / P95 / Max solve: 2.222 / 3.580 / 12.901 ms
- Cart max displacement: 1.034 m
- Max force: 80 N

## Why This Won

- Ranked from 6 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 30 ms / H=60 with max solve time 8.106 ms.
- Smallest cart displacement among converged rows: 30 ms / H=55 with cart max 0.705 m.
- Feasible coverage is 0.040 of the explored grid; relaxed-feasible coverage is 0.040.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 30 ms / H=30 | feasible | 0 | 1.920 | 2.222 | 3.580 | 12.901 | 1.034 | 80 |
| 2 | 30 ms / H=55 | feasible | 0.270 | 2.490 | 2.603 | 4.540 | 13.305 | 0.705 | 51.1 |
| 3 | 30 ms / H=60 | feasible | 0.390 | 2.490 | 3.810 | 5.541 | 8.106 | 1.054 | 54.4 |
| 4 | 30 ms / H=50 | feasible | 0.540 | 2.580 | 3.318 | 5.139 | 8.917 | 0.922 | 46.6 |
| 5 | 20 ms / H=65 | feasible | 0.860 | 2.600 | 4.180 | 6.616 | 10.176 | 1.058 | 37.5 |
| 6 | 30 ms / H=70 | feasible | 0.940 | 2.910 | 4.662 | 7.150 | 17.272 | 1.258 | 50.0 |

## Failure / Exclusion Breakdown

- `failed_run`: 138
- `nonfinite_convergence`: 1
- `incomplete_hold`: 1
- `track_limit_exceeded`: 0
- `deadline_missed`: 4
- `feasible`: 6

## Best By Specialty

- Fastest convergence: 30 ms / H=30 (1.920 s)
- Lowest P95 solve time: 30 ms / H=30 (3.580 ms)
- Smallest cart displacement: 30 ms / H=55 (0.705 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=65 | feasible | 0.860 | 2.600 | 6.616 | 1.058 |
| 30 | 30 ms / H=30 | feasible | 0 | 1.920 | 3.580 | 1.034 |
| 40 | 40 ms / H=25 | failed:track_limit_exceeded | - | 1.800 | 20.031 | 1.601 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 25 | 40 ms / H=25 | failed:track_limit_exceeded | - | 1.800 | 20.031 | 1.601 |
| 30 | 30 ms / H=30 | feasible | 0 | 1.920 | 3.580 | 1.034 |
| 40 | 30 ms / H=40 | nonfinite_convergence | - | - | 64.537 | 1.470 |
| 45 | 20 ms / H=45 | deadline_missed | - | 2.380 | 47.680 | 1.100 |
| 50 | 30 ms / H=50 | feasible | 0.540 | 2.580 | 5.139 | 0.922 |
| 55 | 30 ms / H=55 | feasible | 0.270 | 2.490 | 4.540 | 0.705 |
| 60 | 30 ms / H=60 | feasible | 0.390 | 2.490 | 5.541 | 1.054 |
| 65 | 20 ms / H=65 | feasible | 0.860 | 2.600 | 6.616 | 1.058 |
| 70 | 30 ms / H=70 | feasible | 0.940 | 2.910 | 7.150 | 1.258 |
| 75 | 20 ms / H=75 | deadline_missed | - | 2.580 | 8.143 | 0.881 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 0.824 | 2.302 | 10.204 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 10 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 1.397 | 3.964 | 26.616 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 15 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 3.527 | 11.904 | 83.700 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 3.440 | 9.615 | 30.159 | 1.585 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.585m exceeded limit=1.500m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 3.904 | 11.562 | 24.157 | 1.512 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.512m exceeded limit=1.500m |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 4.926 | 15.139 | 22.160 | 1.501 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.501m exceeded limit=1.500m |
| 10 | 35 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 7.069 | 25.599 | 51.151 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 12.338 | 34.090 | 54.865 | 1.503 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.503m exceeded limit=1.500m |
| 10 | 45 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 9.331 | 30.370 | 44.005 | 1.506 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.506m exceeded limit=1.500m |
| 10 | 50 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 11.467 | 27.259 | 122.809 | 1.600 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.500m |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 11.101 | 34.368 | 49.142 | 1.562 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.562m exceeded limit=1.500m |
| 10 | 60 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 11.998 | 33.183 | 61.516 | 1.524 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.524m exceeded limit=1.500m |
| 10 | 65 | 0.65 | aborted | failed:track_limit_exceeded | - | - | 18.495 | 53.267 | 55.416 | 1.590 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.590m exceeded limit=1.500m |
| 10 | 70 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 12.708 | 31.358 | 52.049 | 1.547 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.547m exceeded limit=1.500m |
| 10 | 75 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 26.878 | 74.575 | 98.009 | 1.547 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.547m exceeded limit=1.500m |
| 20 | 5 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 1.337 | 5.886 | 22.209 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 2.131 | 12.912 | 17.196 | 1.501 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.501m exceeded limit=1.500m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 5.863 | 24.239 | 70.459 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 7.060 | 19.305 | 98.114 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 3.865 | 8.804 | 14.082 | 1.568 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.568m exceeded limit=1.500m |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 4.709 | 8.953 | 17.738 | 1.517 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.517m exceeded limit=1.500m |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 9.165 | 28.005 | 84.447 | 1.727 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.727m exceeded limit=1.500m |
| 20 | 40 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 10.267 | 29.064 | 63.917 | 1.504 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.504m exceeded limit=1.500m |
| 20 | 45 | 0.90 | success | deadline_missed | - | 2.380 | 10.338 | 47.680 | 178.195 | 1.100 | 80 | none | - |
| 20 | 50 | 1 | aborted | failed:track_limit_exceeded | - | - | 9.513 | 31.990 | 38.472 | 1.558 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.558m exceeded limit=1.500m |
| 20 | 55 | 1.10 | aborted | failed:track_limit_exceeded | - | - | 10.545 | 31.676 | 47.251 | 1.559 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.559m exceeded limit=1.500m |
| 20 | 60 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 6.604 | 12.583 | 13.725 | 1.523 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.523m exceeded limit=1.500m |
| 20 | 65 | 1.30 | success | feasible | 0.860 | 2.600 | 4.180 | 6.616 | 10.176 | 1.058 | 37.5 | none | - |
| 20 | 70 | 1.40 | success | deadline_missed | - | 2.420 | 4.582 | 7.379 | 22.255 | 0.991 | 52.1 | none | - |
| 20 | 75 | 1.50 | success | deadline_missed | - | 2.580 | 5.073 | 8.143 | 64.428 | 0.881 | 52.6 | none | - |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 1.683 | 2.165 | 54.417 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 2.344 | 9.876 | 18.086 | 1.502 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.502m exceeded limit=1.500m |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 4.745 | 9.453 | 68.020 | 1.597 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.597m exceeded limit=1.500m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 3.617 | 9.003 | 17.452 | 1.606 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.606m exceeded limit=1.500m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 6.982 | 21.154 | 32.753 | 1.677 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.677m exceeded limit=1.500m |
| 30 | 30 | 0.90 | success | feasible | 0 | 1.920 | 2.222 | 3.580 | 12.901 | 1.034 | 80 | none | - |
| 30 | 35 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 6.664 | 14.589 | 50.449 | 1.579 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.579m exceeded limit=1.500m |
| 30 | 40 | 1.20 | success | nonfinite_convergence | - | - | 17.900 | 64.537 | 131.970 | 1.470 | 50.4 | none | - |
| 30 | 45 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 12.380 | 36.924 | 53.494 | 1.593 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.593m exceeded limit=1.500m |
| 30 | 50 | 1.50 | success | feasible | 0.540 | 2.580 | 3.318 | 5.139 | 8.917 | 0.922 | 46.6 | none | - |
| 30 | 55 | 1.65 | success | feasible | 0.270 | 2.490 | 2.603 | 4.540 | 13.305 | 0.705 | 51.1 | none | - |
| 30 | 60 | 1.80 | success | feasible | 0.390 | 2.490 | 3.810 | 5.541 | 8.106 | 1.054 | 54.4 | none | - |
| 30 | 65 | 1.95 | aborted | failed:slow_convergence | - | - | 16.305 | 38.834 | 86.431 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.39s exceeded cutoff=3.38s |
| 30 | 70 | 2.10 | success | feasible | 0.940 | 2.910 | 4.662 | 7.150 | 17.272 | 1.258 | 50.0 | none | - |
| 30 | 75 | 2.25 | success | deadline_missed | - | 3.090 | 5.158 | 7.501 | 85.930 | 1.305 | 46.8 | none | - |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 1.567 | 5.560 | 15.314 | 1.463 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.92s |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 4.244 | 14.103 | 22.181 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 4.361 | 12.469 | 53.212 | 1.665 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.665m exceeded limit=1.500m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 5.500 | 16.633 | 39.142 | 1.700 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.700m exceeded limit=1.500m |
| 40 | 25 | 1 | aborted | failed:track_limit_exceeded | - | 1.800 | 7.210 | 20.031 | 66.935 | 1.601 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.601m exceeded limit=1.500m |
| 40 | 30 | 1.20 | success | incomplete_hold | - | 2.120 | 8.256 | 27.551 | 67.266 | 1.397 | 42.2 | none | - |
| 40 | 35 | 1.40 | aborted | failed:slow_convergence | - | - | 9.498 | 27.356 | 87.476 | 1.149 | 40.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.38s |
| 40 | 40 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 9.722 | 24.608 | 71.355 | 1.754 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.754m exceeded limit=1.500m |
| 40 | 45 | 1.80 | aborted | failed:slow_convergence | - | - | 12.606 | 39.673 | 55.442 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.92s |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 12.737 | 28.077 | 71.382 | 1.498 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.38s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 13.423 | 32.288 | 69.153 | 1.259 | 63.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.38s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 12.622 | 27.665 | 42.398 | 1.164 | 59.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.38s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 13.200 | 30.609 | 69.599 | 1.079 | 17.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.92s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 19.240 | 42.583 | 94.289 | 1.338 | 28.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.38s |
| 40 | 75 | 3 | aborted | failed:track_limit_exceeded | - | - | 16.406 | 36.914 | 40.942 | 1.500 | 19.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 1.528 | 6.152 | 12.627 | 1.564 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.564m exceeded limit=1.500m |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 6.872 | 25.538 | 28.757 | 1.747 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.747m exceeded limit=1.500m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 3.129 | 7.375 | 11.604 | 1.552 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.552m exceeded limit=1.500m |
| 50 | 20 | 1 | aborted | failed:track_limit_exceeded | - | - | 5.716 | 20.487 | 40.616 | 2.026 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.026m exceeded limit=1.500m |
| 50 | 25 | 1.25 | aborted | failed:track_limit_exceeded | - | - | 5.743 | 12.073 | 31.658 | 1.512 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.512m exceeded limit=1.500m |
| 50 | 30 | 1.50 | aborted | failed:slow_convergence | - | - | 7.125 | 21.592 | 58.341 | 0.905 | 39.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.38s |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 6.256 | 12.936 | 16.295 | 1.598 | 78.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.598m exceeded limit=1.500m |
| 50 | 40 | 2 | aborted | failed:track_limit_exceeded | - | - | 9.113 | 23.680 | 48.748 | 1.500 | 33.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 9.207 | 28.790 | 61.999 | 1.497 | 61.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.38s |
| 50 | 50 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 11.887 | 31.706 | 34.326 | 1.501 | 37.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.501m exceeded limit=1.500m |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 12.188 | 35.624 | 67.853 | 0.733 | 42.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.38s |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 14.313 | 32.764 | 45.202 | 1.454 | 30.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.95s exceeded cutoff=2.92s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 25.374 | 71.252 | 93.970 | 1.498 | 44.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.38s |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 32.803 | 84.383 | 139.199 | 1.500 | 17.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.38s |
| 50 | 75 | 3.75 | aborted | failed:track_limit_exceeded | - | - | 18.925 | 54.331 | 88.883 | 1.511 | 19.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.511m exceeded limit=1.500m |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.561 | 4.788 | 8.206 | 1.534 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.534m exceeded limit=1.500m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 2.883 | 6.973 | 8.895 | 1.508 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.508m exceeded limit=1.500m |
| 60 | 15 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 4.864 | 20.184 | 45.948 | 1.676 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.676m exceeded limit=1.500m |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 4.609 | 14.012 | 18.707 | 1.531 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.531m exceeded limit=1.500m |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 6.357 | 21.350 | 28.953 | 1.831 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.831m exceeded limit=1.500m |
| 60 | 30 | 1.80 | aborted | failed:slow_convergence | - | - | 10.584 | 38.476 | 76.144 | 1.345 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.38s |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 12.423 | 35.367 | 111.649 | 1.475 | 76.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.38s |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 11.471 | 29.057 | 54.543 | 1.472 | 65.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 16.763 | 38.725 | 150.133 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 20.460 | 66.325 | 94.269 | 1.093 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 17.116 | 45.558 | 109.435 | 1.414 | 66.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.38s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 12.069 | 35.800 | 75.313 | 1.445 | 48.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.38s |
| 60 | 65 | 3.90 | aborted | failed:track_limit_exceeded | - | - | 19.949 | 44.472 | 48.649 | 1.500 | 16.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 60 | 70 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 13.298 | 29.770 | 42.302 | 1.500 | 21.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 25.926 | 47.176 | 179.236 | 1.486 | 19.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.38s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 2.678 | 6.686 | 9.550 | 1.781 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.781m exceeded limit=1.500m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 2.930 | 8.549 | 10.267 | 1.853 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.853m exceeded limit=1.500m |
| 70 | 15 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 7.360 | 26.720 | 27.751 | 1.725 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.725m exceeded limit=1.500m |
| 70 | 20 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 4.535 | 11.178 | 15.694 | 1.786 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.786m exceeded limit=1.500m |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 12.727 | 29.210 | 106.526 | 1.622 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.622m exceeded limit=1.500m |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 11.429 | 26.745 | 102.672 | 1.481 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.43s exceeded cutoff=3.38s |
| 70 | 35 | 2.45 | aborted | failed:slow_convergence | - | - | 11.226 | 24.449 | 50.680 | 1.465 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 70 | 40 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 19.795 | 41.327 | 48.794 | 1.645 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.645m exceeded limit=1.500m |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 14.914 | 37.202 | 40.490 | 1.304 | 41.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.43s exceeded cutoff=3.38s |
| 70 | 50 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 12.780 | 24.415 | 32.428 | 1.500 | 16.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 70 | 55 | 3.85 | aborted | failed:track_limit_exceeded | - | - | 27.514 | 79.517 | 98.612 | 1.524 | 14.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.524m exceeded limit=1.500m |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 21.712 | 74.125 | 85.402 | 1.504 | 19.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.504m exceeded limit=1.500m |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 16.339 | 34.243 | 36.368 | 1.385 | 17.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 15.826 | 33.678 | 38.007 | 1.500 | 35.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 70 | 75 | 5.25 | aborted | failed:track_limit_exceeded | - | - | 14.694 | 20.863 | 27.346 | 1.500 | 18.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 2.801 | 10.586 | 19.126 | 2.256 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.256m exceeded limit=1.500m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 3.561 | 8.532 | 10.141 | 1.594 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.594m exceeded limit=1.500m |
| 80 | 15 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 5.642 | 18.383 | 20.893 | 1.806 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.806m exceeded limit=1.500m |
| 80 | 20 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 7.672 | 30.993 | 49.342 | 1.881 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.881m exceeded limit=1.500m |
| 80 | 25 | 2 | aborted | failed:track_limit_exceeded | - | - | 10.331 | 26.002 | 92.738 | 1.663 | 57.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.663m exceeded limit=1.500m |
| 80 | 30 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 10.590 | 29.472 | 37.461 | 1.613 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.613m exceeded limit=1.500m |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 10.107 | 19.229 | 82.119 | 1.432 | 47.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.92s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 14.734 | 47.703 | 58.396 | 1.088 | 48.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.92s |
| 80 | 45 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 16.891 | 36.672 | 42.556 | 1.500 | 15.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 80 | 50 | 4 | aborted | failed:track_limit_exceeded | - | - | 7.917 | 12.527 | 13.706 | 1.500 | 21.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 80 | 55 | 4.40 | aborted | failed:track_limit_exceeded | - | - | 19.960 | 50.705 | 83.994 | 1.506 | 25.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.506m exceeded limit=1.500m |
| 80 | 60 | 4.80 | aborted | failed:track_limit_exceeded | - | - | 12.394 | 33.775 | 40.806 | 1.500 | 24.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 80 | 65 | 5.20 | aborted | failed:track_limit_exceeded | - | - | 21.871 | 51.749 | 90.628 | 1.529 | 18.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.529m exceeded limit=1.500m |
| 80 | 70 | 5.60 | aborted | failed:track_limit_exceeded | - | - | 28.903 | 90.823 | 181.517 | 1.523 | 17.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.523m exceeded limit=1.500m |
| 80 | 75 | 6 | aborted | failed:track_limit_exceeded | - | - | 19.061 | 47.289 | 91.858 | 1.502 | 21.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.502m exceeded limit=1.500m |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 2.598 | 11.170 | 20.845 | 2.539 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.539m exceeded limit=1.500m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 2.011 | 2.625 | 2.688 | 1.517 | 76.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.517m exceeded limit=1.500m |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 11.787 | 42.404 | 86.224 | 1.743 | 37.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.743m exceeded limit=1.500m |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 12.805 | 35.408 | 43.440 | 1.507 | 78.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.507m exceeded limit=1.500m |
| 90 | 25 | 2.25 | aborted | failed:slow_convergence | - | - | 11.139 | 30.398 | 56.926 | 1.289 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.38s |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 13.205 | 28.288 | 52.589 | 1.396 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.92s |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 19.887 | 59.387 | 71.997 | 1.154 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.38s |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 13.266 | 23.819 | 28.389 | 1.500 | 16.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 16.048 | 37.755 | 41.634 | 1.500 | 19.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 20.721 | 33.130 | 139.604 | 1.525 | 19.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.525m exceeded limit=1.500m |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 18.337 | 40.182 | 64.547 | 1.391 | 28.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.38s |
| 90 | 60 | 5.40 | aborted | failed:track_limit_exceeded | - | - | 25.413 | 50.786 | 124.689 | 1.644 | 16.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.644m exceeded limit=1.500m |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 24.928 | 52.757 | 62.088 | 1.500 | 19.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 70 | 6.30 | aborted | failed:track_limit_exceeded | - | - | 24.964 | 51.916 | 59.249 | 1.500 | 16.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 47.492 | 150.684 | 224.159 | 1.499 | 26.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.92s |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 3.875 | 12.736 | 13.339 | 2.154 | 67.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.154m exceeded limit=1.500m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 3.523 | 6.813 | 13.122 | 2.160 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.160m exceeded limit=1.500m |
| 100 | 15 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 6.209 | 18.651 | 51.092 | 1.681 | 66.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.681m exceeded limit=1.500m |
| 100 | 20 | 2 | aborted | failed:track_limit_exceeded | - | - | 4.392 | 6.327 | 6.791 | 1.500 | 20.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 25 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 13.246 | 29.645 | 42.787 | 1.507 | 28.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.507m exceeded limit=1.500m |
| 100 | 30 | 3 | aborted | failed:track_limit_exceeded | - | - | 8.959 | 13.983 | 60.830 | 1.500 | 21.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 12.140 | 29.801 | 47.312 | 1.399 | 54.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.38s |
| 100 | 40 | 4 | aborted | failed:slow_convergence | - | - | 18.079 | 43.366 | 55.363 | 1.500 | 23.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.38s |
| 100 | 45 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 14.260 | 37.529 | 43.099 | 1.500 | 18.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 16.739 | 37.740 | 53.539 | 1.264 | 32.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.00s exceeded cutoff=2.92s |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 23.562 | 52.461 | 58.853 | 1.500 | 15.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 60 | 6 | aborted | failed:track_limit_exceeded | - | - | 24.134 | 54.740 | 56.967 | 1.500 | 21.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 17.725 | 33.246 | 37.097 | 1.500 | 12.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 70 | 7 | aborted | failed:slow_convergence | - | - | 28.087 | 56.051 | 79.597 | 1.372 | 21.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.00s exceeded cutoff=2.92s |
| 100 | 75 | 7.50 | aborted | failed:track_limit_exceeded | - | - | 50.291 | 154.457 | 180.823 | 1.546 | 31.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.546m exceeded limit=1.500m |
