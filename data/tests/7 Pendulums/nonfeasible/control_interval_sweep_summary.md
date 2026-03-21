# Control-Interval Sweep Summary for 7 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 6 / 6 / 4
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 70 ms / H=25
- Feasibility context: feasible
- Control interval: 70 ms, Horizon: 25 (1.75 s)
- Score: 0
- Convergence time: 2.730 s
- Avg / P95 / Max solve: 312.929 / 497.251 / 641.703 ms
- Cart max displacement: 1.258 m
- Max force: 54.7 N

## Why This Won

- Ranked from 4 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 70 ms / H=25 with max solve time 641.703 ms.
- Smallest cart displacement among converged rows: 70 ms / H=25 with cart max 1.258 m.
- Feasible coverage is 0.027 of the explored grid; relaxed-feasible coverage is 0.027.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms / H=25 | feasible | 0 | 2.730 | 312.929 | 497.251 | 641.703 | 1.258 | 54.7 |
| 2 | 50 ms / H=40 | feasible | 0.333 | 3.750 | 735.296 | 1254.753 | 1866.238 | 1.349 | 72.5 |
| 3 | 30 ms / H=75 | feasible | 0.667 | 4.110 | 1421.604 | 2418.355 | 3986.248 | 1.715 | 109.9 |
| 4 | 30 ms / H=60 | feasible | 1 | 4.710 | 973.956 | 1694.421 | 2574.113 | 2.000 | 110.0 |

## Failure / Exclusion Breakdown

- `failed_run`: 144
- `nonfinite_convergence`: 0
- `incomplete_hold`: 2
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 4

## Best By Specialty

- Fastest convergence: 70 ms / H=25 (2.730 s)
- Lowest P95 solve time: 70 ms / H=25 (497.251 ms)
- Smallest cart displacement: 70 ms / H=25 (1.258 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=65 | incomplete_hold | - | 2.340 | 1610.951 | 419.385 |
| 30 | 30 ms / H=75 | feasible | 0.667 | 4.110 | 2418.355 | 1.715 |
| 50 | 50 ms / H=40 | feasible | 0.333 | 3.750 | 1254.753 | 1.349 |
| 70 | 70 ms / H=25 | feasible | 0 | 2.730 | 497.251 | 1.258 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 25 | 70 ms / H=25 | feasible | 0 | 2.730 | 497.251 | 1.258 |
| 40 | 50 ms / H=40 | feasible | 0.333 | 3.750 | 1254.753 | 1.349 |
| 55 | 20 ms / H=55 | incomplete_hold | - | 2.420 | 1129.743 | 1331.021 |
| 60 | 30 ms / H=60 | feasible | 1 | 4.710 | 1694.421 | 2.000 |
| 65 | 20 ms / H=65 | incomplete_hold | - | 2.340 | 1610.951 | 419.385 |
| 75 | 30 ms / H=75 | feasible | 0.667 | 4.110 | 2418.355 | 1.715 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:early_abort_slow_convergence | - | - | 63.766 | 124.685 | 478.268 | 2.122 | 110 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 10 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 102.153 | 178.427 | 461.464 | 2.000 | 110 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 15 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 117.360 | 205.017 | 555.521 | 2.000 | 110 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 20 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 171.206 | 293.160 | 686.391 | 2.000 | 110.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 25 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 192.965 | 345.370 | 929.973 | 1.847 | 110 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 30 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 224.348 | 428.902 | 673.098 | 2.000 | 110.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 35 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 238.169 | 488.296 | 1083.340 | 2.000 | 110.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 40 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 228.428 | 495.845 | 855.151 | 46.306 | 110.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 45 | 0.45 | aborted | failed:early_abort_max_solve_time | - | - | 661.385 | 1357.184 | 6053.602 | 2.000 | 110.0 | early_abort_max_solve_time | early_abort_max_solve_time: solve_time=6.05s exceeded cutoff=5.00s |
| 10 | 50 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 342.478 | 1018.641 | 2154.520 | 48.383 | 110.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 55 | 0.55 | aborted | failed:early_abort_slow_convergence | - | - | 336.851 | 1229.434 | 2647.938 | 1235.369 | 110.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 60 | 0.60 | aborted | failed:early_abort_max_solve_time | - | - | 728.956 | 1522.949 | 7405.592 | 2.000 | 110.0 | early_abort_max_solve_time | early_abort_max_solve_time: solve_time=7.41s exceeded cutoff=5.00s |
| 10 | 65 | 0.65 | aborted | failed:early_abort_slow_convergence | - | - | 175.560 | 285.184 | 983.075 | 0.023 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 70 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 174.957 | 232.727 | 623.373 | 0.023 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 75 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 186.567 | 237.220 | 1713.638 | 0.023 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 20 | 5 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 48.316 | 75.591 | 240.758 | 2.000 | 110 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 10 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 82.490 | 177.294 | 354.814 | 52.310 | 110.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 15 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 242.595 | 631.395 | 2668.498 | 2.000 | 110.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 20 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 113.882 | 342.332 | 826.682 | 1104.375 | 110.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 25 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 350.169 | 979.942 | 2903.668 | 237.400 | 110.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 30 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 134.110 | 426.675 | 834.557 | 1660.854 | 110.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 35 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 117.137 | 235.358 | 782.504 | 0.023 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 40 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 140.251 | 264.373 | 1123.070 | 0.023 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 45 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 154.454 | 278.144 | 1077.926 | 0.023 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 50 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 166.366 | 318.158 | 1067.585 | 0.023 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 55 | 1.10 | success | incomplete_hold | - | 2.420 | 377.807 | 1129.743 | 2884.210 | 1331.021 | 110.0 | none | - |
| 20 | 60 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 361.988 | 1061.961 | 2048.067 | 501.574 | 110.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 65 | 1.30 | success | incomplete_hold | - | 2.340 | 540.472 | 1610.951 | 3805.110 | 419.385 | 110.0 | none | - |
| 20 | 70 | 1.40 | aborted | failed:early_abort_slow_convergence | - | - | 776.314 | 1265.537 | 2968.264 | 1.939 | 110 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 75 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 867.238 | 2175.753 | 3082.602 | 1.803 | 110.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 5 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 45.796 | 92.021 | 143.107 | 83.306 | 110 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 10 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 40.223 | 120.589 | 177.832 | 1512.032 | 110.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 15 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 40.311 | 55.548 | 285.892 | 473.608 | 26.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 20 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 61.372 | 90.455 | 288.073 | 0.023 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 25 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 91.239 | 170.221 | 515.685 | 144.657 | 7.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 30 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 113.209 | 216.160 | 883.943 | 192.811 | 10.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 35 | 1.05 | aborted | failed:early_abort_slow_convergence | - | - | 98.936 | 119.674 | 825.873 | 163.698 | 9.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 40 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 115.712 | 146.453 | 557.624 | 282.699 | 15.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 45 | 1.35 | aborted | failed:early_abort_slow_convergence | - | - | 127.147 | 157.077 | 430.593 | 0.023 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 50 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 144.132 | 176.942 | 863.982 | 662.111 | 36.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 55 | 1.65 | aborted | failed:early_abort_slow_convergence | - | - | 639.270 | 919.700 | 1542.902 | 2.000 | 28.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 60 | 1.80 | success | feasible | 1 | 4.710 | 973.956 | 1694.421 | 2574.113 | 2.000 | 110.0 | none | - |
| 30 | 65 | 1.95 | aborted | failed:early_abort_slow_convergence | - | - | 192.087 | 247.201 | 1011.070 | 0.023 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 70 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 213.513 | 281.387 | 1035.211 | 0.023 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 75 | 2.25 | success | feasible | 0.667 | 4.110 | 1421.604 | 2418.355 | 3986.248 | 1.715 | 109.9 | none | - |
| 40 | 5 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 52.620 | 80.954 | 122.425 | 2.000 | 110 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 10 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 42.063 | 97.393 | 255.209 | 1294.677 | 110.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 15 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 81.909 | 230.936 | 588.382 | 1493.076 | 110.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 20 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 82.761 | 167.246 | 663.540 | 141.363 | 7.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 25 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 96.855 | 169.184 | 542.046 | 372.787 | 20.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 30 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 96.745 | 154.104 | 285.219 | 0.023 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 35 | 1.40 | aborted | failed:early_abort_slow_convergence | - | - | 150.665 | 677.915 | 1385.570 | 182.823 | 98.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 40 | 1.60 | aborted | failed:early_abort_slow_convergence | - | - | 121.810 | 179.183 | 599.157 | 40.890 | 2.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 45 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 131.855 | 188.655 | 939.608 | 60.976 | 3.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 50 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 139.617 | 196.941 | 809.162 | 525.945 | 28.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 55 | 2.20 | aborted | failed:early_abort_slow_convergence | - | - | 156.045 | 239.566 | 818.982 | 351.379 | 19.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 60 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 185.711 | 297.109 | 1112.671 | 1366.979 | 74.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 65 | 2.60 | aborted | failed:early_abort_slow_convergence | - | - | 202.271 | 317.936 | 1122.609 | 1417.716 | 77.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 70 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 223.574 | 353.151 | 1418.919 | 1867.613 | 104.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 75 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 237.519 | 379.859 | 1125.124 | 1623.602 | 88.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 50 | 5 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 62.195 | 128.521 | 314.384 | 2.000 | 110 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.05s exceeded cutoff=10.00s |
| 50 | 10 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 36.685 | 89.747 | 243.780 | 1211.067 | 103.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.05s exceeded cutoff=10.00s |
| 50 | 15 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 68.876 | 201.135 | 550.480 | 1668.013 | 110.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.05s exceeded cutoff=10.00s |
| 50 | 20 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 65.335 | 111.998 | 433.853 | 32.265 | 27.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.05s exceeded cutoff=10.00s |
| 50 | 25 | 1.25 | aborted | failed:early_abort_slow_convergence | - | - | 86.127 | 219.492 | 517.942 | 121.263 | 59.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.05s exceeded cutoff=10.00s |
| 50 | 30 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 194.124 | 729.029 | 1131.272 | 4.423 | 68.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.05s exceeded cutoff=10.00s |
| 50 | 35 | 1.75 | aborted | failed:early_abort_slow_convergence | - | - | 178.505 | 601.292 | 768.430 | 862.433 | 74.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.05s exceeded cutoff=10.00s |
| 50 | 40 | 2 | success | feasible | 0.333 | 3.750 | 735.296 | 1254.753 | 1866.238 | 1.349 | 72.5 | none | - |
| 50 | 45 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 301.990 | 984.517 | 2245.917 | 517.865 | 83.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.05s exceeded cutoff=10.00s |
| 50 | 50 | 2.50 | aborted | failed:early_abort_slow_convergence | - | - | 639.426 | 2124.093 | 3870.335 | 161.546 | 80.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=7.75s exceeded cutoff=7.71s |
| 50 | 55 | 2.75 | aborted | failed:early_abort_slow_convergence | - | - | 1037.706 | 2086.034 | 3686.065 | 1.997 | 39.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=7.75s exceeded cutoff=7.71s |
| 50 | 60 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 768.176 | 2141.435 | 3679.433 | 21.262 | 32.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=7.75s exceeded cutoff=7.71s |
| 50 | 65 | 3.25 | aborted | failed:early_abort_slow_convergence | - | - | 494.845 | 2053.702 | 2451.805 | 58.876 | 31.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=7.75s exceeded cutoff=7.71s |
| 50 | 70 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 458.698 | 1475.248 | 3579.847 | 174.891 | 30.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=7.75s exceeded cutoff=7.71s |
| 50 | 75 | 3.75 | aborted | failed:early_abort_slow_convergence | - | - | 772.174 | 2564.447 | 3347.413 | 53.374 | 61.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.80s exceeded cutoff=6.75s |
| 60 | 5 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 54.169 | 90.456 | 120.782 | 2 | 110.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=7.74s exceeded cutoff=7.71s |
| 60 | 10 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 45.887 | 163.915 | 257.127 | 237.064 | 109.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=7.74s exceeded cutoff=7.71s |
| 60 | 15 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 63.536 | 177.263 | 365.419 | 685.424 | 69.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=7.74s exceeded cutoff=7.71s |
| 60 | 20 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 112.511 | 426.893 | 639.779 | 569.559 | 72.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=7.56s exceeded cutoff=6.75s |
| 60 | 25 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 119.003 | 467.289 | 541.476 | 39.428 | 20.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.78s exceeded cutoff=6.75s |
| 60 | 30 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 221.441 | 539.361 | 1052.236 | 32.000 | 59.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.78s exceeded cutoff=6.75s |
| 60 | 35 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 313.840 | 888.964 | 2052.604 | 22.125 | 71.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.78s exceeded cutoff=6.75s |
| 60 | 40 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 208.761 | 585.159 | 1049.941 | 6.287 | 32.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.78s exceeded cutoff=6.75s |
| 60 | 45 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 877.882 | 1558.567 | 2296.524 | 1.999 | 29.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.78s exceeded cutoff=6.75s |
| 60 | 50 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 569.508 | 1231.328 | 3137.992 | 9.814 | 17.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.78s exceeded cutoff=6.75s |
| 60 | 55 | 3.30 | aborted | failed:early_abort_slow_convergence | - | - | 462.627 | 2289.892 | 2727.308 | 37.314 | 22.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.78s exceeded cutoff=6.75s |
| 60 | 60 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 389.551 | 1364.224 | 1990.838 | 109.747 | 19.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.78s exceeded cutoff=6.75s |
| 60 | 65 | 3.90 | aborted | failed:early_abort_slow_convergence | - | - | 914.417 | 2422.357 | 4375.389 | 26.517 | 60.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.78s exceeded cutoff=6.75s |
| 60 | 70 | 4.20 | aborted | failed:early_abort_max_solve_time | - | - | 1450.911 | 2769.290 | 5247.337 | 1.946 | 24.9 | early_abort_max_solve_time | early_abort_max_solve_time: solve_time=5.25s exceeded cutoff=5.00s |
| 60 | 75 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 1341.867 | 2697.014 | 4451.604 | 1.972 | 34.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.72s exceeded cutoff=5.73s |
| 70 | 5 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 28.781 | 72.305 | 209.750 | 221.287 | 102.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.79s exceeded cutoff=6.75s |
| 70 | 10 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 33.108 | 95.031 | 164.177 | 220.878 | 109.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.79s exceeded cutoff=6.75s |
| 70 | 15 | 1.05 | aborted | failed:early_abort_slow_convergence | - | - | 60.892 | 216.974 | 335.381 | 258.581 | 42.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.79s exceeded cutoff=6.75s |
| 70 | 20 | 1.40 | aborted | failed:early_abort_slow_convergence | - | - | 96.596 | 330.240 | 625.830 | 71.997 | 49.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.79s exceeded cutoff=6.75s |
| 70 | 25 | 1.75 | success | feasible | 0 | 2.730 | 312.929 | 497.251 | 641.703 | 1.258 | 54.7 | none | - |
| 70 | 30 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 198.355 | 486.978 | 819.088 | 49.609 | 39.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.79s exceeded cutoff=6.75s |
| 70 | 35 | 2.45 | aborted | failed:early_abort_slow_convergence | - | - | 182.585 | 576.389 | 856.937 | 62.479 | 28.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.79s exceeded cutoff=6.75s |
| 70 | 40 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 212.788 | 679.439 | 814.837 | 41.088 | 10.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.79s exceeded cutoff=6.75s |
| 70 | 45 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 407.056 | 1060.969 | 1971.399 | 4.845 | 19.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.79s exceeded cutoff=6.75s |
| 70 | 50 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 173.941 | 603.247 | 1001.059 | 66.049 | 21.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.79s exceeded cutoff=6.75s |
| 70 | 55 | 3.85 | aborted | failed:early_abort_slow_convergence | - | - | 370.211 | 921.624 | 1711.168 | 23.079 | 26.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.79s exceeded cutoff=6.75s |
| 70 | 60 | 4.20 | aborted | failed:early_abort_slow_convergence | - | - | 918.004 | 2032.862 | 2861.756 | 3.719 | 28.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.74s exceeded cutoff=5.73s |
| 70 | 65 | 4.55 | aborted | failed:early_abort_slow_convergence | - | - | 589.839 | 1841.116 | 3496.224 | 30.236 | 25.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.74s exceeded cutoff=5.73s |
| 70 | 70 | 4.90 | aborted | failed:early_abort_slow_convergence | - | - | 248.360 | 832.711 | 1280.957 | 53.540 | 16.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.74s exceeded cutoff=5.73s |
| 70 | 75 | 5.25 | aborted | failed:early_abort_slow_convergence | - | - | 245.110 | 763.220 | 1456.711 | 17.801 | 20.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.74s exceeded cutoff=5.73s |
| 80 | 5 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 27.387 | 74.705 | 118.166 | 54.699 | 58.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 80 | 10 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 50.094 | 168.475 | 317.763 | 128.920 | 110.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 80 | 15 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 99.675 | 337.826 | 662.995 | 102.903 | 51.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 80 | 20 | 1.60 | aborted | failed:early_abort_slow_convergence | - | - | 112.350 | 364.032 | 540.966 | 41.893 | 21.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 80 | 25 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 196.237 | 581.660 | 852.133 | 344.763 | 93.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 80 | 30 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 202.879 | 639.011 | 972.942 | 20.038 | 37.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 80 | 35 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 170.726 | 626.968 | 912.027 | 52.290 | 16.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 80 | 40 | 3.20 | aborted | failed:early_abort_slow_convergence | - | - | 329.118 | 929.542 | 1293.136 | 15.534 | 15.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 80 | 45 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 240.225 | 780.426 | 1039.035 | 23.364 | 17.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 80 | 50 | 4 | aborted | failed:early_abort_slow_convergence | - | - | 314.928 | 1062.414 | 1420.079 | 27.527 | 17.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 80 | 55 | 4.40 | aborted | failed:early_abort_slow_convergence | - | - | 471.853 | 1520.153 | 3047.051 | 26.551 | 23.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 80 | 60 | 4.80 | aborted | failed:early_abort_slow_convergence | - | - | 597.501 | 1831.394 | 3077.271 | 46.637 | 22.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 80 | 65 | 5.20 | aborted | failed:early_abort_slow_convergence | - | - | 426.061 | 1445.185 | 4074.526 | 84.636 | 17.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 80 | 70 | 5.60 | aborted | failed:early_abort_slow_convergence | - | - | 677.323 | 2522.444 | 3933.034 | 51.016 | 26.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 80 | 75 | 6 | aborted | failed:early_abort_slow_convergence | - | - | 488.277 | 1690.966 | 2914.644 | 6.684 | 23.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 90 | 5 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 27.862 | 121.730 | 143.432 | 23.141 | 70.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 90 | 10 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 48.235 | 151.901 | 302.021 | 190.729 | 34.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 90 | 15 | 1.35 | aborted | failed:early_abort_slow_convergence | - | - | 96.922 | 380.477 | 829.467 | 163.061 | 36.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 90 | 20 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 103.394 | 344.765 | 589.559 | 7.293 | 34.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 90 | 25 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 117.285 | 448.291 | 495.356 | 88.118 | 24.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 90 | 30 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 145.001 | 507.120 | 859.873 | 34.653 | 21.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 90 | 35 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 168.888 | 577.531 | 787.832 | 64.270 | 12.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 90 | 40 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 364.961 | 1162.453 | 2374.759 | 49.406 | 18.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 90 | 45 | 4.05 | aborted | failed:early_abort_slow_convergence | - | - | 233.751 | 684.003 | 1051.081 | 35.749 | 19.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 90 | 50 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 351.626 | 941.017 | 2156.875 | 22.353 | 25.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 90 | 55 | 4.95 | aborted | failed:early_abort_slow_convergence | - | - | 286.284 | 705.201 | 1312.429 | 78.490 | 16.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 90 | 60 | 5.40 | aborted | failed:early_abort_slow_convergence | - | - | 420.114 | 1640.162 | 2151.946 | 111.351 | 24.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 90 | 65 | 5.85 | aborted | failed:early_abort_slow_convergence | - | - | 459.551 | 1504.692 | 2390.963 | 39.358 | 22.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 90 | 70 | 6.30 | aborted | failed:early_abort_slow_convergence | - | - | 329.707 | 963.040 | 1474.249 | 49.113 | 20.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 90 | 75 | 6.75 | aborted | failed:early_abort_slow_convergence | - | - | 359.590 | 877.145 | 1401.695 | 45.280 | 14.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.76s exceeded cutoff=5.73s |
| 100 | 5 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 23.977 | 66.477 | 109.923 | 233.817 | 74.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.80s exceeded cutoff=5.73s |
| 100 | 10 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 81.132 | 261.025 | 349.231 | 114.981 | 45.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.80s exceeded cutoff=5.73s |
| 100 | 15 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 158.751 | 526.709 | 581.541 | 128.781 | 57.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.80s exceeded cutoff=5.73s |
| 100 | 20 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 147.780 | 518.780 | 591.514 | 146.728 | 28.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.80s exceeded cutoff=5.73s |
| 100 | 25 | 2.50 | aborted | failed:early_abort_slow_convergence | - | - | 229.891 | 942.694 | 1976.520 | 17.914 | 22.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.80s exceeded cutoff=5.73s |
| 100 | 30 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 232.748 | 836.321 | 1907.521 | 51.938 | 13.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.80s exceeded cutoff=5.73s |
| 100 | 35 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 222.327 | 843.584 | 1231.176 | 19.607 | 13.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.80s exceeded cutoff=5.73s |
| 100 | 40 | 4 | aborted | failed:early_abort_slow_convergence | - | - | 207.861 | 794.338 | 1305.245 | 54.320 | 20.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.80s exceeded cutoff=5.73s |
| 100 | 45 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 245.955 | 1055.265 | 1426.877 | 27.635 | 13.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.80s exceeded cutoff=5.73s |
| 100 | 50 | 5 | aborted | failed:early_abort_slow_convergence | - | - | 308.768 | 1310.753 | 1616.293 | 38.941 | 16.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.80s exceeded cutoff=5.73s |
| 100 | 55 | 5.50 | aborted | failed:early_abort_slow_convergence | - | - | 246.314 | 1105.200 | 1681.592 | 32.286 | 19.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.80s exceeded cutoff=5.73s |
| 100 | 60 | 6 | aborted | failed:early_abort_slow_convergence | - | - | 474.322 | 1291.103 | 1972.137 | 26.092 | 24.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.80s exceeded cutoff=5.73s |
| 100 | 65 | 6.50 | aborted | failed:early_abort_slow_convergence | - | - | 227.346 | 917.051 | 1127.413 | 36.852 | 17.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.80s exceeded cutoff=5.73s |
| 100 | 70 | 7 | aborted | failed:early_abort_slow_convergence | - | - | 237.442 | 1094.587 | 1228.774 | 37.490 | 14.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.80s exceeded cutoff=5.73s |
| 100 | 75 | 7.50 | aborted | failed:early_abort_slow_convergence | - | - | 301.617 | 1150.443 | 1553.515 | 88.016 | 21.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.80s exceeded cutoff=5.73s |
