# Control-Interval Sweep Summary for 4 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 20 / 20 / 16
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 30 ms / H=40
- Feasibility context: feasible
- Control interval: 30 ms, Horizon: 40 (1.20 s)
- Score: 0.127
- Convergence time: 2.190 s
- Avg / P95 / Max solve: 14.338 / 49.972 / 101.639 ms
- Cart max displacement: 1.187 m
- Max force: 36.5 N

## Why This Won

- Ranked from 16 scoreable candidates after `strict` filtering.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 60 ms / H=20 with max solve time 93.397 ms.
- Smallest cart displacement among converged rows: 90 ms / H=35 with cart max 0.613 m.
- Feasible coverage is 0.107 of the explored grid; relaxed-feasible coverage is 0.107.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 30 ms / H=40 | feasible | 0.127 | 2.190 | 14.338 | 49.972 | 101.639 | 1.187 | 36.5 |
| 2 | 50 ms / H=25 | feasible | 0.207 | 2.350 | 19.591 | 60.718 | 112.672 | 1.285 | 36.0 |
| 3 | 40 ms / H=30 | feasible | 0.213 | 2.240 | 21.782 | 66.792 | 133.603 | 1.267 | 48.7 |
| 4 | 20 ms / H=60 | feasible | 0.220 | 2.120 | 17.842 | 67.110 | 127.831 | 1.132 | 59.6 |
| 5 | 60 ms / H=20 | feasible | 0.233 | 2.400 | 15.831 | 50.083 | 93.397 | 1.367 | 46.2 |
| 6 | 20 ms / H=55 | feasible | 0.340 | 2.320 | 18.724 | 64.637 | 127.382 | 1.295 | 61.8 |
| 7 | 80 ms / H=30 | feasible | 0.413 | 3.120 | 63.073 | 120.191 | 176.262 | 1.069 | 25.6 |
| 8 | 70 ms / H=30 | feasible | 0.427 | 3.080 | 58.261 | 116.657 | 163.140 | 1.258 | 21.7 |

## Failure / Exclusion Breakdown

- `failed_run`: 130
- `nonfinite_convergence`: 0
- `incomplete_hold`: 4
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 16

## Best By Specialty

- Fastest convergence: 20 ms / H=60 (2.120 s)
- Lowest P95 solve time: 30 ms / H=40 (49.972 ms)
- Smallest cart displacement: 90 ms / H=35 (0.613 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=65 | failed:track_limit_exceeded | - | 2.430 | 213.903 | 1.500 |
| 20 | 20 ms / H=60 | feasible | 0.220 | 2.120 | 67.110 | 1.132 |
| 30 | 30 ms / H=40 | feasible | 0.127 | 2.190 | 49.972 | 1.187 |
| 40 | 40 ms / H=30 | feasible | 0.213 | 2.240 | 66.792 | 1.267 |
| 50 | 50 ms / H=25 | feasible | 0.207 | 2.350 | 60.718 | 1.285 |
| 60 | 60 ms / H=20 | feasible | 0.233 | 2.400 | 50.083 | 1.367 |
| 70 | 70 ms / H=30 | feasible | 0.427 | 3.080 | 116.657 | 1.258 |
| 80 | 80 ms / H=30 | feasible | 0.413 | 3.120 | 120.191 | 1.069 |
| 90 | 90 ms / H=25 | feasible | 0.480 | 3.150 | 138.042 | 1.337 |
| 100 | 100 ms / H=25 | feasible | 0.707 | 3.200 | 363.472 | 1.150 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 15 | 50 ms / H=15 | failed:track_limit_exceeded | - | 2.250 | 94.488 | 1.500 |
| 20 | 60 ms / H=20 | feasible | 0.233 | 2.400 | 50.083 | 1.367 |
| 25 | 50 ms / H=25 | feasible | 0.207 | 2.350 | 60.718 | 1.285 |
| 30 | 40 ms / H=30 | feasible | 0.213 | 2.240 | 66.792 | 1.267 |
| 35 | 90 ms / H=35 | feasible | 0.813 | 3.870 | 195.776 | 0.613 |
| 40 | 30 ms / H=40 | feasible | 0.127 | 2.190 | 49.972 | 1.187 |
| 45 | 40 ms / H=45 | failed:track_limit_exceeded | - | 3.200 | 204.974 | 1.519 |
| 50 | 40 ms / H=50 | incomplete_hold | - | 2.960 | 223.431 | 1.197 |
| 55 | 20 ms / H=55 | feasible | 0.340 | 2.320 | 64.637 | 1.295 |
| 60 | 20 ms / H=60 | feasible | 0.220 | 2.120 | 67.110 | 1.132 |
| 65 | 20 ms / H=65 | feasible | 0.860 | 3.400 | 145.251 | 1.462 |
| 70 | 20 ms / H=70 | feasible | 0.560 | 2.640 | 101.218 | 1.050 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:slow_convergence | - | - | 10.006 | 20.382 | 106.134 | 1.499 | 55.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.13s exceeded cutoff=3.12s |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 16.471 | 38.371 | 100.170 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.41s exceeded cutoff=3.40s |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 33.417 | 82.647 | 127.438 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.13s exceeded cutoff=3.12s |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 33.869 | 80.071 | 134.819 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 25 | 0.25 | aborted | failed:slow_convergence | - | - | 48.618 | 104.257 | 162.037 | 1.350 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.13s exceeded cutoff=3.12s |
| 10 | 30 | 0.30 | aborted | failed:slow_convergence | - | - | 34.052 | 66.742 | 162.907 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=5.40s exceeded cutoff=4.15s |
| 10 | 35 | 0.35 | aborted | failed:slow_convergence | - | - | 88.880 | 162.232 | 230.021 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.13s exceeded cutoff=3.12s |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 125.604 | 215.214 | 270.158 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 45 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 119.306 | 223.189 | 292.773 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 50 | 0.50 | aborted | failed:slow_convergence | - | - | 129.678 | 234.976 | 340.227 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.13s exceeded cutoff=3.12s |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 124.371 | 247.447 | 465.975 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 60 | 0.60 | aborted | failed:slow_convergence | - | - | 92.461 | 224.273 | 304.924 | 1.332 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.41s exceeded cutoff=3.40s |
| 10 | 65 | 0.65 | aborted | failed:track_limit_exceeded | - | 2.430 | 104.508 | 213.903 | 341.495 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 70 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 129.606 | 211.382 | 324.846 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 75 | 0.75 | aborted | failed:slow_convergence | - | - | 160.300 | 268.511 | 552.567 | 1.492 | 55.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.13s exceeded cutoff=3.12s |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 11.944 | 31.409 | 104.540 | 1.500 | 49.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.14s exceeded cutoff=3.12s |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 20.051 | 62.219 | 102.926 | 1.500 | 67.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 29.649 | 122.796 | 182.332 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 76.371 | 167.302 | 289.548 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 25 | 0.50 | aborted | failed:slow_convergence | - | - | 64.299 | 123.041 | 246.866 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.14s exceeded cutoff=3.12s |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 66.418 | 131.998 | 152.210 | 1.500 | 44.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 85.690 | 163.427 | 240.615 | 1.500 | 76.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 20 | 40 | 0.80 | aborted | failed:slow_convergence | - | - | 68.410 | 142.482 | 333.725 | 1.460 | 64.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 20 | 45 | 0.90 | aborted | failed:slow_convergence | - | - | 72.141 | 165.399 | 300.054 | 1.240 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.14s exceeded cutoff=3.12s |
| 20 | 50 | 1 | aborted | failed:slow_convergence | - | - | 73.758 | 191.739 | 387.412 | 1.327 | 50.3 | slow_convergence | early_abort_slow_convergence: sim_time=4.16s exceeded cutoff=4.15s |
| 20 | 55 | 1.10 | success | feasible | 0.340 | 2.320 | 18.724 | 64.637 | 127.382 | 1.295 | 61.8 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.220 | 2.120 | 17.842 | 67.110 | 127.831 | 1.132 | 59.6 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.860 | 3.400 | 36.874 | 145.251 | 244.230 | 1.462 | 40.2 | none | - |
| 20 | 70 | 1.40 | success | feasible | 0.560 | 2.640 | 24.776 | 101.218 | 206.095 | 1.050 | 70.2 | none | - |
| 20 | 75 | 1.50 | aborted | failed:slow_convergence | - | - | 155.756 | 214.245 | 258.348 | 1.500 | 20.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.14s exceeded cutoff=3.12s |
| 30 | 5 | 0.15 | aborted | failed:slow_convergence | - | - | 12.957 | 32.639 | 93.868 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 18.524 | 51.425 | 78.457 | 1.503 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.503m exceeded limit=1.500m |
| 30 | 15 | 0.45 | aborted | failed:slow_convergence | - | - | 31.123 | 71.810 | 105.050 | 1.411 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.81s exceeded cutoff=3.80s |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 62.590 | 149.557 | 349.989 | 1.500 | 31.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 47.166 | 108.218 | 146.078 | 1.500 | 59.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 30 | 30 | 0.90 | aborted | failed:slow_convergence | - | - | 48.184 | 105.488 | 138.552 | 1.429 | 42.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 30 | 35 | 1.05 | aborted | failed:slow_convergence | - | - | 61.455 | 140.606 | 205.896 | 1.390 | 46.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 30 | 40 | 1.20 | success | feasible | 0.127 | 2.190 | 14.338 | 49.972 | 101.639 | 1.187 | 36.5 | none | - |
| 30 | 45 | 1.35 | aborted | failed:slow_convergence | - | - | 96.929 | 164.920 | 189.613 | 0.228 | 5.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 30 | 50 | 1.50 | aborted | failed:slow_convergence | - | - | 102.332 | 158.443 | 217.392 | 1.500 | 7.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.81s exceeded cutoff=3.80s |
| 30 | 55 | 1.65 | aborted | failed:slow_convergence | - | - | 136.417 | 222.031 | 304.139 | 1.498 | 28.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 30 | 60 | 1.80 | aborted | failed:track_limit_exceeded | - | 3.150 | 97.409 | 216.929 | 675.497 | 1.663 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.663m exceeded limit=1.500m |
| 30 | 65 | 1.95 | aborted | failed:track_limit_exceeded | - | 3.060 | 67.500 | 166.158 | 297.926 | 1.555 | 27.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.555m exceeded limit=1.500m |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 139.903 | 207.952 | 408.187 | 1.260 | 20.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 177.614 | 251.799 | 292.180 | 0.852 | 9.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 20.606 | 37.860 | 88.284 | 1.500 | 79.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.16s exceeded cutoff=3.12s |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 48.437 | 111.117 | 121.265 | 1.736 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.736m exceeded limit=1.500m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 66.206 | 137.071 | 164.649 | 1.567 | 77.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.567m exceeded limit=1.500m |
| 40 | 20 | 0.80 | aborted | failed:slow_convergence | - | - | 65.549 | 121.564 | 148.872 | 1.418 | 45.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.40s |
| 40 | 25 | 1 | success | feasible | 0.840 | 4.680 | 26.478 | 83.013 | 193.671 | 1.371 | 38.4 | none | - |
| 40 | 30 | 1.20 | success | feasible | 0.213 | 2.240 | 21.782 | 66.792 | 133.603 | 1.267 | 48.7 | none | - |
| 40 | 35 | 1.40 | aborted | failed:slow_convergence | - | - | 154.146 | 219.889 | 234.747 | 0.031 | 2.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.16s exceeded cutoff=3.12s |
| 40 | 40 | 1.60 | aborted | failed:slow_convergence | - | - | 144.464 | 205.207 | 222.304 | 1.500 | 12.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.40s |
| 40 | 45 | 1.80 | aborted | failed:track_limit_exceeded | - | 3.200 | 89.544 | 204.974 | 243.876 | 1.519 | 26.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.519m exceeded limit=1.500m |
| 40 | 50 | 2 | success | incomplete_hold | - | 2.960 | 91.776 | 223.431 | 342.442 | 1.197 | 26.2 | none | - |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 223.225 | 276.102 | 339.354 | 1.029 | 12.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.16s exceeded cutoff=3.12s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 217.179 | 286.946 | 305.478 | 0.331 | 10.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.80s exceeded cutoff=3.80s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 243.664 | 336.708 | 505.561 | 1.500 | 8.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.40s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 345.949 | 466.141 | 659.880 | 1.500 | 18.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.16s exceeded cutoff=3.12s |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 360.676 | 771.405 | 1284.449 | 1.465 | 18.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.16s exceeded cutoff=3.12s |
| 50 | 5 | 0.25 | aborted | failed:slow_convergence | - | - | 20.286 | 61.241 | 87.888 | 1.497 | 61.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.40s |
| 50 | 10 | 0.50 | aborted | failed:slow_convergence | - | - | 44.900 | 101.608 | 133.136 | 1.489 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.80s exceeded cutoff=3.80s |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | 2.250 | 52.189 | 94.488 | 186.730 | 1.500 | 68.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 50 | 20 | 1 | aborted | failed:slow_convergence | - | - | 53.286 | 117.620 | 128.259 | 1.382 | 33.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.40s |
| 50 | 25 | 1.25 | success | feasible | 0.207 | 2.350 | 19.591 | 60.718 | 112.672 | 1.285 | 36.0 | none | - |
| 50 | 30 | 1.50 | aborted | failed:slow_convergence | - | - | 134.664 | 200.949 | 219.347 | 1.053 | 7.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | 3.250 | 68.846 | 152.653 | 365.381 | 1.775 | 60.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.775m exceeded limit=1.500m |
| 50 | 40 | 2 | success | incomplete_hold | - | 3.050 | 92.250 | 244.023 | 304.126 | 1.281 | 25.5 | none | - |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 190.829 | 336.893 | 376.227 | 1.287 | 28.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 256.451 | 382.984 | 512.569 | 0.834 | 25.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 253.931 | 525.912 | 575.023 | 1.040 | 23.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 346.095 | 675.383 | 783.148 | 1.313 | 25.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 344.185 | 582.802 | 597.562 | 1.092 | 23.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 383.636 | 825.510 | 893.887 | 0.611 | 13.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 526.983 | 763.243 | 830.095 | 1.040 | 23.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.80s exceeded cutoff=3.80s |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 36.733 | 85.914 | 224.601 | 1.729 | 53.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.729m exceeded limit=1.500m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 50.350 | 93.686 | 212.170 | 1.900 | 77.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.900m exceeded limit=1.500m |
| 60 | 15 | 0.90 | aborted | failed:slow_convergence | - | - | 50.463 | 90.127 | 119.773 | 1.129 | 52.9 | slow_convergence | early_abort_slow_convergence: sim_time=4.20s exceeded cutoff=4.15s |
| 60 | 20 | 1.20 | success | feasible | 0.233 | 2.400 | 15.831 | 50.083 | 93.397 | 1.367 | 46.2 | none | - |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | 2.640 | 39.252 | 118.788 | 165.572 | 1.531 | 32.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.531m exceeded limit=1.500m |
| 60 | 30 | 1.80 | aborted | failed:track_limit_exceeded | - | 3 | 62.549 | 139.536 | 224.033 | 1.745 | 31.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.745m exceeded limit=1.500m |
| 60 | 35 | 2.10 | aborted | failed:track_limit_exceeded | - | 3.120 | 90.023 | 231.167 | 479.074 | 1.562 | 25.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.562m exceeded limit=1.500m |
| 60 | 40 | 2.40 | success | feasible | 0.693 | 3.240 | 88.256 | 168.619 | 431.365 | 1.062 | 26.3 | none | - |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 241.297 | 490.638 | 556.303 | 0.518 | 23.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.12s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 295.302 | 499.088 | 528.914 | 1.031 | 22.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 343.097 | 645.890 | 750.067 | 1.086 | 23.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.12s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 318.788 | 645.540 | 686.972 | 0.522 | 14.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.12s |
| 60 | 65 | 3.90 | aborted | failed:slow_convergence | - | - | 316.651 | 677.620 | 752.099 | 0.982 | 14.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 60 | 70 | 4.20 | aborted | failed:slow_convergence | - | - | 395.532 | 657.039 | 818.612 | 1.254 | 16.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.12s |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 408.240 | 608.321 | 783.575 | 0.718 | 13.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.12s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 29.985 | 80.435 | 96.666 | 1.602 | 79.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.602m exceeded limit=1.500m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 89.831 | 167.906 | 176.932 | 1.500 | 31.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 70 | 15 | 1.05 | aborted | failed:slow_convergence | - | - | 65.012 | 157.144 | 204.503 | 1.355 | 36.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 70 | 20 | 1.40 | aborted | failed:track_limit_exceeded | - | 2.590 | 53.968 | 173.321 | 364.552 | 1.571 | 32.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.571m exceeded limit=1.500m |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | 2.730 | 100.836 | 234.998 | 327.283 | 1.589 | 28.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.589m exceeded limit=1.500m |
| 70 | 30 | 2.10 | success | feasible | 0.427 | 3.080 | 58.261 | 116.657 | 163.140 | 1.258 | 21.7 | none | - |
| 70 | 35 | 2.45 | aborted | failed:slow_convergence | - | - | 252.897 | 385.585 | 420.494 | 1.189 | 25.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 336.262 | 646.888 | 692.953 | 0.654 | 23.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 524.343 | 978.060 | 1268.691 | 1.123 | 23.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 448.110 | 794.166 | 918.537 | 0.987 | 22.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 464.607 | 839.298 | 904.345 | 0.682 | 23.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.85s exceeded cutoff=3.80s |
| 70 | 60 | 4.20 | aborted | failed:slow_convergence | - | - | 588.439 | 1147.992 | 1291.609 | 1.101 | 16.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 547.972 | 924.763 | 1010.776 | 0.618 | 13.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 1208.846 | 2551.380 | 2719.433 | 0.800 | 13.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 70 | 75 | 5.25 | aborted | failed:slow_convergence | - | - | 1066.886 | 2461.984 | 2984.248 | 0.920 | 14.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.85s exceeded cutoff=3.80s |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 62.501 | 138.828 | 166.640 | 1.500 | 65.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 126.658 | 200.604 | 202.519 | 1.500 | 22.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 80 | 15 | 1.20 | aborted | failed:track_limit_exceeded | - | 2.560 | 37.434 | 90.162 | 158.807 | 1.568 | 42.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.568m exceeded limit=1.500m |
| 80 | 20 | 1.60 | aborted | failed:track_limit_exceeded | - | 3.040 | 67.187 | 166.303 | 212.518 | 1.534 | 39.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.534m exceeded limit=1.500m |
| 80 | 25 | 2 | success | incomplete_hold | - | 2.800 | 61.353 | 143.753 | 360.619 | 0.964 | 24.8 | none | - |
| 80 | 30 | 2.40 | success | feasible | 0.413 | 3.120 | 63.073 | 120.191 | 176.262 | 1.069 | 25.6 | none | - |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 333.952 | 657.159 | 787.315 | 0.656 | 23.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.12s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 342.975 | 615.883 | 703.575 | 0.969 | 22.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.40s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 441.666 | 851.250 | 880.989 | 0.647 | 23.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.12s |
| 80 | 50 | 4 | aborted | failed:slow_convergence | - | - | 536.142 | 1037.300 | 1074.261 | 0.827 | 13.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.12s |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 577.573 | 1155.901 | 1340.747 | 0.694 | 13.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.84s exceeded cutoff=3.80s |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 680.864 | 1652.789 | 1999.926 | 0.619 | 12.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.40s |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 1243.314 | 2199.886 | 2352.164 | 0.820 | 14.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.40s |
| 80 | 70 | 5.60 | aborted | failed:slow_convergence | - | - | 752.480 | 2061.410 | 2210.399 | 0.429 | 11.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.12s |
| 80 | 75 | 6 | aborted | failed:slow_convergence | - | - | 1166.903 | 3088.913 | 3419.154 | 0.824 | 14.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.12s |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 46.138 | 104.707 | 118.077 | 1.886 | 79.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.886m exceeded limit=1.500m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 90.674 | 182.462 | 203.696 | 1.549 | 41.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.549m exceeded limit=1.500m |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | 2.520 | 56.610 | 156.699 | 198.960 | 1.603 | 31.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.603m exceeded limit=1.500m |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | 2.700 | 66.879 | 153.640 | 237.012 | 1.626 | 30.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.626m exceeded limit=1.500m |
| 90 | 25 | 2.25 | success | feasible | 0.480 | 3.150 | 68.467 | 138.042 | 206.276 | 1.337 | 26.9 | none | - |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 371.194 | 773.449 | 909.928 | 1.107 | 25.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 90 | 35 | 3.15 | success | feasible | 0.813 | 3.870 | 77.574 | 195.776 | 402.355 | 0.613 | 23.2 | none | - |
| 90 | 40 | 3.60 | aborted | failed:slow_convergence | - | - | 463.549 | 858.659 | 1035.272 | 0.835 | 23.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 90 | 45 | 4.05 | aborted | failed:slow_convergence | - | - | 481.439 | 935.735 | 946.106 | 0.797 | 13.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 90 | 50 | 4.50 | aborted | failed:slow_convergence | - | - | 779.280 | 1308.512 | 1400.942 | 0.688 | 12.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 878.632 | 1791.568 | 2320.883 | 0.692 | 40.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 1145.931 | 2303.007 | 2358.641 | 0.592 | 12.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 90 | 65 | 5.85 | aborted | failed:slow_convergence | - | - | 916.718 | 2214.769 | 2506.569 | 0.650 | 13.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 90 | 70 | 6.30 | aborted | failed:slow_convergence | - | - | 1227.264 | 3361.608 | 3517.416 | 0.866 | 14.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 1027.806 | 2150.170 | 2193.696 | 0.793 | 11.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 55.799 | 125.478 | 150.128 | 1.650 | 42.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.650m exceeded limit=1.500m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 98.133 | 205.981 | 238.976 | 1.500 | 53.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 15 | 1.50 | aborted | failed:track_limit_exceeded | - | 2.900 | 84.963 | 214.603 | 257.828 | 1.590 | 41.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.590m exceeded limit=1.500m |
| 100 | 20 | 2 | success | incomplete_hold | - | 2.800 | 74.897 | 181.452 | 269.630 | 1.052 | 25.9 | none | - |
| 100 | 25 | 2.50 | success | feasible | 0.707 | 3.200 | 146.630 | 363.472 | 573.012 | 1.150 | 24.3 | none | - |
| 100 | 30 | 3 | success | feasible | 0.867 | 3.800 | 177.268 | 465.285 | 649.906 | 0.628 | 21.6 | none | - |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 368.306 | 739.616 | 1205.100 | 1.092 | 36.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.80s exceeded cutoff=3.80s |
| 100 | 40 | 4 | aborted | failed:slow_convergence | - | - | 652.729 | 1164.118 | 1214.657 | 0.607 | 12.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.12s |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 830.200 | 1795.115 | 1965.081 | 0.602 | 11.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.12s |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 1175.816 | 2117.760 | 2163.641 | 0.792 | 14.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.12s |
| 100 | 55 | 5.50 | aborted | failed:slow_convergence | - | - | 756.780 | 1753.687 | 2394.667 | 0.735 | 14.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.12s |
| 100 | 60 | 6 | aborted | failed:slow_convergence | - | - | 875.951 | 1761.629 | 2192.060 | 0.817 | 14.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.40s |
| 100 | 65 | 6.50 | aborted | failed:slow_convergence | - | - | 1255.144 | 2385.078 | 2455.572 | 1.039 | 13.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.12s |
| 100 | 70 | 7 | aborted | failed:slow_convergence | - | - | 1374.677 | 2630.735 | 3401.125 | 0.769 | 12.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.12s |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 974.726 | 2156.383 | 2479.724 | 1.451 | 13.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.40s |
