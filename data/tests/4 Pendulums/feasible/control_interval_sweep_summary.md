# Control-Interval Sweep Summary for 4 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 14 / 14 / 6
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 60 ms / H=20
- Feasibility context: feasible
- Control interval: 60 ms, Horizon: 20 (1.20 s)
- Score: 0
- Convergence time: 2.400 s
- Avg / P95 / Max solve: 9.937 / 29.830 / 42.937 ms
- Cart max displacement: 1.210 m
- Max force: 49.6 N

## Why This Won

- Ranked from 6 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 80 ms / H=15 with max solve time 36.066 ms.
- Smallest cart displacement among converged rows: 50 ms / H=20 with cart max 0.958 m.
- Feasible coverage is 0.040 of the explored grid; relaxed-feasible coverage is 0.040.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 60 ms / H=20 | feasible | 0 | 2.400 | 9.937 | 29.830 | 42.937 | 1.210 | 49.6 |
| 2 | 50 ms / H=25 | feasible | 0.200 | 2.600 | 10.892 | 26.160 | 49.268 | 1.260 | 45.3 |
| 3 | 80 ms / H=15 | feasible | 0.400 | 2.800 | 8.730 | 21.107 | 36.066 | 1.326 | 49.4 |
| 4 | 40 ms / H=25 | feasible | 0.600 | 3.400 | 11.422 | 25.533 | 39.863 | 0.977 | 47.2 |
| 5 | 50 ms / H=20 | feasible | 0.800 | 3.600 | 9.746 | 23.741 | 37.051 | 0.958 | 46.1 |
| 6 | 70 ms / H=15 | feasible | 1 | 4.340 | 9.789 | 23.317 | 42.029 | 1.392 | 64.9 |

## Failure / Exclusion Breakdown

- `failed_run`: 136
- `nonfinite_convergence`: 0
- `incomplete_hold`: 6
- `track_limit_exceeded`: 0
- `deadline_missed`: 2
- `feasible`: 6

## Best By Specialty

- Fastest convergence: 60 ms / H=20 (2.400 s)
- Lowest P95 solve time: 80 ms / H=15 (21.107 ms)
- Smallest cart displacement: 50 ms / H=20 (0.958 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 40 | 40 ms / H=25 | feasible | 0.600 | 3.400 | 25.533 | 0.977 |
| 50 | 50 ms / H=25 | feasible | 0.200 | 2.600 | 26.160 | 1.260 |
| 60 | 60 ms / H=20 | feasible | 0 | 2.400 | 29.830 | 1.210 |
| 70 | 70 ms / H=15 | feasible | 1 | 4.340 | 23.317 | 1.392 |
| 80 | 80 ms / H=15 | feasible | 0.400 | 2.800 | 21.107 | 1.326 |
| 90 | 90 ms / H=15 | incomplete_hold | - | 2.520 | 24.352 | 50.802 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 15 | 80 ms / H=15 | feasible | 0.400 | 2.800 | 21.107 | 1.326 |
| 20 | 60 ms / H=20 | feasible | 0 | 2.400 | 29.830 | 1.210 |
| 25 | 50 ms / H=25 | feasible | 0.200 | 2.600 | 26.160 | 1.260 |
| 30 | 50 ms / H=30 | incomplete_hold | - | 2.850 | 44.872 | 227.040 |
| 35 | 40 ms / H=35 | deadline_missed | - | 2.520 | 33.724 | 1.095 |
| 40 | 60 ms / H=40 | incomplete_hold | - | 3.120 | 85.239 | 4.488 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:early_abort_slow_convergence | - | - | 10.433 | 17.818 | 83.353 | 60.365 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 10 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 12.944 | 25.005 | 139.033 | 2.769 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 15 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 13.249 | 24.810 | 126.949 | 695.235 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 20 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 14.668 | 30.722 | 128.430 | 1014.165 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 25 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 16.289 | 32.873 | 147.269 | 599.868 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 30 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 17.224 | 37.854 | 157.963 | 811.969 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 35 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 18.625 | 43.176 | 271.036 | 332.122 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 40 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 19.324 | 42.652 | 176.570 | 1050.065 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 45 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 27.845 | 58.845 | 184.107 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 50 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 28.928 | 55.627 | 331.850 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 55 | 0.55 | aborted | failed:early_abort_slow_convergence | - | - | 31.050 | 56.573 | 307.634 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 60 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 35.770 | 65.290 | 333.160 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 65 | 0.65 | aborted | failed:early_abort_slow_convergence | - | - | 34.331 | 65.630 | 211.006 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 70 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 34.989 | 65.090 | 209.399 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 75 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 44.013 | 83.690 | 381.448 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 20 | 5 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 5.974 | 15.418 | 41.434 | 1.436 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 10 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 12.325 | 25.375 | 105.191 | 1.490 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 15 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 14.005 | 32.510 | 147.874 | 716.407 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 20 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 18.143 | 42.880 | 170.671 | 1268.892 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 25 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 21.305 | 45.152 | 184.147 | 1006.132 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 30 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 20.990 | 35.618 | 158.677 | 1153.870 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 35 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 21.781 | 33.268 | 56.280 | 1100.353 | 61.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 40 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 26.411 | 41.362 | 275.041 | 1241.526 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 45 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 27.946 | 41.733 | 162.404 | 1130.621 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 50 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 34.454 | 51.586 | 280.387 | 332.486 | 58.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 55 | 1.10 | aborted | failed:early_abort_slow_convergence | - | - | 34.880 | 50.526 | 158.675 | 705.941 | 41.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 60 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 42.830 | 88.593 | 303.251 | 424.946 | 20.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 65 | 1.30 | aborted | failed:early_abort_slow_convergence | - | - | 37.568 | 55.950 | 174.256 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 70 | 1.40 | aborted | failed:early_abort_slow_convergence | - | - | 38.478 | 55.733 | 279.737 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 75 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 45.385 | 73.118 | 197.377 | 707.530 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 5 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 4.869 | 10.636 | 17.799 | 1.400 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 10 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 10.203 | 19.814 | 30.512 | 1.400 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 15 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 9.923 | 20.839 | 43.443 | 1043.096 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 20 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 13.000 | 23.990 | 81.679 | 167.989 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 25 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 15.508 | 29.377 | 69.071 | 1179.064 | 63.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 30 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 18.600 | 33.220 | 52.848 | 432.533 | 63.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 35 | 1.05 | aborted | failed:early_abort_slow_convergence | - | - | 20.741 | 37.365 | 69.732 | 1156.374 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 40 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 23.173 | 38.142 | 74.037 | 682.737 | 43.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 45 | 1.35 | aborted | failed:early_abort_slow_convergence | - | - | 26.646 | 43.906 | 71.297 | 939.092 | 60.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 50 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 29.729 | 48.130 | 81.007 | 230.325 | 62.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 55 | 1.65 | aborted | failed:early_abort_slow_convergence | - | - | 32.331 | 53.306 | 77.073 | 490.912 | 47.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 60 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 35.605 | 54.350 | 82.019 | 964.749 | 61.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 65 | 1.95 | aborted | failed:early_abort_slow_convergence | - | - | 39.122 | 58.715 | 222.796 | 964.893 | 60.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 70 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 39.678 | 55.422 | 109.343 | 896.783 | 54.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 75 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 40.422 | 57.970 | 105.976 | 20.733 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 40 | 5 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 4.604 | 8.696 | 43.413 | 1.411 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 10 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 6.538 | 12.556 | 20.539 | 332.609 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 15 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 10.279 | 20.328 | 42.142 | 467.038 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 20 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 15.565 | 29.366 | 43.111 | 152.656 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 25 | 1 | success | feasible | 0.600 | 3.400 | 11.422 | 25.533 | 39.863 | 0.977 | 47.2 | none | - |
| 40 | 30 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 22.958 | 41.540 | 87.734 | 205.024 | 50.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.44s exceeded cutoff=6.40s |
| 40 | 35 | 1.40 | success | deadline_missed | - | 2.520 | 12.508 | 33.724 | 54.982 | 1.095 | 50.4 | none | - |
| 40 | 40 | 1.60 | aborted | failed:early_abort_slow_convergence | - | - | 32.065 | 62.947 | 129.162 | 73.097 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.52s exceeded cutoff=5.52s |
| 40 | 45 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 30.164 | 61.969 | 79.300 | 251.094 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.52s exceeded cutoff=5.52s |
| 40 | 50 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 30.927 | 55.776 | 81.757 | 239.313 | 47.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.52s exceeded cutoff=5.52s |
| 40 | 55 | 2.20 | aborted | failed:early_abort_slow_convergence | - | - | 29.726 | 46.679 | 112.999 | 96.778 | 43.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.52s exceeded cutoff=5.52s |
| 40 | 60 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 43.122 | 75.957 | 97.446 | 14.417 | 51.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.52s exceeded cutoff=5.52s |
| 40 | 65 | 2.60 | aborted | failed:early_abort_slow_convergence | - | - | 40.924 | 69.333 | 84.423 | 49.376 | 42.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.52s exceeded cutoff=5.52s |
| 40 | 70 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 55.593 | 83.302 | 167.323 | 72.659 | 37.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.52s exceeded cutoff=5.52s |
| 40 | 75 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 51.371 | 82.297 | 166.917 | 96.615 | 44.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.52s exceeded cutoff=5.52s |
| 50 | 5 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 4.970 | 9.401 | 15.575 | 1.198 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.55s exceeded cutoff=5.52s |
| 50 | 10 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 8.539 | 22.851 | 39.184 | 219.977 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.55s exceeded cutoff=5.52s |
| 50 | 15 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 12.705 | 26.466 | 59.455 | 93.519 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.55s exceeded cutoff=5.52s |
| 50 | 20 | 1 | success | feasible | 0.800 | 3.600 | 9.746 | 23.741 | 37.051 | 0.958 | 46.1 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.200 | 2.600 | 10.892 | 26.160 | 49.268 | 1.260 | 45.3 | none | - |
| 50 | 30 | 1.50 | success | incomplete_hold | - | 2.850 | 22.453 | 44.872 | 137.170 | 227.040 | 45.3 | none | - |
| 50 | 35 | 1.75 | aborted | failed:early_abort_slow_convergence | - | - | 31.815 | 62.633 | 120.966 | 163.607 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.55s exceeded cutoff=5.52s |
| 50 | 40 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 35.695 | 66.723 | 171.420 | 167.169 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.55s exceeded cutoff=5.52s |
| 50 | 45 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 43.481 | 80.626 | 107.213 | 58.525 | 63.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.55s exceeded cutoff=5.52s |
| 50 | 50 | 2.50 | aborted | failed:early_abort_slow_convergence | - | - | 44.066 | 85.584 | 116.088 | 66.870 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.55s exceeded cutoff=5.52s |
| 50 | 55 | 2.75 | aborted | failed:early_abort_slow_convergence | - | - | 43.042 | 75.624 | 92.427 | 29.136 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.55s exceeded cutoff=5.52s |
| 50 | 60 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 36.847 | 60.903 | 95.932 | 62.653 | 31.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.55s exceeded cutoff=5.52s |
| 50 | 65 | 3.25 | aborted | failed:early_abort_slow_convergence | - | - | 48.971 | 78.421 | 147.263 | 117.525 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.55s exceeded cutoff=5.52s |
| 50 | 70 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 46.131 | 73.574 | 105.852 | 249.873 | 45.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.55s exceeded cutoff=5.52s |
| 50 | 75 | 3.75 | aborted | failed:early_abort_slow_convergence | - | - | 48.242 | 75.712 | 172.628 | 280.158 | 52.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.55s exceeded cutoff=5.52s |
| 60 | 5 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 4.735 | 10.941 | 24.678 | 29.505 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.58s exceeded cutoff=5.52s |
| 60 | 10 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 8.121 | 15.361 | 24.705 | 233.848 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.58s exceeded cutoff=5.52s |
| 60 | 15 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 14.026 | 21.726 | 82.262 | 32.160 | 64.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.58s exceeded cutoff=5.52s |
| 60 | 20 | 1.20 | success | feasible | 0 | 2.400 | 9.937 | 29.830 | 42.937 | 1.210 | 49.6 | none | - |
| 60 | 25 | 1.50 | success | incomplete_hold | - | 2.760 | 17.248 | 40.131 | 84.335 | 82.509 | 43.1 | none | - |
| 60 | 30 | 1.80 | success | incomplete_hold | - | 3 | 20.040 | 41.514 | 69.711 | 36.815 | 43.7 | none | - |
| 60 | 35 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 21.051 | 41.166 | 53.716 | 5.116 | 18.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.40s |
| 60 | 40 | 2.40 | success | incomplete_hold | - | 3.120 | 38.734 | 85.239 | 219.199 | 4.488 | 41.9 | none | - |
| 60 | 45 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 35.877 | 61.693 | 90.280 | 32.820 | 45.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.40s |
| 60 | 50 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 43.156 | 79.321 | 127.766 | 103.966 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.40s |
| 60 | 55 | 3.30 | aborted | failed:early_abort_slow_convergence | - | - | 58.528 | 92.178 | 112.595 | 1.864 | 34.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.40s |
| 60 | 60 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 45.139 | 89.932 | 165.671 | 184.169 | 44.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.40s |
| 60 | 65 | 3.90 | aborted | failed:early_abort_slow_convergence | - | - | 55.379 | 103.893 | 193.263 | 28.917 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.40s |
| 60 | 70 | 4.20 | aborted | failed:early_abort_slow_convergence | - | - | 59.303 | 105.461 | 144.862 | 148.732 | 44.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.40s |
| 60 | 75 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 55.058 | 100.049 | 188.741 | 76.116 | 14.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.40s |
| 70 | 5 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 4.203 | 9.871 | 19.733 | 143.337 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.40s |
| 70 | 10 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 8.505 | 19.530 | 35.278 | 78.072 | 64.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.40s |
| 70 | 15 | 1.05 | success | feasible | 1 | 4.340 | 9.789 | 23.317 | 42.029 | 1.392 | 64.9 | none | - |
| 70 | 20 | 1.40 | aborted | failed:early_abort_slow_convergence | - | - | 16.148 | 31.803 | 135.302 | 41.992 | 43.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.40s |
| 70 | 25 | 1.75 | success | incomplete_hold | - | 3.080 | 18.454 | 34.623 | 107.301 | 55.021 | 37.2 | none | - |
| 70 | 30 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 22.310 | 33.243 | 102.824 | 1.299 | 45.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.40s |
| 70 | 35 | 2.45 | aborted | failed:early_abort_slow_convergence | - | - | 25.974 | 65.453 | 79.949 | 17.764 | 7.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.40s |
| 70 | 40 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 41.506 | 76.066 | 86.745 | 1.400 | 52.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.40s |
| 70 | 45 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 43.999 | 87.431 | 116.977 | 38.504 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.40s |
| 70 | 50 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 56.495 | 126.515 | 172.081 | 37.008 | 37.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.40s |
| 70 | 55 | 3.85 | aborted | failed:early_abort_slow_convergence | - | - | 57.990 | 94.863 | 169.908 | 1.741 | 22.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.40s |
| 70 | 60 | 4.20 | aborted | failed:early_abort_slow_convergence | - | - | 47.717 | 104.236 | 137.654 | 266.072 | 57.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.40s |
| 70 | 65 | 4.55 | aborted | failed:early_abort_slow_convergence | - | - | 79.259 | 141.612 | 155.240 | 1.764 | 38.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.40s |
| 70 | 70 | 4.90 | aborted | failed:early_abort_slow_convergence | - | - | 49.323 | 95.096 | 120.420 | 35.493 | 25.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.40s |
| 70 | 75 | 5.25 | aborted | failed:early_abort_slow_convergence | - | - | 52.674 | 103.295 | 134.038 | 172.472 | 34.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.40s |
| 80 | 5 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 4.193 | 10.391 | 13.569 | 101.692 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.40s |
| 80 | 10 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 6.689 | 14.278 | 20.137 | 340.507 | 64.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.40s |
| 80 | 15 | 1.20 | success | feasible | 0.400 | 2.800 | 8.730 | 21.107 | 36.066 | 1.326 | 49.4 | none | - |
| 80 | 20 | 1.60 | aborted | failed:early_abort_slow_convergence | - | - | 13.669 | 26.440 | 39.137 | 41.525 | 17.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.40s |
| 80 | 25 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 18.172 | 44.691 | 70.933 | 106.943 | 24.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.40s |
| 80 | 30 | 2.40 | success | deadline_missed | - | 3.120 | 25.175 | 48.756 | 84.166 | 1.386 | 41.0 | none | - |
| 80 | 35 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 37.703 | 73.407 | 86.657 | 2.165 | 45.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.40s |
| 80 | 40 | 3.20 | aborted | failed:early_abort_slow_convergence | - | - | 38.100 | 71.199 | 80.394 | 1.400 | 27.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.40s |
| 80 | 45 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 37.144 | 86.547 | 92.597 | 10.442 | 60.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.40s |
| 80 | 50 | 4 | aborted | failed:early_abort_slow_convergence | - | - | 61.319 | 118.101 | 196.979 | 1.404 | 64.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.40s |
| 80 | 55 | 4.40 | aborted | failed:early_abort_slow_convergence | - | - | 61.037 | 156.459 | 236.001 | 11.617 | 18.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.40s |
| 80 | 60 | 4.80 | aborted | failed:early_abort_slow_convergence | - | - | 69.528 | 141.645 | 255.827 | 2.105 | 56.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.40s |
| 80 | 65 | 5.20 | aborted | failed:early_abort_slow_convergence | - | - | 71.188 | 151.853 | 173.343 | 5.061 | 31.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.40s |
| 80 | 70 | 5.60 | aborted | failed:early_abort_slow_convergence | - | - | 76.435 | 195.012 | 313.125 | 66.278 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.40s |
| 80 | 75 | 6 | aborted | failed:early_abort_slow_convergence | - | - | 93.665 | 365.203 | 421.654 | 34.897 | 51.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.40s |
| 90 | 5 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 5.182 | 10.622 | 47.308 | 297.703 | 51.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.49s exceeded cutoff=5.40s |
| 90 | 10 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 7.685 | 15.227 | 22.064 | 9.124 | 19.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.49s exceeded cutoff=5.40s |
| 90 | 15 | 1.35 | success | incomplete_hold | - | 2.520 | 10.294 | 24.352 | 51.873 | 50.802 | 44.4 | none | - |
| 90 | 20 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 12.639 | 24.792 | 91.695 | 27.493 | 21.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.49s exceeded cutoff=5.40s |
| 90 | 25 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 18.942 | 35.450 | 78.353 | 44.052 | 18.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.49s exceeded cutoff=5.40s |
| 90 | 30 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 32.283 | 46.404 | 169.692 | 13.182 | 37.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.49s exceeded cutoff=5.40s |
| 90 | 35 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 24.113 | 47.344 | 102.151 | 15.786 | 16.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.49s exceeded cutoff=5.40s |
| 90 | 40 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 39.288 | 95.359 | 139.465 | 30.624 | 43.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.49s exceeded cutoff=5.40s |
| 90 | 45 | 4.05 | aborted | failed:early_abort_slow_convergence | - | - | 52.031 | 108.488 | 144.505 | 2.823 | 30.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.49s exceeded cutoff=5.40s |
| 90 | 50 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 35.741 | 83.339 | 96.380 | 32.157 | 26.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.49s exceeded cutoff=5.40s |
| 90 | 55 | 4.95 | aborted | failed:early_abort_slow_convergence | - | - | 50.727 | 102.207 | 170.748 | 12.708 | 22.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.49s exceeded cutoff=5.40s |
| 90 | 60 | 5.40 | aborted | failed:early_abort_slow_convergence | - | - | 40.084 | 87.479 | 124.642 | 7.941 | 19.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.49s exceeded cutoff=5.40s |
| 90 | 65 | 5.85 | aborted | failed:early_abort_slow_convergence | - | - | 198.928 | 289.791 | 405.652 | 1.400 | 22.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.49s exceeded cutoff=5.40s |
| 90 | 70 | 6.30 | aborted | failed:early_abort_slow_convergence | - | - | 102.619 | 301.572 | 400.240 | 12.950 | 16.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.49s exceeded cutoff=5.40s |
| 90 | 75 | 6.75 | aborted | failed:early_abort_slow_convergence | - | - | 60.523 | 122.885 | 167.922 | 21.051 | 38.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.49s exceeded cutoff=5.40s |
| 100 | 5 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 3.963 | 11.100 | 13.434 | 27.642 | 46.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.50s exceeded cutoff=5.40s |
| 100 | 10 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 6.404 | 10.558 | 14.354 | 24.057 | 26.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.50s exceeded cutoff=5.40s |
| 100 | 15 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 10.789 | 22.834 | 34.590 | 44.947 | 16.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.50s exceeded cutoff=5.40s |
| 100 | 20 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 13.452 | 23.052 | 39.003 | 22.844 | 16.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.50s exceeded cutoff=5.40s |
| 100 | 25 | 2.50 | aborted | failed:early_abort_slow_convergence | - | - | 19.393 | 39.652 | 41.901 | 23.820 | 13.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.50s exceeded cutoff=5.40s |
| 100 | 30 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 21.747 | 42.851 | 53.517 | 26.387 | 12.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.50s exceeded cutoff=5.40s |
| 100 | 35 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 21.916 | 34.163 | 54.699 | 33.780 | 20.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.50s exceeded cutoff=5.40s |
| 100 | 40 | 4 | aborted | failed:early_abort_slow_convergence | - | - | 29.888 | 59.512 | 75.327 | 35.027 | 10.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.50s exceeded cutoff=5.40s |
| 100 | 45 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 50.332 | 124.806 | 223.391 | 7.314 | 17.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.50s exceeded cutoff=5.40s |
| 100 | 50 | 5 | aborted | failed:early_abort_slow_convergence | - | - | 39.715 | 113.818 | 168.073 | 16.220 | 20.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.50s exceeded cutoff=5.40s |
| 100 | 55 | 5.50 | aborted | failed:early_abort_slow_convergence | - | - | 30.467 | 68.890 | 81.313 | 17.540 | 16.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.50s exceeded cutoff=5.40s |
| 100 | 60 | 6 | aborted | failed:early_abort_slow_convergence | - | - | 30.169 | 65.915 | 80.569 | 26.634 | 11.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.50s exceeded cutoff=5.40s |
| 100 | 65 | 6.50 | aborted | failed:early_abort_slow_convergence | - | - | 33.750 | 72.706 | 88.742 | 45.211 | 20.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.50s exceeded cutoff=5.40s |
| 100 | 70 | 7 | aborted | failed:early_abort_slow_convergence | - | - | 36.392 | 86.703 | 142.933 | 38.539 | 21.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.50s exceeded cutoff=5.40s |
| 100 | 75 | 7.50 | aborted | failed:early_abort_slow_convergence | - | - | 32.249 | 84.664 | 94.491 | 9.786 | 11.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.50s exceeded cutoff=5.40s |
