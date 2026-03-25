# Control-Interval Sweep Summary for 5 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 18 / 15 / 12
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 70 ms / H=25
- Feasibility context: feasible
- Control interval: 70 ms, Horizon: 25 (1.75 s)
- Score: 0.127
- Convergence time: 2.870 s
- Avg / P95 / Max solve: 47.231 / 98.060 / 151.947 ms
- Cart max displacement: 0.976 m
- Max force: 61.6 N

## Why This Won

- Ranked from 12 scoreable candidates after `strict` filtering.
- It offers the best conservative tradeoff between convergence speed and P95 solve time.

## Landscape Insights

- Best latency headroom row: 60 ms / H=30 with max solve time 103.693 ms.
- Smallest cart displacement among converged rows: 70 ms / H=25 with cart max 0.976 m.
- Feasible coverage is 0.080 of the explored grid; relaxed-feasible coverage is 0.080.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms / H=25 | feasible | 0.127 | 2.870 | 47.231 | 98.060 | 151.947 | 0.976 | 61.6 |
| 2 | 20 ms / H=65 | feasible | 0.273 | 2.420 | 22.534 | 70.116 | 113.278 | 1.438 | 73.1 |
| 3 | 90 ms / H=25 | feasible | 0.277 | 3.060 | 63.209 | 147.080 | 279.666 | 1.600 | 45.8 |
| 4 | 20 ms / H=60 | feasible | 0.309 | 2.520 | 20.645 | 66.464 | 131.185 | 1.539 | 79.9 |
| 5 | 60 ms / H=40 | feasible | 0.386 | 3.060 | 57.738 | 172.449 | 228.442 | 1.600 | 56.1 |
| 6 | 30 ms / H=65 | feasible | 0.518 | 3.240 | 39.639 | 77.332 | 264.811 | 1.598 | 70.3 |
| 7 | 50 ms / H=40 | feasible | 0.527 | 3.250 | 48.084 | 122.774 | 172.052 | 1.600 | 56.0 |
| 8 | 60 ms / H=30 | feasible | 0.536 | 3.480 | 40.989 | 84.100 | 103.693 | 1.600 | 59.9 |

## Failure / Exclusion Breakdown

- `failed_run`: 132
- `nonfinite_convergence`: 3
- `incomplete_hold`: 3
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 12

## Best By Specialty

- Fastest convergence: 20 ms / H=65 (2.420 s)
- Lowest P95 solve time: 20 ms / H=60 (66.464 ms)
- Smallest cart displacement: 70 ms / H=25 (0.976 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=65 | feasible | 0.273 | 2.420 | 70.116 | 1.438 |
| 30 | 30 ms / H=65 | feasible | 0.518 | 3.240 | 77.332 | 1.598 |
| 40 | 40 ms / H=30 | failed:track_limit_exceeded | - | 2.040 | 111.502 | 1.750 |
| 50 | 50 ms / H=40 | feasible | 0.527 | 3.250 | 122.774 | 1.600 |
| 60 | 60 ms / H=40 | feasible | 0.386 | 3.060 | 172.449 | 1.600 |
| 70 | 70 ms / H=25 | feasible | 0.127 | 2.870 | 98.060 | 0.976 |
| 80 | 80 ms / H=20 | incomplete_hold | - | 2.640 | 187.792 | 1.214 |
| 90 | 90 ms / H=25 | feasible | 0.277 | 3.060 | 147.080 | 1.600 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 15 | 90 ms / H=15 | incomplete_hold | - | 2.610 | 118.448 | 1.590 |
| 20 | 60 ms / H=20 | failed:track_limit_exceeded | - | 2.100 | 83.747 | 1.639 |
| 25 | 70 ms / H=25 | feasible | 0.127 | 2.870 | 98.060 | 0.976 |
| 30 | 60 ms / H=30 | feasible | 0.536 | 3.480 | 84.100 | 1.600 |
| 35 | 70 ms / H=35 | feasible | 0.536 | 3.080 | 225.144 | 1.600 |
| 40 | 60 ms / H=40 | feasible | 0.386 | 3.060 | 172.449 | 1.600 |
| 50 | 60 ms / H=50 | feasible | 0.936 | 3.600 | 430.376 | 1.600 |
| 60 | 20 ms / H=60 | feasible | 0.309 | 2.520 | 66.464 | 1.539 |
| 65 | 20 ms / H=65 | feasible | 0.273 | 2.420 | 70.116 | 1.438 |
| 70 | 20 ms / H=70 | failed:track_limit_exceeded | - | 2.600 | 135.674 | 1.673 |
| 75 | 20 ms / H=75 | failed:track_limit_exceeded | - | 2.960 | 148.245 | 1.613 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:slow_convergence | - | - | 6.956 | 12.140 | 18.805 | 1.600 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 10 | 10 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 17.358 | 32.035 | 55.969 | 1.600 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.600m exceeded limit=1.600m |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 26.964 | 43.608 | 59.810 | 1.600 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 10 | 20 | 0.20 | aborted | failed:slow_convergence | - | - | 34.437 | 64.126 | 89.071 | 1.600 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 10 | 25 | 0.25 | aborted | failed:slow_convergence | - | - | 55.974 | 93.417 | 111.204 | 1.600 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 10 | 30 | 0.30 | aborted | failed:slow_convergence | - | - | 64.448 | 102.510 | 128.281 | 1.565 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 10 | 35 | 0.35 | aborted | failed:slow_convergence | - | - | 82.592 | 125.792 | 158.247 | 1.470 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 10 | 40 | 0.40 | aborted | failed:slow_convergence | - | - | 96.243 | 154.073 | 195.349 | 1.600 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 10 | 45 | 0.45 | aborted | failed:slow_convergence | - | - | 113.696 | 183.399 | 221.141 | 1.600 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 10 | 50 | 0.50 | aborted | failed:slow_convergence | - | - | 119.489 | 194.504 | 414.581 | 1.600 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.43s exceeded cutoff=3.42s |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 25.018 | 74.050 | 195.705 | 1.637 | 59.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.637m exceeded limit=1.600m |
| 10 | 60 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 28.044 | 108.747 | 256.683 | 1.649 | 31.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.649m exceeded limit=1.600m |
| 10 | 65 | 0.65 | aborted | failed:track_limit_exceeded | - | - | 41.178 | 190.712 | 276.131 | 1.637 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.637m exceeded limit=1.600m |
| 10 | 70 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 37.807 | 78.842 | 475.579 | 1.632 | 12.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.632m exceeded limit=1.600m |
| 10 | 75 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 24.298 | 33.083 | 281.229 | 1.606 | 10.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.606m exceeded limit=1.600m |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 7.572 | 13.094 | 14.812 | 1.600 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.26s exceeded cutoff=3.24s |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 19.699 | 31.294 | 48.768 | 1.600 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.600m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 28.255 | 54.906 | 64.394 | 1.686 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.686m exceeded limit=1.600m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 39.715 | 112.958 | 118.771 | 1.623 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.623m exceeded limit=1.600m |
| 20 | 25 | 0.50 | aborted | failed:slow_convergence | - | - | 7.286 | 12.358 | 69.507 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.26s exceeded cutoff=3.24s |
| 20 | 30 | 0.60 | aborted | failed:slow_convergence | - | - | 8.476 | 13.243 | 70.936 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.42s |
| 20 | 35 | 0.70 | aborted | failed:slow_convergence | - | - | 9.974 | 15.871 | 74.058 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.26s exceeded cutoff=3.24s |
| 20 | 40 | 0.80 | aborted | failed:slow_convergence | - | - | 9.991 | 12.516 | 69.092 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.26s exceeded cutoff=3.24s |
| 20 | 45 | 0.90 | aborted | failed:slow_convergence | - | - | 12.923 | 18.985 | 88.777 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.26s exceeded cutoff=3.24s |
| 20 | 50 | 1 | aborted | failed:track_limit_exceeded | - | - | 37.879 | 165.714 | 201.083 | 1.751 | 70.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.751m exceeded limit=1.600m |
| 20 | 55 | 1.10 | aborted | failed:track_limit_exceeded | - | - | 27.981 | 76.435 | 150.173 | 1.637 | 2.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.637m exceeded limit=1.600m |
| 20 | 60 | 1.20 | success | feasible | 0.309 | 2.520 | 20.645 | 66.464 | 131.185 | 1.539 | 79.9 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.273 | 2.420 | 22.534 | 70.116 | 113.278 | 1.438 | 73.1 | none | - |
| 20 | 70 | 1.40 | aborted | failed:track_limit_exceeded | - | 2.600 | 57.412 | 135.674 | 242.357 | 1.673 | 66.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.673m exceeded limit=1.600m |
| 20 | 75 | 1.50 | aborted | failed:track_limit_exceeded | - | 2.960 | 56.514 | 148.245 | 217.619 | 1.613 | 61.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.613m exceeded limit=1.600m |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 13.834 | 49.721 | 96.416 | 1.600 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.600m |
| 30 | 10 | 0.30 | aborted | failed:slow_convergence | - | - | 19.203 | 34.386 | 47.133 | 1.482 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.27s exceeded cutoff=3.24s |
| 30 | 15 | 0.45 | aborted | failed:slow_convergence | - | - | 4.446 | 8.387 | 18.133 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.27s exceeded cutoff=3.24s |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 11.831 | 39.354 | 57.027 | 1.804 | 51.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.804m exceeded limit=1.600m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 40.367 | 97.935 | 100.923 | 1.763 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.763m exceeded limit=1.600m |
| 30 | 30 | 0.90 | aborted | failed:slow_convergence | - | - | 8.822 | 13.964 | 60.006 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.27s exceeded cutoff=3.24s |
| 30 | 35 | 1.05 | aborted | failed:slow_convergence | - | - | 51.937 | 82.838 | 102.387 | 1.028 | 68.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.27s exceeded cutoff=3.24s |
| 30 | 40 | 1.20 | aborted | failed:slow_convergence | - | - | 11.924 | 18.298 | 77.308 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.27s exceeded cutoff=3.24s |
| 30 | 45 | 1.35 | aborted | failed:slow_convergence | - | - | 13.967 | 21.626 | 93.137 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.45s exceeded cutoff=3.42s |
| 30 | 50 | 1.50 | success | nonfinite_convergence | - | - | 23.494 | 57.161 | 167.831 | 0.017 | 0 | none | - |
| 30 | 55 | 1.65 | aborted | failed:track_limit_exceeded | - | - | 29.581 | 100.023 | 138.323 | 1.703 | 56.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.703m exceeded limit=1.600m |
| 30 | 60 | 1.80 | aborted | failed:slow_convergence | - | - | 16.816 | 21.648 | 163.143 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.27s exceeded cutoff=3.24s |
| 30 | 65 | 1.95 | success | feasible | 0.518 | 3.240 | 39.639 | 77.332 | 264.811 | 1.598 | 70.3 | none | - |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 18.511 | 23.444 | 173.944 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.27s exceeded cutoff=3.24s |
| 30 | 75 | 2.25 | success | nonfinite_convergence | - | - | 27.910 | 70.802 | 157.389 | 0.017 | 0 | none | - |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 18.764 | 30.620 | 44.109 | 1.587 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.24s |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 41.987 | 65.265 | 85.291 | 1.690 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.690m exceeded limit=1.600m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 64.780 | 107.192 | 130.751 | 1.839 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.839m exceeded limit=1.600m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 101.326 | 154.365 | 159.080 | 1.616 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.616m exceeded limit=1.600m |
| 40 | 25 | 1 | aborted | failed:track_limit_exceeded | - | - | 27.576 | 81.490 | 85.822 | 1.674 | 37.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.674m exceeded limit=1.600m |
| 40 | 30 | 1.20 | aborted | failed:track_limit_exceeded | - | 2.040 | 46.872 | 111.502 | 127.901 | 1.750 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.750m exceeded limit=1.600m |
| 40 | 35 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 56.092 | 150.089 | 157.244 | 1.686 | 30.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.686m exceeded limit=1.600m |
| 40 | 40 | 1.60 | aborted | failed:track_limit_exceeded | - | 2.560 | 49.892 | 135.376 | 167.710 | 1.671 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.671m exceeded limit=1.600m |
| 40 | 45 | 1.80 | aborted | failed:slow_convergence | - | - | 25.560 | 32.940 | 155.887 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.68s exceeded cutoff=3.64s |
| 40 | 50 | 2 | aborted | failed:track_limit_exceeded | - | - | 57.780 | 175.076 | 175.687 | 1.841 | 53.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.841m exceeded limit=1.600m |
| 40 | 55 | 2.20 | aborted | failed:track_limit_exceeded | - | - | 47.874 | 152.559 | 192.926 | 1.650 | 22.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.650m exceeded limit=1.600m |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 33.148 | 38.661 | 257.628 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.24s |
| 40 | 65 | 2.60 | aborted | failed:track_limit_exceeded | - | - | 76.691 | 229.543 | 283.340 | 1.742 | 63.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.742m exceeded limit=1.600m |
| 40 | 70 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 58.879 | 239.479 | 263.888 | 1.671 | 63.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.671m exceeded limit=1.600m |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 39.155 | 45.732 | 262.656 | 0.017 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.24s |
| 50 | 5 | 0.25 | aborted | failed:slow_convergence | - | - | 15.820 | 26.368 | 42.925 | 1.600 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.65s exceeded cutoff=3.64s |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 38.003 | 77.399 | 80.832 | 1.645 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.645m exceeded limit=1.600m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 55.903 | 109.113 | 120.320 | 1.670 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.670m exceeded limit=1.600m |
| 50 | 20 | 1 | aborted | failed:slow_convergence | - | - | 63.144 | 100.772 | 126.212 | 1.547 | 68.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 50 | 25 | 1.25 | aborted | failed:track_limit_exceeded | - | 2.550 | 38.296 | 98.820 | 123.287 | 1.669 | 76.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.669m exceeded limit=1.600m |
| 50 | 30 | 1.50 | aborted | failed:track_limit_exceeded | - | 2.600 | 54.674 | 134.930 | 352.400 | 1.684 | 56.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.684m exceeded limit=1.600m |
| 50 | 35 | 1.75 | success | feasible | 0.809 | 3.600 | 74.328 | 128.237 | 209.271 | 1.600 | 64.3 | none | - |
| 50 | 40 | 2 | success | feasible | 0.527 | 3.250 | 48.084 | 122.774 | 172.052 | 1.600 | 56.0 | none | - |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 195.480 | 385.172 | 399.082 | 1.600 | 61.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.65s exceeded cutoff=3.64s |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 150.376 | 164.607 | 187.166 | 0.651 | 25.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 160.847 | 177.375 | 191.931 | 0.635 | 12.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 50 | 60 | 3 | success | nonfinite_convergence | - | - | 117.436 | 206.815 | 631.175 | 1.600 | 18.3 | none | - |
| 50 | 65 | 3.25 | aborted | failed:track_limit_exceeded | - | - | 191.713 | 221.812 | 230.447 | 1.600 | 28.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.600m exceeded limit=1.600m |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 203.567 | 224.386 | 232.099 | 1.600 | 38.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 219.042 | 232.613 | 255.039 | 1.600 | 33.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 14.364 | 18.515 | 22.181 | 1.600 | 18.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.600m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 45.906 | 76.329 | 82.273 | 1.733 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.733m exceeded limit=1.600m |
| 60 | 15 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 55.453 | 96.886 | 121.993 | 2.135 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.135m exceeded limit=1.600m |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | 2.100 | 34.046 | 83.747 | 148.440 | 1.639 | 66.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.639m exceeded limit=1.600m |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | 2.520 | 40.299 | 110.919 | 181.277 | 1.780 | 49.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.780m exceeded limit=1.600m |
| 60 | 30 | 1.80 | success | feasible | 0.536 | 3.480 | 40.989 | 84.100 | 103.693 | 1.600 | 59.9 | none | - |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 149.384 | 287.669 | 293.106 | 1.150 | 54.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.24s |
| 60 | 40 | 2.40 | success | feasible | 0.386 | 3.060 | 57.738 | 172.449 | 228.442 | 1.600 | 56.1 | none | - |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 230.232 | 366.718 | 382.859 | 1.600 | 55.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.24s |
| 60 | 50 | 3 | success | feasible | 0.936 | 3.600 | 150.909 | 430.376 | 587.034 | 1.600 | 53.9 | none | - |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 356.974 | 736.947 | 897.928 | 1.502 | 56.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.24s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 381.955 | 1015.935 | 1192.834 | 1.600 | 32.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.24s |
| 60 | 65 | 3.90 | aborted | failed:slow_convergence | - | - | 210.321 | 248.389 | 293.559 | 1.600 | 19.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.24s |
| 60 | 70 | 4.20 | aborted | failed:slow_convergence | - | - | 216.707 | 244.756 | 254.572 | 1.600 | 20.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.24s |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 222.073 | 239.452 | 263.932 | 1.600 | 24.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.24s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 22.802 | 42.997 | 62.753 | 1.901 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.901m exceeded limit=1.600m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 34.906 | 81.632 | 93.831 | 1.607 | 76.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.607m exceeded limit=1.600m |
| 70 | 15 | 1.05 | aborted | failed:slow_convergence | - | - | 72.234 | 112.848 | 129.511 | 1.053 | 75.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.64s exceeded cutoff=3.64s |
| 70 | 20 | 1.40 | success | incomplete_hold | - | 2.240 | 35.864 | 115.247 | 198.165 | 1.242 | 72.4 | none | - |
| 70 | 25 | 1.75 | success | feasible | 0.127 | 2.870 | 47.231 | 98.060 | 151.947 | 0.976 | 61.6 | none | - |
| 70 | 30 | 2.10 | success | feasible | 0.764 | 3.500 | 57.057 | 207.096 | 259.209 | 1.338 | 44.8 | none | - |
| 70 | 35 | 2.45 | success | feasible | 0.536 | 3.080 | 75.221 | 225.144 | 298.292 | 1.600 | 46.2 | none | - |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 291.302 | 491.482 | 498.177 | 1.600 | 52.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.24s |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 457.158 | 1069.051 | 1115.805 | 1.600 | 46.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.24s |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 609.540 | 1194.495 | 1274.716 | 1.594 | 32.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.24s |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 286.967 | 368.372 | 423.861 | 1.600 | 19.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.24s |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 282.597 | 304.790 | 314.693 | 1.600 | 16.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.600m exceeded limit=1.600m |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 294.036 | 333.545 | 387.218 | 1.600 | 25.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.24s |
| 70 | 70 | 4.90 | aborted | failed:track_limit_exceeded | - | - | 409.335 | 799.461 | 824.120 | 1.600 | 34.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.600m |
| 70 | 75 | 5.25 | aborted | failed:track_limit_exceeded | - | - | 890.945 | 1790.282 | 1884.118 | 1.600 | 30.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.600m |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 25.245 | 46.704 | 55.919 | 1.912 | 56.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.912m exceeded limit=1.600m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 48.470 | 85.465 | 87.771 | 1.779 | 67.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.779m exceeded limit=1.600m |
| 80 | 15 | 1.20 | aborted | failed:track_limit_exceeded | - | 3.120 | 37.308 | 108.002 | 124.539 | 1.623 | 49.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.623m exceeded limit=1.600m |
| 80 | 20 | 1.60 | success | incomplete_hold | - | 2.640 | 51.395 | 187.792 | 343.076 | 1.214 | 42.6 | none | - |
| 80 | 25 | 2 | aborted | failed:track_limit_exceeded | - | - | 92.792 | 197.257 | 208.025 | 1.766 | 28.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.766m exceeded limit=1.600m |
| 80 | 30 | 2.40 | aborted | failed:slow_convergence | - | - | 192.401 | 372.602 | 412.773 | 1.362 | 49.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.24s |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 250.397 | 431.126 | 462.944 | 1.221 | 36.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.24s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 385.411 | 799.022 | 929.443 | 1.600 | 26.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.24s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 295.509 | 583.147 | 927.657 | 1.600 | 27.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.24s |
| 80 | 50 | 4 | aborted | failed:track_limit_exceeded | - | - | 266.677 | 314.701 | 322.637 | 1.600 | 17.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.600m exceeded limit=1.600m |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 379.288 | 652.313 | 1024.290 | 1.600 | 23.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.42s |
| 80 | 60 | 4.80 | aborted | failed:track_limit_exceeded | - | - | 218.234 | 601.694 | 859.391 | 1.668 | 29.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.668m exceeded limit=1.600m |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 414.075 | 780.397 | 1482.125 | 1.600 | 30.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.42s |
| 80 | 70 | 5.60 | aborted | failed:track_limit_exceeded | - | - | 264.428 | 556.058 | 594.868 | 1.670 | 28.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.670m exceeded limit=1.600m |
| 80 | 75 | 6 | aborted | failed:track_limit_exceeded | - | - | 505.990 | 1321.260 | 1591.214 | 1.610 | 24.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.610m exceeded limit=1.600m |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 45.377 | 132.875 | 146.781 | 2.375 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.375m exceeded limit=1.600m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 76.957 | 139.667 | 154.216 | 2.276 | 65.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.276m exceeded limit=1.600m |
| 90 | 15 | 1.35 | success | incomplete_hold | - | 2.610 | 34.603 | 118.448 | 157.630 | 1.590 | 44.2 | none | - |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 118.034 | 207.361 | 251.921 | 1.817 | 29.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.817m exceeded limit=1.600m |
| 90 | 25 | 2.25 | success | feasible | 0.277 | 3.060 | 63.209 | 147.080 | 279.666 | 1.600 | 45.8 | none | - |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 334.486 | 546.476 | 676.651 | 1.335 | 32.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.69s exceeded cutoff=3.64s |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 515.464 | 977.156 | 1098.961 | 0.920 | 27.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.33s exceeded cutoff=3.24s |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 348.732 | 919.072 | 1006.902 | 2.112 | 24.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.112m exceeded limit=1.600m |
| 90 | 45 | 4.05 | aborted | failed:slow_convergence | - | - | 609.650 | 1148.039 | 1417.300 | 1.600 | 27.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.33s exceeded cutoff=3.24s |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 439.235 | 853.656 | 1580.821 | 1.946 | 58.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.946m exceeded limit=1.600m |
| 90 | 55 | 4.95 | aborted | failed:track_limit_exceeded | - | - | 272.746 | 578.838 | 621.854 | 1.819 | 30.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.819m exceeded limit=1.600m |
| 90 | 60 | 5.40 | aborted | failed:track_limit_exceeded | - | - | 578.973 | 1271.650 | 1350.937 | 1.600 | 22.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.600m |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 835.897 | 3159.726 | 3547.160 | 1.632 | 12.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.632m exceeded limit=1.600m |
| 90 | 70 | 6.30 | aborted | failed:track_limit_exceeded | - | - | 521.963 | 1123.604 | 1551.720 | 1.739 | 29.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.739m exceeded limit=1.600m |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 897.539 | 1846.384 | 2581.458 | 1.379 | 41.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.69s exceeded cutoff=3.64s |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 41.729 | 70.112 | 73.487 | 1.682 | 71.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.682m exceeded limit=1.600m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 91.789 | 146.456 | 148.096 | 1.913 | 66.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.913m exceeded limit=1.600m |
| 100 | 15 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 98.272 | 176.231 | 177.942 | 1.774 | 27.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.774m exceeded limit=1.600m |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 32.582 | 136.491 | 166.778 | 1.200 | 15.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.24s |
| 100 | 25 | 2.50 | aborted | failed:slow_convergence | - | - | 246.025 | 404.830 | 439.627 | 1.452 | 34.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.24s |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 597.474 | 910.190 | 952.970 | 1.525 | 58.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.50s exceeded cutoff=3.42s |
| 100 | 35 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 296.709 | 353.394 | 354.346 | 1.655 | 22.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.655m exceeded limit=1.600m |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 450.685 | 804.612 | 900.460 | 1.600 | 13.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.600m exceeded limit=1.600m |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 406.879 | 907.803 | 1060.551 | 1.584 | 26.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.24s |
| 100 | 50 | 5 | aborted | failed:track_limit_exceeded | - | - | 267.932 | 654.449 | 816.185 | 1.936 | 28.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.936m exceeded limit=1.600m |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 374.327 | 549.060 | 576.784 | 1.721 | 18.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.721m exceeded limit=1.600m |
| 100 | 60 | 6 | aborted | failed:track_limit_exceeded | - | - | 400.834 | 1041.950 | 1337.649 | 1.788 | 25.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.788m exceeded limit=1.600m |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 627.090 | 1114.294 | 1343.399 | 1.606 | 18.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.606m exceeded limit=1.600m |
| 100 | 70 | 7 | aborted | failed:track_limit_exceeded | - | - | 378.968 | 879.890 | 1328.145 | 1.689 | 28.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.689m exceeded limit=1.600m |
| 100 | 75 | 7.50 | aborted | failed:track_limit_exceeded | - | - | 742.324 | 1768.630 | 2597.167 | 1.942 | 67.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.942m exceeded limit=1.600m |
