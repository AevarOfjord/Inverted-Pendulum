# Control-Interval Sweep Summary for 4 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 22 / 21 / 19
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 50 ms / H=20
- Feasibility context: feasible
- Control interval: 50 ms, Horizon: 20 (1 s)
- Score: 0.053
- Convergence time: 1.800 s
- Avg / P95 / Max solve: 12.130 / 37.560 / 55.551 ms
- Cart max displacement: 0.779 m
- Max force: 60.1 N

## Why This Won

- Ranked from 19 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 60 ms / H=20 with max solve time 41.891 ms.
- Smallest cart displacement among converged rows: 70 ms / H=15 with cart max 0.628 m.
- Feasible coverage is 0.127 of the explored grid; relaxed-feasible coverage is 0.127.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 ms / H=20 | feasible | 0.053 | 1.800 | 12.130 | 37.560 | 55.551 | 0.779 | 60.1 |
| 2 | 40 ms / H=25 | feasible | 0.103 | 1.800 | 14.403 | 54.454 | 70.337 | 0.693 | 74.9 |
| 3 | 30 ms / H=35 | feasible | 0.233 | 2.040 | 10.882 | 46.354 | 64.946 | 1.140 | 65.8 |
| 4 | 20 ms / H=45 | feasible | 0.278 | 1.900 | 13.453 | 52.496 | 97.290 | 0.630 | 80.0 |
| 5 | 50 ms / H=25 | feasible | 0.283 | 2.150 | 12.011 | 40.625 | 64.519 | 1.139 | 51.9 |
| 6 | 60 ms / H=20 | feasible | 0.311 | 2.220 | 10.045 | 28.764 | 41.891 | 1.293 | 55.4 |
| 7 | 20 ms / H=50 | feasible | 0.344 | 2.100 | 11.206 | 42.692 | 101.696 | 1.227 | 80.0 |
| 8 | 80 ms / H=15 | feasible | 0.367 | 2.240 | 14.719 | 44.240 | 66.262 | 1.223 | 50.5 |

## Failure / Exclusion Breakdown

- `failed_run`: 128
- `nonfinite_convergence`: 1
- `incomplete_hold`: 2
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 19

## Best By Specialty

- Fastest convergence: 50 ms / H=20 (1.800 s)
- Lowest P95 solve time: 60 ms / H=20 (28.764 ms)
- Smallest cart displacement: 70 ms / H=15 (0.628 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=45 | feasible | 0.278 | 1.900 | 52.496 | 0.630 |
| 30 | 30 ms / H=35 | feasible | 0.233 | 2.040 | 46.354 | 1.140 |
| 40 | 40 ms / H=25 | feasible | 0.103 | 1.800 | 54.454 | 0.693 |
| 50 | 50 ms / H=20 | feasible | 0.053 | 1.800 | 37.560 | 0.779 |
| 60 | 60 ms / H=20 | feasible | 0.311 | 2.220 | 28.764 | 1.293 |
| 70 | 70 ms / H=15 | feasible | 0.650 | 2.800 | 70.551 | 0.628 |
| 80 | 80 ms / H=15 | feasible | 0.367 | 2.240 | 44.240 | 1.223 |
| 90 | 90 ms / H=25 | feasible | 0.678 | 2.790 | 174.745 | 1.257 |
| 100 | 100 ms / H=15 | incomplete_hold | - | 2.500 | 121.901 | 1.108 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 15 | 80 ms / H=15 | feasible | 0.367 | 2.240 | 44.240 | 1.223 |
| 20 | 50 ms / H=20 | feasible | 0.053 | 1.800 | 37.560 | 0.779 |
| 25 | 40 ms / H=25 | feasible | 0.103 | 1.800 | 54.454 | 0.693 |
| 30 | 40 ms / H=30 | feasible | 0.372 | 2.200 | 60.835 | 1.187 |
| 35 | 30 ms / H=35 | feasible | 0.233 | 2.040 | 46.354 | 1.140 |
| 40 | 30 ms / H=40 | feasible | 0.633 | 2.400 | 69.582 | 1.339 |
| 45 | 20 ms / H=45 | feasible | 0.278 | 1.900 | 52.496 | 0.630 |
| 50 | 20 ms / H=50 | feasible | 0.344 | 2.100 | 42.692 | 1.227 |
| 55 | 20 ms / H=55 | feasible | 0.639 | 2.260 | 80.669 | 1.291 |
| 60 | 20 ms / H=60 | feasible | 0.372 | 2.080 | 56.999 | 1.150 |
| 65 | 20 ms / H=65 | feasible | 0.711 | 2.320 | 97.055 | 1.254 |
| 70 | 20 ms / H=70 | feasible | 0.806 | 2.480 | 120.068 | 1.344 |
| 75 | 40 ms / H=75 | nonfinite_convergence | - | - | 154.501 | 1.500 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 17.521 | 39.832 | 70.624 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 14.449 | 23.962 | 79.807 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.23s exceeded cutoff=3.22s |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 20.816 | 31.492 | 39.452 | 1.454 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 28.071 | 44.360 | 138.557 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 52.800 | 110.509 | 155.464 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 66.387 | 120.561 | 177.624 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 35 | 0.35 | aborted | failed:slow_convergence | - | - | 63.168 | 94.844 | 138.941 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 40 | 0.40 | aborted | failed:slow_convergence | - | - | 70.300 | 123.143 | 177.574 | 1.405 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 45 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 85.631 | 135.089 | 180.502 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 50 | 0.50 | aborted | failed:slow_convergence | - | - | 127.999 | 255.962 | 438.440 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.23s exceeded cutoff=3.22s |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 124.260 | 185.796 | 290.999 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 60 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 122.644 | 186.233 | 312.946 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 65 | 0.65 | aborted | failed:track_limit_exceeded | - | - | 91.194 | 154.536 | 422.502 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 70 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 131.110 | 225.339 | 291.770 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 75 | 0.75 | aborted | failed:slow_convergence | - | - | 94.427 | 181.644 | 233.386 | 1.412 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 6.290 | 13.244 | 20.576 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 17.147 | 27.878 | 48.967 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 15 | 0.30 | aborted | failed:slow_convergence | - | - | 28.408 | 47.084 | 97.500 | 1.405 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 20 | 20 | 0.40 | aborted | failed:slow_convergence | - | - | 38.296 | 61.241 | 105.000 | 1.492 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 46.407 | 76.901 | 85.471 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 56.830 | 85.506 | 90.081 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 61.713 | 115.886 | 152.703 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 40 | 0.80 | aborted | failed:slow_convergence | - | - | 55.145 | 81.690 | 123.468 | 1.311 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 20 | 45 | 0.90 | success | feasible | 0.278 | 1.900 | 13.453 | 52.496 | 97.290 | 0.630 | 80.0 | none | - |
| 20 | 50 | 1 | success | feasible | 0.344 | 2.100 | 11.206 | 42.692 | 101.696 | 1.227 | 80.0 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.639 | 2.260 | 19.409 | 80.669 | 187.373 | 1.291 | 80.0 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.372 | 2.080 | 12.972 | 56.999 | 101.726 | 1.150 | 78.5 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.711 | 2.320 | 25.523 | 97.055 | 287.872 | 1.254 | 52.8 | none | - |
| 20 | 70 | 1.40 | success | feasible | 0.806 | 2.480 | 29.637 | 120.068 | 249.587 | 1.344 | 80.0 | none | - |
| 20 | 75 | 1.50 | aborted | failed:slow_convergence | - | - | 85.624 | 136.084 | 173.858 | 1.500 | 79.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 22.807 | 69.744 | 137.830 | 1.567 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.567m exceeded limit=1.500m |
| 30 | 10 | 0.30 | aborted | failed:slow_convergence | - | - | 17.985 | 31.552 | 41.110 | 1.337 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 35.278 | 63.191 | 69.031 | 1.662 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.662m exceeded limit=1.500m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 29.323 | 59.540 | 93.141 | 1.567 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.567m exceeded limit=1.500m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 39.053 | 55.524 | 84.405 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 30 | 30 | 0.90 | aborted | failed:slow_convergence | - | - | 31.956 | 54.275 | 59.917 | 0.806 | 77.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 35 | 1.05 | success | feasible | 0.233 | 2.040 | 10.882 | 46.354 | 64.946 | 1.140 | 65.8 | none | - |
| 30 | 40 | 1.20 | success | feasible | 0.633 | 2.400 | 17.666 | 69.582 | 108.461 | 1.339 | 57.8 | none | - |
| 30 | 45 | 1.35 | success | feasible | 0.856 | 3.420 | 25.687 | 96.825 | 181.256 | 1.276 | 51.8 | none | - |
| 30 | 50 | 1.50 | aborted | failed:slow_convergence | - | - | 70.994 | 93.263 | 133.166 | 1.500 | 44.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 30 | 55 | 1.65 | aborted | failed:slow_convergence | - | - | 79.535 | 98.381 | 136.410 | 1.432 | 78.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.06s exceeded cutoff=3.04s |
| 30 | 60 | 1.80 | aborted | failed:slow_convergence | - | - | 90.918 | 120.194 | 173.892 | 1.500 | 79.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 65 | 1.95 | aborted | failed:track_limit_exceeded | - | 3.660 | 58.965 | 141.872 | 209.763 | 1.516 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.516m exceeded limit=1.500m |
| 30 | 70 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 30.937 | 113.305 | 117.334 | 1.575 | 52.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.575m exceeded limit=1.500m |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 121.548 | 193.108 | 402.802 | 0.762 | 55.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 13.604 | 21.841 | 34.862 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.04s |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 31.619 | 65.088 | 88.540 | 1.517 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.517m exceeded limit=1.500m |
| 40 | 15 | 0.60 | aborted | failed:slow_convergence | - | - | 56.142 | 92.075 | 122.905 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 20 | 0.80 | aborted | failed:slow_convergence | - | - | 53.864 | 70.073 | 109.146 | 1.299 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 25 | 1 | success | feasible | 0.103 | 1.800 | 14.403 | 54.454 | 70.337 | 0.693 | 74.9 | none | - |
| 40 | 30 | 1.20 | success | feasible | 0.372 | 2.200 | 13.705 | 60.835 | 83.762 | 1.187 | 69.6 | none | - |
| 40 | 35 | 1.40 | aborted | failed:track_limit_exceeded | - | 2.720 | 61.260 | 125.839 | 159.494 | 1.634 | 59.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.634m exceeded limit=1.500m |
| 40 | 40 | 1.60 | aborted | failed:slow_convergence | - | - | 112.587 | 159.745 | 191.511 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 45 | 1.80 | aborted | failed:slow_convergence | - | - | 118.074 | 149.201 | 181.689 | 1.365 | 65.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 130.711 | 168.594 | 186.086 | 1.260 | 72.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.04s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 146.124 | 173.572 | 244.289 | 0.841 | 40.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 162.509 | 209.492 | 241.552 | 0.028 | 20.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 167.278 | 191.931 | 230.856 | 1.499 | 23.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 187.616 | 226.620 | 477.670 | 1.498 | 27.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 75 | 3 | success | nonfinite_convergence | - | - | 110.170 | 154.501 | 191.414 | 1.500 | 35.8 | none | - |
| 50 | 5 | 0.25 | aborted | failed:slow_convergence | - | - | 15.626 | 27.433 | 34.169 | 1.466 | 66.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.05s exceeded cutoff=3.04s |
| 50 | 10 | 0.50 | aborted | failed:slow_convergence | - | - | 37.552 | 60.353 | 66.693 | 1.461 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 43.844 | 61.808 | 89.730 | 1.505 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.505m exceeded limit=1.500m |
| 50 | 20 | 1 | success | feasible | 0.053 | 1.800 | 12.130 | 37.560 | 55.551 | 0.779 | 60.1 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.283 | 2.150 | 12.011 | 40.625 | 64.519 | 1.139 | 51.9 | none | - |
| 50 | 30 | 1.50 | aborted | failed:slow_convergence | - | - | 77.793 | 97.525 | 105.481 | 1.500 | 33.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | 3.100 | 54.990 | 118.707 | 153.192 | 1.522 | 44.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.522m exceeded limit=1.500m |
| 50 | 40 | 2 | aborted | failed:slow_convergence | - | - | 111.107 | 151.953 | 178.126 | 1.324 | 50.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 121.176 | 164.867 | 190.625 | 0.675 | 34.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 128.188 | 159.801 | 192.754 | 0.416 | 15.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 146.904 | 186.065 | 200.664 | 1.499 | 22.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 158.746 | 204.310 | 233.422 | 1.500 | 29.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.22s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 169.906 | 202.498 | 236.626 | 1.500 | 28.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 183.503 | 223.199 | 270.853 | 1.500 | 26.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 205.414 | 232.531 | 360.935 | 1.500 | 19.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 60 | 5 | 0.30 | aborted | failed:slow_convergence | - | - | 14.588 | 23.525 | 27.108 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 47.033 | 70.910 | 120.946 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 60 | 15 | 0.90 | aborted | failed:slow_convergence | - | - | 37.562 | 64.485 | 90.784 | 1.323 | 79.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 20 | 1.20 | success | feasible | 0.311 | 2.220 | 10.045 | 28.764 | 41.891 | 1.293 | 55.4 | none | - |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | 2.580 | 41.869 | 90.682 | 135.788 | 1.537 | 44.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.537m exceeded limit=1.500m |
| 60 | 30 | 1.80 | aborted | failed:slow_convergence | - | - | 86.498 | 133.786 | 166.455 | 1.484 | 55.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 91.803 | 118.399 | 126.657 | 1.500 | 47.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 112.621 | 158.069 | 191.710 | 1.249 | 22.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 131.917 | 168.566 | 191.419 | 1.499 | 17.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 143.565 | 189.994 | 219.942 | 1.500 | 25.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 170.886 | 214.912 | 219.939 | 1.500 | 24.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 170.526 | 195.554 | 204.851 | 1.500 | 20.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 65 | 3.90 | aborted | failed:slow_convergence | - | - | 192.283 | 243.946 | 267.018 | 1.500 | 20.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 70 | 4.20 | aborted | failed:slow_convergence | - | - | 207.290 | 261.938 | 275.942 | 1.500 | 22.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 218.795 | 254.940 | 348.375 | 1.500 | 27.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 25.955 | 41.203 | 48.788 | 1.604 | 78.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.604m exceeded limit=1.500m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 42.803 | 91.740 | 96.938 | 1.765 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.765m exceeded limit=1.500m |
| 70 | 15 | 1.05 | success | feasible | 0.650 | 2.800 | 21.921 | 70.551 | 93.805 | 0.628 | 61.6 | none | - |
| 70 | 20 | 1.40 | aborted | failed:track_limit_exceeded | - | 2.240 | 47.477 | 106.328 | 171.072 | 1.617 | 39.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.617m exceeded limit=1.500m |
| 70 | 25 | 1.75 | aborted | failed:slow_convergence | - | - | 101.332 | 154.732 | 166.821 | 1.493 | 42.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 120.900 | 172.166 | 207.758 | 1.454 | 45.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 35 | 2.45 | aborted | failed:slow_convergence | - | - | 169.889 | 262.385 | 368.418 | 1.384 | 23.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.04s |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 197.272 | 440.870 | 488.232 | 1.500 | 22.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 287.922 | 491.918 | 596.370 | 1.500 | 28.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 409.080 | 637.060 | 706.186 | 1.500 | 22.8 | slow_convergence | early_abort_slow_convergence: sim_time=4.97s exceeded cutoff=3.40s |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 225.706 | 269.804 | 303.901 | 1.500 | 20.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 60 | 4.20 | success | feasible | 0.967 | 6.510 | 104.975 | 289.426 | 347.729 | 1.500 | 46.5 | none | - |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 286.526 | 371.764 | 396.354 | 1.500 | 27.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 323.030 | 405.083 | 671.684 | 1.499 | 27.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 75 | 5.25 | aborted | failed:track_limit_exceeded | - | - | 214.445 | 452.553 | 904.111 | 1.500 | 24.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 80 | 5 | 0.40 | aborted | failed:slow_convergence | - | - | 27.976 | 43.276 | 49.530 | 1.447 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 10 | 0.80 | aborted | failed:slow_convergence | - | - | 45.128 | 72.084 | 80.809 | 1.346 | 76.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.22s |
| 80 | 15 | 1.20 | success | feasible | 0.367 | 2.240 | 14.719 | 44.240 | 66.262 | 1.223 | 50.5 | none | - |
| 80 | 20 | 1.60 | aborted | failed:track_limit_exceeded | - | 2.480 | 53.602 | 160.294 | 206.263 | 1.606 | 31.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.606m exceeded limit=1.500m |
| 80 | 25 | 2 | aborted | failed:slow_convergence | - | - | 83.262 | 103.438 | 111.350 | 0.906 | 36.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 30 | 2.40 | aborted | failed:slow_convergence | - | - | 183.307 | 337.743 | 404.532 | 1.500 | 55.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 194.742 | 360.173 | 383.475 | 1.093 | 31.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 251.139 | 470.418 | 511.284 | 1.500 | 27.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 45 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 242.362 | 295.007 | 312.276 | 1.500 | 16.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 80 | 50 | 4 | aborted | failed:slow_convergence | - | - | 268.235 | 491.120 | 511.950 | 1.500 | 21.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 416.418 | 596.402 | 649.215 | 1.500 | 20.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.92s exceeded cutoff=3.40s |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 384.521 | 677.667 | 732.943 | 1.500 | 25.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 818.510 | 1526.175 | 1835.779 | 1.500 | 24.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 70 | 5.60 | aborted | failed:track_limit_exceeded | - | - | 619.206 | 758.172 | 802.445 | 1.500 | 16.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 80 | 75 | 6 | aborted | failed:track_limit_exceeded | - | - | 676.743 | 1753.291 | 2038.580 | 1.568 | 19.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.568m exceeded limit=1.500m |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 97.076 | 184.654 | 209.663 | 1.732 | 69.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.732m exceeded limit=1.500m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 52.594 | 73.656 | 75.438 | 2.176 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.176m exceeded limit=1.500m |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | 2.340 | 44.832 | 124.733 | 170.827 | 1.706 | 39.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.706m exceeded limit=1.500m |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | 2.700 | 56.450 | 132.164 | 199.460 | 1.520 | 43.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.520m exceeded limit=1.500m |
| 90 | 25 | 2.25 | success | feasible | 0.678 | 2.790 | 87.999 | 174.745 | 255.902 | 1.257 | 29.5 | none | - |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 227.621 | 441.226 | 482.648 | 1.415 | 28.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 35 | 3.15 | success | feasible | 0.844 | 4.320 | 102.329 | 226.768 | 374.789 | 1.500 | 43.3 | none | - |
| 90 | 40 | 3.60 | aborted | failed:slow_convergence | - | - | 322.617 | 633.401 | 692.182 | 1.500 | 44.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 297.826 | 467.936 | 471.051 | 1.500 | 13.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 50 | 4.50 | aborted | failed:slow_convergence | - | - | 374.857 | 682.892 | 741.698 | 1.500 | 20.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 90 | 55 | 4.95 | aborted | failed:track_limit_exceeded | - | - | 323.581 | 404.751 | 416.708 | 1.500 | 21.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 926.362 | 1696.537 | 1743.715 | 1.500 | 19.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 504.398 | 651.507 | 665.036 | 1.500 | 14.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 70 | 6.30 | aborted | failed:slow_convergence | - | - | 838.633 | 1983.633 | 2349.444 | 1.500 | 36.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 795.693 | 1749.276 | 2223.703 | 1.499 | 41.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 24.306 | 61.270 | 76.262 | 2.072 | 52.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.072m exceeded limit=1.500m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 70.263 | 107.405 | 120.858 | 1.500 | 70.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 15 | 1.50 | success | incomplete_hold | - | 2.500 | 34.665 | 121.901 | 136.359 | 1.108 | 45.7 | none | - |
| 100 | 20 | 2 | success | incomplete_hold | - | 2.700 | 58.695 | 118.822 | 152.478 | 1.032 | 38.6 | none | - |
| 100 | 25 | 2.50 | aborted | failed:slow_convergence | - | - | 183.358 | 312.300 | 358.613 | 1.500 | 34.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 244.449 | 495.429 | 528.477 | 1.483 | 26.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 289.681 | 553.857 | 618.483 | 1.500 | 42.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 40 | 4 | aborted | failed:slow_convergence | - | - | 178.722 | 430.234 | 487.862 | 1.500 | 23.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 375.984 | 707.299 | 920.632 | 1.375 | 20.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 536.751 | 1121.896 | 1189.646 | 1.500 | 26.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 240.380 | 504.304 | 550.010 | 1.602 | 15.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.602m exceeded limit=1.500m |
| 100 | 60 | 6 | aborted | failed:slow_convergence | - | - | 605.622 | 1316.743 | 1426.011 | 1.500 | 19.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 65 | 6.50 | aborted | failed:slow_convergence | - | - | 610.151 | 1249.282 | 1312.368 | 1.500 | 43.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 70 | 7 | aborted | failed:track_limit_exceeded | - | - | 380.997 | 880.269 | 917.778 | 2.000 | 24.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.000m exceeded limit=1.500m |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 778.412 | 1689.135 | 2034.195 | 1.500 | 27.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
