# Control-Interval Sweep Summary for 4 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 22 / 21 / 21
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 50 ms / H=20
- Feasibility context: feasible
- Control interval: 50 ms, Horizon: 20 (1 s)
- Score: 0.033
- Convergence time: 1.800 s
- Avg / P95 / Max solve: 10.274 / 34.840 / 108.579 ms
- Cart max displacement: 0.779 m
- Max force: 60.1 N

## Why This Won

- Ranked from 21 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 50 ms / H=25 with max solve time 98.802 ms.
- Smallest cart displacement among converged rows: 70 ms / H=15 with cart max 0.628 m.
- Feasible coverage is 0.140 of the explored grid; relaxed-feasible coverage is 0.140.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 ms / H=20 | feasible | 0.033 | 1.800 | 10.274 | 34.840 | 108.579 | 0.779 | 60.1 |
| 2 | 40 ms / H=25 | feasible | 0.062 | 1.800 | 12.045 | 38.950 | 151.782 | 0.693 | 74.9 |
| 3 | 30 ms / H=35 | feasible | 0.180 | 2.040 | 8.831 | 31.697 | 99.054 | 1.142 | 65.8 |
| 4 | 20 ms / H=45 | feasible | 0.235 | 1.900 | 11.566 | 42.892 | 120.300 | 0.629 | 80.0 |
| 5 | 50 ms / H=25 | feasible | 0.275 | 2.150 | 12.365 | 41.800 | 98.802 | 1.135 | 51.1 |
| 6 | 60 ms / H=20 | feasible | 0.315 | 2.220 | 10.257 | 32.248 | 103.567 | 1.264 | 55.4 |
| 7 | 20 ms / H=50 | feasible | 0.325 | 2.100 | 11.076 | 40.427 | 125.817 | 1.227 | 80.0 |
| 8 | 20 ms / H=60 | feasible | 0.365 | 2.080 | 11.724 | 50.300 | 133.413 | 1.141 | 79.8 |

## Failure / Exclusion Breakdown

- `failed_run`: 128
- `nonfinite_convergence`: 1
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 21

## Best By Specialty

- Fastest convergence: 50 ms / H=20 (1.800 s)
- Lowest P95 solve time: 30 ms / H=35 (31.697 ms)
- Smallest cart displacement: 70 ms / H=15 (0.628 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=75 | feasible | 0.825 | 2.490 | 116.730 | 0.902 |
| 20 | 20 ms / H=45 | feasible | 0.235 | 1.900 | 42.892 | 0.629 |
| 30 | 30 ms / H=35 | feasible | 0.180 | 2.040 | 31.697 | 1.142 |
| 40 | 40 ms / H=25 | feasible | 0.062 | 1.800 | 38.950 | 0.693 |
| 50 | 50 ms / H=20 | feasible | 0.033 | 1.800 | 34.840 | 0.779 |
| 60 | 60 ms / H=20 | feasible | 0.315 | 2.220 | 32.248 | 1.264 |
| 70 | 70 ms / H=15 | feasible | 0.720 | 2.800 | 82.190 | 0.628 |
| 80 | 80 ms / H=15 | feasible | 0.410 | 2.240 | 83.462 | 1.262 |
| 90 | 90 ms / H=25 | feasible | 0.805 | 2.790 | 205.919 | 1.150 |
| 100 | 100 ms / H=20 | failed:track_limit_exceeded | - | 2.700 | 148.457 | 1.478 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 20 ms / H=5 | nonfinite_convergence | - | - | 48.338 | 1.400 |
| 15 | 80 ms / H=15 | feasible | 0.410 | 2.240 | 83.462 | 1.262 |
| 20 | 50 ms / H=20 | feasible | 0.033 | 1.800 | 34.840 | 0.779 |
| 25 | 40 ms / H=25 | feasible | 0.062 | 1.800 | 38.950 | 0.693 |
| 30 | 40 ms / H=30 | feasible | 0.385 | 2.200 | 50.007 | 1.180 |
| 35 | 30 ms / H=35 | feasible | 0.180 | 2.040 | 31.697 | 1.142 |
| 40 | 30 ms / H=40 | feasible | 0.600 | 2.340 | 65.411 | 1.288 |
| 45 | 20 ms / H=45 | feasible | 0.235 | 1.900 | 42.892 | 0.629 |
| 50 | 20 ms / H=50 | feasible | 0.325 | 2.100 | 40.427 | 1.227 |
| 55 | 20 ms / H=55 | feasible | 0.405 | 2.140 | 43.721 | 1.228 |
| 60 | 20 ms / H=60 | feasible | 0.365 | 2.080 | 50.300 | 1.141 |
| 65 | 20 ms / H=65 | feasible | 0.655 | 2.320 | 104.156 | 1.235 |
| 70 | 20 ms / H=70 | feasible | 0.775 | 2.480 | 147.765 | 1.400 |
| 75 | 10 ms / H=75 | feasible | 0.825 | 2.490 | 116.730 | 0.902 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:slow_convergence | - | - | 7.922 | 18.089 | 84.975 | 1.400 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 14.199 | 23.651 | 91.085 | 1.400 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 15 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 22.513 | 34.353 | 105.093 | 1.400 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 10 | 20 | 0.20 | aborted | failed:slow_convergence | - | - | 37.977 | 80.767 | 131.940 | 1.388 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 35.537 | 81.959 | 152.904 | 1.532 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.532m exceeded limit=1.400m |
| 10 | 30 | 0.30 | aborted | failed:slow_convergence | - | - | 66.302 | 134.758 | 171.502 | 1.233 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 35 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 64.372 | 117.398 | 139.133 | 1.400 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 10 | 40 | 0.40 | aborted | failed:slow_convergence | - | - | 89.859 | 170.720 | 302.802 | 1.400 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 45 | 0.45 | aborted | failed:slow_convergence | - | - | 94.562 | 165.186 | 236.963 | 1.400 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 50 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 109.292 | 202.425 | 266.369 | 1.400 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 10 | 55 | 0.55 | aborted | failed:slow_convergence | - | - | 116.121 | 215.923 | 340.924 | 1.399 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 60 | 0.60 | aborted | failed:slow_convergence | - | - | 80.242 | 166.665 | 264.170 | 1.400 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 65 | 0.65 | aborted | failed:slow_convergence | - | - | 114.907 | 199.015 | 338.656 | 1.400 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 70 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 152.112 | 262.479 | 356.202 | 1.400 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 10 | 75 | 0.75 | success | feasible | 0.825 | 2.490 | 39.902 | 116.730 | 438.588 | 0.902 | 80.0 | none | - |
| 20 | 5 | 0.10 | success | nonfinite_convergence | - | - | 21.949 | 48.338 | 116.355 | 1.400 | 80 | none | - |
| 20 | 10 | 0.20 | aborted | failed:slow_convergence | - | - | 19.521 | 35.657 | 108.057 | 1.400 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 35.204 | 77.970 | 129.132 | 1.400 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 38.781 | 64.113 | 153.048 | 1.400 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.400m exceeded limit=1.400m |
| 20 | 25 | 0.50 | aborted | failed:slow_convergence | - | - | 60.613 | 127.953 | 168.562 | 1.400 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 58.299 | 128.646 | 175.715 | 1.400 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 71.450 | 137.962 | 167.825 | 1.430 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.430m exceeded limit=1.400m |
| 20 | 40 | 0.80 | aborted | failed:slow_convergence | - | - | 99.911 | 198.645 | 290.247 | 1.336 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.16s exceeded cutoff=3.15s |
| 20 | 45 | 0.90 | success | feasible | 0.235 | 1.900 | 11.566 | 42.892 | 120.300 | 0.629 | 80.0 | none | - |
| 20 | 50 | 1 | success | feasible | 0.325 | 2.100 | 11.076 | 40.427 | 125.817 | 1.227 | 80.0 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.405 | 2.140 | 11.650 | 43.721 | 121.239 | 1.228 | 80.0 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.365 | 2.080 | 11.724 | 50.300 | 133.413 | 1.141 | 79.8 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.655 | 2.320 | 27.681 | 104.156 | 237.049 | 1.235 | 54.6 | none | - |
| 20 | 70 | 1.40 | success | feasible | 0.775 | 2.480 | 34.012 | 147.765 | 255.897 | 1.400 | 80.0 | none | - |
| 20 | 75 | 1.50 | aborted | failed:slow_convergence | - | - | 130.698 | 205.096 | 319.021 | 1.400 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 12.787 | 33.664 | 76.516 | 1.400 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.400m exceeded limit=1.400m |
| 30 | 10 | 0.30 | aborted | failed:slow_convergence | - | - | 22.357 | 46.962 | 98.433 | 1.378 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 41.806 | 87.768 | 114.535 | 1.513 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.513m exceeded limit=1.400m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 47.449 | 83.873 | 117.283 | 1.400 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 79.317 | 131.344 | 190.593 | 1.526 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.526m exceeded limit=1.400m |
| 30 | 30 | 0.90 | aborted | failed:slow_convergence | - | - | 36.941 | 74.581 | 123.828 | 0.806 | 77.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 35 | 1.05 | success | feasible | 0.180 | 2.040 | 8.831 | 31.697 | 99.054 | 1.142 | 65.8 | none | - |
| 30 | 40 | 1.20 | success | feasible | 0.600 | 2.340 | 18.356 | 65.411 | 176.890 | 1.288 | 57.6 | none | - |
| 30 | 45 | 1.35 | success | feasible | 0.815 | 2.730 | 21.906 | 87.384 | 201.618 | 1.282 | 49.3 | none | - |
| 30 | 50 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 77.376 | 131.357 | 141.064 | 1.400 | 28.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 30 | 55 | 1.65 | aborted | failed:slow_convergence | - | - | 87.206 | 151.728 | 182.008 | 1.343 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 60 | 1.80 | aborted | failed:track_limit_exceeded | - | 2.790 | 64.759 | 185.453 | 318.015 | 1.407 | 49.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.407m exceeded limit=1.400m |
| 30 | 65 | 1.95 | aborted | failed:track_limit_exceeded | - | - | 114.126 | 191.527 | 203.876 | 1.424 | 44.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.424m exceeded limit=1.400m |
| 30 | 70 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 41.064 | 122.286 | 164.076 | 1.447 | 52.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.447m exceeded limit=1.400m |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 194.179 | 368.267 | 417.348 | 1.400 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 15.572 | 23.425 | 84.692 | 1.397 | 69.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 64.492 | 152.342 | 153.970 | 1.587 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.587m exceeded limit=1.400m |
| 40 | 15 | 0.60 | aborted | failed:slow_convergence | - | - | 63.685 | 123.668 | 159.065 | 1.397 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 20 | 0.80 | aborted | failed:slow_convergence | - | - | 55.760 | 101.621 | 159.875 | 1.255 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 25 | 1 | success | feasible | 0.062 | 1.800 | 12.045 | 38.950 | 151.782 | 0.693 | 74.9 | none | - |
| 40 | 30 | 1.20 | success | feasible | 0.385 | 2.200 | 13.346 | 50.007 | 132.382 | 1.180 | 69.5 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.695 | 2.440 | 33.212 | 107.333 | 192.386 | 0.972 | 61.7 | none | - |
| 40 | 40 | 1.60 | aborted | failed:slow_convergence | - | - | 116.627 | 185.188 | 223.738 | 1.400 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 45 | 1.80 | aborted | failed:slow_convergence | - | - | 130.739 | 191.509 | 268.348 | 1.400 | 65.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.16s exceeded cutoff=3.15s |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 141.756 | 212.802 | 224.254 | 1.189 | 75.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 171.244 | 294.869 | 360.533 | 0.722 | 38.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 185.095 | 279.881 | 367.064 | 0.154 | 20.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 179.685 | 247.191 | 262.679 | 1.400 | 25.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 201.133 | 272.118 | 287.061 | 1.400 | 28.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 213.332 | 280.219 | 327.976 | 1.400 | 36.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 5 | 0.25 | aborted | failed:slow_convergence | - | - | 14.985 | 25.336 | 99.305 | 1.380 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 40.473 | 63.019 | 100.610 | 1.400 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 35.732 | 77.654 | 156.045 | 1.561 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.561m exceeded limit=1.400m |
| 50 | 20 | 1 | success | feasible | 0.033 | 1.800 | 10.274 | 34.840 | 108.579 | 0.779 | 60.1 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.275 | 2.150 | 12.365 | 41.800 | 98.802 | 1.135 | 51.1 | none | - |
| 50 | 30 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 85.796 | 149.435 | 171.728 | 1.400 | 19.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 50 | 35 | 1.75 | aborted | failed:slow_convergence | - | - | 98.574 | 165.373 | 187.702 | 1.340 | 48.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 40 | 2 | aborted | failed:slow_convergence | - | - | 121.985 | 204.942 | 323.166 | 1.230 | 40.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 125.560 | 190.425 | 221.085 | 0.554 | 32.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 153.587 | 224.015 | 248.595 | 0.566 | 16.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 163.268 | 221.854 | 241.415 | 1.400 | 20.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 172.595 | 240.791 | 249.992 | 1.400 | 28.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 180.573 | 243.485 | 249.356 | 1.400 | 28.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 205.478 | 282.777 | 335.558 | 1.400 | 26.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 222.990 | 281.190 | 290.846 | 1.400 | 19.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 14.596 | 28.084 | 42.109 | 1.556 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.556m exceeded limit=1.400m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 35.062 | 73.893 | 115.125 | 1.628 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.628m exceeded limit=1.400m |
| 60 | 15 | 0.90 | aborted | failed:slow_convergence | - | - | 37.332 | 82.521 | 113.318 | 1.228 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 20 | 1.20 | success | feasible | 0.315 | 2.220 | 10.257 | 32.248 | 103.567 | 1.264 | 55.4 | none | - |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | 2.460 | 37.221 | 97.387 | 165.543 | 1.410 | 44.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.410m exceeded limit=1.400m |
| 60 | 30 | 1.80 | aborted | failed:slow_convergence | - | - | 89.535 | 159.664 | 162.672 | 1.399 | 49.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 102.222 | 181.223 | 199.257 | 1.362 | 47.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 148.306 | 245.300 | 331.453 | 1.151 | 21.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 142.239 | 203.248 | 218.029 | 1.400 | 17.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 160.694 | 233.523 | 260.068 | 1.400 | 25.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.15s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 170.732 | 244.315 | 248.363 | 1.400 | 25.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 184.820 | 255.341 | 278.083 | 1.400 | 19.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 65 | 3.90 | aborted | failed:slow_convergence | - | - | 206.225 | 268.381 | 345.054 | 1.400 | 20.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 70 | 4.20 | aborted | failed:slow_convergence | - | - | 213.850 | 287.262 | 317.408 | 1.400 | 20.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 230.499 | 296.316 | 378.253 | 1.400 | 30.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.15s |
| 70 | 5 | 0.35 | aborted | failed:slow_convergence | - | - | 25.909 | 36.609 | 44.837 | 1.400 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 47.354 | 83.667 | 126.703 | 1.900 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.900m exceeded limit=1.400m |
| 70 | 15 | 1.05 | success | feasible | 0.720 | 2.800 | 24.208 | 82.190 | 149.630 | 0.628 | 61.6 | none | - |
| 70 | 20 | 1.40 | aborted | failed:track_limit_exceeded | - | 2.170 | 55.775 | 137.330 | 216.274 | 1.417 | 42.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.417m exceeded limit=1.400m |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | 2.940 | 57.536 | 138.245 | 195.327 | 1.405 | 44.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.405m exceeded limit=1.400m |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 131.335 | 199.683 | 232.444 | 1.400 | 48.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 35 | 2.45 | aborted | failed:slow_convergence | - | - | 201.999 | 322.478 | 377.549 | 0.026 | 7.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 221.457 | 479.539 | 501.979 | 1.399 | 22.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 288.198 | 572.882 | 579.875 | 1.400 | 42.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.15s |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 233.696 | 311.036 | 331.522 | 1.400 | 22.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 265.017 | 339.382 | 371.692 | 1.400 | 19.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 60 | 4.20 | aborted | failed:slow_convergence | - | - | 296.044 | 405.073 | 545.486 | 1.400 | 24.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 310.677 | 391.610 | 422.332 | 1.400 | 26.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 322.983 | 403.940 | 439.824 | 1.400 | 25.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 75 | 5.25 | aborted | failed:slow_convergence | - | - | 352.592 | 427.116 | 500.666 | 1.317 | 24.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 5 | 0.40 | aborted | failed:slow_convergence | - | - | 28.858 | 50.285 | 79.478 | 1.359 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 65.274 | 109.899 | 116.635 | 1.438 | 79.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.438m exceeded limit=1.400m |
| 80 | 15 | 1.20 | success | feasible | 0.410 | 2.240 | 23.731 | 83.462 | 138.355 | 1.262 | 49.9 | none | - |
| 80 | 20 | 1.60 | aborted | failed:slow_convergence | - | - | 83.685 | 153.262 | 235.056 | 0.928 | 37.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 25 | 2 | aborted | failed:slow_convergence | - | - | 91.846 | 163.429 | 182.921 | 0.906 | 36.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 30 | 2.40 | success | feasible | 0.785 | 3.200 | 53.766 | 148.117 | 175.924 | 1.294 | 37.8 | none | - |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 229.509 | 463.950 | 509.198 | 1.076 | 31.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 344.895 | 568.668 | 644.541 | 1.400 | 38.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.15s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 178.026 | 316.638 | 390.471 | 1.400 | 32.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 50 | 4 | aborted | failed:slow_convergence | - | - | 307.981 | 618.569 | 635.458 | 1.400 | 16.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 337.974 | 684.125 | 923.525 | 1.387 | 21.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 420.659 | 721.465 | 812.814 | 1.400 | 25.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 420.403 | 1664.925 | 1735.831 | 1.375 | 24.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.15s |
| 80 | 70 | 5.60 | aborted | failed:slow_convergence | - | - | 696.564 | 1612.052 | 1876.178 | 1.400 | 21.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 75 | 6 | aborted | failed:slow_convergence | - | - | 573.331 | 1792.183 | 1889.531 | 1.400 | 18.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 55.015 | 132.442 | 153.901 | 1.656 | 71.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.656m exceeded limit=1.400m |
| 90 | 10 | 0.90 | aborted | failed:slow_convergence | - | - | 60.292 | 132.004 | 204.757 | 0.933 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | 2.430 | 42.318 | 150.233 | 210.289 | 1.437 | 39.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.437m exceeded limit=1.400m |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | 2.880 | 66.616 | 155.621 | 268.405 | 1.456 | 31.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.456m exceeded limit=1.400m |
| 90 | 25 | 2.25 | success | feasible | 0.805 | 2.790 | 95.059 | 205.919 | 302.701 | 1.150 | 29.5 | none | - |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 252.393 | 495.266 | 590.381 | 1.055 | 33.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 35 | 3.15 | success | feasible | 0.835 | 4.140 | 74.451 | 171.283 | 226.747 | 1.400 | 38.1 | none | - |
| 90 | 40 | 3.60 | aborted | failed:slow_convergence | - | - | 293.517 | 576.433 | 697.627 | 1.400 | 37.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 45 | 4.05 | aborted | failed:slow_convergence | - | - | 324.276 | 511.363 | 841.858 | 1.400 | 38.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.15s |
| 90 | 50 | 4.50 | aborted | failed:slow_convergence | - | - | 473.043 | 696.238 | 732.218 | 1.169 | 24.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 587.950 | 1275.806 | 1400.820 | 1.400 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 1162.329 | 1830.005 | 1924.460 | 1.400 | 26.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 490.689 | 634.072 | 634.844 | 1.400 | 15.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 90 | 70 | 6.30 | aborted | failed:track_limit_exceeded | - | - | 748.345 | 1936.502 | 1977.620 | 1.400 | 19.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 90 | 75 | 6.75 | aborted | failed:track_limit_exceeded | - | - | 770.937 | 1726.379 | 1852.953 | 1.400 | 25.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 32.682 | 52.159 | 56.575 | 1.553 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.553m exceeded limit=1.400m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 71.551 | 111.900 | 121.702 | 1.400 | 70.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.400m exceeded limit=1.400m |
| 100 | 15 | 1.50 | aborted | failed:slow_convergence | - | - | 103.063 | 197.759 | 250.717 | 1.258 | 35.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 20 | 2 | aborted | failed:track_limit_exceeded | - | 2.700 | 60.196 | 148.457 | 223.423 | 1.478 | 38.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.478m exceeded limit=1.400m |
| 100 | 25 | 2.50 | aborted | failed:slow_convergence | - | - | 190.648 | 400.675 | 431.488 | 1.296 | 23.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 250.604 | 493.322 | 499.411 | 1.396 | 26.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 252.859 | 557.312 | 583.062 | 1.400 | 43.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 40 | 4 | aborted | failed:slow_convergence | - | - | 449.518 | 652.626 | 750.550 | 1.400 | 22.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.15s |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 363.352 | 1084.535 | 1095.700 | 1.145 | 26.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.15s |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 557.931 | 1154.602 | 1241.106 | 1.400 | 25.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 433.924 | 604.329 | 660.223 | 1.400 | 16.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 100 | 60 | 6 | aborted | failed:track_limit_exceeded | - | - | 567.320 | 1133.012 | 1305.248 | 1.400 | 17.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 486.479 | 633.766 | 656.479 | 1.400 | 18.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 100 | 70 | 7 | aborted | failed:track_limit_exceeded | - | - | 339.542 | 657.205 | 805.010 | 2.019 | 23.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.019m exceeded limit=1.400m |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 774.242 | 1597.399 | 1853.740 | 1.400 | 37.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
