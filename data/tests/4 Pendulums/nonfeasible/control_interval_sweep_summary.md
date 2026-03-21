# Control-Interval Sweep Summary for 4 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 61 / 61 / 3
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 60 ms / H=20
- Feasibility context: feasible
- Control interval: 60 ms, Horizon: 20 (1.20 s)
- Score: 0
- Convergence time: 2.520 s
- Avg / P95 / Max solve: 9.381 / 30.793 / 46.088 ms
- Cart max displacement: 1.225 m
- Max force: 46.2 N

## Why This Won

- Ranked from 3 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 80 ms / H=15 with max solve time 28.658 ms.
- Smallest cart displacement among converged rows: 40 ms / H=65 with cart max 0.826 m.
- Feasible coverage is 0.020 of the explored grid; relaxed-feasible coverage is 0.020.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 60 ms / H=20 | feasible | 0 | 2.520 | 9.381 | 30.793 | 46.088 | 1.225 | 46.2 |
| 2 | 80 ms / H=15 | feasible | 0.500 | 2.640 | 7.101 | 22.766 | 28.658 | 1.171 | 44.1 |
| 3 | 70 ms / H=15 | feasible | 1 | 2.660 | 9.451 | 25.831 | 56.791 | 0.992 | 49.5 |

## Failure / Exclusion Breakdown

- `failed_run`: 89
- `nonfinite_convergence`: 0
- `incomplete_hold`: 32
- `track_limit_exceeded`: 0
- `deadline_missed`: 26
- `feasible`: 3

## Best By Specialty

- Fastest convergence: 60 ms / H=20 (2.520 s)
- Lowest P95 solve time: 80 ms / H=15 (22.766 ms)
- Smallest cart displacement: 40 ms / H=65 (0.826 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=35 | incomplete_hold | - | 1.560 | 56.083 | 1033.171 |
| 30 | 30 ms / H=30 | deadline_missed | - | 2.460 | 42.338 | 1.068 |
| 40 | 40 ms / H=20 | incomplete_hold | - | 1.560 | 32.886 | 1.088 |
| 50 | 50 ms / H=25 | deadline_missed | - | 2.550 | 50.399 | 1.047 |
| 60 | 60 ms / H=20 | feasible | 0 | 2.520 | 30.793 | 1.225 |
| 70 | 70 ms / H=15 | feasible | 1 | 2.660 | 25.831 | 0.992 |
| 80 | 80 ms / H=15 | feasible | 0.500 | 2.640 | 22.766 | 1.171 |
| 90 | 90 ms / H=15 | incomplete_hold | - | 2.880 | 28.321 | 39.983 |
| 100 | 100 ms / H=15 | incomplete_hold | - | 2.800 | 27.055 | 32.116 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 15 | 80 ms / H=15 | feasible | 0.500 | 2.640 | 22.766 | 1.171 |
| 20 | 60 ms / H=20 | feasible | 0 | 2.520 | 30.793 | 1.225 |
| 25 | 40 ms / H=25 | deadline_missed | - | 2.360 | 35.405 | 1.065 |
| 30 | 30 ms / H=30 | deadline_missed | - | 2.460 | 42.338 | 1.068 |
| 35 | 20 ms / H=35 | incomplete_hold | - | 1.560 | 56.083 | 1033.171 |
| 40 | 30 ms / H=40 | deadline_missed | - | 2.610 | 57.555 | 1.261 |
| 45 | 20 ms / H=45 | deadline_missed | - | 2.220 | 67.006 | 1.212 |
| 50 | 20 ms / H=50 | deadline_missed | - | 2.480 | 68.994 | 1.212 |
| 55 | 20 ms / H=55 | deadline_missed | - | 2.520 | 72.991 | 1.253 |
| 60 | 20 ms / H=60 | deadline_missed | - | 2.720 | 87.719 | 1.254 |
| 65 | 20 ms / H=65 | deadline_missed | - | 2.520 | 89.619 | 1.157 |
| 70 | 30 ms / H=70 | incomplete_hold | - | 2.970 | 131.833 | 3.297 |
| 75 | 20 ms / H=75 | deadline_missed | - | 2.620 | 101.009 | 1.202 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:early_abort_slow_convergence | - | - | 21.299 | 51.973 | 164.846 | 1.447 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 10 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 28.396 | 61.239 | 169.039 | 1.400 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 15 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 26.079 | 69.483 | 179.665 | 177.116 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 20 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 38.514 | 99.085 | 371.537 | 1.400 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 25 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 47.598 | 125.607 | 230.214 | 1.400 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 30 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 47.325 | 119.131 | 224.099 | 25.028 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 35 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 32.466 | 131.252 | 238.591 | 540.589 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 40 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 39.797 | 139.025 | 312.773 | 348.292 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 45 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 43.357 | 153.288 | 493.131 | 765.801 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 50 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 91.372 | 166.932 | 753.199 | 1.400 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=7.29s exceeded cutoff=5.22s |
| 10 | 55 | 0.55 | aborted | failed:early_abort_slow_convergence | - | - | 26.292 | 78.898 | 526.131 | 1220.442 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 60 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 51.952 | 116.394 | 486.344 | 1.400 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 65 | 0.65 | aborted | failed:early_abort_slow_convergence | - | - | 65.864 | 146.965 | 862.404 | 1.400 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=8.17s exceeded cutoff=5.22s |
| 10 | 70 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 33.088 | 129.510 | 605.153 | 1132.745 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 75 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 122.277 | 217.391 | 288.279 | 1.444 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.23s exceeded cutoff=5.22s |
| 20 | 5 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 9.287 | 16.752 | 151.387 | 1.400 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 10 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 19.067 | 35.586 | 118.644 | 1.400 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 15 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 9.108 | 33.969 | 59.821 | 1036.288 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 20 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 18.433 | 45.545 | 86.051 | 127.404 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 25 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 42.071 | 75.726 | 116.376 | 2.035 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 30 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 12.275 | 42.501 | 75.812 | 1078.590 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 35 | 0.70 | success | incomplete_hold | - | 1.560 | 19.348 | 56.083 | 137.677 | 1033.171 | 65.0 | none | - |
| 20 | 40 | 0.80 | success | deadline_missed | - | 8.280 | 20.218 | 53.709 | 168.936 | 0.994 | 65.0 | none | - |
| 20 | 45 | 0.90 | success | deadline_missed | - | 2.220 | 18.351 | 67.006 | 86.650 | 1.212 | 65.0 | none | - |
| 20 | 50 | 1 | success | deadline_missed | - | 2.480 | 17.106 | 68.994 | 114.891 | 1.212 | 65.0 | none | - |
| 20 | 55 | 1.10 | success | deadline_missed | - | 2.520 | 18.489 | 72.991 | 142.598 | 1.253 | 58.7 | none | - |
| 20 | 60 | 1.20 | success | deadline_missed | - | 2.720 | 20.777 | 87.719 | 147.283 | 1.254 | 49.3 | none | - |
| 20 | 65 | 1.30 | success | deadline_missed | - | 2.520 | 21.636 | 89.619 | 185.459 | 1.157 | 49.3 | none | - |
| 20 | 70 | 1.40 | success | deadline_missed | - | 3.580 | 35.829 | 127.895 | 222.414 | 1.400 | 46.8 | none | - |
| 20 | 75 | 1.50 | success | deadline_missed | - | 2.620 | 27.707 | 101.009 | 166.701 | 1.202 | 49.2 | none | - |
| 30 | 5 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 7.270 | 12.666 | 15.750 | 1.400 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.25s exceeded cutoff=5.22s |
| 30 | 10 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 16.734 | 28.571 | 42.543 | 1.400 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.25s exceeded cutoff=5.22s |
| 30 | 15 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 6.817 | 25.595 | 42.267 | 321.761 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.25s exceeded cutoff=5.22s |
| 30 | 20 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 9.586 | 35.082 | 64.051 | 326.608 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.25s exceeded cutoff=5.22s |
| 30 | 25 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 27.063 | 54.422 | 102.908 | 1.390 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.25s exceeded cutoff=5.22s |
| 30 | 30 | 0.90 | success | deadline_missed | - | 2.460 | 11.319 | 42.338 | 65.925 | 1.068 | 60.7 | none | - |
| 30 | 35 | 1.05 | success | deadline_missed | - | 2.460 | 12.637 | 50.737 | 94.108 | 1.179 | 61.1 | none | - |
| 30 | 40 | 1.20 | success | deadline_missed | - | 2.610 | 15.051 | 57.555 | 89.449 | 1.261 | 49.9 | none | - |
| 30 | 45 | 1.35 | success | deadline_missed | - | 2.760 | 18.424 | 69.019 | 128.023 | 1.144 | 48.8 | none | - |
| 30 | 50 | 1.50 | success | deadline_missed | - | 2.820 | 23.356 | 81.760 | 296.559 | 1.148 | 46.0 | none | - |
| 30 | 55 | 1.65 | success | deadline_missed | - | 3.060 | 28.052 | 94.743 | 371.737 | 1.398 | 42.1 | none | - |
| 30 | 60 | 1.80 | success | incomplete_hold | - | 2.940 | 39.739 | 114.171 | 482.304 | 131.200 | 44.9 | none | - |
| 30 | 65 | 1.95 | success | incomplete_hold | - | 2.880 | 44.625 | 119.280 | 457.945 | 58.960 | 43.0 | none | - |
| 30 | 70 | 2.10 | success | incomplete_hold | - | 2.970 | 53.268 | 131.833 | 497.162 | 3.297 | 49.9 | none | - |
| 30 | 75 | 2.25 | success | incomplete_hold | - | 2.910 | 63.273 | 165.128 | 615.481 | 1.183 | 41.9 | none | - |
| 40 | 5 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 5.107 | 9.209 | 14.406 | 36.253 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.24s exceeded cutoff=5.22s |
| 40 | 10 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 16.269 | 27.333 | 41.283 | 1.400 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.24s exceeded cutoff=5.22s |
| 40 | 15 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 15.858 | 39.765 | 50.194 | 69.536 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.24s exceeded cutoff=5.22s |
| 40 | 20 | 0.80 | success | incomplete_hold | - | 1.560 | 22.383 | 32.886 | 98.984 | 1.088 | 64.7 | none | - |
| 40 | 25 | 1 | success | deadline_missed | - | 2.360 | 9.684 | 35.405 | 64.181 | 1.065 | 60.9 | none | - |
| 40 | 30 | 1.20 | success | deadline_missed | - | 2.640 | 11.502 | 42.104 | 73.765 | 1.240 | 49.4 | none | - |
| 40 | 35 | 1.40 | success | incomplete_hold | - | 2.680 | 17.961 | 58.391 | 73.346 | 53.341 | 50.1 | none | - |
| 40 | 40 | 1.60 | success | deadline_missed | - | 2.960 | 19.990 | 60.711 | 74.092 | 1.110 | 45.1 | none | - |
| 40 | 45 | 1.80 | success | incomplete_hold | - | 3.280 | 27.047 | 78.083 | 110.810 | 122.026 | 48.6 | none | - |
| 40 | 50 | 2 | success | incomplete_hold | - | 2.880 | 34.856 | 86.928 | 134.550 | 1.280 | 48.3 | none | - |
| 40 | 55 | 2.20 | success | incomplete_hold | - | 2.840 | 40.203 | 96.025 | 203.698 | 5.656 | 41.1 | none | - |
| 40 | 60 | 2.40 | success | deadline_missed | - | 3.360 | 56.996 | 101.831 | 219.249 | 1.182 | 44.5 | none | - |
| 40 | 65 | 2.60 | success | deadline_missed | - | 3.600 | 70.961 | 201.494 | 434.494 | 0.826 | 45.1 | none | - |
| 40 | 70 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 140.107 | 282.437 | 532.679 | 1.400 | 41.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.60s exceeded cutoff=4.56s |
| 40 | 75 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 137.491 | 336.035 | 565.269 | 1.400 | 42.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.60s exceeded cutoff=4.56s |
| 50 | 5 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 11.549 | 22.125 | 38.018 | 1.400 | 65 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.60s exceeded cutoff=4.56s |
| 50 | 10 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 14.223 | 24.331 | 32.661 | 1.395 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.60s exceeded cutoff=4.56s |
| 50 | 15 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 19.562 | 26.381 | 32.913 | 1.363 | 62.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.60s exceeded cutoff=4.56s |
| 50 | 20 | 1 | success | deadline_missed | - | 3.250 | 10.774 | 30.785 | 130.778 | 1.071 | 60.5 | none | - |
| 50 | 25 | 1.25 | success | deadline_missed | - | 2.550 | 12.451 | 50.399 | 113.148 | 1.047 | 49.4 | none | - |
| 50 | 30 | 1.50 | success | incomplete_hold | - | 2.800 | 18.831 | 63.635 | 121.819 | 31.278 | 47.7 | none | - |
| 50 | 35 | 1.75 | success | incomplete_hold | - | 3.550 | 25.130 | 80.632 | 184.909 | 51.831 | 65.0 | none | - |
| 50 | 40 | 2 | success | incomplete_hold | - | 2.900 | 26.436 | 67.011 | 80.454 | 1.319 | 48.9 | none | - |
| 50 | 45 | 2.25 | success | incomplete_hold | - | 3 | 34.390 | 74.137 | 93.181 | 1.252 | 46.2 | none | - |
| 50 | 50 | 2.50 | success | deadline_missed | - | 3.500 | 45.937 | 85.503 | 131.352 | 1.220 | 46.6 | none | - |
| 50 | 55 | 2.75 | aborted | failed:early_abort_slow_convergence | - | - | 89.213 | 206.107 | 295.579 | 1.396 | 42.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.60s exceeded cutoff=4.56s |
| 50 | 60 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 112.530 | 236.382 | 281.141 | 1.400 | 42.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.60s exceeded cutoff=4.56s |
| 50 | 65 | 3.25 | aborted | failed:early_abort_slow_convergence | - | - | 133.879 | 259.100 | 311.159 | 1.400 | 43.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.60s exceeded cutoff=4.56s |
| 50 | 70 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 149.982 | 270.273 | 329.565 | 1.400 | 48.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.60s exceeded cutoff=4.56s |
| 50 | 75 | 3.75 | aborted | failed:early_abort_slow_convergence | - | - | 167.198 | 300.265 | 327.130 | 1.400 | 47.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.60s exceeded cutoff=4.56s |
| 60 | 5 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 3.224 | 9.655 | 14.994 | 36.765 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.62s exceeded cutoff=4.56s |
| 60 | 10 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 17.346 | 24.796 | 32.419 | 1.400 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.62s exceeded cutoff=4.56s |
| 60 | 15 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 15.464 | 27.040 | 49.095 | 0.789 | 63.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.62s exceeded cutoff=4.56s |
| 60 | 20 | 1.20 | success | feasible | 0 | 2.520 | 9.381 | 30.793 | 46.088 | 1.225 | 46.2 | none | - |
| 60 | 25 | 1.50 | success | incomplete_hold | - | 2.760 | 13.807 | 42.380 | 60.490 | 34.380 | 45.3 | none | - |
| 60 | 30 | 1.80 | success | incomplete_hold | - | 2.640 | 18.069 | 51.273 | 87.244 | 3.841 | 46.0 | none | - |
| 60 | 35 | 2.10 | success | incomplete_hold | - | 2.820 | 24.217 | 54.838 | 88.602 | 1.316 | 38.4 | none | - |
| 60 | 40 | 2.40 | success | incomplete_hold | - | 3.300 | 31.626 | 64.101 | 90.973 | 1.279 | 42.8 | none | - |
| 60 | 45 | 2.70 | success | deadline_missed | - | 3.600 | 47.551 | 115.203 | 222.542 | 1.009 | 46.3 | none | - |
| 60 | 50 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 89.875 | 197.201 | 289.191 | 1.400 | 40.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.62s exceeded cutoff=4.56s |
| 60 | 55 | 3.30 | aborted | failed:early_abort_slow_convergence | - | - | 114.988 | 225.908 | 301.973 | 1.400 | 43.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.62s exceeded cutoff=4.56s |
| 60 | 60 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 133.347 | 251.666 | 541.382 | 1.400 | 43.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.62s exceeded cutoff=4.56s |
| 60 | 65 | 3.90 | success | incomplete_hold | - | 4.500 | 105.707 | 250.358 | 832.140 | 1.400 | 42.9 | none | - |
| 60 | 70 | 4.20 | aborted | failed:early_abort_slow_convergence | - | - | 183.954 | 386.879 | 935.305 | 1.400 | 42.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.62s exceeded cutoff=4.56s |
| 60 | 75 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 221.575 | 404.830 | 822.579 | 1.400 | 36.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.62s exceeded cutoff=4.56s |
| 70 | 5 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 9.960 | 16.106 | 23.854 | 1.393 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.62s exceeded cutoff=4.56s |
| 70 | 10 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 6.025 | 25.725 | 45.899 | 153.511 | 63.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.62s exceeded cutoff=4.56s |
| 70 | 15 | 1.05 | success | feasible | 1 | 2.660 | 9.451 | 25.831 | 56.791 | 0.992 | 49.5 | none | - |
| 70 | 20 | 1.40 | success | incomplete_hold | - | 2.590 | 14.111 | 44.024 | 190.974 | 80.575 | 40.6 | none | - |
| 70 | 25 | 1.75 | success | incomplete_hold | - | 3.010 | 21.104 | 73.205 | 291.087 | 2.630 | 44.7 | none | - |
| 70 | 30 | 2.10 | success | incomplete_hold | - | 2.870 | 21.029 | 54.654 | 81.195 | 3.456 | 44.1 | none | - |
| 70 | 35 | 2.45 | success | deadline_missed | - | 3.360 | 33.444 | 66.256 | 143.257 | 1.400 | 43.3 | none | - |
| 70 | 40 | 2.80 | success | deadline_missed | - | 4.620 | 40.546 | 101.937 | 162.800 | 1.282 | 43.0 | none | - |
| 70 | 45 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 90.061 | 168.394 | 195.794 | 1.400 | 39.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.62s exceeded cutoff=4.56s |
| 70 | 50 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 108.863 | 205.608 | 249.920 | 1.400 | 42.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.62s exceeded cutoff=4.56s |
| 70 | 55 | 3.85 | success | incomplete_hold | - | 4.480 | 58.486 | 213.266 | 257.673 | 294.139 | 40.9 | none | - |
| 70 | 60 | 4.20 | aborted | failed:early_abort_slow_convergence | - | - | 178.407 | 261.094 | 419.433 | 1.400 | 41.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.62s exceeded cutoff=4.56s |
| 70 | 65 | 4.55 | aborted | failed:early_abort_slow_convergence | - | - | 185.355 | 338.473 | 457.266 | 1.400 | 41.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.62s exceeded cutoff=4.56s |
| 70 | 70 | 4.90 | aborted | failed:early_abort_slow_convergence | - | - | 210.534 | 357.790 | 496.306 | 1.400 | 41.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.62s exceeded cutoff=4.56s |
| 70 | 75 | 5.25 | aborted | failed:early_abort_slow_convergence | - | - | 238.748 | 483.153 | 517.300 | 1.400 | 46.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.62s exceeded cutoff=4.56s |
| 80 | 5 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 5.310 | 14.019 | 18.337 | 85.124 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.64s exceeded cutoff=4.56s |
| 80 | 10 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 5.519 | 21.414 | 26.391 | 52.515 | 60.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.64s exceeded cutoff=4.56s |
| 80 | 15 | 1.20 | success | feasible | 0.500 | 2.640 | 7.101 | 22.766 | 28.658 | 1.171 | 44.1 | none | - |
| 80 | 20 | 1.60 | success | incomplete_hold | - | 2.880 | 11.942 | 34.480 | 96.888 | 2.667 | 44.5 | none | - |
| 80 | 25 | 2 | success | incomplete_hold | - | 2.720 | 19.002 | 43.818 | 56.955 | 4.788 | 45.2 | none | - |
| 80 | 30 | 2.40 | success | incomplete_hold | - | 3.120 | 28.253 | 65.372 | 206.667 | 1.400 | 45.1 | none | - |
| 80 | 35 | 2.80 | success | incomplete_hold | - | 3.680 | 39.394 | 105.593 | 146.562 | 1.050 | 40.8 | none | - |
| 80 | 40 | 3.20 | aborted | failed:early_abort_slow_convergence | - | - | 89.171 | 167.216 | 258.534 | 1.400 | 52.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.64s exceeded cutoff=4.56s |
| 80 | 45 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 107.528 | 218.705 | 239.076 | 1.400 | 42.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.64s exceeded cutoff=4.56s |
| 80 | 50 | 4 | aborted | failed:early_abort_slow_convergence | - | - | 153.354 | 227.585 | 270.640 | 1.400 | 43.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.64s exceeded cutoff=4.56s |
| 80 | 55 | 4.40 | aborted | failed:early_abort_slow_convergence | - | - | 143.556 | 245.000 | 409.059 | 1.327 | 44.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.64s exceeded cutoff=4.56s |
| 80 | 60 | 4.80 | aborted | failed:early_abort_slow_convergence | - | - | 179.526 | 264.291 | 359.958 | 1.400 | 39.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.64s exceeded cutoff=4.56s |
| 80 | 65 | 5.20 | aborted | failed:early_abort_slow_convergence | - | - | 183.061 | 276.075 | 355.159 | 1.400 | 48.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.64s exceeded cutoff=4.56s |
| 80 | 70 | 5.60 | aborted | failed:early_abort_slow_convergence | - | - | 317.622 | 774.607 | 818.108 | 1.400 | 21.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.64s exceeded cutoff=4.56s |
| 80 | 75 | 6 | aborted | failed:early_abort_slow_convergence | - | - | 583.950 | 903.115 | 1002.117 | 1.400 | 20.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.64s exceeded cutoff=4.56s |
| 90 | 5 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 2.568 | 7.679 | 8.703 | 36.234 | 65.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.59s exceeded cutoff=4.56s |
| 90 | 10 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 5.583 | 20.734 | 23.428 | 245.721 | 62.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.59s exceeded cutoff=4.56s |
| 90 | 15 | 1.35 | success | incomplete_hold | - | 2.880 | 8.632 | 28.321 | 40.074 | 39.983 | 49.4 | none | - |
| 90 | 20 | 1.80 | success | incomplete_hold | - | 3.060 | 12.304 | 29.265 | 45.512 | 0.911 | 45.4 | none | - |
| 90 | 25 | 2.25 | success | incomplete_hold | - | 2.970 | 19.946 | 43.365 | 98.260 | 1.400 | 42.1 | none | - |
| 90 | 30 | 2.70 | success | deadline_missed | - | 3.600 | 29.282 | 62.284 | 117.983 | 0.901 | 40.1 | none | - |
| 90 | 35 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 70.813 | 142.796 | 153.162 | 1.400 | 50.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.59s exceeded cutoff=4.56s |
| 90 | 40 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 89.498 | 164.905 | 181.342 | 1.400 | 46.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.59s exceeded cutoff=4.56s |
| 90 | 45 | 4.05 | aborted | failed:early_abort_slow_convergence | - | - | 119.755 | 189.768 | 196.905 | 1.400 | 46.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.59s exceeded cutoff=4.56s |
| 90 | 50 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 130.475 | 207.968 | 213.207 | 1.174 | 46.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.59s exceeded cutoff=4.56s |
| 90 | 55 | 4.95 | aborted | failed:early_abort_slow_convergence | - | - | 144.541 | 237.821 | 257.289 | 1.400 | 44.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.59s exceeded cutoff=4.56s |
| 90 | 60 | 5.40 | aborted | failed:early_abort_slow_convergence | - | - | 265.590 | 595.757 | 628.589 | 1.400 | 38.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.59s exceeded cutoff=4.56s |
| 90 | 65 | 5.85 | aborted | failed:early_abort_slow_convergence | - | - | 324.974 | 737.630 | 745.526 | 1.400 | 22.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.59s exceeded cutoff=4.56s |
| 90 | 70 | 6.30 | aborted | failed:early_abort_slow_convergence | - | - | 329.199 | 754.574 | 877.176 | 1.400 | 25.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.59s exceeded cutoff=4.56s |
| 90 | 75 | 6.75 | aborted | failed:early_abort_slow_convergence | - | - | 329.235 | 817.058 | 914.163 | 1.400 | 31.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.59s exceeded cutoff=4.56s |
| 100 | 5 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 3.990 | 14.361 | 19.353 | 130.568 | 64.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.60s exceeded cutoff=4.56s |
| 100 | 10 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 6.482 | 20.985 | 30.196 | 130.281 | 37.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.60s exceeded cutoff=4.56s |
| 100 | 15 | 1.50 | success | incomplete_hold | - | 2.800 | 8.738 | 27.055 | 36.073 | 32.116 | 48.1 | none | - |
| 100 | 20 | 2 | success | incomplete_hold | - | 2.900 | 14.412 | 36.343 | 69.236 | 9.065 | 39.5 | none | - |
| 100 | 25 | 2.50 | aborted | failed:early_abort_slow_convergence | - | - | 10.909 | 34.093 | 48.579 | 5.994 | 7.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.60s exceeded cutoff=4.56s |
| 100 | 30 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 56.602 | 118.716 | 145.889 | 1.399 | 38.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.60s exceeded cutoff=4.56s |
| 100 | 35 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 77.147 | 136.611 | 142.152 | 1.400 | 42.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.60s exceeded cutoff=4.56s |
| 100 | 40 | 4 | aborted | failed:early_abort_slow_convergence | - | - | 114.713 | 204.506 | 249.489 | 1.400 | 39.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.60s exceeded cutoff=4.56s |
| 100 | 45 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 124.664 | 245.498 | 284.558 | 1.234 | 39.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.60s exceeded cutoff=4.56s |
| 100 | 50 | 5 | aborted | failed:early_abort_slow_convergence | - | - | 24.831 | 98.188 | 156.739 | 22.208 | 21.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.60s exceeded cutoff=4.56s |
| 100 | 55 | 5.50 | aborted | failed:early_abort_slow_convergence | - | - | 316.657 | 583.920 | 617.424 | 1.400 | 39.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.60s exceeded cutoff=4.56s |
| 100 | 60 | 6 | aborted | failed:early_abort_slow_convergence | - | - | 279.896 | 558.235 | 574.810 | 1.400 | 17.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.60s exceeded cutoff=4.56s |
| 100 | 65 | 6.50 | aborted | failed:early_abort_slow_convergence | - | - | 185.399 | 568.430 | 665.519 | 1.400 | 28.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.60s exceeded cutoff=4.56s |
| 100 | 70 | 7 | aborted | failed:early_abort_slow_convergence | - | - | 125.328 | 642.843 | 713.972 | 21.345 | 22.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.60s exceeded cutoff=4.56s |
| 100 | 75 | 7.50 | aborted | failed:early_abort_slow_convergence | - | - | 33.184 | 121.126 | 188.747 | 32.221 | 12.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.60s exceeded cutoff=4.56s |
