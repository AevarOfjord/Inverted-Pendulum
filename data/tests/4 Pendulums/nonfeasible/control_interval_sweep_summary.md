# Control-Interval Sweep Summary for 4 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 21 / 21 / 20
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 50 ms / H=20
- Feasibility context: feasible
- Control interval: 50 ms, Horizon: 20 (1 s)
- Score: 0.034
- Convergence time: 1.800 s
- Avg / P95 / Max solve: 10.714 / 33.963 / 57.441 ms
- Cart max displacement: 0.779 m
- Max force: 60.1 N

## Why This Won

- Ranked from 20 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 50 ms / H=20 with max solve time 57.441 ms.
- Smallest cart displacement among converged rows: 70 ms / H=15 with cart max 0.628 m.
- Feasible coverage is 0.133 of the explored grid; relaxed-feasible coverage is 0.133.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 ms / H=20 | feasible | 0.034 | 1.800 | 10.714 | 33.963 | 57.441 | 0.779 | 60.1 |
| 2 | 40 ms / H=25 | feasible | 0.176 | 1.800 | 18.274 | 68.676 | 115.613 | 0.693 | 74.9 |
| 3 | 30 ms / H=35 | feasible | 0.189 | 2.040 | 9.001 | 34.526 | 58.571 | 1.142 | 65.8 |
| 4 | 20 ms / H=45 | feasible | 0.263 | 1.900 | 11.098 | 45.259 | 119.350 | 0.629 | 80.0 |
| 5 | 60 ms / H=20 | feasible | 0.363 | 2.220 | 13.139 | 46.597 | 90.465 | 1.264 | 55.4 |
| 6 | 80 ms / H=15 | feasible | 0.368 | 2.240 | 13.720 | 38.850 | 68.824 | 1.262 | 49.9 |
| 7 | 20 ms / H=60 | feasible | 0.384 | 2.080 | 12.739 | 51.815 | 121.640 | 1.141 | 79.8 |
| 8 | 20 ms / H=50 | feasible | 0.389 | 2.100 | 11.703 | 48.155 | 87.158 | 1.227 | 80.0 |

## Failure / Exclusion Breakdown

- `failed_run`: 129
- `nonfinite_convergence`: 0
- `incomplete_hold`: 1
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 20

## Best By Specialty

- Fastest convergence: 50 ms / H=20 (1.800 s)
- Lowest P95 solve time: 50 ms / H=20 (33.963 ms)
- Smallest cart displacement: 70 ms / H=15 (0.628 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=75 | feasible | 0.853 | 2.490 | 99.693 | 0.902 |
| 20 | 20 ms / H=45 | feasible | 0.263 | 1.900 | 45.259 | 0.629 |
| 30 | 30 ms / H=35 | feasible | 0.189 | 2.040 | 34.526 | 1.142 |
| 40 | 40 ms / H=25 | feasible | 0.176 | 1.800 | 68.676 | 0.693 |
| 50 | 50 ms / H=20 | feasible | 0.034 | 1.800 | 33.963 | 0.779 |
| 60 | 60 ms / H=20 | feasible | 0.363 | 2.220 | 46.597 | 1.264 |
| 70 | 70 ms / H=15 | feasible | 0.711 | 2.800 | 62.917 | 0.628 |
| 80 | 80 ms / H=15 | feasible | 0.368 | 2.240 | 38.850 | 1.262 |
| 90 | 90 ms / H=25 | feasible | 0.689 | 2.790 | 101.320 | 1.150 |
| 100 | 100 ms / H=20 | failed:unexpected_error | - | 2.700 | 82.782 | 1.478 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 15 | 80 ms / H=15 | feasible | 0.368 | 2.240 | 38.850 | 1.262 |
| 20 | 50 ms / H=20 | feasible | 0.034 | 1.800 | 33.963 | 0.779 |
| 25 | 40 ms / H=25 | feasible | 0.176 | 1.800 | 68.676 | 0.693 |
| 30 | 40 ms / H=30 | feasible | 0.421 | 2.200 | 52.110 | 1.180 |
| 35 | 30 ms / H=35 | feasible | 0.189 | 2.040 | 34.526 | 1.142 |
| 40 | 30 ms / H=40 | feasible | 0.553 | 2.340 | 36.767 | 1.288 |
| 45 | 20 ms / H=45 | feasible | 0.263 | 1.900 | 45.259 | 0.629 |
| 50 | 20 ms / H=50 | feasible | 0.389 | 2.100 | 48.155 | 1.227 |
| 55 | 20 ms / H=55 | feasible | 0.505 | 2.140 | 73.616 | 1.228 |
| 60 | 20 ms / H=60 | feasible | 0.384 | 2.080 | 51.815 | 1.141 |
| 65 | 20 ms / H=65 | feasible | 0.674 | 2.320 | 64.043 | 1.235 |
| 70 | 20 ms / H=70 | feasible | 0.768 | 2.480 | 57.468 | 1.400 |
| 75 | 10 ms / H=75 | feasible | 0.853 | 2.490 | 99.693 | 0.902 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:early_abort_slow_convergence | - | - | 4.405 | 8.706 | 12.791 | 1.400 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.91s exceeded cutoff=2.90s |
| 10 | 10 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 14.731 | 35.680 | 64.827 | 1.400 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.91s exceeded cutoff=2.90s |
| 10 | 15 | 0.15 | aborted | failed:unexpected_error | - | - | 20.679 | 38.998 | 112.223 | 1.400 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 10 | 20 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 23.575 | 41.222 | 88.690 | 1.388 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.91s exceeded cutoff=2.90s |
| 10 | 25 | 0.25 | aborted | failed:unexpected_error | - | - | 31.109 | 64.501 | 110.365 | 1.532 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.532m exceeded limit=1.400m |
| 10 | 30 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 37.873 | 63.615 | 106.542 | 1.233 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.91s exceeded cutoff=2.90s |
| 10 | 35 | 0.35 | aborted | failed:unexpected_error | - | - | 37.168 | 51.581 | 59.200 | 1.400 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 10 | 40 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 71.130 | 137.890 | 219.105 | 1.400 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 45 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 85.046 | 157.581 | 189.650 | 1.400 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 50 | 0.50 | aborted | failed:unexpected_error | - | - | 66.123 | 120.717 | 184.080 | 1.400 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 10 | 55 | 0.55 | aborted | failed:early_abort_slow_convergence | - | - | 75.864 | 137.074 | 243.634 | 1.399 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 60 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 44.231 | 85.664 | 123.130 | 1.400 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 65 | 0.65 | aborted | failed:early_abort_slow_convergence | - | - | 66.017 | 105.871 | 187.334 | 1.400 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.91s exceeded cutoff=2.90s |
| 10 | 70 | 0.70 | aborted | failed:unexpected_error | - | - | 85.302 | 137.755 | 162.825 | 1.400 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 10 | 75 | 0.75 | success | feasible | 0.853 | 2.490 | 34.533 | 99.693 | 241.895 | 0.902 | 80.0 | none | - |
| 20 | 5 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 4.792 | 9.221 | 15.103 | 1.400 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.92s exceeded cutoff=2.90s |
| 20 | 10 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 10.416 | 17.967 | 24.738 | 1.400 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.92s exceeded cutoff=2.90s |
| 20 | 15 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 17.705 | 29.684 | 36.883 | 1.366 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 20 | 20 | 0.40 | aborted | failed:unexpected_error | - | - | 22.146 | 42.245 | 49.775 | 1.400 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.400m exceeded limit=1.400m |
| 20 | 25 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 33.422 | 58.024 | 68.672 | 1.400 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 20 | 30 | 0.60 | aborted | failed:unexpected_error | - | - | 32.919 | 48.186 | 64.511 | 1.400 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 20 | 35 | 0.70 | aborted | failed:unexpected_error | - | - | 40.397 | 92.285 | 94.805 | 1.430 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.430m exceeded limit=1.400m |
| 20 | 40 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 54.523 | 86.538 | 141.375 | 1.336 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 20 | 45 | 0.90 | success | feasible | 0.263 | 1.900 | 11.098 | 45.259 | 119.350 | 0.629 | 80.0 | none | - |
| 20 | 50 | 1 | success | feasible | 0.389 | 2.100 | 11.703 | 48.155 | 87.158 | 1.227 | 80.0 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.505 | 2.140 | 18.921 | 73.616 | 163.767 | 1.228 | 80.0 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.384 | 2.080 | 12.739 | 51.815 | 121.640 | 1.141 | 79.8 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.674 | 2.320 | 15.594 | 64.043 | 97.707 | 1.235 | 54.6 | none | - |
| 20 | 70 | 1.40 | success | feasible | 0.768 | 2.480 | 13.336 | 57.468 | 174.073 | 1.400 | 80.0 | none | - |
| 20 | 75 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 72.057 | 86.944 | 148.033 | 1.400 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.92s exceeded cutoff=2.90s |
| 30 | 5 | 0.15 | aborted | failed:unexpected_error | - | - | 7.074 | 15.739 | 23.898 | 1.400 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.400m exceeded limit=1.400m |
| 30 | 10 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 11.690 | 23.537 | 47.075 | 1.378 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.91s exceeded cutoff=2.90s |
| 30 | 15 | 0.45 | aborted | failed:unexpected_error | - | - | 33.229 | 65.938 | 72.173 | 1.513 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.513m exceeded limit=1.400m |
| 30 | 20 | 0.60 | aborted | failed:unexpected_error | - | - | 39.707 | 83.766 | 122.247 | 1.400 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 30 | 25 | 0.75 | aborted | failed:unexpected_error | - | - | 38.446 | 68.184 | 71.453 | 1.526 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.526m exceeded limit=1.400m |
| 30 | 30 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 42.758 | 104.023 | 183.470 | 0.806 | 77.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 35 | 1.05 | success | feasible | 0.189 | 2.040 | 9.001 | 34.526 | 58.571 | 1.142 | 65.8 | none | - |
| 30 | 40 | 1.20 | success | feasible | 0.553 | 2.340 | 10.489 | 36.767 | 68.247 | 1.288 | 57.6 | none | - |
| 30 | 45 | 1.35 | success | feasible | 0.811 | 2.730 | 19.785 | 72.675 | 162.538 | 1.282 | 49.3 | none | - |
| 30 | 50 | 1.50 | aborted | failed:unexpected_error | - | - | 46.263 | 61.116 | 88.711 | 1.400 | 28.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 30 | 55 | 1.65 | aborted | failed:early_abort_slow_convergence | - | - | 47.737 | 59.995 | 94.516 | 1.343 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 60 | 1.80 | aborted | failed:unexpected_error | - | 2.790 | 56.825 | 152.312 | 508.694 | 1.407 | 49.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.407m exceeded limit=1.400m |
| 30 | 65 | 1.95 | aborted | failed:unexpected_error | - | - | 70.503 | 127.448 | 189.180 | 1.424 | 44.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.424m exceeded limit=1.400m |
| 30 | 70 | 2.10 | aborted | failed:unexpected_error | - | - | 37.683 | 94.952 | 108.070 | 1.447 | 52.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.447m exceeded limit=1.400m |
| 30 | 75 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 167.615 | 314.617 | 340.078 | 1.400 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 40 | 5 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 7.953 | 11.550 | 17.737 | 1.397 | 69.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.92s exceeded cutoff=2.90s |
| 40 | 10 | 0.40 | aborted | failed:unexpected_error | - | - | 31.591 | 57.298 | 65.451 | 1.587 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.587m exceeded limit=1.400m |
| 40 | 15 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 41.354 | 79.775 | 96.374 | 1.397 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.92s exceeded cutoff=2.90s |
| 40 | 20 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 32.708 | 44.017 | 53.515 | 1.255 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.92s exceeded cutoff=2.90s |
| 40 | 25 | 1 | success | feasible | 0.176 | 1.800 | 18.274 | 68.676 | 115.613 | 0.693 | 74.9 | none | - |
| 40 | 30 | 1.20 | success | feasible | 0.421 | 2.200 | 14.482 | 52.110 | 129.567 | 1.180 | 69.5 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.653 | 2.440 | 27.694 | 83.815 | 157.360 | 0.972 | 61.7 | none | - |
| 40 | 40 | 1.60 | aborted | failed:early_abort_slow_convergence | - | - | 64.366 | 89.584 | 107.189 | 1.400 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.92s exceeded cutoff=2.90s |
| 40 | 45 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 115.193 | 165.856 | 174.778 | 1.281 | 65.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 50 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 79.601 | 94.658 | 129.210 | 1.189 | 75.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.92s exceeded cutoff=2.90s |
| 40 | 55 | 2.20 | aborted | failed:early_abort_slow_convergence | - | - | 135.827 | 187.627 | 261.602 | 0.722 | 38.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 60 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 155.471 | 210.350 | 366.614 | 0.154 | 20.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 65 | 2.60 | aborted | failed:early_abort_slow_convergence | - | - | 126.149 | 197.025 | 230.810 | 1.400 | 25.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 70 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 112.313 | 134.561 | 167.589 | 1.400 | 28.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 75 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 125.925 | 155.268 | 186.408 | 1.400 | 36.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.92s exceeded cutoff=2.90s |
| 50 | 5 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 10.287 | 17.087 | 21.033 | 1.380 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.90s |
| 50 | 10 | 0.50 | aborted | failed:unexpected_error | - | - | 29.529 | 61.754 | 75.743 | 1.400 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 50 | 15 | 0.75 | aborted | failed:unexpected_error | - | - | 38.974 | 120.922 | 144.717 | 1.561 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.561m exceeded limit=1.400m |
| 50 | 20 | 1 | success | feasible | 0.034 | 1.800 | 10.714 | 33.963 | 57.441 | 0.779 | 60.1 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.400 | 2.150 | 19.379 | 70.651 | 129.870 | 1.135 | 51.1 | none | - |
| 50 | 30 | 1.50 | aborted | failed:unexpected_error | - | - | 49.156 | 60.234 | 62.623 | 1.400 | 19.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 50 | 35 | 1.75 | aborted | failed:early_abort_slow_convergence | - | - | 87.410 | 144.961 | 165.662 | 1.340 | 48.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 40 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 110.781 | 201.670 | 294.720 | 1.230 | 40.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 45 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 78.450 | 101.520 | 171.884 | 0.554 | 32.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.90s |
| 50 | 50 | 2.50 | aborted | failed:early_abort_slow_convergence | - | - | 87.561 | 106.213 | 153.654 | 0.566 | 16.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.90s |
| 50 | 55 | 2.75 | aborted | failed:early_abort_slow_convergence | - | - | 98.253 | 130.651 | 179.131 | 1.400 | 20.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.90s |
| 50 | 60 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 97.567 | 125.744 | 160.140 | 1.400 | 28.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.90s |
| 50 | 65 | 3.25 | aborted | failed:early_abort_slow_convergence | - | - | 112.919 | 142.131 | 191.797 | 1.400 | 28.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.90s |
| 50 | 70 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 111.666 | 135.942 | 180.491 | 1.400 | 26.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 75 | 3.75 | aborted | failed:early_abort_slow_convergence | - | - | 152.013 | 238.613 | 275.346 | 1.400 | 19.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 60 | 5 | 0.30 | aborted | failed:unexpected_error | - | - | 15.387 | 38.569 | 70.639 | 1.556 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.556m exceeded limit=1.400m |
| 60 | 10 | 0.60 | aborted | failed:unexpected_error | - | - | 43.054 | 103.360 | 119.569 | 1.628 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.628m exceeded limit=1.400m |
| 60 | 15 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 28.232 | 48.234 | 53.153 | 1.228 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 20 | 1.20 | success | feasible | 0.363 | 2.220 | 13.139 | 46.597 | 90.465 | 1.264 | 55.4 | none | - |
| 60 | 25 | 1.50 | aborted | failed:unexpected_error | - | 2.460 | 20.412 | 51.858 | 83.127 | 1.410 | 44.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.410m exceeded limit=1.400m |
| 60 | 30 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 79.222 | 126.075 | 167.154 | 1.399 | 49.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 35 | 2.10 | success | incomplete_hold | - | 2.940 | 34.646 | 68.504 | 117.294 | 1.362 | 47.1 | none | - |
| 60 | 40 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 110.014 | 168.058 | 189.971 | 1.151 | 21.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 45 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 119.704 | 163.033 | 190.373 | 1.400 | 17.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 50 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 95.444 | 115.299 | 280.269 | 1.400 | 25.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.90s |
| 60 | 55 | 3.30 | aborted | failed:early_abort_slow_convergence | - | - | 151.543 | 204.081 | 270.088 | 1.400 | 25.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 60 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 109.437 | 125.688 | 159.031 | 1.400 | 19.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.90s |
| 60 | 65 | 3.90 | aborted | failed:early_abort_slow_convergence | - | - | 111.153 | 130.049 | 171.879 | 1.400 | 20.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 70 | 4.20 | aborted | failed:early_abort_slow_convergence | - | - | 79.259 | 129.369 | 161.517 | 1.400 | 20.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.74s exceeded cutoff=3.20s |
| 60 | 75 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 133.152 | 165.243 | 231.072 | 1.400 | 30.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.90s |
| 70 | 5 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 16.006 | 26.773 | 27.025 | 1.400 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.90s |
| 70 | 10 | 0.70 | aborted | failed:unexpected_error | - | - | 28.146 | 43.995 | 57.176 | 1.900 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.900m exceeded limit=1.400m |
| 70 | 15 | 1.05 | success | feasible | 0.711 | 2.800 | 20.021 | 62.917 | 120.622 | 0.628 | 61.6 | none | - |
| 70 | 20 | 1.40 | aborted | failed:unexpected_error | - | 2.170 | 43.991 | 125.605 | 300.288 | 1.417 | 42.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.417m exceeded limit=1.400m |
| 70 | 25 | 1.75 | aborted | failed:unexpected_error | - | 2.940 | 40.146 | 96.518 | 119.586 | 1.405 | 44.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.405m exceeded limit=1.400m |
| 70 | 30 | 2.10 | success | feasible | 0.795 | 2.870 | 44.877 | 84.797 | 106.926 | 1.400 | 48.5 | none | - |
| 70 | 35 | 2.45 | aborted | failed:early_abort_slow_convergence | - | - | 97.665 | 116.701 | 137.419 | 0.026 | 7.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.90s |
| 70 | 40 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 140.451 | 273.333 | 281.097 | 1.399 | 22.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.90s |
| 70 | 45 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 162.376 | 310.763 | 346.194 | 1.400 | 42.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.90s |
| 70 | 50 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 162.695 | 229.098 | 332.273 | 1.400 | 22.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 55 | 3.85 | aborted | failed:early_abort_slow_convergence | - | - | 152.775 | 184.376 | 222.100 | 1.400 | 19.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.90s |
| 70 | 60 | 4.20 | aborted | failed:early_abort_slow_convergence | - | - | 181.688 | 285.641 | 479.867 | 1.400 | 24.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.90s |
| 70 | 65 | 4.55 | aborted | failed:early_abort_slow_convergence | - | - | 184.071 | 222.959 | 404.907 | 1.400 | 26.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.90s |
| 70 | 70 | 4.90 | aborted | failed:early_abort_slow_convergence | - | - | 186.633 | 225.174 | 235.965 | 1.400 | 25.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.90s |
| 70 | 75 | 5.25 | aborted | failed:early_abort_slow_convergence | - | - | 322.228 | 402.852 | 534.858 | 1.317 | 24.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 5 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 20.691 | 32.227 | 46.167 | 1.359 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 10 | 0.80 | aborted | failed:unexpected_error | - | - | 58.993 | 90.642 | 97.104 | 1.438 | 79.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.438m exceeded limit=1.400m |
| 80 | 15 | 1.20 | success | feasible | 0.368 | 2.240 | 13.720 | 38.850 | 68.824 | 1.262 | 49.9 | none | - |
| 80 | 20 | 1.60 | aborted | failed:early_abort_slow_convergence | - | - | 50.908 | 92.545 | 129.448 | 0.928 | 37.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 25 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 55.560 | 80.566 | 111.744 | 0.906 | 36.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 30 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 137.648 | 269.232 | 300.563 | 1.294 | 37.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 35 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 138.360 | 238.596 | 240.020 | 1.076 | 31.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.90s |
| 80 | 40 | 3.20 | aborted | failed:early_abort_slow_convergence | - | - | 212.047 | 445.728 | 470.664 | 1.400 | 38.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 45 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 223.409 | 487.760 | 545.227 | 1.400 | 32.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 50 | 4 | aborted | failed:early_abort_slow_convergence | - | - | 299.325 | 465.732 | 559.622 | 1.400 | 16.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 55 | 4.40 | aborted | failed:early_abort_slow_convergence | - | - | 203.436 | 388.281 | 542.751 | 1.387 | 21.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.90s |
| 80 | 60 | 4.80 | aborted | failed:early_abort_slow_convergence | - | - | 328.516 | 629.055 | 663.000 | 1.400 | 25.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 65 | 5.20 | aborted | failed:early_abort_slow_convergence | - | - | 521.856 | 1489.479 | 2183.531 | 1.375 | 24.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 70 | 5.60 | aborted | failed:early_abort_slow_convergence | - | - | 618.659 | 1471.948 | 1696.680 | 1.400 | 21.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 75 | 6 | aborted | failed:unexpected_error | - | - | 324.772 | 1052.227 | 1105.365 | 1.552 | 18.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.552m exceeded limit=1.400m |
| 90 | 5 | 0.45 | aborted | failed:unexpected_error | - | - | 30.754 | 53.261 | 57.542 | 1.656 | 71.9 | unexpected_error | early_abort_cart_limit: cart_pos=1.656m exceeded limit=1.400m |
| 90 | 10 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 49.680 | 83.902 | 109.064 | 0.933 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 15 | 1.35 | aborted | failed:unexpected_error | - | 2.430 | 27.587 | 80.347 | 159.367 | 1.437 | 39.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.437m exceeded limit=1.400m |
| 90 | 20 | 1.80 | aborted | failed:unexpected_error | - | 2.880 | 36.715 | 87.673 | 129.550 | 1.456 | 31.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.456m exceeded limit=1.400m |
| 90 | 25 | 2.25 | success | feasible | 0.689 | 2.790 | 40.471 | 101.320 | 181.560 | 1.150 | 29.5 | none | - |
| 90 | 30 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 143.507 | 273.700 | 275.051 | 1.055 | 33.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.90s |
| 90 | 35 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 208.059 | 313.951 | 360.784 | 1.400 | 37.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 40 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 260.298 | 447.632 | 969.456 | 1.400 | 37.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 45 | 4.05 | aborted | failed:early_abort_slow_convergence | - | - | 174.960 | 229.031 | 361.955 | 1.400 | 38.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.90s |
| 90 | 50 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 408.111 | 581.245 | 694.468 | 1.169 | 24.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 55 | 4.95 | aborted | failed:early_abort_slow_convergence | - | - | 350.284 | 725.657 | 889.932 | 1.400 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.90s |
| 90 | 60 | 5.40 | aborted | failed:early_abort_slow_convergence | - | - | 665.695 | 1044.794 | 1068.160 | 1.400 | 26.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.80s |
| 90 | 65 | 5.85 | aborted | failed:unexpected_error | - | - | 299.897 | 366.469 | 387.981 | 1.400 | 15.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 90 | 70 | 6.30 | aborted | failed:unexpected_error | - | - | 410.112 | 1394.496 | 1413.775 | 1.400 | 19.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 90 | 75 | 6.75 | aborted | failed:unexpected_error | - | - | 428.915 | 965.318 | 1014.949 | 1.400 | 25.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 100 | 5 | 0.50 | aborted | failed:unexpected_error | - | - | 29.004 | 46.150 | 47.159 | 1.553 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.553m exceeded limit=1.400m |
| 100 | 10 | 1 | aborted | failed:unexpected_error | - | - | 44.380 | 74.892 | 81.518 | 1.400 | 70.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.400m exceeded limit=1.400m |
| 100 | 15 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 62.465 | 88.693 | 111.671 | 1.258 | 35.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 20 | 2 | aborted | failed:unexpected_error | - | 2.700 | 35.775 | 82.782 | 124.402 | 1.478 | 38.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.478m exceeded limit=1.400m |
| 100 | 25 | 2.50 | aborted | failed:early_abort_slow_convergence | - | - | 109.865 | 220.295 | 225.160 | 1.296 | 23.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.90s |
| 100 | 30 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 226.388 | 389.922 | 419.045 | 1.396 | 26.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 35 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 210.094 | 462.806 | 507.269 | 1.400 | 43.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 40 | 4 | aborted | failed:early_abort_slow_convergence | - | - | 228.437 | 382.421 | 394.573 | 1.400 | 22.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.90s |
| 100 | 45 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 449.523 | 1131.529 | 1686.607 | 1.145 | 26.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 50 | 5 | aborted | failed:early_abort_slow_convergence | - | - | 419.336 | 692.333 | 777.819 | 1.400 | 25.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.90s |
| 100 | 55 | 5.50 | aborted | failed:unexpected_error | - | - | 232.986 | 325.721 | 400.658 | 1.400 | 16.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 100 | 60 | 6 | aborted | failed:unexpected_error | - | - | 321.574 | 784.589 | 786.760 | 1.400 | 17.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 100 | 65 | 6.50 | aborted | failed:unexpected_error | - | - | 417.430 | 492.066 | 499.121 | 1.400 | 18.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 100 | 70 | 7 | aborted | failed:unexpected_error | - | - | 194.263 | 448.253 | 467.552 | 2.019 | 23.8 | unexpected_error | early_abort_cart_limit: cart_pos=2.019m exceeded limit=1.400m |
| 100 | 75 | 7.50 | aborted | failed:early_abort_slow_convergence | - | - | 442.901 | 934.668 | 1032.479 | 1.400 | 66.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.90s |
