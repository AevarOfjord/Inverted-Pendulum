# Control-Interval Sweep Summary for 6 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 12 / 12 / 4
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 30 ms / H=75
- Feasibility context: feasible
- Control interval: 30 ms, Horizon: 75 (2.25 s)
- Score: 0
- Convergence time: 3.180 s
- Avg / P95 / Max solve: 571.909 / 1216.243 / 3231.614 ms
- Cart max displacement: 1.670 m
- Max force: 92.3 N

## Why This Won

- Ranked from 4 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 70 ms / H=20 with max solve time 337.788 ms.
- Smallest cart displacement among converged rows: 30 ms / H=45 with cart max 1.298 m.
- Feasible coverage is 0.027 of the explored grid; relaxed-feasible coverage is 0.027.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 30 ms / H=75 | feasible | 0 | 3.180 | 571.909 | 1216.243 | 3231.614 | 1.670 | 92.3 |
| 2 | 60 ms / H=45 | feasible | 0.333 | 3.480 | 381.144 | 1024.378 | 2932.683 | 1.793 | 86.1 |
| 3 | 70 ms / H=35 | feasible | 0.667 | 4.130 | 234.254 | 428.654 | 900.525 | 1.705 | 67.6 |
| 4 | 70 ms / H=20 | feasible | 1 | 4.620 | 94.583 | 165.932 | 337.788 | 1.675 | 64.5 |

## Failure / Exclusion Breakdown

- `failed_run`: 138
- `nonfinite_convergence`: 0
- `incomplete_hold`: 8
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 4

## Best By Specialty

- Fastest convergence: 30 ms / H=75 (3.180 s)
- Lowest P95 solve time: 70 ms / H=20 (165.932 ms)
- Smallest cart displacement: 30 ms / H=45 (1.298 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=70 | incomplete_hold | - | 6.730 | 1019.590 | 1020.366 |
| 20 | 20 ms / H=75 | incomplete_hold | - | 3.080 | 1470.052 | 6.679 |
| 30 | 30 ms / H=75 | feasible | 0 | 3.180 | 1216.243 | 1.670 |
| 50 | 50 ms / H=25 | incomplete_hold | - | 2.900 | 271.525 | 1.635 |
| 60 | 60 ms / H=45 | feasible | 0.333 | 3.480 | 1024.378 | 1.793 |
| 70 | 70 ms / H=35 | feasible | 0.667 | 4.130 | 428.654 | 1.705 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 70 ms / H=20 | feasible | 1 | 4.620 | 165.932 | 1.675 |
| 25 | 50 ms / H=25 | incomplete_hold | - | 2.900 | 271.525 | 1.635 |
| 30 | 50 ms / H=30 | incomplete_hold | - | 4.450 | 314.371 | 83.514 |
| 35 | 70 ms / H=35 | feasible | 0.667 | 4.130 | 428.654 | 1.705 |
| 40 | 50 ms / H=40 | incomplete_hold | - | 3.650 | 322.304 | 105.289 |
| 45 | 60 ms / H=45 | feasible | 0.333 | 3.480 | 1024.378 | 1.793 |
| 55 | 30 ms / H=55 | incomplete_hold | - | 3.990 | 513.378 | 24.636 |
| 65 | 30 ms / H=65 | incomplete_hold | - | 3.270 | 510.685 | 49.926 |
| 70 | 10 ms / H=70 | incomplete_hold | - | 6.730 | 1019.590 | 1020.366 |
| 75 | 30 ms / H=75 | feasible | 0 | 3.180 | 1216.243 | 1.670 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:early_abort_slow_convergence | - | - | 69.222 | 156.665 | 322.826 | 1.856 | 95 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 10 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 108.878 | 199.291 | 278.279 | 1.800 | 95 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 15 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 118.492 | 205.466 | 346.425 | 1.800 | 95 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 20 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 140.122 | 241.803 | 404.152 | 1.800 | 95.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 25 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 136.068 | 294.344 | 460.113 | 285.239 | 95.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 30 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 137.909 | 332.981 | 515.671 | 428.686 | 95.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 35 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 190.981 | 383.412 | 569.231 | 1.800 | 95.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 40 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 85.417 | 164.089 | 524.700 | 1077.063 | 57.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 45 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 572.060 | 1145.565 | 1981.859 | 1.800 | 95.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 50 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 497.795 | 1252.568 | 2799.130 | 248.719 | 95 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 55 | 0.55 | aborted | failed:early_abort_slow_convergence | - | - | 474.257 | 1383.197 | 4676.119 | 518.193 | 95.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 60 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 287.325 | 796.483 | 2116.046 | 464.407 | 95.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 65 | 0.65 | aborted | failed:early_abort_slow_convergence | - | - | 177.569 | 231.110 | 2204.978 | 724.898 | 39.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 70 | 0.70 | success | incomplete_hold | - | 6.730 | 373.342 | 1019.590 | 2735.456 | 1020.366 | 95.0 | none | - |
| 10 | 75 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 205.582 | 278.921 | 2239.655 | 1264.199 | 67.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 20 | 5 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 43.075 | 61.662 | 91.007 | 1.800 | 95 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 10 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 119.032 | 210.964 | 568.433 | 1.800 | 95 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 15 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 46.041 | 66.751 | 333.470 | 1275.660 | 76.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 20 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 90.412 | 215.741 | 458.646 | 904.565 | 69.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 25 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 98.016 | 178.225 | 2211.301 | 1360.697 | 74.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 30 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 105.069 | 135.944 | 2187.009 | 1435.275 | 76.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 35 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 100.075 | 142.177 | 608.147 | 66.003 | 3.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 40 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 113.366 | 160.200 | 686.787 | 336.531 | 17.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 45 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 112.440 | 177.765 | 730.606 | 373.910 | 19.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 50 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 118.290 | 184.200 | 1069.575 | 368.156 | 19.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 55 | 1.10 | aborted | failed:early_abort_slow_convergence | - | - | 99.733 | 125.531 | 818.994 | 260.570 | 13.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 60 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 105.477 | 135.368 | 788.987 | 559.313 | 29.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 65 | 1.30 | aborted | failed:early_abort_slow_convergence | - | - | 117.267 | 157.365 | 758.047 | 649.482 | 34.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 70 | 1.40 | aborted | failed:early_abort_slow_convergence | - | - | 135.226 | 209.026 | 747.781 | 267.775 | 14.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 75 | 1.50 | success | incomplete_hold | - | 3.080 | 573.766 | 1470.052 | 3742.557 | 6.679 | 70.1 | none | - |
| 30 | 5 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 44.030 | 82.358 | 187.611 | 1.800 | 95 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 10 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 87.860 | 189.549 | 471.853 | 21.283 | 95.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 15 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 37.297 | 67.359 | 203.072 | 1578.454 | 83.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 20 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 37.589 | 52.765 | 206.470 | 303.215 | 16.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 25 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 46.431 | 63.139 | 209.248 | 323.842 | 17.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 30 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 49.915 | 66.185 | 380.185 | 482.296 | 25.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 35 | 1.05 | aborted | failed:early_abort_slow_convergence | - | - | 66.897 | 110.863 | 324.782 | 281.951 | 14.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 40 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 85.694 | 146.685 | 300.004 | 988.538 | 52.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 45 | 1.35 | success | incomplete_hold | - | 5.610 | 368.869 | 936.972 | 2124.126 | 1.298 | 94.3 | none | - |
| 30 | 50 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 79.482 | 162.100 | 485.936 | 1022.913 | 54.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 55 | 1.65 | success | incomplete_hold | - | 3.990 | 151.626 | 513.378 | 2703.690 | 24.636 | 75.8 | none | - |
| 30 | 60 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 61.936 | 142.370 | 1037.599 | 1319.284 | 69.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 65 | 1.95 | success | incomplete_hold | - | 3.270 | 192.635 | 510.685 | 2694.495 | 49.926 | 95.0 | none | - |
| 30 | 70 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 150.004 | 425.416 | 3130.255 | 433.227 | 93.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 75 | 2.25 | success | feasible | 0 | 3.180 | 571.909 | 1216.243 | 3231.614 | 1.670 | 92.3 | none | - |
| 40 | 5 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 5.701 | 13.952 | 128.657 | 1405.709 | 95 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 10 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 14.509 | 49.620 | 82.840 | 56.283 | 95.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 15 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 35.816 | 107.969 | 187.302 | 454.319 | 95.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 20 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 87.742 | 347.352 | 570.993 | 206.909 | 95.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 25 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 100.453 | 417.680 | 553.660 | 115.100 | 86.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 30 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 109.659 | 403.784 | 659.377 | 313.739 | 95.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 35 | 1.40 | aborted | failed:early_abort_slow_convergence | - | - | 104.412 | 317.507 | 695.374 | 69.391 | 33.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 40 | 1.60 | aborted | failed:early_abort_slow_convergence | - | - | 99.425 | 122.303 | 544.694 | 698.668 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 45 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 136.447 | 553.188 | 1130.225 | 617.804 | 95.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 50 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 110.122 | 147.659 | 656.389 | 28.620 | 30.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 55 | 2.20 | aborted | failed:early_abort_slow_convergence | - | - | 79.346 | 149.683 | 864.541 | 340.417 | 18.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 60 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 82.526 | 161.225 | 724.682 | 766.571 | 41.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 65 | 2.60 | aborted | failed:early_abort_slow_convergence | - | - | 67.036 | 212.917 | 276.423 | 156.308 | 10.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=8.64s exceeded cutoff=8.61s |
| 40 | 70 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 88.652 | 226.896 | 269.924 | 99.627 | 6.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=8.64s exceeded cutoff=8.61s |
| 40 | 75 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 280.537 | 1202.812 | 1640.613 | 133.690 | 95 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=8.64s exceeded cutoff=8.61s |
| 50 | 5 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 36.469 | 72.904 | 169.616 | 1.800 | 95 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=8.65s exceeded cutoff=8.61s |
| 50 | 10 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 29.081 | 103.590 | 357.019 | 1083.247 | 95.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=8.65s exceeded cutoff=8.61s |
| 50 | 15 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 23.797 | 94.696 | 169.184 | 428.732 | 95.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=8.65s exceeded cutoff=8.61s |
| 50 | 20 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 29.354 | 97.667 | 146.454 | 165.982 | 91.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=8.65s exceeded cutoff=8.61s |
| 50 | 25 | 1.25 | success | incomplete_hold | - | 2.900 | 148.135 | 271.525 | 376.198 | 1.635 | 60.3 | none | - |
| 50 | 30 | 1.50 | success | incomplete_hold | - | 4.450 | 82.107 | 314.371 | 351.973 | 83.514 | 75.8 | none | - |
| 50 | 35 | 1.75 | aborted | failed:early_abort_slow_convergence | - | - | 44.521 | 52.261 | 247.890 | 236.101 | 17.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=8.65s exceeded cutoff=8.61s |
| 50 | 40 | 2 | success | incomplete_hold | - | 3.650 | 102.276 | 322.304 | 607.181 | 105.289 | 67.6 | none | - |
| 50 | 45 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 72.744 | 242.034 | 341.067 | 132.994 | 29.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=8.65s exceeded cutoff=8.61s |
| 50 | 50 | 2.50 | aborted | failed:early_abort_slow_convergence | - | - | 73.290 | 251.295 | 317.177 | 44.607 | 38.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=8.65s exceeded cutoff=8.61s |
| 50 | 55 | 2.75 | aborted | failed:early_abort_slow_convergence | - | - | 336.522 | 687.333 | 1138.328 | 1.711 | 92.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.95s exceeded cutoff=5.90s |
| 50 | 60 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 126.449 | 367.022 | 531.090 | 9.792 | 17.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.95s exceeded cutoff=5.90s |
| 50 | 65 | 3.25 | aborted | failed:early_abort_slow_convergence | - | - | 545.379 | 1554.505 | 3337.886 | 1.317 | 90.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.95s exceeded cutoff=5.90s |
| 50 | 70 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 378.101 | 1221.346 | 1549.667 | 20.858 | 31.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.95s exceeded cutoff=5.90s |
| 50 | 75 | 3.75 | aborted | failed:early_abort_slow_convergence | - | - | 605.965 | 1519.647 | 2815.767 | 4.716 | 32.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.95s exceeded cutoff=5.90s |
| 60 | 5 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 27.176 | 52.143 | 98.852 | 1.800 | 95.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 60 | 10 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 14.505 | 34.755 | 267.247 | 206.262 | 95.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 60 | 15 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 20.255 | 52.722 | 134.350 | 173.469 | 39.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 60 | 20 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 49.609 | 124.911 | 177.935 | 43.182 | 77.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 60 | 25 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 39.210 | 148.482 | 192.391 | 33.361 | 19.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 60 | 30 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 40.793 | 145.186 | 208.242 | 36.376 | 9.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 60 | 35 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 63.756 | 200.606 | 307.123 | 24.590 | 32.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 60 | 40 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 167.977 | 408.827 | 554.039 | 69.796 | 54.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 60 | 45 | 2.70 | success | feasible | 0.333 | 3.480 | 381.144 | 1024.378 | 2932.683 | 1.793 | 86.1 | none | - |
| 60 | 50 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 123.054 | 407.542 | 555.708 | 26.618 | 13.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 60 | 55 | 3.30 | aborted | failed:early_abort_slow_convergence | - | - | 253.109 | 951.846 | 2302.972 | 15.972 | 14.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 60 | 60 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 302.272 | 1030.168 | 1368.084 | 49.309 | 27.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 60 | 65 | 3.90 | aborted | failed:early_abort_slow_convergence | - | - | 259.564 | 941.553 | 1366.028 | 22.150 | 21.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 60 | 70 | 4.20 | aborted | failed:early_abort_slow_convergence | - | - | 499.639 | 1204.515 | 2474.681 | 2.879 | 46.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 60 | 75 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 539.801 | 1168.989 | 1490.415 | 1.800 | 32.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 70 | 5 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 28.298 | 72.401 | 120.271 | 259.301 | 82.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.95s exceeded cutoff=5.90s |
| 70 | 10 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 29.087 | 157.949 | 307.527 | 235.871 | 82.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.95s exceeded cutoff=5.90s |
| 70 | 15 | 1.05 | aborted | failed:early_abort_slow_convergence | - | - | 50.202 | 83.865 | 136.669 | 1.800 | 48.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.95s exceeded cutoff=5.90s |
| 70 | 20 | 1.40 | success | feasible | 1 | 4.620 | 94.583 | 165.932 | 337.788 | 1.675 | 64.5 | none | - |
| 70 | 25 | 1.75 | aborted | failed:early_abort_slow_convergence | - | - | 36.292 | 147.955 | 205.234 | 33.648 | 20.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.95s exceeded cutoff=5.90s |
| 70 | 30 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 99.967 | 201.760 | 256.611 | 8.487 | 81.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.95s exceeded cutoff=5.90s |
| 70 | 35 | 2.45 | success | feasible | 0.667 | 4.130 | 234.254 | 428.654 | 900.525 | 1.705 | 67.6 | none | - |
| 70 | 40 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 47.249 | 146.299 | 220.160 | 63.637 | 19.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.95s exceeded cutoff=5.90s |
| 70 | 45 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 75.769 | 234.694 | 293.581 | 20.846 | 20.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.95s exceeded cutoff=5.90s |
| 70 | 50 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 204.376 | 592.157 | 736.124 | 19.674 | 22.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.95s exceeded cutoff=5.90s |
| 70 | 55 | 3.85 | aborted | failed:early_abort_slow_convergence | - | - | 296.345 | 840.333 | 1428.689 | 6.389 | 23.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.95s exceeded cutoff=5.90s |
| 70 | 60 | 4.20 | aborted | failed:early_abort_slow_convergence | - | - | 75.654 | 266.424 | 357.563 | 13.345 | 14.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.95s exceeded cutoff=5.90s |
| 70 | 65 | 4.55 | aborted | failed:early_abort_slow_convergence | - | - | 294.669 | 862.562 | 2691.720 | 58.119 | 30.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.95s exceeded cutoff=5.90s |
| 70 | 70 | 4.90 | aborted | failed:early_abort_slow_convergence | - | - | 284.306 | 938.402 | 1536.497 | 38.183 | 19.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.95s exceeded cutoff=5.90s |
| 70 | 75 | 5.25 | aborted | failed:early_abort_slow_convergence | - | - | 372.490 | 1249.692 | 1749.342 | 33.534 | 24.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.95s exceeded cutoff=5.90s |
| 80 | 5 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 14.902 | 40.957 | 75.373 | 66.458 | 84.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.92s exceeded cutoff=5.90s |
| 80 | 10 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 19.843 | 67.680 | 124.609 | 301.100 | 94.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.92s exceeded cutoff=5.90s |
| 80 | 15 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 52.461 | 146.316 | 196.499 | 122.193 | 40.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.92s exceeded cutoff=5.90s |
| 80 | 20 | 1.60 | aborted | failed:early_abort_slow_convergence | - | - | 46.322 | 162.381 | 225.890 | 21.333 | 69.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.92s exceeded cutoff=5.90s |
| 80 | 25 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 59.566 | 152.870 | 173.966 | 13.527 | 54.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.92s exceeded cutoff=5.90s |
| 80 | 30 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 45.896 | 164.790 | 261.195 | 7.404 | 24.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.92s exceeded cutoff=5.90s |
| 80 | 35 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 36.539 | 70.659 | 152.692 | 3.826 | 12.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.92s exceeded cutoff=5.90s |
| 80 | 40 | 3.20 | aborted | failed:early_abort_slow_convergence | - | - | 60.544 | 140.843 | 258.733 | 18.857 | 10.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.92s exceeded cutoff=5.90s |
| 80 | 45 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 62.029 | 112.703 | 242.603 | 31.482 | 18.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.92s exceeded cutoff=5.90s |
| 80 | 50 | 4 | aborted | failed:early_abort_slow_convergence | - | - | 98.666 | 405.354 | 498.119 | 19.787 | 17.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.92s exceeded cutoff=5.90s |
| 80 | 55 | 4.40 | aborted | failed:early_abort_slow_convergence | - | - | 92.962 | 285.004 | 441.220 | 55.098 | 14.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.92s exceeded cutoff=5.90s |
| 80 | 60 | 4.80 | aborted | failed:early_abort_slow_convergence | - | - | 101.412 | 329.311 | 520.813 | 50.492 | 9.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.92s exceeded cutoff=5.90s |
| 80 | 65 | 5.20 | aborted | failed:early_abort_slow_convergence | - | - | 121.186 | 409.132 | 535.249 | 20.746 | 20.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.92s exceeded cutoff=5.90s |
| 80 | 70 | 5.60 | aborted | failed:early_abort_slow_convergence | - | - | 121.128 | 360.266 | 734.376 | 38.283 | 25.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.92s exceeded cutoff=5.90s |
| 80 | 75 | 6 | aborted | failed:early_abort_slow_convergence | - | - | 129.547 | 400.837 | 559.964 | 46.293 | 23.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.92s exceeded cutoff=5.90s |
| 90 | 5 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 8.710 | 17.431 | 35.500 | 256.235 | 53.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 90 | 10 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 21.810 | 90.422 | 130.728 | 214.444 | 36.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 90 | 15 | 1.35 | aborted | failed:early_abort_slow_convergence | - | - | 36.970 | 128.181 | 164.493 | 117.664 | 43.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 90 | 20 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 69.637 | 182.871 | 240.756 | 3.563 | 68.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 90 | 25 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 92.507 | 243.642 | 432.878 | 17.595 | 46.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 90 | 30 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 110.166 | 283.388 | 401.095 | 21.227 | 21.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 90 | 35 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 68.081 | 248.670 | 358.737 | 11.388 | 9.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 90 | 40 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 74.017 | 293.255 | 398.486 | 45.106 | 17.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 90 | 45 | 4.05 | aborted | failed:early_abort_slow_convergence | - | - | 144.546 | 433.292 | 485.575 | 44.426 | 18.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 90 | 50 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 278.391 | 713.336 | 1045.904 | 6.236 | 29.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 90 | 55 | 4.95 | aborted | failed:early_abort_slow_convergence | - | - | 194.765 | 544.936 | 1069.987 | 37.455 | 18.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 90 | 60 | 5.40 | aborted | failed:early_abort_slow_convergence | - | - | 154.412 | 474.492 | 853.218 | 32.039 | 24.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 90 | 65 | 5.85 | aborted | failed:early_abort_slow_convergence | - | - | 169.155 | 616.314 | 754.553 | 52.630 | 24.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 90 | 70 | 6.30 | aborted | failed:early_abort_slow_convergence | - | - | 162.357 | 644.033 | 717.954 | 13.023 | 18.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 90 | 75 | 6.75 | aborted | failed:early_abort_slow_convergence | - | - | 120.766 | 575.537 | 711.496 | 39.281 | 13.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.94s exceeded cutoff=5.90s |
| 100 | 5 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 9.985 | 22.862 | 49.903 | 7.409 | 63.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.00s exceeded cutoff=5.90s |
| 100 | 10 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 12.059 | 27.641 | 52.031 | 62.438 | 35.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.00s exceeded cutoff=5.90s |
| 100 | 15 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 24.862 | 72.784 | 130.376 | 2.923 | 41.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.00s exceeded cutoff=5.90s |
| 100 | 20 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 31.972 | 123.853 | 182.700 | 152.378 | 26.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.00s exceeded cutoff=5.90s |
| 100 | 25 | 2.50 | aborted | failed:early_abort_slow_convergence | - | - | 47.053 | 140.535 | 187.925 | 63.602 | 22.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.00s exceeded cutoff=5.90s |
| 100 | 30 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 40.052 | 133.765 | 228.785 | 38.211 | 8.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.00s exceeded cutoff=5.90s |
| 100 | 35 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 47.109 | 112.491 | 200.165 | 73.760 | 15.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.00s exceeded cutoff=5.90s |
| 100 | 40 | 4 | aborted | failed:early_abort_slow_convergence | - | - | 71.335 | 197.098 | 327.827 | 48.407 | 15.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.00s exceeded cutoff=5.90s |
| 100 | 45 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 110.676 | 431.090 | 662.230 | 30.409 | 12.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.00s exceeded cutoff=5.90s |
| 100 | 50 | 5 | aborted | failed:early_abort_slow_convergence | - | - | 128.201 | 483.171 | 663.772 | 46.605 | 15.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.00s exceeded cutoff=5.90s |
| 100 | 55 | 5.50 | aborted | failed:early_abort_slow_convergence | - | - | 193.607 | 563.347 | 706.729 | 53.014 | 23.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.00s exceeded cutoff=5.90s |
| 100 | 60 | 6 | aborted | failed:early_abort_slow_convergence | - | - | 104.916 | 339.176 | 584.848 | 47.064 | 21.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.00s exceeded cutoff=5.90s |
| 100 | 65 | 6.50 | aborted | failed:early_abort_slow_convergence | - | - | 103.971 | 296.038 | 646.767 | 65.590 | 15.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.00s exceeded cutoff=5.90s |
| 100 | 70 | 7 | aborted | failed:early_abort_slow_convergence | - | - | 103.358 | 326.731 | 692.144 | 54.624 | 11.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.00s exceeded cutoff=5.90s |
| 100 | 75 | 7.50 | aborted | failed:early_abort_slow_convergence | - | - | 117.980 | 533.549 | 814.553 | 19.234 | 13.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.00s exceeded cutoff=5.90s |
