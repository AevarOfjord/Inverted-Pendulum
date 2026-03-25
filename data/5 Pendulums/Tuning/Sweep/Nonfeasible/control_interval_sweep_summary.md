# Control-Interval Sweep Summary for 5 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 18 / 17 / 14
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 70 ms / H=25
- Feasibility context: feasible
- Control interval: 70 ms, Horizon: 25 (1.75 s)
- Score: 0.131
- Convergence time: 2.870 s
- Avg / P95 / Max solve: 45.757 / 96.962 / 161.423 ms
- Cart max displacement: 0.976 m
- Max force: 61.6 N

## Why This Won

- Ranked from 14 scoreable candidates after `strict` filtering.
- It offers the best conservative tradeoff between convergence speed and P95 solve time.

## Landscape Insights

- Best latency headroom row: 20 ms / H=65 with max solve time 119.904 ms.
- Smallest cart displacement among converged rows: 70 ms / H=25 with cart max 0.976 m.
- Feasible coverage is 0.093 of the explored grid; relaxed-feasible coverage is 0.093.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms / H=25 | feasible | 0.131 | 2.870 | 45.757 | 96.962 | 161.423 | 0.976 | 61.6 |
| 2 | 20 ms / H=65 | feasible | 0.185 | 2.420 | 23.307 | 66.153 | 119.904 | 1.438 | 73.1 |
| 3 | 90 ms / H=25 | feasible | 0.188 | 3.060 | 59.864 | 122.533 | 284.762 | 1.600 | 45.8 |
| 4 | 20 ms / H=60 | feasible | 0.285 | 2.520 | 22.518 | 68.281 | 151.520 | 1.539 | 79.9 |
| 5 | 60 ms / H=40 | feasible | 0.304 | 3.060 | 56.810 | 170.315 | 233.256 | 1.600 | 56.1 |
| 6 | 30 ms / H=65 | feasible | 0.392 | 3.240 | 40.655 | 80.357 | 189.973 | 1.598 | 70.3 |
| 7 | 50 ms / H=40 | feasible | 0.423 | 3.250 | 48.599 | 115.512 | 230.189 | 1.600 | 56.0 |
| 8 | 70 ms / H=35 | feasible | 0.477 | 3.080 | 73.924 | 233.739 | 288.054 | 1.600 | 46.2 |

## Failure / Exclusion Breakdown

- `failed_run`: 132
- `nonfinite_convergence`: 1
- `incomplete_hold`: 3
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 14

## Best By Specialty

- Fastest convergence: 20 ms / H=65 (2.420 s)
- Lowest P95 solve time: 20 ms / H=65 (66.153 ms)
- Smallest cart displacement: 70 ms / H=25 (0.976 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=65 | feasible | 0.185 | 2.420 | 66.153 | 1.438 |
| 30 | 30 ms / H=65 | feasible | 0.392 | 3.240 | 80.357 | 1.598 |
| 40 | 40 ms / H=30 | failed:track_limit_exceeded | - | 2.040 | 118.191 | 1.750 |
| 50 | 50 ms / H=40 | feasible | 0.423 | 3.250 | 115.512 | 1.600 |
| 60 | 60 ms / H=40 | feasible | 0.304 | 3.060 | 170.315 | 1.600 |
| 70 | 70 ms / H=25 | feasible | 0.131 | 2.870 | 96.962 | 0.976 |
| 80 | 80 ms / H=35 | feasible | 0.954 | 4.640 | 288.875 | 1.221 |
| 90 | 90 ms / H=25 | feasible | 0.188 | 3.060 | 122.533 | 1.600 |
| 100 | 100 ms / H=25 | feasible | 0.754 | 3.900 | 315.704 | 1.452 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 15 | 90 ms / H=15 | incomplete_hold | - | 2.610 | 126.030 | 1.590 |
| 20 | 60 ms / H=20 | failed:track_limit_exceeded | - | 2.100 | 111.250 | 1.639 |
| 25 | 70 ms / H=25 | feasible | 0.131 | 2.870 | 96.962 | 0.976 |
| 30 | 70 ms / H=30 | feasible | 0.523 | 3.500 | 193.534 | 1.338 |
| 35 | 70 ms / H=35 | feasible | 0.477 | 3.080 | 233.739 | 1.600 |
| 40 | 60 ms / H=40 | feasible | 0.304 | 3.060 | 170.315 | 1.600 |
| 45 | 50 ms / H=45 | feasible | 0.623 | 3.700 | 157.784 | 1.600 |
| 60 | 20 ms / H=60 | feasible | 0.285 | 2.520 | 68.281 | 1.539 |
| 65 | 20 ms / H=65 | feasible | 0.185 | 2.420 | 66.153 | 1.438 |
| 70 | 20 ms / H=70 | failed:track_limit_exceeded | - | 2.600 | 141.946 | 1.673 |
| 75 | 20 ms / H=75 | failed:track_limit_exceeded | - | 2.960 | 164.384 | 1.613 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:slow_convergence | - | - | 7.609 | 12.683 | 23.562 | 1.600 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.88s exceeded cutoff=3.87s |
| 10 | 10 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 15.422 | 21.220 | 55.067 | 1.600 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.600m exceeded limit=1.600m |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 27.483 | 47.064 | 63.057 | 1.600 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 10 | 20 | 0.20 | aborted | failed:slow_convergence | - | - | 36.285 | 67.507 | 93.021 | 1.600 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 10 | 25 | 0.25 | aborted | failed:slow_convergence | - | - | 57.014 | 91.295 | 107.890 | 1.600 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 10 | 30 | 0.30 | aborted | failed:slow_convergence | - | - | 58.961 | 106.209 | 147.170 | 1.565 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.26s exceeded cutoff=4.25s |
| 10 | 35 | 0.35 | aborted | failed:slow_convergence | - | - | 92.356 | 146.968 | 293.791 | 1.470 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 10 | 40 | 0.40 | aborted | failed:slow_convergence | - | - | 112.625 | 170.961 | 222.796 | 1.600 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 10 | 45 | 0.45 | aborted | failed:slow_convergence | - | - | 122.475 | 205.172 | 348.284 | 1.600 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 10 | 50 | 0.50 | aborted | failed:slow_convergence | - | - | 122.661 | 197.016 | 275.252 | 1.600 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 25.874 | 82.829 | 169.346 | 1.637 | 59.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.637m exceeded limit=1.600m |
| 10 | 60 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 29.352 | 119.003 | 252.175 | 1.649 | 31.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.649m exceeded limit=1.600m |
| 10 | 65 | 0.65 | aborted | failed:track_limit_exceeded | - | - | 47.495 | 144.770 | 309.409 | 1.637 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.637m exceeded limit=1.600m |
| 10 | 70 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 23.560 | 29.457 | 246.461 | 1.632 | 12.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.632m exceeded limit=1.600m |
| 10 | 75 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 23.937 | 27.647 | 248.523 | 1.606 | 10.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.606m exceeded limit=1.600m |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 8.166 | 14.611 | 19.160 | 1.600 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.88s exceeded cutoff=3.87s |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 46.519 | 89.792 | 165.807 | 1.600 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.600m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 30.309 | 58.250 | 67.071 | 1.686 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.686m exceeded limit=1.600m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 33.999 | 84.360 | 89.356 | 1.623 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.623m exceeded limit=1.600m |
| 20 | 25 | 0.50 | aborted | failed:slow_convergence | - | - | 7.119 | 11.960 | 68.478 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.88s exceeded cutoff=3.87s |
| 20 | 30 | 0.60 | aborted | failed:slow_convergence | - | - | 9.124 | 14.359 | 79.677 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.26s exceeded cutoff=3.24s |
| 20 | 35 | 0.70 | aborted | failed:slow_convergence | - | - | 11.172 | 18.571 | 87.662 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=4.26s exceeded cutoff=4.25s |
| 20 | 40 | 0.80 | aborted | failed:slow_convergence | - | - | 11.551 | 16.904 | 72.952 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.88s exceeded cutoff=3.87s |
| 20 | 45 | 0.90 | aborted | failed:slow_convergence | - | - | 14.279 | 23.285 | 92.666 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.26s exceeded cutoff=3.24s |
| 20 | 50 | 1 | aborted | failed:track_limit_exceeded | - | - | 29.373 | 119.401 | 120.805 | 1.751 | 70.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.751m exceeded limit=1.600m |
| 20 | 55 | 1.10 | aborted | failed:track_limit_exceeded | - | - | 25.226 | 72.509 | 133.800 | 1.637 | 2.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.637m exceeded limit=1.600m |
| 20 | 60 | 1.20 | success | feasible | 0.285 | 2.520 | 22.518 | 68.281 | 151.520 | 1.539 | 79.9 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.185 | 2.420 | 23.307 | 66.153 | 119.904 | 1.438 | 73.1 | none | - |
| 20 | 70 | 1.40 | aborted | failed:track_limit_exceeded | - | 2.600 | 59.955 | 141.946 | 242.824 | 1.673 | 66.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.673m exceeded limit=1.600m |
| 20 | 75 | 1.50 | aborted | failed:track_limit_exceeded | - | 2.960 | 60.591 | 164.384 | 243.144 | 1.613 | 61.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.613m exceeded limit=1.600m |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 8.348 | 12.828 | 18.138 | 1.600 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.600m |
| 30 | 10 | 0.30 | aborted | failed:slow_convergence | - | - | 20.432 | 34.413 | 51.624 | 1.482 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.27s exceeded cutoff=3.24s |
| 30 | 15 | 0.45 | aborted | failed:slow_convergence | - | - | 4.748 | 7.271 | 32.847 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.27s exceeded cutoff=3.24s |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 11.950 | 36.304 | 53.963 | 1.804 | 51.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.804m exceeded limit=1.600m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 44.385 | 122.859 | 163.957 | 1.763 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.763m exceeded limit=1.600m |
| 30 | 30 | 0.90 | aborted | failed:slow_convergence | - | - | 9.070 | 15.206 | 69.957 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.27s exceeded cutoff=3.24s |
| 30 | 35 | 1.05 | aborted | failed:slow_convergence | - | - | 55.286 | 85.018 | 111.966 | 1.028 | 68.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.27s exceeded cutoff=3.24s |
| 30 | 40 | 1.20 | aborted | failed:slow_convergence | - | - | 13.341 | 23.969 | 89.173 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.27s exceeded cutoff=3.24s |
| 30 | 45 | 1.35 | aborted | failed:slow_convergence | - | - | 14.437 | 20.076 | 103.681 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.90s exceeded cutoff=3.87s |
| 30 | 50 | 1.50 | aborted | failed:slow_convergence | - | - | 14.030 | 21.256 | 70.050 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.90s exceeded cutoff=3.87s |
| 30 | 55 | 1.65 | aborted | failed:track_limit_exceeded | - | - | 29.596 | 100.178 | 141.400 | 1.703 | 56.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.703m exceeded limit=1.600m |
| 30 | 60 | 1.80 | aborted | failed:slow_convergence | - | - | 19.517 | 25.978 | 208.814 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.27s exceeded cutoff=3.24s |
| 30 | 65 | 1.95 | success | feasible | 0.392 | 3.240 | 40.655 | 80.357 | 189.973 | 1.598 | 70.3 | none | - |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 24.154 | 44.824 | 191.948 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.27s exceeded cutoff=3.24s |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 26.120 | 37.579 | 245.534 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.27s exceeded cutoff=3.24s |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 18.593 | 29.563 | 41.398 | 1.587 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=4.28s exceeded cutoff=4.25s |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 43.821 | 68.583 | 86.783 | 1.690 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.690m exceeded limit=1.600m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 65.190 | 110.001 | 126.407 | 1.839 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.839m exceeded limit=1.600m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 100.551 | 159.140 | 165.205 | 1.616 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.616m exceeded limit=1.600m |
| 40 | 25 | 1 | aborted | failed:track_limit_exceeded | - | - | 32.770 | 103.508 | 111.934 | 1.674 | 37.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.674m exceeded limit=1.600m |
| 40 | 30 | 1.20 | aborted | failed:track_limit_exceeded | - | 2.040 | 48.756 | 118.191 | 141.798 | 1.750 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.750m exceeded limit=1.600m |
| 40 | 35 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 56.123 | 144.043 | 158.373 | 1.686 | 30.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.686m exceeded limit=1.600m |
| 40 | 40 | 1.60 | aborted | failed:track_limit_exceeded | - | 2.560 | 78.390 | 244.430 | 377.812 | 1.671 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.671m exceeded limit=1.600m |
| 40 | 45 | 1.80 | success | nonfinite_convergence | - | - | 29.245 | 49.828 | 105.698 | 0.017 | 0 | none | - |
| 40 | 50 | 2 | aborted | failed:track_limit_exceeded | - | - | 71.010 | 217.100 | 228.436 | 1.841 | 53.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.841m exceeded limit=1.600m |
| 40 | 55 | 2.20 | aborted | failed:track_limit_exceeded | - | - | 48.698 | 150.675 | 180.902 | 1.650 | 22.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.650m exceeded limit=1.600m |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 38.410 | 53.625 | 359.136 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=4.28s exceeded cutoff=4.25s |
| 40 | 65 | 2.60 | aborted | failed:track_limit_exceeded | - | - | 79.771 | 233.311 | 275.748 | 1.742 | 63.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.742m exceeded limit=1.600m |
| 40 | 70 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 62.564 | 247.092 | 296.811 | 1.671 | 63.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.671m exceeded limit=1.600m |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 40.862 | 47.115 | 253.087 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.24s |
| 50 | 5 | 0.25 | aborted | failed:slow_convergence | - | - | 15.032 | 20.674 | 23.672 | 1.581 | 78.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 39.742 | 69.496 | 81.380 | 1.645 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.645m exceeded limit=1.600m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 57.374 | 119.305 | 121.283 | 1.670 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.670m exceeded limit=1.600m |
| 50 | 20 | 1 | aborted | failed:slow_convergence | - | - | 68.009 | 92.665 | 144.221 | 1.547 | 68.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 50 | 25 | 1.25 | aborted | failed:track_limit_exceeded | - | 2.550 | 39.299 | 98.235 | 128.097 | 1.669 | 76.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.669m exceeded limit=1.600m |
| 50 | 30 | 1.50 | aborted | failed:track_limit_exceeded | - | 2.600 | 47.908 | 119.889 | 136.288 | 1.684 | 56.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.684m exceeded limit=1.600m |
| 50 | 35 | 1.75 | aborted | failed:slow_convergence | - | - | 117.367 | 173.029 | 194.681 | 1.600 | 64.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 50 | 40 | 2 | success | feasible | 0.423 | 3.250 | 48.599 | 115.512 | 230.189 | 1.600 | 56.0 | none | - |
| 50 | 45 | 2.25 | success | feasible | 0.623 | 3.700 | 60.611 | 157.784 | 253.449 | 1.600 | 61.0 | none | - |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 157.458 | 175.071 | 188.897 | 0.651 | 25.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.90s exceeded cutoff=3.87s |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 185.597 | 252.473 | 371.167 | 0.635 | 12.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 181.904 | 213.227 | 241.186 | 1.600 | 18.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 50 | 65 | 3.25 | aborted | failed:track_limit_exceeded | - | - | 148.994 | 202.230 | 214.199 | 1.600 | 28.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.600m exceeded limit=1.600m |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 216.061 | 256.618 | 412.612 | 1.600 | 38.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 222.324 | 246.136 | 294.454 | 1.600 | 33.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 14.413 | 19.609 | 20.165 | 1.600 | 18.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.600m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 46.952 | 77.095 | 85.468 | 1.733 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.733m exceeded limit=1.600m |
| 60 | 15 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 57.096 | 102.242 | 115.152 | 2.135 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.135m exceeded limit=1.600m |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | 2.100 | 43.779 | 111.250 | 278.157 | 1.639 | 66.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.639m exceeded limit=1.600m |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | 2.520 | 39.654 | 105.066 | 145.057 | 1.780 | 49.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.780m exceeded limit=1.600m |
| 60 | 30 | 1.80 | aborted | failed:slow_convergence | - | - | 102.753 | 148.036 | 154.285 | 1.600 | 59.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.24s |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 155.491 | 303.533 | 321.785 | 1.150 | 54.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.24s |
| 60 | 40 | 2.40 | success | feasible | 0.304 | 3.060 | 56.810 | 170.315 | 233.256 | 1.600 | 56.1 | none | - |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 218.698 | 386.989 | 397.469 | 1.600 | 55.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.90s exceeded cutoff=3.87s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 283.248 | 495.722 | 704.296 | 1.600 | 53.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.24s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 389.205 | 826.976 | 936.694 | 1.502 | 56.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.24s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 466.532 | 1262.235 | 1481.317 | 1.600 | 32.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.24s |
| 60 | 65 | 3.90 | aborted | failed:slow_convergence | - | - | 214.360 | 281.803 | 297.293 | 1.600 | 19.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.24s |
| 60 | 70 | 4.20 | aborted | failed:slow_convergence | - | - | 328.028 | 546.535 | 655.964 | 1.600 | 20.9 | slow_convergence | early_abort_slow_convergence: sim_time=4.26s exceeded cutoff=4.25s |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 238.574 | 282.786 | 332.111 | 1.600 | 24.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.24s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 24.002 | 44.817 | 70.151 | 1.901 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.901m exceeded limit=1.600m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 39.011 | 90.886 | 102.052 | 1.607 | 76.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.607m exceeded limit=1.600m |
| 70 | 15 | 1.05 | aborted | failed:slow_convergence | - | - | 71.829 | 100.728 | 155.077 | 1.053 | 75.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.92s exceeded cutoff=3.87s |
| 70 | 20 | 1.40 | success | incomplete_hold | - | 2.240 | 36.071 | 119.609 | 165.304 | 1.242 | 72.4 | none | - |
| 70 | 25 | 1.75 | success | feasible | 0.131 | 2.870 | 45.757 | 96.962 | 161.423 | 0.976 | 61.6 | none | - |
| 70 | 30 | 2.10 | success | feasible | 0.523 | 3.500 | 56.288 | 193.534 | 228.191 | 1.338 | 44.8 | none | - |
| 70 | 35 | 2.45 | success | feasible | 0.477 | 3.080 | 73.924 | 233.739 | 288.054 | 1.600 | 46.2 | none | - |
| 70 | 40 | 2.80 | success | feasible | 0.923 | 4.130 | 177.791 | 567.081 | 1051.621 | 1.600 | 52.8 | none | - |
| 70 | 45 | 3.15 | success | feasible | 0.838 | 3.710 | 217.919 | 747.593 | 1189.667 | 1.600 | 46.2 | none | - |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 629.399 | 1171.457 | 1240.932 | 1.594 | 32.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.24s |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 367.948 | 1166.979 | 1198.752 | 1.600 | 20.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.92s exceeded cutoff=3.87s |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 280.219 | 313.371 | 319.423 | 1.600 | 16.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.600m exceeded limit=1.600m |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 347.287 | 403.996 | 420.313 | 1.600 | 25.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.24s |
| 70 | 70 | 4.90 | aborted | failed:track_limit_exceeded | - | - | 435.538 | 839.727 | 897.733 | 1.600 | 34.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.600m |
| 70 | 75 | 5.25 | aborted | failed:track_limit_exceeded | - | - | 894.121 | 1783.805 | 1806.914 | 1.600 | 30.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.600m |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 28.731 | 53.841 | 60.852 | 1.912 | 56.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.912m exceeded limit=1.600m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 51.121 | 93.187 | 98.170 | 1.779 | 67.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.779m exceeded limit=1.600m |
| 80 | 15 | 1.20 | aborted | failed:track_limit_exceeded | - | 3.120 | 36.420 | 100.621 | 129.331 | 1.623 | 49.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.623m exceeded limit=1.600m |
| 80 | 20 | 1.60 | success | incomplete_hold | - | 2.640 | 41.234 | 132.245 | 184.485 | 1.214 | 42.6 | none | - |
| 80 | 25 | 2 | aborted | failed:track_limit_exceeded | - | - | 116.531 | 252.912 | 283.612 | 1.766 | 28.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.766m exceeded limit=1.600m |
| 80 | 30 | 2.40 | aborted | failed:slow_convergence | - | - | 204.853 | 372.813 | 378.889 | 1.362 | 49.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.24s |
| 80 | 35 | 2.80 | success | feasible | 0.954 | 4.640 | 90.695 | 288.875 | 428.429 | 1.221 | 36.4 | none | - |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 313.311 | 555.873 | 588.726 | 1.600 | 26.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.24s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 300.084 | 582.118 | 914.239 | 1.600 | 27.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.24s |
| 80 | 50 | 4 | aborted | failed:track_limit_exceeded | - | - | 273.986 | 338.227 | 341.734 | 1.600 | 17.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.600m exceeded limit=1.600m |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 384.637 | 523.752 | 1051.846 | 1.600 | 23.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.68s exceeded cutoff=3.24s |
| 80 | 60 | 4.80 | aborted | failed:track_limit_exceeded | - | - | 234.431 | 535.802 | 681.032 | 1.668 | 29.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.668m exceeded limit=1.600m |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 565.325 | 1071.866 | 1425.587 | 1.600 | 30.5 | slow_convergence | early_abort_slow_convergence: sim_time=4.32s exceeded cutoff=4.25s |
| 80 | 70 | 5.60 | aborted | failed:track_limit_exceeded | - | - | 272.273 | 551.794 | 604.646 | 1.670 | 28.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.670m exceeded limit=1.600m |
| 80 | 75 | 6 | aborted | failed:track_limit_exceeded | - | - | 516.099 | 1428.649 | 1554.382 | 1.610 | 24.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.610m exceeded limit=1.600m |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 23.578 | 48.956 | 58.090 | 2.375 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.375m exceeded limit=1.600m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 78.559 | 156.706 | 187.676 | 2.276 | 65.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.276m exceeded limit=1.600m |
| 90 | 15 | 1.35 | success | incomplete_hold | - | 2.610 | 37.606 | 126.030 | 177.797 | 1.590 | 44.2 | none | - |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 112.102 | 200.931 | 212.037 | 1.817 | 29.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.817m exceeded limit=1.600m |
| 90 | 25 | 2.25 | success | feasible | 0.188 | 3.060 | 59.864 | 122.533 | 284.762 | 1.600 | 45.8 | none | - |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 308.736 | 527.736 | 592.264 | 1.335 | 32.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.96s exceeded cutoff=3.87s |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 550.507 | 1021.376 | 1130.746 | 0.920 | 27.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.96s exceeded cutoff=3.87s |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 376.236 | 1020.844 | 1098.183 | 2.112 | 24.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.112m exceeded limit=1.600m |
| 90 | 45 | 4.05 | aborted | failed:slow_convergence | - | - | 557.864 | 995.839 | 1098.542 | 1.600 | 27.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.33s exceeded cutoff=3.24s |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 432.690 | 747.505 | 1621.374 | 1.946 | 58.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.946m exceeded limit=1.600m |
| 90 | 55 | 4.95 | aborted | failed:track_limit_exceeded | - | - | 292.929 | 654.890 | 753.821 | 1.819 | 30.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.819m exceeded limit=1.600m |
| 90 | 60 | 5.40 | aborted | failed:track_limit_exceeded | - | - | 636.520 | 1377.583 | 1471.605 | 1.600 | 22.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.600m |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 656.787 | 1587.836 | 1653.711 | 1.632 | 12.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.632m exceeded limit=1.600m |
| 90 | 70 | 6.30 | aborted | failed:track_limit_exceeded | - | - | 532.894 | 1135.249 | 1633.706 | 1.739 | 29.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.739m exceeded limit=1.600m |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 828.585 | 1729.154 | 2434.320 | 1.379 | 41.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.33s exceeded cutoff=3.24s |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 54.227 | 79.872 | 82.690 | 1.682 | 71.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.682m exceeded limit=1.600m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 90.662 | 137.275 | 140.762 | 1.913 | 66.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.913m exceeded limit=1.600m |
| 100 | 15 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 101.122 | 180.853 | 187.422 | 1.774 | 27.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.774m exceeded limit=1.600m |
| 100 | 20 | 2 | aborted | failed:track_limit_exceeded | - | - | 34.021 | 140.683 | 176.471 | 1.827 | 15.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.827m exceeded limit=1.600m |
| 100 | 25 | 2.50 | success | feasible | 0.754 | 3.900 | 128.853 | 315.704 | 443.152 | 1.452 | 34.2 | none | - |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 547.926 | 866.703 | 911.107 | 1.525 | 58.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.90s exceeded cutoff=3.87s |
| 100 | 35 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 319.197 | 378.736 | 384.932 | 1.655 | 22.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.655m exceeded limit=1.600m |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 433.749 | 793.709 | 921.692 | 1.600 | 13.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.600m exceeded limit=1.600m |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 477.210 | 1017.189 | 1259.438 | 1.584 | 26.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.70s exceeded cutoff=3.24s |
| 100 | 50 | 5 | aborted | failed:track_limit_exceeded | - | - | 283.547 | 667.924 | 850.569 | 1.936 | 28.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.936m exceeded limit=1.600m |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 387.401 | 573.406 | 573.749 | 1.721 | 18.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.721m exceeded limit=1.600m |
| 100 | 60 | 6 | aborted | failed:track_limit_exceeded | - | - | 391.449 | 1004.312 | 1284.627 | 1.788 | 25.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.788m exceeded limit=1.600m |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 617.533 | 1100.814 | 1346.629 | 1.606 | 18.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.606m exceeded limit=1.600m |
| 100 | 70 | 7 | aborted | failed:track_limit_exceeded | - | - | 398.966 | 934.155 | 1401.026 | 1.689 | 28.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.689m exceeded limit=1.600m |
| 100 | 75 | 7.50 | aborted | failed:track_limit_exceeded | - | - | 724.796 | 1647.120 | 2237.345 | 1.942 | 67.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.942m exceeded limit=1.600m |
