# Control-Interval Sweep Summary for 5 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 7 / 7 / 3
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 30 ms / H=65
- Feasibility context: feasible
- Control interval: 30 ms, Horizon: 65 (1.95 s)
- Score: 0
- Convergence time: 3.120 s
- Avg / P95 / Max solve: 68.356 / 106.551 / 159.586 ms
- Cart max displacement: 1.450 m
- Max force: 80.0 N

## Why This Won

- Ranked from 3 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 40 ms / H=45 with max solve time 107.314 ms.
- Smallest cart displacement among converged rows: 40 ms / H=40 with cart max 0.970 m.
- Feasible coverage is 0.020 of the explored grid; relaxed-feasible coverage is 0.020.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 30 ms / H=65 | feasible | 0 | 3.120 | 68.356 | 106.551 | 159.586 | 1.450 | 80.0 |
| 2 | 40 ms / H=50 | feasible | 0.500 | 3.160 | 55.504 | 87.656 | 113.569 | 0.998 | 80 |
| 3 | 40 ms / H=45 | feasible | 1 | 3.240 | 40.222 | 74.766 | 107.314 | 1.136 | 79.9 |

## Failure / Exclusion Breakdown

- `failed_run`: 143
- `nonfinite_convergence`: 0
- `incomplete_hold`: 4
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 3

## Best By Specialty

- Fastest convergence: 30 ms / H=65 (3.120 s)
- Lowest P95 solve time: 40 ms / H=45 (74.766 ms)
- Smallest cart displacement: 40 ms / H=40 (0.970 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=75 | incomplete_hold | - | 2.660 | 104.663 | 1.278 |
| 30 | 30 ms / H=65 | feasible | 0 | 3.120 | 106.551 | 1.450 |
| 40 | 40 ms / H=50 | feasible | 0.500 | 3.160 | 87.656 | 0.998 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 35 | 40 ms / H=35 | incomplete_hold | - | 2.840 | 31.339 | 20.392 |
| 40 | 40 ms / H=40 | incomplete_hold | - | 2.720 | 32.851 | 0.970 |
| 45 | 40 ms / H=45 | feasible | 1 | 3.240 | 74.766 | 1.136 |
| 50 | 40 ms / H=50 | feasible | 0.500 | 3.160 | 87.656 | 0.998 |
| 65 | 30 ms / H=65 | feasible | 0 | 3.120 | 106.551 | 1.450 |
| 75 | 20 ms / H=75 | incomplete_hold | - | 2.660 | 104.663 | 1.278 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:early_abort_slow_convergence | - | - | 5.360 | 11.918 | 109.748 | 7.370 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 10 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 7.682 | 18.303 | 129.220 | 1.600 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 15 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 9.105 | 19.737 | 69.493 | 1.600 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 20 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 11.964 | 23.610 | 130.078 | 1.600 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 25 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 14.343 | 32.438 | 127.345 | 1.600 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 30 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 13.066 | 28.420 | 94.156 | 40.873 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 35 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 17.898 | 37.269 | 134.092 | 1.600 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 40 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 9.281 | 27.270 | 128.232 | 1577.564 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 45 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 17.713 | 60.567 | 201.637 | 375.035 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 50 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 36.788 | 67.223 | 163.632 | 1.601 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 55 | 0.55 | aborted | failed:early_abort_slow_convergence | - | - | 12.982 | 24.231 | 96.326 | 1017.106 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 60 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 27.839 | 58.885 | 154.227 | 338.974 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 65 | 0.65 | aborted | failed:early_abort_slow_convergence | - | - | 14.470 | 23.799 | 67.179 | 365.824 | 18.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 70 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 15.617 | 24.133 | 65.654 | 280.739 | 14.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 75 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 16.674 | 24.561 | 82.885 | 372.702 | 18.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 20 | 5 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 2.696 | 5.776 | 13.094 | 1.601 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 10 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 6.055 | 11.382 | 21.273 | 1.600 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 15 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 10.770 | 19.583 | 32.936 | 1.600 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 20 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 10.751 | 18.766 | 44.535 | 1.600 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 25 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 5.817 | 10.603 | 23.455 | 819.799 | 41.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 30 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 7.126 | 11.801 | 30.314 | 407.375 | 20.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 35 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 8.152 | 13.624 | 31.385 | 1.319 | 0.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 40 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 12.814 | 37.330 | 99.539 | 260.456 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 45 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 10.341 | 16.877 | 30.223 | 246.512 | 12.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 50 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 11.824 | 18.339 | 57.562 | 439.203 | 22.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 55 | 1.10 | aborted | failed:early_abort_slow_convergence | - | - | 12.559 | 19.120 | 45.520 | 366.122 | 18.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 60 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 14.146 | 21.499 | 78.428 | 395.898 | 20.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 65 | 1.30 | aborted | failed:early_abort_slow_convergence | - | - | 15.394 | 22.689 | 66.212 | 374.120 | 18.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 70 | 1.40 | aborted | failed:early_abort_slow_convergence | - | - | 16.454 | 23.505 | 88.705 | 328.255 | 16.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 75 | 1.50 | success | incomplete_hold | - | 2.660 | 34.833 | 104.663 | 147.296 | 1.278 | 80 | none | - |
| 30 | 5 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 3.038 | 6.064 | 16.437 | 1.600 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 10 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 3.241 | 8.003 | 22.294 | 522.012 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 15 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 7.642 | 19.443 | 28.300 | 486.738 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 20 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 6.244 | 16.235 | 40.409 | 300.755 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 25 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 8.075 | 21.392 | 35.820 | 1188.688 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 30 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 8.230 | 17.858 | 37.917 | 879.272 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 35 | 1.05 | aborted | failed:early_abort_slow_convergence | - | - | 10.822 | 29.019 | 61.081 | 1055.858 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 40 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 9.723 | 15.984 | 32.230 | 1241.733 | 63.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 45 | 1.35 | aborted | failed:early_abort_slow_convergence | - | - | 14.785 | 41.601 | 74.939 | 379.985 | 75.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 50 | 1.50 | success | incomplete_hold | - | 2.850 | 19.788 | 47.964 | 95.590 | 13.177 | 80.0 | none | - |
| 30 | 55 | 1.65 | aborted | failed:early_abort_slow_convergence | - | - | 16.359 | 34.709 | 76.387 | 114.983 | 35.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 60 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 22.776 | 73.415 | 111.515 | 557.627 | 69.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 65 | 1.95 | success | feasible | 0 | 3.120 | 68.356 | 106.551 | 159.586 | 1.450 | 80.0 | none | - |
| 30 | 70 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 17.689 | 23.932 | 108.443 | 50.216 | 2.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 75 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 18.314 | 24.779 | 75.343 | 43.739 | 2.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 40 | 5 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 2.157 | 4.796 | 9.836 | 648.447 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 10 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 3.051 | 7.814 | 18.837 | 280.615 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 15 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 4.572 | 10.637 | 24.415 | 345.814 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 20 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 6.314 | 15.165 | 28.586 | 802.847 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 25 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 6.894 | 15.090 | 36.019 | 3.797 | 39.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 30 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 8.263 | 14.391 | 56.977 | 125.623 | 52.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 35 | 1.40 | success | incomplete_hold | - | 2.840 | 13.657 | 31.339 | 68.512 | 20.392 | 66.9 | none | - |
| 40 | 40 | 1.60 | success | incomplete_hold | - | 2.720 | 16.988 | 32.851 | 75.697 | 0.970 | 69.9 | none | - |
| 40 | 45 | 1.80 | success | feasible | 1 | 3.240 | 40.222 | 74.766 | 107.314 | 1.136 | 79.9 | none | - |
| 40 | 50 | 2 | success | feasible | 0.500 | 3.160 | 55.504 | 87.656 | 113.569 | 0.998 | 80 | none | - |
| 40 | 55 | 2.20 | aborted | failed:early_abort_slow_convergence | - | - | 18.144 | 54.519 | 80.622 | 3.097 | 43.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.68s exceeded cutoff=5.66s |
| 40 | 60 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 28.099 | 70.309 | 173.801 | 32.823 | 33.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.68s exceeded cutoff=5.66s |
| 40 | 65 | 2.60 | aborted | failed:early_abort_slow_convergence | - | - | 20.325 | 47.459 | 107.302 | 13.344 | 18.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.68s exceeded cutoff=5.66s |
| 40 | 70 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 25.027 | 82.814 | 107.483 | 5.376 | 32.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.68s exceeded cutoff=5.66s |
| 40 | 75 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 41.734 | 171.980 | 245.318 | 37.877 | 20.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.68s exceeded cutoff=5.66s |
| 50 | 5 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 3.401 | 7.811 | 18.782 | 1.600 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 50 | 10 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 3.224 | 7.407 | 13.039 | 408.745 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 50 | 15 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 4.537 | 10.046 | 19.346 | 300.049 | 50.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 50 | 20 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 5.429 | 11.739 | 16.103 | 29.575 | 39.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 50 | 25 | 1.25 | aborted | failed:early_abort_slow_convergence | - | - | 10.143 | 27.096 | 41.962 | 20.804 | 64.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 50 | 30 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 8.740 | 19.648 | 41.999 | 105.826 | 17.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 50 | 35 | 1.75 | aborted | failed:early_abort_slow_convergence | - | - | 9.542 | 18.172 | 38.751 | 0.725 | 20.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 50 | 40 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 13.211 | 36.001 | 45.260 | 61.408 | 32.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 50 | 45 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 13.915 | 32.953 | 63.053 | 19.984 | 30.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 50 | 50 | 2.50 | aborted | failed:early_abort_slow_convergence | - | - | 14.822 | 37.835 | 59.444 | 29.553 | 16.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 50 | 55 | 2.75 | aborted | failed:early_abort_slow_convergence | - | - | 20.344 | 60.693 | 74.785 | 41.923 | 12.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 50 | 60 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 19.568 | 48.302 | 75.614 | 80.450 | 15.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 50 | 65 | 3.25 | aborted | failed:early_abort_slow_convergence | - | - | 31.989 | 91.019 | 188.833 | 53.655 | 23.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 50 | 70 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 35.938 | 84.565 | 170.507 | 21.273 | 21.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 50 | 75 | 3.75 | aborted | failed:early_abort_slow_convergence | - | - | 37.226 | 148.496 | 230.342 | 53.460 | 19.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 60 | 5 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 2.000 | 4.428 | 7.821 | 108.480 | 28.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 60 | 10 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 3.194 | 6.945 | 11.235 | 345.209 | 52.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 60 | 15 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 4.528 | 10.113 | 15.995 | 219.833 | 59.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 60 | 20 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 5.995 | 12.889 | 23.443 | 312.307 | 75.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 60 | 25 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 7.427 | 17.551 | 30.873 | 122.731 | 18.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 60 | 30 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 9.210 | 21.630 | 33.124 | 5.117 | 18.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 60 | 35 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 8.948 | 14.136 | 38.284 | 63.603 | 28.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 60 | 40 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 12.014 | 27.388 | 49.119 | 247.540 | 40.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 60 | 45 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 13.217 | 21.309 | 63.506 | 40.573 | 18.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 60 | 50 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 16.669 | 49.673 | 74.691 | 13.864 | 5.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 60 | 55 | 3.30 | aborted | failed:early_abort_slow_convergence | - | - | 26.311 | 65.860 | 128.795 | 17.673 | 27.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 60 | 60 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 17.600 | 40.848 | 95.110 | 34.548 | 21.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 60 | 65 | 3.90 | aborted | failed:early_abort_slow_convergence | - | - | 24.555 | 64.719 | 70.343 | 82.607 | 18.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 60 | 70 | 4.20 | aborted | failed:early_abort_slow_convergence | - | - | 22.790 | 49.969 | 82.054 | 93.086 | 14.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 60 | 75 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 28.974 | 71.095 | 193.730 | 103.424 | 17.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 70 | 5 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 2.470 | 7.212 | 17.101 | 329.521 | 68.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 70 | 10 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 3.438 | 8.982 | 14.373 | 16.609 | 37.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 70 | 15 | 1.05 | aborted | failed:early_abort_slow_convergence | - | - | 4.798 | 10.175 | 24.117 | 282.631 | 43.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 70 | 20 | 1.40 | aborted | failed:early_abort_slow_convergence | - | - | 6.997 | 15.168 | 25.600 | 37.449 | 20.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 70 | 25 | 1.75 | aborted | failed:early_abort_slow_convergence | - | - | 8.598 | 18.249 | 41.209 | 36.110 | 18.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 70 | 30 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 9.981 | 18.733 | 45.488 | 4.817 | 22.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 70 | 35 | 2.45 | aborted | failed:early_abort_slow_convergence | - | - | 20.194 | 56.278 | 94.810 | 43.609 | 26.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 70 | 40 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 13.228 | 20.323 | 75.437 | 45.797 | 13.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 70 | 45 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 15.615 | 27.509 | 91.688 | 13.476 | 13.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 70 | 50 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 21.165 | 56.043 | 102.712 | 18.004 | 21.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 70 | 55 | 3.85 | aborted | failed:early_abort_slow_convergence | - | - | 21.718 | 63.348 | 96.612 | 17.572 | 15.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 70 | 60 | 4.20 | aborted | failed:early_abort_slow_convergence | - | - | 22.834 | 66.075 | 88.627 | 397.787 | 74.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 70 | 65 | 4.55 | aborted | failed:early_abort_slow_convergence | - | - | 23.431 | 50.073 | 152.242 | 71.963 | 14.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 70 | 70 | 4.90 | aborted | failed:early_abort_slow_convergence | - | - | 23.897 | 34.144 | 134.030 | 45.969 | 23.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 70 | 75 | 5.25 | aborted | failed:early_abort_slow_convergence | - | - | 25.305 | 40.018 | 135.541 | 33.586 | 26.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 80 | 5 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 1.922 | 4.663 | 8.803 | 214.895 | 56.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.68s exceeded cutoff=5.66s |
| 80 | 10 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 3.184 | 7.057 | 10.333 | 229.770 | 35.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.68s exceeded cutoff=5.66s |
| 80 | 15 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 5.288 | 14.901 | 26.273 | 111.324 | 29.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.68s exceeded cutoff=5.66s |
| 80 | 20 | 1.60 | aborted | failed:early_abort_slow_convergence | - | - | 6.128 | 9.374 | 33.250 | 47.703 | 18.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.68s exceeded cutoff=5.66s |
| 80 | 25 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 7.235 | 13.238 | 33.623 | 75.585 | 20.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.68s exceeded cutoff=5.66s |
| 80 | 30 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 9.355 | 20.106 | 35.408 | 7.496 | 20.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.68s exceeded cutoff=5.66s |
| 80 | 35 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 11.033 | 21.867 | 47.407 | 28.514 | 12.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.68s exceeded cutoff=5.66s |
| 80 | 40 | 3.20 | aborted | failed:early_abort_slow_convergence | - | - | 13.002 | 27.601 | 57.598 | 5.287 | 14.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.68s exceeded cutoff=5.66s |
| 80 | 45 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 14.271 | 32.094 | 62.256 | 48.153 | 20.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.68s exceeded cutoff=5.66s |
| 80 | 50 | 4 | aborted | failed:early_abort_slow_convergence | - | - | 16.497 | 37.060 | 92.991 | 81.510 | 12.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.68s exceeded cutoff=5.66s |
| 80 | 55 | 4.40 | aborted | failed:early_abort_slow_convergence | - | - | 17.441 | 36.621 | 87.805 | 32.353 | 5.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.68s exceeded cutoff=5.66s |
| 80 | 60 | 4.80 | aborted | failed:early_abort_slow_convergence | - | - | 18.668 | 32.183 | 79.347 | 28.971 | 15.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.68s exceeded cutoff=5.66s |
| 80 | 65 | 5.20 | aborted | failed:early_abort_slow_convergence | - | - | 19.972 | 32.485 | 87.646 | 46.373 | 20.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.68s exceeded cutoff=5.66s |
| 80 | 70 | 5.60 | aborted | failed:early_abort_slow_convergence | - | - | 21.895 | 38.810 | 93.380 | 63.919 | 19.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.68s exceeded cutoff=5.66s |
| 80 | 75 | 6 | aborted | failed:early_abort_slow_convergence | - | - | 28.046 | 64.865 | 107.624 | 43.210 | 13.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.68s exceeded cutoff=5.66s |
| 90 | 5 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 1.778 | 3.948 | 6.586 | 114.846 | 37.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 90 | 10 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 3.306 | 6.480 | 10.279 | 234.033 | 34.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 90 | 15 | 1.35 | aborted | failed:early_abort_slow_convergence | - | - | 5.133 | 10.458 | 23.822 | 226.961 | 34.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 90 | 20 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 7.715 | 14.573 | 23.339 | 2.133 | 17.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 90 | 25 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 9.799 | 20.663 | 48.789 | 40.856 | 18.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 90 | 30 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 12.131 | 29.356 | 46.290 | 23.217 | 16.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 90 | 35 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 14.295 | 35.634 | 64.681 | 26.377 | 6.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 90 | 40 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 15.044 | 29.314 | 84.339 | 31.342 | 18.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 90 | 45 | 4.05 | aborted | failed:early_abort_slow_convergence | - | - | 16.346 | 30.615 | 73.422 | 79.044 | 11.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 90 | 50 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 18.465 | 40.803 | 83.428 | 21.197 | 7.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 90 | 55 | 4.95 | aborted | failed:early_abort_slow_convergence | - | - | 20.119 | 38.310 | 135.454 | 13.896 | 16.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 90 | 60 | 5.40 | aborted | failed:early_abort_slow_convergence | - | - | 23.187 | 56.190 | 125.215 | 45.071 | 19.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 90 | 65 | 5.85 | aborted | failed:early_abort_slow_convergence | - | - | 25.823 | 53.687 | 134.152 | 42.026 | 14.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 90 | 70 | 6.30 | aborted | failed:early_abort_slow_convergence | - | - | 26.862 | 57.952 | 128.809 | 82.203 | 12.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 90 | 75 | 6.75 | aborted | failed:early_abort_slow_convergence | - | - | 26.452 | 45.768 | 140.561 | 59.699 | 9.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.67s exceeded cutoff=5.66s |
| 100 | 5 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 2.367 | 6.473 | 11.649 | 174.725 | 25.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 100 | 10 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 3.673 | 7.667 | 14.783 | 123.892 | 22.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 100 | 15 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 5.003 | 9.732 | 32.682 | 57.823 | 8.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 100 | 20 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 6.941 | 13.176 | 32.636 | 98.466 | 18.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 100 | 25 | 2.50 | aborted | failed:early_abort_slow_convergence | - | - | 8.577 | 15.867 | 28.845 | 17.544 | 21.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 100 | 30 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 10.231 | 21.661 | 37.528 | 76.424 | 12.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 100 | 35 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 11.728 | 20.723 | 46.902 | 20.938 | 15.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 100 | 40 | 4 | aborted | failed:early_abort_slow_convergence | - | - | 16.018 | 31.331 | 80.051 | 69.399 | 10.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 100 | 45 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 13.658 | 19.687 | 42.751 | 4.412 | 5.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 100 | 50 | 5 | aborted | failed:early_abort_slow_convergence | - | - | 16.059 | 29.080 | 65.302 | 52.929 | 15.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 100 | 55 | 5.50 | aborted | failed:early_abort_slow_convergence | - | - | 16.960 | 28.201 | 96.267 | 60.161 | 18.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 100 | 60 | 6 | aborted | failed:early_abort_slow_convergence | - | - | 17.591 | 27.236 | 84.406 | 48.834 | 11.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 100 | 65 | 6.50 | aborted | failed:early_abort_slow_convergence | - | - | 21.633 | 58.902 | 79.612 | 78.473 | 11.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 100 | 70 | 7 | aborted | failed:early_abort_slow_convergence | - | - | 18.901 | 55.286 | 82.955 | 50.271 | 7.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
| 100 | 75 | 7.50 | aborted | failed:early_abort_slow_convergence | - | - | 18.872 | 33.945 | 106.408 | 31.065 | 6.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.70s exceeded cutoff=5.66s |
