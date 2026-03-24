# Control-Interval Sweep Summary for 5 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 0 / 0 / 0
- Sweep mode: `deadline_enforced`
- Recommendation mode: `no_viable_config`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- No viable config found: 150 failed.

## Why This Won

- No row remained scoreable after feasibility filtering.

## Landscape Insights

- Feasible coverage is 0 of the explored grid; relaxed-feasible coverage is 0.

## Failure / Exclusion Breakdown

- `failed_run`: 150
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 0

## Best By Specialty


## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:early_abort_slow_convergence | - | - | 11.051 | 16.475 | 102.215 | 33.587 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 10 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 13.397 | 25.441 | 128.210 | 866.611 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 15 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 13.667 | 22.587 | 130.585 | 624.408 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 20 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 15.516 | 29.711 | 146.400 | 949.165 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 25 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 16.195 | 33.311 | 141.012 | 1309.080 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 30 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 16.797 | 35.556 | 142.067 | 838.464 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 35 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 17.758 | 35.891 | 138.357 | 516.542 | 79.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 40 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 18.291 | 45.582 | 159.803 | 986.925 | 50.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 45 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 24.318 | 51.983 | 265.062 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 50 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 26.557 | 51.296 | 262.836 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 55 | 0.55 | aborted | failed:early_abort_slow_convergence | - | - | 25.719 | 48.813 | 179.977 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 60 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 33.200 | 56.373 | 310.734 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 65 | 0.65 | aborted | failed:early_abort_slow_convergence | - | - | 27.656 | 47.895 | 206.494 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 70 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 28.583 | 48.473 | 210.694 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 75 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 29.759 | 48.721 | 330.707 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 20 | 5 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 9.253 | 17.389 | 30.038 | 1.603 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 10 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 17.071 | 32.152 | 104.584 | 1483.293 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 15 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 18.263 | 27.456 | 84.389 | 1255.425 | 64.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 20 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 22.577 | 30.713 | 103.073 | 19.630 | 1.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 25 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 26.183 | 34.735 | 174.519 | 700.108 | 37.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 30 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 27.417 | 36.913 | 65.572 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 35 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 28.857 | 38.468 | 64.277 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 40 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 30.442 | 43.238 | 87.930 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 45 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 31.828 | 44.226 | 100.877 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 50 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 33.715 | 47.488 | 108.790 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 55 | 1.10 | aborted | failed:early_abort_slow_convergence | - | - | 34.059 | 47.854 | 113.286 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 60 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 35.177 | 47.341 | 137.369 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 65 | 1.30 | aborted | failed:early_abort_slow_convergence | - | - | 36.696 | 51.632 | 172.864 | 300.124 | 15.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 70 | 1.40 | aborted | failed:early_abort_slow_convergence | - | - | 38.986 | 57.514 | 170.464 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 75 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 42.142 | 63.324 | 192.430 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 5 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 13.585 | 24.559 | 48.813 | 1.600 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 10 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 14.315 | 29.832 | 112.138 | 1421.783 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 15 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 20.484 | 33.110 | 78.535 | 764.318 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 20 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 25.335 | 37.282 | 84.667 | 312.785 | 15.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 25 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 32.249 | 42.229 | 174.365 | 1508.773 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 30 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 35.678 | 48.080 | 122.102 | 679.216 | 67.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 35 | 1.05 | aborted | failed:early_abort_slow_convergence | - | - | 38.100 | 50.817 | 158.040 | 848.332 | 72.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 40 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 39.846 | 53.653 | 128.714 | 885.060 | 78.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 45 | 1.35 | aborted | failed:early_abort_slow_convergence | - | - | 40.674 | 51.445 | 128.317 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 50 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 42.157 | 55.089 | 97.932 | 635.640 | 54.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 55 | 1.65 | aborted | failed:early_abort_slow_convergence | - | - | 43.937 | 57.654 | 277.481 | 540.993 | 55.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 60 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 44.379 | 55.625 | 119.371 | 344.140 | 32.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 65 | 1.95 | aborted | failed:early_abort_slow_convergence | - | - | 47.514 | 61.811 | 88.192 | 103.723 | 11.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 70 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 47.169 | 59.894 | 110.395 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 30 | 75 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 48.852 | 61.294 | 143.220 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 40 | 5 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 8.227 | 16.922 | 39.711 | 439.859 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 10 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 14.704 | 29.604 | 58.523 | 496.787 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 15 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 20.538 | 33.022 | 48.564 | 1489.318 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 20 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 25.292 | 37.092 | 64.100 | 1251.527 | 64.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 25 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 31.536 | 45.428 | 60.095 | 1153.690 | 64.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 30 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 35.917 | 48.156 | 73.275 | 550.600 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 35 | 1.40 | aborted | failed:early_abort_slow_convergence | - | - | 39.453 | 49.793 | 60.631 | 1066.343 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 40 | 1.60 | aborted | failed:early_abort_slow_convergence | - | - | 44.338 | 54.725 | 64.089 | 366.622 | 72.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 45 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 47.317 | 55.384 | 72.925 | 865.029 | 51.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 50 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 50.787 | 60.152 | 85.496 | 158.967 | 58.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 55 | 2.20 | aborted | failed:early_abort_slow_convergence | - | - | 52.131 | 64.218 | 84.685 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 60 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 53.267 | 63.262 | 89.415 | 813.638 | 41.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 65 | 2.60 | aborted | failed:early_abort_slow_convergence | - | - | 57.205 | 79.006 | 106.107 | 7.368 | 0.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 70 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 55.543 | 67.334 | 81.209 | 171.854 | 8.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 40 | 75 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 59.369 | 73.803 | 190.187 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.04s exceeded cutoff=10.00s |
| 50 | 5 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 8.376 | 16.149 | 61.515 | 579.210 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.05s exceeded cutoff=10.00s |
| 50 | 10 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 17.298 | 36.587 | 50.126 | 204.239 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.05s exceeded cutoff=10.00s |
| 50 | 15 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 19.876 | 34.022 | 61.304 | 674.801 | 53.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.05s exceeded cutoff=10.00s |
| 50 | 20 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 22.793 | 33.390 | 57.675 | 1037.209 | 52.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.05s exceeded cutoff=10.00s |
| 50 | 25 | 1.25 | aborted | failed:early_abort_slow_convergence | - | - | 31.385 | 49.449 | 68.216 | 807.537 | 48.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.05s exceeded cutoff=10.00s |
| 50 | 30 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 37.370 | 55.776 | 159.483 | 391.593 | 21.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.05s exceeded cutoff=10.00s |
| 50 | 35 | 1.75 | aborted | failed:early_abort_slow_convergence | - | - | 43.156 | 58.631 | 159.411 | 234.298 | 12.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.05s exceeded cutoff=10.00s |
| 50 | 40 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 48.342 | 63.698 | 197.172 | 149.160 | 14.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.05s exceeded cutoff=10.00s |
| 50 | 45 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 54.081 | 69.808 | 195.375 | 129.088 | 49.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.05s exceeded cutoff=10.00s |
| 50 | 50 | 2.50 | aborted | failed:early_abort_slow_convergence | - | - | 60.533 | 71.674 | 192.195 | 811.762 | 55.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.05s exceeded cutoff=10.00s |
| 50 | 55 | 2.75 | aborted | failed:early_abort_slow_convergence | - | - | 62.265 | 75.124 | 175.715 | 74.433 | 4.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.05s exceeded cutoff=10.00s |
| 50 | 60 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 65.254 | 76.308 | 190.354 | 99.473 | 25.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.05s exceeded cutoff=10.00s |
| 50 | 65 | 3.25 | aborted | failed:early_abort_slow_convergence | - | - | 65.781 | 81.920 | 92.660 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.05s exceeded cutoff=10.00s |
| 50 | 70 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 66.572 | 79.606 | 92.847 | 667.482 | 34.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.05s exceeded cutoff=10.00s |
| 50 | 75 | 3.75 | aborted | failed:early_abort_slow_convergence | - | - | 76.382 | 140.067 | 175.004 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.05s exceeded cutoff=10.00s |
| 60 | 5 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 7.842 | 15.875 | 24.557 | 465.217 | 78.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 60 | 10 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 12.507 | 20.247 | 30.459 | 988.135 | 49.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 60 | 15 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 19.776 | 30.177 | 61.284 | 1047.608 | 55.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 60 | 20 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 24.438 | 38.723 | 65.356 | 359.751 | 65.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 60 | 25 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 29.456 | 45.593 | 72.642 | 951.424 | 52.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 60 | 30 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 33.481 | 50.042 | 70.774 | 426.588 | 23.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 60 | 35 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 39.151 | 65.925 | 78.075 | 306.822 | 18.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 60 | 40 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 43.936 | 57.344 | 110.599 | 386.172 | 21.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 60 | 45 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 53.500 | 79.075 | 126.622 | 160.008 | 20.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 60 | 50 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 54.314 | 68.748 | 76.570 | 633.675 | 34.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 60 | 55 | 3.30 | aborted | failed:early_abort_slow_convergence | - | - | 62.170 | 79.006 | 128.335 | 31.698 | 2.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 60 | 60 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 65.142 | 80.875 | 103.518 | 339.252 | 21.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 60 | 65 | 3.90 | aborted | failed:early_abort_slow_convergence | - | - | 69.514 | 80.962 | 107.440 | 288.421 | 37.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 60 | 70 | 4.20 | aborted | failed:early_abort_slow_convergence | - | - | 74.757 | 87.171 | 135.771 | 138.728 | 19.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 60 | 75 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 75.237 | 83.398 | 97.049 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 70 | 5 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 6.455 | 13.784 | 25.551 | 857.168 | 55.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 70 | 10 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 11.407 | 17.862 | 24.969 | 558.145 | 46.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 70 | 15 | 1.05 | aborted | failed:early_abort_slow_convergence | - | - | 17.685 | 29.755 | 68.546 | 31.329 | 63.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 70 | 20 | 1.40 | aborted | failed:early_abort_slow_convergence | - | - | 22.884 | 33.523 | 66.143 | 27.668 | 3.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 70 | 25 | 1.75 | aborted | failed:early_abort_slow_convergence | - | - | 36.061 | 69.742 | 75.703 | 2.633 | 47.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 70 | 30 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 34.346 | 46.257 | 73.275 | 1226.860 | 66.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 70 | 35 | 2.45 | aborted | failed:early_abort_slow_convergence | - | - | 54.270 | 93.719 | 115.945 | 146.907 | 18.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 70 | 40 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 50.589 | 82.721 | 432.705 | 379.975 | 22.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 70 | 45 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 63.097 | 93.106 | 150.774 | 106.631 | 10.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 70 | 50 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 59.429 | 82.264 | 269.729 | 245.622 | 12.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 70 | 55 | 3.85 | aborted | failed:early_abort_slow_convergence | - | - | 63.411 | 87.019 | 125.720 | 652.464 | 36.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 70 | 60 | 4.20 | aborted | failed:early_abort_slow_convergence | - | - | 68.713 | 91.941 | 201.723 | 95.777 | 5.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 70 | 65 | 4.55 | aborted | failed:early_abort_slow_convergence | - | - | 76.509 | 97.714 | 302.194 | 35.247 | 1.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 70 | 70 | 4.90 | aborted | failed:early_abort_slow_convergence | - | - | 84.108 | 108.672 | 436.004 | 92.395 | 4.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 70 | 75 | 5.25 | aborted | failed:early_abort_slow_convergence | - | - | 84.335 | 108.700 | 177.235 | 153.763 | 15.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 80 | 5 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 6.586 | 13.123 | 19.772 | 1067.037 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 80 | 10 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 10.739 | 19.373 | 22.504 | 857.517 | 43.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 80 | 15 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 17.350 | 28.724 | 49.430 | 158.529 | 48.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 80 | 20 | 1.60 | aborted | failed:early_abort_slow_convergence | - | - | 26.180 | 43.460 | 115.475 | 134.889 | 6.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 80 | 25 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 34.254 | 61.390 | 78.372 | 21.717 | 40.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 80 | 30 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 39.559 | 63.935 | 103.051 | 373.937 | 18.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 80 | 35 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 48.911 | 89.167 | 129.645 | 409.987 | 26.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 80 | 40 | 3.20 | aborted | failed:early_abort_slow_convergence | - | - | 51.251 | 86.894 | 164.650 | 368.994 | 18.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 80 | 45 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 54.975 | 75.775 | 178.600 | 125.514 | 6.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 80 | 50 | 4 | aborted | failed:early_abort_slow_convergence | - | - | 59.742 | 93.188 | 166.011 | 275.056 | 25.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 80 | 55 | 4.40 | aborted | failed:early_abort_slow_convergence | - | - | 62.449 | 85.921 | 158.372 | 188.318 | 10.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 80 | 60 | 4.80 | aborted | failed:early_abort_slow_convergence | - | - | 67.061 | 92.547 | 107.610 | 542.696 | 30.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 80 | 65 | 5.20 | aborted | failed:early_abort_slow_convergence | - | - | 75.313 | 95.342 | 121.895 | 64.233 | 27.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 80 | 70 | 5.60 | aborted | failed:early_abort_slow_convergence | - | - | 82.837 | 105.802 | 131.539 | 71.215 | 4.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 80 | 75 | 6 | aborted | failed:early_abort_slow_convergence | - | - | 85.387 | 100.558 | 118.398 | 190.428 | 9.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 90 | 5 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 6.073 | 11.797 | 14.617 | 594.792 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 90 | 10 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 12.799 | 21.395 | 32.195 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 90 | 15 | 1.35 | aborted | failed:early_abort_slow_convergence | - | - | 18.510 | 30.175 | 41.290 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 90 | 20 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 24.449 | 39.533 | 66.771 | 559.069 | 27.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 90 | 25 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 32.818 | 48.243 | 110.610 | 407.948 | 21.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 90 | 30 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 36.069 | 52.107 | 84.768 | 100.120 | 5.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 90 | 35 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 41.234 | 57.232 | 100.195 | 257.725 | 27.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 90 | 40 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 46.682 | 73.474 | 128.120 | 499.462 | 25.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 90 | 45 | 4.05 | aborted | failed:early_abort_slow_convergence | - | - | 58.148 | 98.427 | 132.107 | 553.545 | 29.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 90 | 50 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 67.250 | 110.418 | 161.894 | 305.491 | 16.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 90 | 55 | 4.95 | aborted | failed:early_abort_slow_convergence | - | - | 72.090 | 115.456 | 181.393 | 700.780 | 36.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 90 | 60 | 5.40 | aborted | failed:early_abort_slow_convergence | - | - | 76.331 | 124.710 | 223.871 | 433.666 | 23.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 90 | 65 | 5.85 | aborted | failed:early_abort_slow_convergence | - | - | 81.914 | 119.383 | 188.444 | 475.842 | 25.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 90 | 70 | 6.30 | aborted | failed:early_abort_slow_convergence | - | - | 88.028 | 123.803 | 256.665 | 468.146 | 24.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 90 | 75 | 6.75 | aborted | failed:early_abort_slow_convergence | - | - | 92.965 | 133.796 | 240.567 | 63.382 | 3.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.08s exceeded cutoff=10.00s |
| 100 | 5 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 10.001 | 22.737 | 75.433 | 555.871 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.10s exceeded cutoff=10.00s |
| 100 | 10 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 13.643 | 23.029 | 109.351 | 825.416 | 41.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.10s exceeded cutoff=10.00s |
| 100 | 15 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 15.960 | 23.358 | 42.755 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.10s exceeded cutoff=10.00s |
| 100 | 20 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 21.135 | 29.038 | 55.244 | 0.016 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.10s exceeded cutoff=10.00s |
| 100 | 25 | 2.50 | aborted | failed:early_abort_slow_convergence | - | - | 28.007 | 38.212 | 91.949 | 112.112 | 5.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.10s exceeded cutoff=10.00s |
| 100 | 30 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 33.083 | 47.074 | 89.332 | 44.838 | 22.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.10s exceeded cutoff=10.00s |
| 100 | 35 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 38.968 | 50.337 | 81.531 | 530.033 | 26.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.10s exceeded cutoff=10.00s |
| 100 | 40 | 4 | aborted | failed:early_abort_slow_convergence | - | - | 47.225 | 58.194 | 115.599 | 82.609 | 4.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.10s exceeded cutoff=10.00s |
| 100 | 45 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 50.326 | 70.285 | 142.764 | 23.438 | 19.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.10s exceeded cutoff=10.00s |
| 100 | 50 | 5 | aborted | failed:early_abort_slow_convergence | - | - | 53.350 | 71.272 | 109.870 | 604.118 | 30.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.10s exceeded cutoff=10.00s |
| 100 | 55 | 5.50 | aborted | failed:early_abort_slow_convergence | - | - | 56.007 | 73.954 | 131.108 | 635.029 | 32.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.10s exceeded cutoff=10.00s |
| 100 | 60 | 6 | aborted | failed:early_abort_slow_convergence | - | - | 63.161 | 88.056 | 152.219 | 59.031 | 3.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.10s exceeded cutoff=10.00s |
| 100 | 65 | 6.50 | aborted | failed:early_abort_slow_convergence | - | - | 63.222 | 83.359 | 119.702 | 95.823 | 4.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.10s exceeded cutoff=10.00s |
| 100 | 70 | 7 | aborted | failed:early_abort_slow_convergence | - | - | 66.345 | 83.291 | 202.538 | 81.667 | 4.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.10s exceeded cutoff=10.00s |
| 100 | 75 | 7.50 | aborted | failed:early_abort_slow_convergence | - | - | 64.536 | 86.025 | 118.425 | 203.035 | 10.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.10s exceeded cutoff=10.00s |
