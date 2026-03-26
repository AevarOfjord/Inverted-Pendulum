# Control-Interval Sweep Summary for 5 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 15 / 13 / 9
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 30 ms / H=35
- Feasibility context: feasible
- Control interval: 30 ms, Horizon: 35 (1.05 s)
- Score: 0.087
- Convergence time: 2.370 s
- Avg / P95 / Max solve: 15.562 / 49.152 / 106.158 ms
- Cart max displacement: 1.027 m
- Max force: 76.2 N

## Why This Won

- Ranked from 9 scoreable candidates after `strict` filtering.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 30 ms / H=35 with max solve time 106.158 ms.
- Smallest cart displacement among converged rows: 70 ms / H=25 with cart max 0.738 m.
- Feasible coverage is 0.060 of the explored grid; relaxed-feasible coverage is 0.060.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 30 ms / H=35 | feasible | 0.087 | 2.370 | 15.562 | 49.152 | 106.158 | 1.027 | 76.2 |
| 2 | 20 ms / H=60 | feasible | 0.225 | 2.220 | 25.166 | 87.551 | 180.167 | 1.271 | 77.6 |
| 3 | 70 ms / H=25 | feasible | 0.337 | 2.660 | 61.638 | 124.908 | 210.678 | 0.738 | 61.6 |
| 4 | 60 ms / H=30 | feasible | 0.387 | 2.700 | 45.373 | 99.071 | 177.773 | 0.808 | 69.5 |
| 5 | 20 ms / H=65 | feasible | 0.438 | 2.440 | 32.518 | 98.839 | 147.010 | 1.464 | 71.5 |
| 6 | 30 ms / H=65 | feasible | 0.625 | 3.210 | 59.920 | 117.094 | 296.530 | 1.499 | 71.8 |
| 7 | 80 ms / H=30 | feasible | 0.675 | 3.760 | 104.719 | 259.484 | 427.726 | 1.215 | 45.0 |
| 8 | 100 ms / H=25 | feasible | 0.812 | 4 | 95.504 | 225.719 | 316.326 | 1.421 | 36.4 |

## Failure / Exclusion Breakdown

- `failed_run`: 135
- `nonfinite_convergence`: 2
- `incomplete_hold`: 4
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 9

## Best By Specialty

- Fastest convergence: 20 ms / H=60 (2.220 s)
- Lowest P95 solve time: 30 ms / H=35 (49.152 ms)
- Smallest cart displacement: 70 ms / H=25 (0.738 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=60 | feasible | 0.225 | 2.220 | 87.551 | 1.271 |
| 30 | 30 ms / H=35 | feasible | 0.087 | 2.370 | 49.152 | 1.027 |
| 40 | 40 ms / H=30 | incomplete_hold | - | 2.040 | 86.113 | 1.067 |
| 50 | 50 ms / H=25 | failed:track_limit_exceeded | - | 2.350 | 107.726 | 1.519 |
| 60 | 60 ms / H=30 | feasible | 0.387 | 2.700 | 99.071 | 0.808 |
| 70 | 70 ms / H=25 | feasible | 0.337 | 2.660 | 124.908 | 0.738 |
| 80 | 80 ms / H=30 | feasible | 0.675 | 3.760 | 259.484 | 1.215 |
| 100 | 100 ms / H=25 | feasible | 0.812 | 4 | 225.719 | 1.421 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 15 | 50 ms / H=15 | failed:track_limit_exceeded | - | 2.950 | 107.142 | 1.560 |
| 20 | 60 ms / H=20 | failed:track_limit_exceeded | - | 2.040 | 88.035 | 1.508 |
| 25 | 70 ms / H=25 | feasible | 0.337 | 2.660 | 124.908 | 0.738 |
| 30 | 60 ms / H=30 | feasible | 0.387 | 2.700 | 99.071 | 0.808 |
| 35 | 30 ms / H=35 | feasible | 0.087 | 2.370 | 49.152 | 1.027 |
| 40 | 40 ms / H=40 | failed:track_limit_exceeded | - | 2.560 | 164.201 | 1.596 |
| 45 | 70 ms / H=45 | feasible | 0.912 | 3.780 | 651.889 | 1.500 |
| 60 | 20 ms / H=60 | feasible | 0.225 | 2.220 | 87.551 | 1.271 |
| 65 | 20 ms / H=65 | feasible | 0.438 | 2.440 | 98.839 | 1.464 |
| 70 | 20 ms / H=70 | failed:track_limit_exceeded | - | 2.560 | 162.414 | 1.531 |
| 75 | 20 ms / H=75 | failed:track_limit_exceeded | - | 2.780 | 189.265 | 1.530 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:slow_convergence | - | - | 8.332 | 13.509 | 21.652 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.23s exceeded cutoff=3.22s |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 17.662 | 26.214 | 41.385 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.23s exceeded cutoff=3.22s |
| 10 | 15 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 28.514 | 45.247 | 76.103 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 20 | 0.20 | aborted | failed:slow_convergence | - | - | 38.747 | 64.574 | 104.026 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.05s exceeded cutoff=3.04s |
| 10 | 25 | 0.25 | aborted | failed:slow_convergence | - | - | 66.476 | 109.542 | 131.876 | 1.493 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.58s exceeded cutoff=3.44s |
| 10 | 30 | 0.30 | aborted | failed:slow_convergence | - | - | 105.122 | 183.886 | 522.053 | 1.472 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=4.77s exceeded cutoff=4.76s |
| 10 | 35 | 0.35 | aborted | failed:slow_convergence | - | - | 73.484 | 119.730 | 194.093 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.05s exceeded cutoff=3.04s |
| 10 | 40 | 0.40 | aborted | failed:slow_convergence | - | - | 114.743 | 196.931 | 270.414 | 1.365 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.23s exceeded cutoff=3.22s |
| 10 | 45 | 0.45 | aborted | failed:slow_convergence | - | - | 127.567 | 230.218 | 782.034 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.71s exceeded cutoff=3.70s |
| 10 | 50 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 37.043 | 170.135 | 193.336 | 1.532 | 68.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.532m exceeded limit=1.500m |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 29.738 | 78.851 | 210.666 | 1.528 | 33.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.528m exceeded limit=1.500m |
| 10 | 60 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 30.927 | 78.295 | 290.326 | 1.526 | 28.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.526m exceeded limit=1.500m |
| 10 | 65 | 0.65 | aborted | failed:track_limit_exceeded | - | - | 159.427 | 272.757 | 338.369 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 70 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 28.712 | 33.668 | 294.634 | 1.536 | 15.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.536m exceeded limit=1.500m |
| 10 | 75 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 26.725 | 32.713 | 328.499 | 1.523 | 8.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.523m exceeded limit=1.500m |
| 20 | 5 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 14.470 | 36.445 | 106.124 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 26.001 | 43.951 | 53.957 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 20 | 15 | 0.30 | aborted | failed:slow_convergence | - | - | 37.711 | 57.429 | 91.307 | 1.496 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.46s exceeded cutoff=3.44s |
| 20 | 20 | 0.40 | aborted | failed:slow_convergence | - | - | 57.193 | 92.190 | 116.618 | 1.371 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.72s exceeded cutoff=3.70s |
| 20 | 25 | 0.50 | aborted | failed:slow_convergence | - | - | 8.552 | 14.310 | 58.240 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 20 | 30 | 0.60 | aborted | failed:slow_convergence | - | - | 10.142 | 15.046 | 96.079 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 20 | 35 | 0.70 | aborted | failed:slow_convergence | - | - | 11.315 | 16.812 | 94.316 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.72s exceeded cutoff=3.70s |
| 20 | 40 | 0.80 | aborted | failed:slow_convergence | - | - | 13.683 | 19.523 | 92.572 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.72s exceeded cutoff=3.70s |
| 20 | 45 | 0.90 | success | nonfinite_convergence | - | - | 21.836 | 45.487 | 157.377 | 0.017 | 0 | none | - |
| 20 | 50 | 1 | aborted | failed:track_limit_exceeded | - | - | 34.060 | 148.362 | 149.595 | 1.580 | 71.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.580m exceeded limit=1.500m |
| 20 | 55 | 1.10 | aborted | failed:track_limit_exceeded | - | - | 19.916 | 24.968 | 199.476 | 1.504 | 2.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.504m exceeded limit=1.500m |
| 20 | 60 | 1.20 | success | feasible | 0.225 | 2.220 | 25.166 | 87.551 | 180.167 | 1.271 | 77.6 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.438 | 2.440 | 32.518 | 98.839 | 147.010 | 1.464 | 71.5 | none | - |
| 20 | 70 | 1.40 | aborted | failed:track_limit_exceeded | - | 2.560 | 59.891 | 162.414 | 287.610 | 1.531 | 70.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.531m exceeded limit=1.500m |
| 20 | 75 | 1.50 | aborted | failed:track_limit_exceeded | - | 2.780 | 68.703 | 189.265 | 367.820 | 1.530 | 62.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.530m exceeded limit=1.500m |
| 30 | 5 | 0.15 | aborted | failed:slow_convergence | - | - | 8.845 | 14.690 | 17.670 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 30 | 10 | 0.30 | aborted | failed:slow_convergence | - | - | 22.132 | 37.475 | 48.537 | 1.402 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 30 | 15 | 0.45 | aborted | failed:slow_convergence | - | - | 5.127 | 8.644 | 18.900 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 27.493 | 74.662 | 107.845 | 1.576 | 51.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.576m exceeded limit=1.500m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 41.501 | 95.168 | 111.158 | 1.641 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.641m exceeded limit=1.500m |
| 30 | 30 | 0.90 | aborted | failed:slow_convergence | - | - | 11.343 | 18.503 | 59.611 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 30 | 35 | 1.05 | success | feasible | 0.087 | 2.370 | 15.562 | 49.152 | 106.158 | 1.027 | 76.2 | none | - |
| 30 | 40 | 1.20 | aborted | failed:slow_convergence | - | - | 13.776 | 18.815 | 203.765 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.04s |
| 30 | 45 | 1.35 | aborted | failed:slow_convergence | - | - | 15.216 | 21.473 | 105.140 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 30 | 50 | 1.50 | aborted | failed:slow_convergence | - | - | 17.441 | 25.449 | 85.551 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.72s exceeded cutoff=3.70s |
| 30 | 55 | 1.65 | aborted | failed:track_limit_exceeded | - | - | 42.112 | 114.810 | 148.286 | 1.538 | 59.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.538m exceeded limit=1.500m |
| 30 | 60 | 1.80 | aborted | failed:slow_convergence | - | - | 21.804 | 28.326 | 227.532 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 30 | 65 | 1.95 | success | feasible | 0.625 | 3.210 | 59.920 | 117.094 | 296.530 | 1.499 | 71.8 | none | - |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 23.635 | 29.763 | 198.493 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 25.991 | 35.417 | 146.198 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 22.827 | 34.086 | 41.197 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 44.482 | 90.156 | 109.394 | 1.549 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.549m exceeded limit=1.500m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 82.067 | 136.771 | 176.105 | 2.158 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.158m exceeded limit=1.500m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 95.346 | 139.834 | 166.053 | 1.511 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.511m exceeded limit=1.500m |
| 40 | 25 | 1 | aborted | failed:track_limit_exceeded | - | - | 54.135 | 152.368 | 162.985 | 1.502 | 41.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.502m exceeded limit=1.500m |
| 40 | 30 | 1.20 | success | incomplete_hold | - | 2.040 | 28.122 | 86.113 | 156.639 | 1.067 | 80.0 | none | - |
| 40 | 35 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 33.400 | 86.736 | 199.677 | 1.657 | 19.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.657m exceeded limit=1.500m |
| 40 | 40 | 1.60 | aborted | failed:track_limit_exceeded | - | 2.560 | 68.613 | 164.201 | 192.837 | 1.596 | 69.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.596m exceeded limit=1.500m |
| 40 | 45 | 1.80 | aborted | failed:slow_convergence | - | - | 27.893 | 33.776 | 168.500 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 31.154 | 37.856 | 233.043 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.48s exceeded cutoff=3.44s |
| 40 | 55 | 2.20 | aborted | failed:track_limit_exceeded | - | - | 54.217 | 176.767 | 214.037 | 1.652 | 22.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.652m exceeded limit=1.500m |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 37.564 | 43.037 | 315.112 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=4.80s exceeded cutoff=4.76s |
| 40 | 65 | 2.60 | aborted | failed:track_limit_exceeded | - | - | 86.151 | 239.859 | 287.802 | 1.742 | 63.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.742m exceeded limit=1.500m |
| 40 | 70 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 69.319 | 294.195 | 346.914 | 1.517 | 62.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.517m exceeded limit=1.500m |
| 40 | 75 | 3 | aborted | failed:track_limit_exceeded | - | - | 84.332 | 268.790 | 417.512 | 1.617 | 45.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.617m exceeded limit=1.500m |
| 50 | 5 | 0.25 | aborted | failed:slow_convergence | - | - | 15.170 | 20.728 | 24.559 | 1.500 | 27.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.22s |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 94.675 | 175.932 | 201.846 | 1.587 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.587m exceeded limit=1.500m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | 2.950 | 62.309 | 107.142 | 174.222 | 1.560 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.560m exceeded limit=1.500m |
| 50 | 20 | 1 | aborted | failed:track_limit_exceeded | - | - | 88.433 | 155.746 | 192.713 | 1.500 | 69.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 50 | 25 | 1.25 | aborted | failed:track_limit_exceeded | - | 2.350 | 37.274 | 107.726 | 149.406 | 1.519 | 76.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.519m exceeded limit=1.500m |
| 50 | 30 | 1.50 | success | incomplete_hold | - | 2.400 | 41.097 | 119.880 | 180.321 | 1.471 | 59.3 | none | - |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 124.243 | 163.471 | 166.372 | 1.500 | 20.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 50 | 40 | 2 | aborted | failed:slow_convergence | - | - | 176.805 | 303.394 | 384.926 | 1.499 | 57.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.22s |
| 50 | 45 | 2.25 | aborted | failed:track_limit_exceeded | - | 3.150 | 170.530 | 378.575 | 486.577 | 1.594 | 61.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.594m exceeded limit=1.500m |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 180.094 | 217.572 | 395.409 | 0.532 | 22.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.22s |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 198.809 | 231.673 | 284.727 | 0.770 | 11.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.75s exceeded cutoff=3.70s |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 205.673 | 249.584 | 254.445 | 1.500 | 17.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.22s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 227.786 | 262.330 | 290.247 | 1.500 | 32.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.22s |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 196.403 | 242.794 | 253.259 | 1.500 | 39.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.05s exceeded cutoff=3.04s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 258.922 | 298.663 | 313.856 | 1.500 | 28.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.22s |
| 60 | 5 | 0.30 | aborted | failed:slow_convergence | - | - | 20.949 | 34.819 | 48.188 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=4.80s exceeded cutoff=4.76s |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 37.503 | 64.164 | 73.261 | 1.605 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.605m exceeded limit=1.500m |
| 60 | 15 | 0.90 | aborted | failed:slow_convergence | - | - | 59.794 | 97.323 | 113.767 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | 2.040 | 26.747 | 88.035 | 118.309 | 1.508 | 66.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.508m exceeded limit=1.500m |
| 60 | 25 | 1.50 | success | incomplete_hold | - | 2.760 | 35.217 | 107.863 | 161.621 | 1.482 | 49.1 | none | - |
| 60 | 30 | 1.80 | success | feasible | 0.387 | 2.700 | 45.373 | 99.071 | 177.773 | 0.808 | 69.5 | none | - |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 178.693 | 345.924 | 381.298 | 1.159 | 54.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 195.724 | 388.497 | 449.808 | 1.500 | 55.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 273.278 | 428.826 | 692.157 | 1.500 | 54.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 305.374 | 517.646 | 545.263 | 1.500 | 53.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 486.647 | 1270.004 | 1346.414 | 1.487 | 56.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 60 | 60 | 3.60 | success | nonfinite_convergence | - | - | 231.254 | 1378.309 | 1657.023 | 1.500 | 32.3 | none | - |
| 60 | 65 | 3.90 | aborted | failed:track_limit_exceeded | - | - | 463.822 | 1967.213 | 2609.597 | 1.622 | 22.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.622m exceeded limit=1.500m |
| 60 | 70 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 549.343 | 1491.871 | 1967.862 | 1.500 | 13.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 278.769 | 346.968 | 620.357 | 1.500 | 25.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 70 | 5 | 0.35 | aborted | failed:slow_convergence | - | - | 29.303 | 47.030 | 214.627 | 1.442 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.22s |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 79.453 | 133.410 | 151.868 | 1.867 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.867m exceeded limit=1.500m |
| 70 | 15 | 1.05 | aborted | failed:slow_convergence | - | - | 84.901 | 155.424 | 162.126 | 1.363 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.43s exceeded cutoff=3.40s |
| 70 | 20 | 1.40 | success | incomplete_hold | - | 2.450 | 42.320 | 124.560 | 163.092 | 1.393 | 50.8 | none | - |
| 70 | 25 | 1.75 | success | feasible | 0.337 | 2.660 | 61.638 | 124.908 | 210.678 | 0.738 | 61.6 | none | - |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 230.165 | 418.120 | 496.958 | 1.343 | 44.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.22s |
| 70 | 35 | 2.45 | aborted | failed:slow_convergence | - | - | 242.193 | 483.191 | 489.180 | 1.500 | 46.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.22s |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 353.977 | 577.084 | 650.908 | 1.500 | 52.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.22s |
| 70 | 45 | 3.15 | success | feasible | 0.912 | 3.780 | 172.427 | 651.889 | 950.942 | 1.500 | 48.4 | none | - |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 729.943 | 1487.220 | 1546.779 | 1.500 | 32.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.22s |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 399.304 | 547.212 | 1456.069 | 1.500 | 34.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.22s |
| 70 | 60 | 4.20 | aborted | failed:slow_convergence | - | - | 354.720 | 411.742 | 436.187 | 1.500 | 19.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.22s |
| 70 | 65 | 4.55 | aborted | failed:track_limit_exceeded | - | - | 457.110 | 1037.245 | 1362.142 | 1.500 | 22.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 70 | 70 | 4.90 | aborted | failed:track_limit_exceeded | - | - | 440.793 | 1195.373 | 1932.936 | 1.500 | 35.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 70 | 75 | 5.25 | aborted | failed:track_limit_exceeded | - | - | 984.726 | 2040.494 | 2090.380 | 1.500 | 25.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 28.495 | 49.517 | 61.400 | 1.727 | 72.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.727m exceeded limit=1.500m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 65.468 | 122.867 | 130.450 | 1.592 | 69.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.592m exceeded limit=1.500m |
| 80 | 15 | 1.20 | aborted | failed:slow_convergence | - | - | 89.518 | 127.895 | 252.917 | 1.034 | 47.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.22s |
| 80 | 20 | 1.60 | aborted | failed:track_limit_exceeded | - | 2.640 | 57.857 | 174.726 | 245.953 | 1.610 | 61.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.610m exceeded limit=1.500m |
| 80 | 25 | 2 | aborted | failed:slow_convergence | - | - | 169.089 | 361.356 | 395.396 | 1.491 | 42.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.22s |
| 80 | 30 | 2.40 | success | feasible | 0.675 | 3.760 | 104.719 | 259.484 | 427.726 | 1.215 | 45.0 | none | - |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 325.180 | 535.829 | 657.928 | 1.197 | 40.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.22s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 649.088 | 1469.705 | 2037.633 | 1.500 | 48.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.80s exceeded cutoff=4.76s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 540.039 | 1346.136 | 1476.041 | 1.500 | 26.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.22s |
| 80 | 50 | 4 | aborted | failed:slow_convergence | - | - | 717.632 | 2020.477 | 2648.023 | 1.500 | 23.3 | slow_convergence | early_abort_slow_convergence: sim_time=4.80s exceeded cutoff=4.76s |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 656.405 | 1646.201 | 1800.334 | 1.499 | 30.3 | slow_convergence | early_abort_slow_convergence: sim_time=4.80s exceeded cutoff=4.76s |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 549.873 | 1121.046 | 1697.090 | 1.500 | 32.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.40s |
| 80 | 65 | 5.20 | aborted | failed:track_limit_exceeded | - | - | 258.028 | 611.613 | 1060.655 | 1.559 | 29.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.559m exceeded limit=1.500m |
| 80 | 70 | 5.60 | aborted | failed:slow_convergence | - | - | 684.674 | 1465.792 | 2135.167 | 1.498 | 27.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.52s exceeded cutoff=3.44s |
| 80 | 75 | 6 | aborted | failed:track_limit_exceeded | - | - | 430.262 | 1617.281 | 1844.330 | 1.769 | 27.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.769m exceeded limit=1.500m |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 25.464 | 64.266 | 69.749 | 2.396 | 48.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.396m exceeded limit=1.500m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 85.304 | 175.455 | 210.990 | 1.728 | 79.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.728m exceeded limit=1.500m |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 75.007 | 171.766 | 199.727 | 1.682 | 24.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.682m exceeded limit=1.500m |
| 90 | 20 | 1.80 | aborted | failed:slow_convergence | - | - | 146.800 | 229.479 | 259.055 | 0.594 | 37.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.78s exceeded cutoff=3.70s |
| 90 | 25 | 2.25 | aborted | failed:slow_convergence | - | - | 232.689 | 466.576 | 536.167 | 1.500 | 45.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 338.125 | 587.905 | 607.154 | 1.477 | 33.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 435.817 | 749.970 | 790.261 | 0.920 | 27.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.06s exceeded cutoff=3.04s |
| 90 | 40 | 3.60 | aborted | failed:slow_convergence | - | - | 583.427 | 1213.788 | 1361.146 | 1.500 | 24.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 284.669 | 353.844 | 377.558 | 1.500 | 13.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 288.424 | 625.718 | 1173.911 | 1.684 | 23.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.684m exceeded limit=1.500m |
| 90 | 55 | 4.95 | aborted | failed:track_limit_exceeded | - | - | 316.839 | 632.288 | 703.564 | 1.673 | 31.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.673m exceeded limit=1.500m |
| 90 | 60 | 5.40 | aborted | failed:track_limit_exceeded | - | - | 429.000 | 985.302 | 1000.510 | 1.673 | 27.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.673m exceeded limit=1.500m |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 372.932 | 817.812 | 1230.384 | 1.536 | 27.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.536m exceeded limit=1.500m |
| 90 | 70 | 6.30 | aborted | failed:slow_convergence | - | - | 909.534 | 1952.161 | 3150.044 | 1.500 | 22.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.06s exceeded cutoff=3.04s |
| 90 | 75 | 6.75 | aborted | failed:track_limit_exceeded | - | - | 858.287 | 2095.816 | 2213.048 | 1.510 | 28.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.510m exceeded limit=1.500m |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 33.651 | 70.198 | 71.127 | 1.633 | 64.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.633m exceeded limit=1.500m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 107.177 | 161.160 | 167.746 | 1.863 | 63.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.863m exceeded limit=1.500m |
| 100 | 15 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 129.148 | 223.007 | 311.555 | 1.997 | 68.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.997m exceeded limit=1.500m |
| 100 | 20 | 2 | aborted | failed:track_limit_exceeded | - | - | 124.602 | 271.235 | 302.519 | 1.554 | 23.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.554m exceeded limit=1.500m |
| 100 | 25 | 2.50 | success | feasible | 0.812 | 4 | 95.504 | 225.719 | 316.326 | 1.421 | 36.4 | none | - |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 636.574 | 981.777 | 1192.038 | 1.297 | 31.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.22s |
| 100 | 35 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 241.015 | 482.693 | 483.064 | 1.593 | 25.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.593m exceeded limit=1.500m |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 470.677 | 802.594 | 1045.435 | 1.500 | 13.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 45 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 561.938 | 1216.907 | 1232.535 | 1.588 | 19.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.588m exceeded limit=1.500m |
| 100 | 50 | 5 | aborted | failed:track_limit_exceeded | - | - | 324.652 | 715.801 | 938.417 | 1.789 | 27.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.789m exceeded limit=1.500m |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 378.829 | 715.320 | 1173.713 | 1.542 | 24.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.542m exceeded limit=1.500m |
| 100 | 60 | 6 | aborted | failed:slow_convergence | - | - | 822.339 | 1831.560 | 1946.895 | 1.500 | 30.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.22s |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 775.171 | 1134.113 | 1202.214 | 1.529 | 19.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.529m exceeded limit=1.500m |
| 100 | 70 | 7 | aborted | failed:track_limit_exceeded | - | - | 782.650 | 1570.194 | 2316.148 | 2.048 | 29.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.048m exceeded limit=1.500m |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 1150.067 | 2187.593 | 2583.148 | 1.500 | 23.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.80s exceeded cutoff=3.70s |
