# Control-Interval Sweep Summary for 4 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 20 / 20 / 18
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 50 ms / H=20
- Feasibility context: feasible
- Control interval: 50 ms, Horizon: 20 (1 s)
- Score: 0.056
- Convergence time: 1.800 s
- Avg / P95 / Max solve: 7.414 / 23.092 / 84.412 ms
- Cart max displacement: 0.779 m
- Max force: 60.1 N

## Why This Won

- Ranked from 18 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 80 ms / H=15 with max solve time 63.052 ms.
- Smallest cart displacement among converged rows: 70 ms / H=15 with cart max 0.628 m.
- Feasible coverage is 0.120 of the explored grid; relaxed-feasible coverage is 0.120.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 ms / H=20 | feasible | 0.056 | 1.800 | 7.414 | 23.092 | 84.412 | 0.779 | 60.1 |
| 2 | 40 ms / H=25 | feasible | 0.091 | 1.800 | 8.284 | 27.125 | 69.923 | 0.693 | 74.9 |
| 3 | 20 ms / H=45 | feasible | 0.241 | 1.900 | 8.820 | 26.246 | 95.371 | 0.630 | 80.0 |
| 4 | 30 ms / H=35 | feasible | 0.247 | 2.040 | 7.834 | 31.326 | 92.008 | 1.140 | 65.8 |
| 5 | 50 ms / H=25 | feasible | 0.300 | 2.150 | 8.846 | 29.600 | 85.929 | 1.139 | 51.9 |
| 6 | 60 ms / H=20 | feasible | 0.347 | 2.220 | 9.878 | 26.840 | 87.324 | 1.293 | 55.4 |
| 7 | 20 ms / H=60 | feasible | 0.359 | 2.080 | 8.167 | 30.850 | 120.288 | 1.150 | 78.5 |
| 8 | 80 ms / H=15 | feasible | 0.371 | 2.240 | 9.264 | 30.174 | 63.052 | 1.223 | 50.5 |

## Failure / Exclusion Breakdown

- `failed_run`: 130
- `nonfinite_convergence`: 0
- `incomplete_hold`: 2
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 18

## Best By Specialty

- Fastest convergence: 50 ms / H=20 (1.800 s)
- Lowest P95 solve time: 50 ms / H=20 (23.092 ms)
- Smallest cart displacement: 70 ms / H=15 (0.628 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=45 | feasible | 0.241 | 1.900 | 26.246 | 0.630 |
| 30 | 30 ms / H=35 | feasible | 0.247 | 2.040 | 31.326 | 1.140 |
| 40 | 40 ms / H=25 | feasible | 0.091 | 1.800 | 27.125 | 0.693 |
| 50 | 50 ms / H=20 | feasible | 0.056 | 1.800 | 23.092 | 0.779 |
| 60 | 60 ms / H=20 | feasible | 0.347 | 2.220 | 26.840 | 1.293 |
| 70 | 70 ms / H=15 | feasible | 0.706 | 2.800 | 59.082 | 0.628 |
| 80 | 80 ms / H=15 | feasible | 0.371 | 2.240 | 30.174 | 1.223 |
| 90 | 90 ms / H=25 | feasible | 0.718 | 2.790 | 113.381 | 1.257 |
| 100 | 100 ms / H=15 | incomplete_hold | - | 2.500 | 65.624 | 1.108 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 15 | 80 ms / H=15 | feasible | 0.371 | 2.240 | 30.174 | 1.223 |
| 20 | 50 ms / H=20 | feasible | 0.056 | 1.800 | 23.092 | 0.779 |
| 25 | 40 ms / H=25 | feasible | 0.091 | 1.800 | 27.125 | 0.693 |
| 30 | 40 ms / H=30 | feasible | 0.394 | 2.200 | 34.047 | 1.187 |
| 35 | 30 ms / H=35 | feasible | 0.247 | 2.040 | 31.326 | 1.140 |
| 40 | 30 ms / H=40 | feasible | 0.741 | 2.400 | 74.310 | 1.339 |
| 45 | 20 ms / H=45 | feasible | 0.241 | 1.900 | 26.246 | 0.630 |
| 50 | 20 ms / H=50 | feasible | 0.382 | 2.100 | 30.592 | 1.227 |
| 55 | 20 ms / H=55 | feasible | 0.712 | 2.260 | 81.041 | 1.291 |
| 60 | 20 ms / H=60 | feasible | 0.359 | 2.080 | 30.850 | 1.150 |
| 65 | 20 ms / H=65 | feasible | 0.718 | 2.320 | 65.848 | 1.254 |
| 70 | 20 ms / H=70 | feasible | 0.818 | 2.480 | 69.826 | 1.344 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 4.885 | 10.219 | 17.346 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 18.362 | 51.447 | 332.689 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.91s exceeded cutoff=2.90s |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 25.022 | 56.154 | 139.413 | 1.454 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 19.466 | 32.519 | 111.520 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 35.604 | 74.451 | 164.399 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 38.078 | 69.343 | 96.514 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 35 | 0.35 | aborted | failed:slow_convergence | - | - | 71.287 | 152.848 | 285.828 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 40 | 0.40 | aborted | failed:slow_convergence | - | - | 44.684 | 75.248 | 173.577 | 1.405 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.91s exceeded cutoff=2.90s |
| 10 | 45 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 87.919 | 155.267 | 276.380 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 50 | 0.50 | aborted | failed:slow_convergence | - | - | 109.418 | 205.777 | 748.829 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 85.135 | 172.195 | 441.929 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 60 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 127.344 | 256.304 | 410.466 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 65 | 0.65 | aborted | failed:track_limit_exceeded | - | - | 110.575 | 203.428 | 349.916 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 70 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 66.928 | 138.953 | 216.886 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 75 | 0.75 | aborted | failed:slow_convergence | - | - | 95.487 | 180.520 | 1372.411 | 1.412 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.91s exceeded cutoff=2.90s |
| 20 | 5 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 23.040 | 78.333 | 140.265 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 14.580 | 35.537 | 77.200 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 15 | 0.30 | aborted | failed:slow_convergence | - | - | 19.684 | 35.819 | 133.262 | 1.405 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.92s exceeded cutoff=2.90s |
| 20 | 20 | 0.40 | aborted | failed:slow_convergence | - | - | 37.956 | 66.510 | 137.920 | 1.492 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 43.661 | 89.644 | 115.259 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 63.521 | 120.674 | 242.879 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 46.828 | 97.364 | 124.389 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 40 | 0.80 | aborted | failed:slow_convergence | - | - | 34.210 | 53.950 | 142.043 | 1.311 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.92s exceeded cutoff=2.90s |
| 20 | 45 | 0.90 | success | feasible | 0.241 | 1.900 | 8.820 | 26.246 | 95.371 | 0.630 | 80.0 | none | - |
| 20 | 50 | 1 | success | feasible | 0.382 | 2.100 | 8.242 | 30.592 | 107.440 | 1.227 | 80.0 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.712 | 2.260 | 18.507 | 81.041 | 155.277 | 1.291 | 80.0 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.359 | 2.080 | 8.167 | 30.850 | 120.288 | 1.150 | 78.5 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.718 | 2.320 | 15.638 | 65.848 | 114.418 | 1.254 | 52.8 | none | - |
| 20 | 70 | 1.40 | success | feasible | 0.818 | 2.480 | 23.364 | 69.826 | 492.903 | 1.344 | 80.0 | none | - |
| 20 | 75 | 1.50 | aborted | failed:slow_convergence | - | - | 111.394 | 242.886 | 811.880 | 1.500 | 79.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.92s exceeded cutoff=2.90s |
| 30 | 5 | 0.15 | aborted | failed:slow_convergence | - | - | 5.790 | 15.934 | 28.761 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.91s exceeded cutoff=2.90s |
| 30 | 10 | 0.30 | aborted | failed:slow_convergence | - | - | 16.102 | 30.408 | 61.527 | 1.337 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 23.874 | 42.848 | 51.793 | 1.662 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.662m exceeded limit=1.500m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 29.164 | 76.754 | 105.245 | 1.567 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.567m exceeded limit=1.500m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 24.190 | 36.499 | 42.297 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 30 | 30 | 0.90 | aborted | failed:slow_convergence | - | - | 34.837 | 94.141 | 346.998 | 0.806 | 77.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.91s exceeded cutoff=2.90s |
| 30 | 35 | 1.05 | success | feasible | 0.247 | 2.040 | 7.834 | 31.326 | 92.008 | 1.140 | 65.8 | none | - |
| 30 | 40 | 1.20 | success | feasible | 0.741 | 2.400 | 17.968 | 74.310 | 273.904 | 1.339 | 57.8 | none | - |
| 30 | 45 | 1.35 | aborted | failed:slow_convergence | - | - | 39.975 | 63.719 | 72.558 | 1.276 | 51.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.91s exceeded cutoff=2.90s |
| 30 | 50 | 1.50 | aborted | failed:slow_convergence | - | - | 65.841 | 117.221 | 259.232 | 1.500 | 44.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 55 | 1.65 | aborted | failed:slow_convergence | - | - | 48.548 | 85.534 | 124.840 | 1.432 | 78.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.91s exceeded cutoff=2.90s |
| 30 | 60 | 1.80 | aborted | failed:slow_convergence | - | - | 86.907 | 165.855 | 219.220 | 1.500 | 79.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 65 | 1.95 | aborted | failed:slow_convergence | - | - | 62.121 | 84.464 | 186.426 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.91s exceeded cutoff=2.90s |
| 30 | 70 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 16.838 | 68.909 | 81.600 | 1.575 | 52.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.575m exceeded limit=1.500m |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 106.838 | 182.387 | 228.212 | 0.762 | 55.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.91s exceeded cutoff=2.90s |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 8.225 | 14.591 | 17.270 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.92s exceeded cutoff=2.90s |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 17.780 | 37.522 | 48.934 | 1.517 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.517m exceeded limit=1.500m |
| 40 | 15 | 0.60 | aborted | failed:slow_convergence | - | - | 56.436 | 116.495 | 169.385 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 20 | 0.80 | aborted | failed:slow_convergence | - | - | 50.233 | 98.723 | 179.906 | 1.299 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 25 | 1 | success | feasible | 0.091 | 1.800 | 8.284 | 27.125 | 69.923 | 0.693 | 74.9 | none | - |
| 40 | 30 | 1.20 | success | feasible | 0.394 | 2.200 | 9.719 | 34.047 | 99.384 | 1.187 | 69.6 | none | - |
| 40 | 35 | 1.40 | aborted | failed:track_limit_exceeded | - | 2.720 | 58.621 | 159.827 | 205.123 | 1.634 | 59.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.634m exceeded limit=1.500m |
| 40 | 40 | 1.60 | aborted | failed:slow_convergence | - | - | 100.693 | 159.115 | 216.281 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 45 | 1.80 | aborted | failed:slow_convergence | - | - | 76.655 | 164.062 | 415.381 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=3.22s |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 150.724 | 237.300 | 373.270 | 1.260 | 72.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 140.748 | 216.141 | 245.620 | 0.841 | 40.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 144.401 | 210.332 | 278.950 | 0.028 | 20.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 159.643 | 248.066 | 285.150 | 1.499 | 23.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 123.352 | 197.372 | 237.216 | 1.498 | 27.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.92s exceeded cutoff=2.90s |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 110.976 | 163.149 | 242.634 | 1.500 | 35.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.92s exceeded cutoff=2.90s |
| 50 | 5 | 0.25 | aborted | failed:slow_convergence | - | - | 12.955 | 24.141 | 80.191 | 1.466 | 66.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 10 | 0.50 | aborted | failed:slow_convergence | - | - | 25.520 | 47.305 | 63.003 | 1.461 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.90s |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 35.858 | 71.038 | 80.542 | 1.505 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.505m exceeded limit=1.500m |
| 50 | 20 | 1 | success | feasible | 0.056 | 1.800 | 7.414 | 23.092 | 84.412 | 0.779 | 60.1 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.300 | 2.150 | 8.846 | 29.600 | 85.929 | 1.139 | 51.9 | none | - |
| 50 | 30 | 1.50 | aborted | failed:slow_convergence | - | - | 48.718 | 69.740 | 78.706 | 1.500 | 33.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.90s |
| 50 | 35 | 1.75 | aborted | failed:slow_convergence | - | - | 85.763 | 153.619 | 168.234 | 1.479 | 44.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 40 | 2 | aborted | failed:slow_convergence | - | - | 120.987 | 200.877 | 360.934 | 1.324 | 50.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 74.611 | 97.385 | 112.833 | 0.675 | 34.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.90s |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 83.685 | 105.765 | 119.823 | 0.416 | 15.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.90s |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 122.360 | 177.941 | 281.244 | 1.499 | 22.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 99.305 | 123.512 | 146.895 | 1.500 | 29.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.90s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 98.936 | 148.885 | 174.125 | 1.500 | 28.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.90s |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 161.918 | 247.247 | 286.356 | 1.500 | 26.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 190.415 | 299.213 | 368.728 | 1.500 | 19.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 60 | 5 | 0.30 | aborted | failed:slow_convergence | - | - | 11.872 | 30.284 | 59.326 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 38.398 | 86.423 | 117.006 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 60 | 15 | 0.90 | success | feasible | 0.912 | 4.800 | 32.279 | 119.287 | 258.786 | 1.323 | 79.9 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.347 | 2.220 | 9.878 | 26.840 | 87.324 | 1.293 | 55.4 | none | - |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | 2.580 | 27.137 | 62.304 | 176.558 | 1.537 | 44.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.537m exceeded limit=1.500m |
| 60 | 30 | 1.80 | aborted | failed:slow_convergence | - | - | 83.049 | 125.170 | 194.128 | 1.484 | 55.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 84.743 | 139.459 | 223.511 | 1.500 | 47.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 96.901 | 140.451 | 154.587 | 1.249 | 22.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 77.388 | 115.872 | 190.368 | 1.499 | 17.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.90s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 92.326 | 125.923 | 180.159 | 1.500 | 25.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.90s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 101.257 | 126.281 | 287.157 | 1.500 | 24.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.90s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 160.330 | 244.763 | 367.213 | 1.500 | 20.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 65 | 3.90 | aborted | failed:slow_convergence | - | - | 137.682 | 187.850 | 289.811 | 1.500 | 20.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.90s |
| 60 | 70 | 4.20 | aborted | failed:slow_convergence | - | - | 177.063 | 260.779 | 307.908 | 1.500 | 22.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 206.975 | 294.936 | 361.979 | 1.500 | 27.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 25.106 | 52.518 | 57.922 | 1.604 | 78.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.604m exceeded limit=1.500m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 25.250 | 59.699 | 91.073 | 1.765 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.765m exceeded limit=1.500m |
| 70 | 15 | 1.05 | success | feasible | 0.706 | 2.800 | 18.164 | 59.082 | 110.041 | 0.628 | 61.6 | none | - |
| 70 | 20 | 1.40 | aborted | failed:track_limit_exceeded | - | 2.240 | 42.760 | 114.029 | 186.916 | 1.617 | 39.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.617m exceeded limit=1.500m |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | 2.940 | 56.203 | 148.790 | 516.712 | 1.550 | 42.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.550m exceeded limit=1.500m |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 95.170 | 152.329 | 206.738 | 1.454 | 45.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 35 | 2.45 | success | feasible | 0.888 | 4.200 | 55.120 | 173.120 | 408.433 | 1.384 | 42.0 | none | - |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 199.168 | 372.886 | 428.944 | 1.500 | 22.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 274.424 | 564.493 | 629.251 | 1.500 | 29.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.90s |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 186.837 | 259.326 | 327.756 | 1.500 | 20.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 161.624 | 239.617 | 282.435 | 1.500 | 21.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.90s |
| 70 | 60 | 4.20 | aborted | failed:slow_convergence | - | - | 144.466 | 203.268 | 228.808 | 1.500 | 24.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.90s |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 164.244 | 220.685 | 303.187 | 1.500 | 27.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.90s |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 284.131 | 375.227 | 486.633 | 1.499 | 27.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 75 | 5.25 | aborted | failed:slow_convergence | - | - | 353.869 | 464.635 | 506.570 | 1.371 | 24.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 5 | 0.40 | aborted | failed:slow_convergence | - | - | 17.639 | 24.698 | 33.662 | 1.447 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.90s |
| 80 | 10 | 0.80 | aborted | failed:slow_convergence | - | - | 42.040 | 69.816 | 79.535 | 1.346 | 76.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.90s |
| 80 | 15 | 1.20 | success | feasible | 0.371 | 2.240 | 9.264 | 30.174 | 63.052 | 1.223 | 50.5 | none | - |
| 80 | 20 | 1.60 | aborted | failed:track_limit_exceeded | - | 2.480 | 48.652 | 122.726 | 266.388 | 1.606 | 31.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.606m exceeded limit=1.500m |
| 80 | 25 | 2 | aborted | failed:slow_convergence | - | - | 83.130 | 116.854 | 170.704 | 0.906 | 36.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 30 | 2.40 | aborted | failed:slow_convergence | - | - | 153.170 | 267.155 | 282.154 | 1.500 | 55.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 186.537 | 388.691 | 528.507 | 1.093 | 31.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 180.053 | 297.769 | 401.329 | 1.500 | 27.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.90s |
| 80 | 45 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 193.800 | 303.566 | 337.235 | 1.500 | 16.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 80 | 50 | 4 | aborted | failed:slow_convergence | - | - | 268.235 | 694.517 | 1275.207 | 1.500 | 21.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.90s |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 238.740 | 386.030 | 524.183 | 1.500 | 20.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 327.263 | 652.271 | 729.261 | 1.500 | 25.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 782.770 | 1479.837 | 1710.543 | 1.500 | 24.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 70 | 5.60 | aborted | failed:track_limit_exceeded | - | - | 311.581 | 444.763 | 471.466 | 1.500 | 16.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 80 | 75 | 6 | aborted | failed:track_limit_exceeded | - | - | 425.014 | 1061.866 | 1215.327 | 1.568 | 19.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.568m exceeded limit=1.500m |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 19.891 | 42.011 | 48.359 | 1.732 | 69.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.732m exceeded limit=1.500m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 37.518 | 56.435 | 64.028 | 2.176 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.176m exceeded limit=1.500m |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | 2.340 | 47.626 | 183.333 | 524.266 | 1.706 | 39.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.706m exceeded limit=1.500m |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | 2.700 | 51.967 | 142.157 | 192.958 | 1.520 | 43.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.520m exceeded limit=1.500m |
| 90 | 25 | 2.25 | success | feasible | 0.718 | 2.790 | 58.838 | 113.381 | 264.678 | 1.257 | 29.5 | none | - |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 183.843 | 394.383 | 507.498 | 1.415 | 28.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 139.457 | 243.604 | 331.393 | 1.500 | 43.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.90s |
| 90 | 40 | 3.60 | aborted | failed:slow_convergence | - | - | 291.064 | 583.752 | 655.224 | 1.500 | 44.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 172.427 | 297.794 | 308.005 | 1.500 | 13.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 50 | 4.50 | aborted | failed:slow_convergence | - | - | 280.346 | 412.261 | 519.959 | 1.500 | 20.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 55 | 4.95 | aborted | failed:track_limit_exceeded | - | - | 192.208 | 220.831 | 227.722 | 1.500 | 21.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 923.945 | 1883.173 | 2278.004 | 1.500 | 19.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 330.231 | 465.167 | 511.199 | 1.500 | 14.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 70 | 6.30 | aborted | failed:slow_convergence | - | - | 734.661 | 1824.771 | 2227.662 | 1.500 | 36.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 749.422 | 1804.461 | 3331.760 | 1.499 | 41.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.90s |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 15.035 | 39.782 | 48.985 | 2.072 | 52.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.072m exceeded limit=1.500m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 64.218 | 138.940 | 159.003 | 1.500 | 70.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 15 | 1.50 | success | incomplete_hold | - | 2.500 | 21.369 | 65.624 | 90.739 | 1.108 | 45.7 | none | - |
| 100 | 20 | 2 | success | incomplete_hold | - | 2.700 | 35.539 | 77.584 | 173.976 | 1.032 | 38.6 | none | - |
| 100 | 25 | 2.50 | aborted | failed:slow_convergence | - | - | 171.253 | 330.367 | 651.648 | 1.500 | 34.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 231.758 | 459.798 | 484.739 | 1.483 | 26.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 254.997 | 415.316 | 663.815 | 1.500 | 42.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.90s |
| 100 | 40 | 4 | aborted | failed:slow_convergence | - | - | 166.264 | 370.060 | 509.334 | 1.500 | 23.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 259.693 | 468.858 | 601.554 | 1.375 | 20.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.90s |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 352.458 | 800.174 | 853.762 | 1.500 | 26.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.90s |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 128.719 | 278.047 | 343.761 | 1.602 | 15.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.602m exceeded limit=1.500m |
| 100 | 60 | 6 | aborted | failed:slow_convergence | - | - | 569.869 | 1180.846 | 1481.836 | 1.500 | 19.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 65 | 6.50 | aborted | failed:slow_convergence | - | - | 548.892 | 1116.988 | 1169.377 | 1.500 | 43.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 70 | 7 | aborted | failed:track_limit_exceeded | - | - | 226.621 | 513.058 | 526.646 | 2.000 | 24.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.000m exceeded limit=1.500m |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 474.081 | 1462.431 | 2030.918 | 1.500 | 27.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.90s |
