# Control-Interval Sweep Summary for 4 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 24 / 22 / 21
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 50 ms / H=20
- Feasibility context: feasible
- Control interval: 50 ms, Horizon: 20 (1 s)
- Score: 0.062
- Convergence time: 1.800 s
- Avg / P95 / Max solve: 10.460 / 31.152 / 50.702 ms
- Cart max displacement: 0.779 m
- Max force: 60.1 N

## Why This Won

- Ranked from 21 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 60 ms / H=20 with max solve time 48.102 ms.
- Smallest cart displacement among converged rows: 70 ms / H=15 with cart max 0.628 m.
- Feasible coverage is 0.140 of the explored grid; relaxed-feasible coverage is 0.140.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 ms / H=20 | feasible | 0.062 | 1.800 | 10.460 | 31.152 | 50.702 | 0.779 | 60.1 |
| 2 | 40 ms / H=25 | feasible | 0.092 | 1.800 | 11.880 | 40.130 | 60.386 | 0.693 | 74.9 |
| 3 | 30 ms / H=35 | feasible | 0.195 | 2.040 | 8.369 | 32.716 | 55.368 | 1.142 | 65.8 |
| 4 | 20 ms / H=45 | feasible | 0.280 | 1.900 | 11.058 | 40.960 | 100.033 | 0.629 | 80.0 |
| 5 | 50 ms / H=25 | feasible | 0.305 | 2.150 | 12.347 | 43.030 | 60.481 | 1.135 | 51.1 |
| 6 | 60 ms / H=20 | feasible | 0.330 | 2.220 | 9.923 | 33.311 | 48.102 | 1.264 | 55.4 |
| 7 | 80 ms / H=15 | feasible | 0.350 | 2.240 | 12.882 | 33.675 | 78.357 | 1.262 | 49.9 |
| 8 | 20 ms / H=60 | feasible | 0.395 | 2.080 | 11.274 | 51.159 | 74.965 | 1.141 | 79.8 |

## Failure / Exclusion Breakdown

- `failed_run`: 126
- `nonfinite_convergence`: 2
- `incomplete_hold`: 1
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 21

## Best By Specialty

- Fastest convergence: 50 ms / H=20 (1.800 s)
- Lowest P95 solve time: 50 ms / H=20 (31.152 ms)
- Smallest cart displacement: 70 ms / H=15 (0.628 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=75 | feasible | 0.825 | 2.490 | 62.479 | 0.902 |
| 20 | 20 ms / H=45 | feasible | 0.280 | 1.900 | 40.960 | 0.629 |
| 30 | 30 ms / H=35 | feasible | 0.195 | 2.040 | 32.716 | 1.142 |
| 40 | 40 ms / H=25 | feasible | 0.092 | 1.800 | 40.130 | 0.693 |
| 50 | 50 ms / H=20 | feasible | 0.062 | 1.800 | 31.152 | 0.779 |
| 60 | 60 ms / H=20 | feasible | 0.330 | 2.220 | 33.311 | 1.264 |
| 70 | 70 ms / H=15 | feasible | 0.660 | 2.800 | 39.205 | 0.628 |
| 80 | 80 ms / H=15 | feasible | 0.350 | 2.240 | 33.675 | 1.262 |
| 90 | 90 ms / H=25 | feasible | 0.745 | 2.790 | 118.725 | 1.150 |
| 100 | 100 ms / H=25 | feasible | 0.785 | 3.300 | 118.326 | 1.296 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 15 | 80 ms / H=15 | feasible | 0.350 | 2.240 | 33.675 | 1.262 |
| 20 | 50 ms / H=20 | feasible | 0.062 | 1.800 | 31.152 | 0.779 |
| 25 | 40 ms / H=25 | feasible | 0.092 | 1.800 | 40.130 | 0.693 |
| 30 | 40 ms / H=30 | feasible | 0.415 | 2.200 | 48.306 | 1.180 |
| 35 | 30 ms / H=35 | feasible | 0.195 | 2.040 | 32.716 | 1.142 |
| 40 | 30 ms / H=40 | feasible | 0.525 | 2.340 | 34.234 | 1.288 |
| 45 | 20 ms / H=45 | feasible | 0.280 | 1.900 | 40.960 | 0.629 |
| 50 | 20 ms / H=50 | feasible | 0.400 | 2.100 | 45.370 | 1.227 |
| 55 | 20 ms / H=55 | feasible | 0.450 | 2.140 | 47.476 | 1.228 |
| 60 | 20 ms / H=60 | feasible | 0.395 | 2.080 | 51.159 | 1.141 |
| 65 | 20 ms / H=65 | feasible | 0.655 | 2.320 | 60.070 | 1.235 |
| 70 | 20 ms / H=70 | feasible | 0.775 | 2.480 | 73.631 | 1.400 |
| 75 | 10 ms / H=75 | feasible | 0.825 | 2.490 | 62.479 | 0.902 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:early_abort_slow_convergence | - | - | 4.256 | 7.201 | 11.955 | 1.400 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 10 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 8.430 | 13.884 | 20.272 | 1.400 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 15 | 0.15 | aborted | failed:unexpected_error | - | - | 12.533 | 18.395 | 53.801 | 1.400 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 10 | 20 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 20.865 | 34.598 | 43.557 | 1.388 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 25 | 0.25 | aborted | failed:unexpected_error | - | - | 19.017 | 31.475 | 76.240 | 1.532 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.532m exceeded limit=1.400m |
| 10 | 30 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 35.193 | 58.207 | 67.155 | 1.233 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 35 | 0.35 | aborted | failed:unexpected_error | - | - | 34.126 | 50.021 | 68.549 | 1.400 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 10 | 40 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 44.950 | 75.964 | 96.104 | 1.400 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 45 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 50.638 | 82.691 | 110.050 | 1.400 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 50 | 0.50 | aborted | failed:unexpected_error | - | - | 59.419 | 106.982 | 127.957 | 1.400 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 10 | 55 | 0.55 | aborted | failed:early_abort_slow_convergence | - | - | 60.527 | 102.602 | 119.206 | 1.399 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 60 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 43.766 | 75.266 | 116.411 | 1.400 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 65 | 0.65 | aborted | failed:early_abort_slow_convergence | - | - | 62.158 | 98.445 | 138.214 | 1.400 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 70 | 0.70 | aborted | failed:unexpected_error | - | - | 83.593 | 126.722 | 164.544 | 1.400 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 10 | 75 | 0.75 | success | feasible | 0.825 | 2.490 | 20.717 | 62.479 | 140.974 | 0.902 | 80.0 | none | - |
| 20 | 5 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 4.312 | 8.614 | 10.399 | 1.400 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 20 | 10 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 10.216 | 15.929 | 25.333 | 1.400 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 20 | 15 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 17.607 | 30.306 | 37.066 | 1.366 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 20 | 20 | 0.40 | aborted | failed:unexpected_error | - | - | 20.742 | 36.749 | 42.082 | 1.400 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.400m exceeded limit=1.400m |
| 20 | 25 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 32.772 | 55.766 | 62.216 | 1.400 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 20 | 30 | 0.60 | aborted | failed:unexpected_error | - | - | 31.226 | 47.646 | 64.762 | 1.400 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 20 | 35 | 0.70 | aborted | failed:unexpected_error | - | - | 37.984 | 68.400 | 76.225 | 1.430 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.430m exceeded limit=1.400m |
| 20 | 40 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 33.394 | 45.528 | 53.999 | 1.336 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 20 | 45 | 0.90 | success | feasible | 0.280 | 1.900 | 11.058 | 40.960 | 100.033 | 0.629 | 80.0 | none | - |
| 20 | 50 | 1 | success | feasible | 0.400 | 2.100 | 11.224 | 45.370 | 64.783 | 1.227 | 80.0 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.450 | 2.140 | 11.539 | 47.476 | 77.620 | 1.228 | 80.0 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.395 | 2.080 | 11.274 | 51.159 | 74.965 | 1.141 | 79.8 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.655 | 2.320 | 14.865 | 60.070 | 82.519 | 1.235 | 54.6 | none | - |
| 20 | 70 | 1.40 | success | feasible | 0.775 | 2.480 | 15.431 | 73.631 | 125.581 | 1.400 | 80.0 | none | - |
| 20 | 75 | 1.50 | aborted | failed:unexpected_error | - | - | 63.138 | 92.027 | 112.077 | 1.400 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 30 | 5 | 0.15 | aborted | failed:unexpected_error | - | - | 5.399 | 10.347 | 11.141 | 1.400 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.400m exceeded limit=1.400m |
| 30 | 10 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 10.924 | 18.853 | 25.999 | 1.378 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 15 | 0.45 | aborted | failed:unexpected_error | - | - | 19.780 | 36.241 | 38.154 | 1.513 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.513m exceeded limit=1.400m |
| 30 | 20 | 0.60 | aborted | failed:unexpected_error | - | - | 23.933 | 34.738 | 38.107 | 1.400 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 30 | 25 | 0.75 | aborted | failed:unexpected_error | - | - | 30.382 | 52.352 | 55.553 | 1.526 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.526m exceeded limit=1.400m |
| 30 | 30 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 19.618 | 34.828 | 60.519 | 0.806 | 77.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 35 | 1.05 | success | feasible | 0.195 | 2.040 | 8.369 | 32.716 | 55.368 | 1.142 | 65.8 | none | - |
| 30 | 40 | 1.20 | success | feasible | 0.525 | 2.340 | 9.153 | 34.234 | 49.348 | 1.288 | 57.6 | none | - |
| 30 | 45 | 1.35 | success | feasible | 0.725 | 2.730 | 11.976 | 42.060 | 73.834 | 1.282 | 49.3 | none | - |
| 30 | 50 | 1.50 | aborted | failed:unexpected_error | - | - | 40.878 | 45.769 | 49.323 | 1.400 | 28.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 30 | 55 | 1.65 | aborted | failed:early_abort_slow_convergence | - | - | 47.760 | 56.639 | 63.842 | 1.343 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 60 | 1.80 | aborted | failed:unexpected_error | - | 2.790 | 35.935 | 103.689 | 146.818 | 1.407 | 49.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.407m exceeded limit=1.400m |
| 30 | 65 | 1.95 | aborted | failed:unexpected_error | - | - | 67.410 | 97.503 | 119.385 | 1.424 | 44.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.424m exceeded limit=1.400m |
| 30 | 70 | 2.10 | aborted | failed:unexpected_error | - | - | 20.736 | 62.457 | 69.935 | 1.447 | 52.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.447m exceeded limit=1.400m |
| 30 | 75 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 103.520 | 175.312 | 188.673 | 1.400 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 40 | 5 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 8.261 | 13.446 | 17.045 | 1.397 | 69.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 10 | 0.40 | aborted | failed:unexpected_error | - | - | 21.805 | 44.480 | 46.340 | 1.587 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.587m exceeded limit=1.400m |
| 40 | 15 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 33.507 | 55.294 | 67.854 | 1.397 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 20 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 30.674 | 41.889 | 49.488 | 1.255 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 25 | 1 | success | feasible | 0.092 | 1.800 | 11.880 | 40.130 | 60.386 | 0.693 | 74.9 | none | - |
| 40 | 30 | 1.20 | success | feasible | 0.415 | 2.200 | 12.947 | 48.306 | 79.008 | 1.180 | 69.5 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.635 | 2.440 | 17.968 | 58.951 | 79.981 | 0.972 | 61.7 | none | - |
| 40 | 40 | 1.60 | aborted | failed:unexpected_error | - | 3.320 | 39.804 | 92.409 | 166.052 | 1.404 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.404m exceeded limit=1.400m |
| 40 | 45 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 69.397 | 77.374 | 85.178 | 1.281 | 65.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 50 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 76.655 | 86.433 | 103.861 | 1.189 | 75.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 55 | 2.20 | aborted | failed:early_abort_slow_convergence | - | - | 87.470 | 96.247 | 107.659 | 0.722 | 38.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.80s exceeded cutoff=3.79s |
| 40 | 60 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 92.616 | 103.759 | 105.299 | 0.154 | 20.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 65 | 2.60 | aborted | failed:early_abort_slow_convergence | - | - | 100.712 | 112.286 | 141.755 | 1.400 | 25.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 70 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 106.837 | 116.290 | 122.760 | 1.400 | 28.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 75 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 118.859 | 133.507 | 161.123 | 1.400 | 36.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.32s exceeded cutoff=3.32s |
| 50 | 5 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 8.830 | 16.088 | 17.172 | 1.380 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 10 | 0.50 | aborted | failed:unexpected_error | - | - | 24.447 | 37.609 | 38.509 | 1.400 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 50 | 15 | 0.75 | aborted | failed:unexpected_error | - | - | 17.704 | 40.872 | 43.871 | 1.561 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.561m exceeded limit=1.400m |
| 50 | 20 | 1 | success | feasible | 0.062 | 1.800 | 10.460 | 31.152 | 50.702 | 0.779 | 60.1 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.305 | 2.150 | 12.347 | 43.030 | 60.481 | 1.135 | 51.1 | none | - |
| 50 | 30 | 1.50 | aborted | failed:unexpected_error | - | - | 47.512 | 54.305 | 61.014 | 1.400 | 19.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 50 | 35 | 1.75 | aborted | failed:early_abort_slow_convergence | - | - | 52.715 | 75.665 | 78.439 | 1.340 | 48.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 40 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 67.021 | 98.334 | 148.776 | 1.230 | 40.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 45 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 70.205 | 79.228 | 111.709 | 0.554 | 32.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 50 | 2.50 | success | nonfinite_convergence | - | - | 76.505 | 104.015 | 122.066 | 0.566 | 16.7 | none | - |
| 50 | 55 | 2.75 | success | nonfinite_convergence | - | - | 77.663 | 106.886 | 138.542 | 1.400 | 21.2 | none | - |
| 50 | 60 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 96.451 | 114.649 | 125.442 | 1.400 | 28.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 65 | 3.25 | aborted | failed:early_abort_slow_convergence | - | - | 100.429 | 115.120 | 121.249 | 1.400 | 28.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 70 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 111.705 | 123.133 | 153.654 | 1.400 | 26.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 75 | 3.75 | aborted | failed:early_abort_slow_convergence | - | - | 121.905 | 143.930 | 157.363 | 1.400 | 19.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 60 | 5 | 0.30 | aborted | failed:unexpected_error | - | - | 8.577 | 14.066 | 17.144 | 1.556 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.556m exceeded limit=1.400m |
| 60 | 10 | 0.60 | aborted | failed:unexpected_error | - | - | 18.483 | 34.902 | 42.923 | 1.628 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.628m exceeded limit=1.400m |
| 60 | 15 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 19.860 | 37.070 | 45.717 | 1.228 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 20 | 1.20 | success | feasible | 0.330 | 2.220 | 9.923 | 33.311 | 48.102 | 1.264 | 55.4 | none | - |
| 60 | 25 | 1.50 | aborted | failed:unexpected_error | - | 2.460 | 24.042 | 72.893 | 121.162 | 1.410 | 44.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.410m exceeded limit=1.400m |
| 60 | 30 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 47.689 | 66.648 | 76.257 | 1.399 | 49.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 35 | 2.10 | success | incomplete_hold | - | 2.940 | 44.553 | 83.783 | 123.899 | 1.362 | 47.1 | none | - |
| 60 | 40 | 2.40 | success | feasible | 0.895 | 4.380 | 48.284 | 106.449 | 153.102 | 1.151 | 47.2 | none | - |
| 60 | 45 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 76.727 | 88.375 | 139.264 | 1.400 | 17.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 50 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 84.947 | 100.205 | 103.262 | 1.400 | 25.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 55 | 3.30 | aborted | failed:early_abort_slow_convergence | - | - | 90.600 | 105.095 | 114.436 | 1.400 | 25.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 60 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 103.257 | 120.234 | 126.093 | 1.400 | 19.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 65 | 3.90 | aborted | failed:early_abort_slow_convergence | - | - | 112.566 | 129.616 | 131.967 | 1.400 | 20.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 70 | 4.20 | aborted | failed:early_abort_slow_convergence | - | - | 119.357 | 141.325 | 151.334 | 1.400 | 20.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 75 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 138.770 | 170.234 | 186.437 | 1.400 | 30.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.96s exceeded cutoff=3.94s |
| 70 | 5 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 15.583 | 23.095 | 25.884 | 1.400 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 10 | 0.70 | aborted | failed:unexpected_error | - | - | 25.752 | 42.414 | 54.840 | 1.900 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.900m exceeded limit=1.400m |
| 70 | 15 | 1.05 | success | feasible | 0.660 | 2.800 | 12.821 | 39.205 | 59.410 | 0.628 | 61.6 | none | - |
| 70 | 20 | 1.40 | aborted | failed:unexpected_error | - | 2.170 | 23.929 | 59.779 | 74.282 | 1.417 | 42.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.417m exceeded limit=1.400m |
| 70 | 25 | 1.75 | aborted | failed:unexpected_error | - | 2.940 | 40.043 | 83.275 | 95.156 | 1.405 | 44.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.405m exceeded limit=1.400m |
| 70 | 30 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 72.238 | 92.718 | 96.428 | 1.400 | 48.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 35 | 2.45 | aborted | failed:early_abort_slow_convergence | - | - | 92.550 | 104.705 | 111.101 | 0.026 | 7.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 40 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 124.504 | 254.295 | 262.049 | 1.399 | 22.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 45 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 139.601 | 292.789 | 295.482 | 1.400 | 42.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 50 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 127.682 | 156.000 | 182.757 | 1.400 | 22.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 55 | 3.85 | aborted | failed:early_abort_slow_convergence | - | - | 141.647 | 167.086 | 202.063 | 1.400 | 19.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 60 | 4.20 | aborted | failed:early_abort_slow_convergence | - | - | 157.539 | 242.615 | 292.572 | 1.400 | 25.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.18s exceeded cutoff=3.94s |
| 70 | 65 | 4.55 | aborted | failed:early_abort_slow_convergence | - | - | 168.171 | 197.876 | 208.769 | 1.400 | 26.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 70 | 4.90 | aborted | failed:early_abort_slow_convergence | - | - | 153.172 | 206.856 | 219.165 | 1.400 | 25.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 75 | 5.25 | aborted | failed:early_abort_slow_convergence | - | - | 196.327 | 231.143 | 255.198 | 1.317 | 24.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 5 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 14.948 | 22.927 | 23.909 | 1.359 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 10 | 0.80 | aborted | failed:unexpected_error | - | - | 31.830 | 48.591 | 54.513 | 1.438 | 79.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.438m exceeded limit=1.400m |
| 80 | 15 | 1.20 | success | feasible | 0.350 | 2.240 | 12.882 | 33.675 | 78.357 | 1.262 | 49.9 | none | - |
| 80 | 20 | 1.60 | aborted | failed:early_abort_slow_convergence | - | - | 49.755 | 94.957 | 104.233 | 0.928 | 37.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 25 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 51.062 | 62.397 | 63.859 | 0.906 | 36.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 30 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 86.589 | 167.770 | 178.972 | 1.294 | 37.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 35 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 121.920 | 230.985 | 233.099 | 1.076 | 31.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 40 | 3.20 | aborted | failed:early_abort_slow_convergence | - | - | 137.091 | 262.771 | 266.981 | 1.400 | 38.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 45 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 145.369 | 293.056 | 298.248 | 1.400 | 32.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 50 | 4 | aborted | failed:early_abort_slow_convergence | - | - | 169.882 | 333.387 | 335.774 | 1.400 | 16.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 55 | 4.40 | aborted | failed:early_abort_slow_convergence | - | - | 185.560 | 380.929 | 553.394 | 1.387 | 21.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 60 | 4.80 | aborted | failed:unexpected_error | - | - | 341.062 | 812.428 | 921.022 | 1.400 | 25.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 80 | 65 | 5.20 | aborted | failed:early_abort_slow_convergence | - | - | 291.285 | 760.432 | 855.313 | 1.375 | 24.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 70 | 5.60 | aborted | failed:early_abort_slow_convergence | - | - | 310.591 | 645.719 | 734.406 | 1.400 | 21.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 75 | 6 | aborted | failed:early_abort_slow_convergence | - | - | 313.535 | 959.954 | 1005.265 | 1.400 | 18.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 90 | 5 | 0.45 | aborted | failed:unexpected_error | - | - | 21.713 | 36.090 | 39.207 | 1.656 | 71.9 | unexpected_error | early_abort_cart_limit: cart_pos=1.656m exceeded limit=1.400m |
| 90 | 10 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 31.413 | 47.905 | 59.547 | 0.933 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.87s exceeded cutoff=3.79s |
| 90 | 15 | 1.35 | aborted | failed:unexpected_error | - | 2.430 | 20.455 | 59.166 | 65.997 | 1.437 | 39.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.437m exceeded limit=1.400m |
| 90 | 20 | 1.80 | aborted | failed:unexpected_error | - | 2.880 | 57.669 | 128.817 | 184.374 | 1.456 | 31.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.456m exceeded limit=1.400m |
| 90 | 25 | 2.25 | success | feasible | 0.745 | 2.790 | 55.650 | 118.725 | 190.217 | 1.150 | 29.5 | none | - |
| 90 | 30 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 136.961 | 256.290 | 265.684 | 1.055 | 33.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 35 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 122.952 | 173.265 | 189.497 | 1.400 | 37.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 40 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 156.656 | 306.468 | 339.384 | 1.400 | 37.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 45 | 4.05 | aborted | failed:early_abort_slow_convergence | - | - | 148.740 | 199.984 | 207.600 | 1.400 | 38.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 50 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 253.604 | 362.214 | 387.759 | 1.169 | 24.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 55 | 4.95 | aborted | failed:unexpected_error | - | - | 431.951 | 1053.775 | 1325.116 | 1.400 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 90 | 60 | 5.40 | aborted | failed:early_abort_slow_convergence | - | - | 621.903 | 961.344 | 1003.877 | 1.400 | 26.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 65 | 5.85 | aborted | failed:unexpected_error | - | - | 277.193 | 348.762 | 357.744 | 1.400 | 15.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 90 | 70 | 6.30 | aborted | failed:unexpected_error | - | - | 418.701 | 1038.718 | 1082.876 | 1.400 | 19.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 90 | 75 | 6.75 | aborted | failed:unexpected_error | - | - | 413.587 | 961.012 | 1009.701 | 1.400 | 25.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 100 | 5 | 0.50 | aborted | failed:unexpected_error | - | - | 20.524 | 32.186 | 32.838 | 1.553 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.553m exceeded limit=1.400m |
| 100 | 10 | 1 | aborted | failed:unexpected_error | - | - | 40.430 | 64.892 | 71.778 | 1.400 | 70.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.400m exceeded limit=1.400m |
| 100 | 15 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 54.838 | 84.424 | 88.092 | 1.258 | 35.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 20 | 2 | aborted | failed:unexpected_error | - | 2.700 | 33.269 | 69.815 | 98.759 | 1.478 | 38.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.478m exceeded limit=1.400m |
| 100 | 25 | 2.50 | success | feasible | 0.785 | 3.300 | 58.486 | 118.326 | 228.816 | 1.296 | 23.4 | none | - |
| 100 | 30 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 137.765 | 263.739 | 271.559 | 1.396 | 26.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 35 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 135.555 | 291.079 | 304.730 | 1.400 | 43.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 40 | 4 | aborted | failed:early_abort_slow_convergence | - | - | 216.019 | 363.459 | 419.243 | 1.400 | 22.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 45 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 373.256 | 766.685 | 777.326 | 1.145 | 33.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.80s exceeded cutoff=3.79s |
| 100 | 50 | 5 | aborted | failed:early_abort_slow_convergence | - | - | 305.380 | 637.208 | 687.968 | 1.400 | 25.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 55 | 5.50 | aborted | failed:unexpected_error | - | - | 229.342 | 312.515 | 325.630 | 1.400 | 16.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 100 | 60 | 6 | aborted | failed:unexpected_error | - | - | 308.612 | 653.607 | 754.313 | 1.400 | 17.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 100 | 65 | 6.50 | aborted | failed:unexpected_error | - | - | 264.817 | 331.695 | 341.812 | 1.400 | 18.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 100 | 70 | 7 | aborted | failed:unexpected_error | - | - | 186.639 | 373.049 | 465.765 | 2.019 | 23.8 | unexpected_error | early_abort_cart_limit: cart_pos=2.019m exceeded limit=1.400m |
| 100 | 75 | 7.50 | aborted | failed:unexpected_error | - | - | 369.597 | 903.809 | 1005.459 | 2.216 | 66.6 | unexpected_error | early_abort_cart_limit: cart_pos=-2.216m exceeded limit=1.400m |
