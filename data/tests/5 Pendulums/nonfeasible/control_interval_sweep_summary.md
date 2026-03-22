# Control-Interval Sweep Summary for 5 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 13 / 12 / 9
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 70 ms / H=25
- Feasibility context: feasible
- Control interval: 70 ms, Horizon: 25 (1.75 s)
- Score: 0.250
- Convergence time: 2.870 s
- Avg / P95 / Max solve: 88.309 / 208.066 / 283.058 ms
- Cart max displacement: 0.976 m
- Max force: 61.6 N

## Why This Won

- Ranked from 9 scoreable candidates after `strict` filtering.
- It offers the best conservative tradeoff between convergence speed and P95 solve time.

## Landscape Insights

- Best latency headroom row: 20 ms / H=65 with max solve time 165.750 ms.
- Smallest cart displacement among converged rows: 70 ms / H=25 with cart max 0.976 m.
- Feasible coverage is 0.060 of the explored grid; relaxed-feasible coverage is 0.060.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms / H=25 | feasible | 0.250 | 2.870 | 88.309 | 208.066 | 283.058 | 0.976 | 61.6 |
| 2 | 20 ms / H=65 | feasible | 0.263 | 2.420 | 40.702 | 120.310 | 165.750 | 1.438 | 73.1 |
| 3 | 90 ms / H=25 | feasible | 0.306 | 3.060 | 90.169 | 213.144 | 400.493 | 1.600 | 45.8 |
| 4 | 20 ms / H=60 | feasible | 0.312 | 2.520 | 36.331 | 110.409 | 210.376 | 1.539 | 79.9 |
| 5 | 60 ms / H=40 | feasible | 0.494 | 3.060 | 98.560 | 304.704 | 369.407 | 1.600 | 56.1 |
| 6 | 30 ms / H=65 | feasible | 0.675 | 3.240 | 70.836 | 139.556 | 346.152 | 1.598 | 70.3 |
| 7 | 50 ms / H=40 | feasible | 0.725 | 3.250 | 91.123 | 200.214 | 409.046 | 1.600 | 56.0 |
| 8 | 50 ms / H=35 | feasible | 0.737 | 3.600 | 75.981 | 140.501 | 192.592 | 1.600 | 64.3 |

## Failure / Exclusion Breakdown

- `failed_run`: 137
- `nonfinite_convergence`: 1
- `incomplete_hold`: 3
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 9

## Best By Specialty

- Fastest convergence: 20 ms / H=65 (2.420 s)
- Lowest P95 solve time: 20 ms / H=60 (110.409 ms)
- Smallest cart displacement: 70 ms / H=25 (0.976 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=20 | nonfinite_convergence | - | - | 57.927 | 1.600 |
| 20 | 20 ms / H=65 | feasible | 0.263 | 2.420 | 120.310 | 1.438 |
| 30 | 30 ms / H=65 | feasible | 0.675 | 3.240 | 139.556 | 1.598 |
| 40 | 40 ms / H=30 | failed:unexpected_error | - | 2.040 | 124.373 | 1.750 |
| 50 | 50 ms / H=40 | feasible | 0.725 | 3.250 | 200.214 | 1.600 |
| 60 | 60 ms / H=40 | feasible | 0.494 | 3.060 | 304.704 | 1.600 |
| 70 | 70 ms / H=25 | feasible | 0.250 | 2.870 | 208.066 | 0.976 |
| 80 | 80 ms / H=20 | incomplete_hold | - | 2.640 | 147.193 | 1.214 |
| 90 | 90 ms / H=25 | feasible | 0.306 | 3.060 | 213.144 | 1.600 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 15 | 90 ms / H=15 | incomplete_hold | - | 2.610 | 128.233 | 1.590 |
| 20 | 60 ms / H=20 | failed:unexpected_error | - | 2.100 | 89.731 | 1.639 |
| 25 | 70 ms / H=25 | feasible | 0.250 | 2.870 | 208.066 | 0.976 |
| 30 | 40 ms / H=30 | failed:unexpected_error | - | 2.040 | 124.373 | 1.750 |
| 35 | 50 ms / H=35 | feasible | 0.737 | 3.600 | 140.501 | 1.600 |
| 40 | 60 ms / H=40 | feasible | 0.494 | 3.060 | 304.704 | 1.600 |
| 60 | 20 ms / H=60 | feasible | 0.312 | 2.520 | 110.409 | 1.539 |
| 65 | 20 ms / H=65 | feasible | 0.263 | 2.420 | 120.310 | 1.438 |
| 70 | 20 ms / H=70 | failed:unexpected_error | - | 2.600 | 149.923 | 1.673 |
| 75 | 20 ms / H=75 | failed:unexpected_error | - | 2.960 | 173.333 | 1.613 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:early_abort_slow_convergence | - | - | 7.701 | 12.044 | 17.746 | 1.600 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.88s exceeded cutoff=3.87s |
| 10 | 10 | 0.10 | aborted | failed:unexpected_error | - | - | 15.934 | 21.965 | 47.414 | 1.600 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.600m exceeded limit=1.600m |
| 10 | 15 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 27.647 | 42.486 | 61.169 | 1.600 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 10 | 20 | 0.20 | success | nonfinite_convergence | - | - | 36.245 | 57.927 | 133.445 | 1.600 | 80 | none | - |
| 10 | 25 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 62.625 | 103.259 | 165.056 | 1.600 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.88s exceeded cutoff=3.87s |
| 10 | 30 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 70.893 | 113.295 | 133.118 | 1.565 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 10 | 35 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 84.996 | 137.758 | 167.777 | 1.509 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.88s exceeded cutoff=3.87s |
| 10 | 40 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 121.239 | 186.740 | 330.046 | 1.600 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 10 | 45 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 120.046 | 197.795 | 216.361 | 1.600 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.43s exceeded cutoff=3.42s |
| 10 | 50 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 93.158 | 175.854 | 219.101 | 1.600 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 10 | 55 | 0.55 | aborted | failed:unexpected_error | - | - | 25.045 | 76.659 | 180.511 | 1.637 | 59.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.637m exceeded limit=1.600m |
| 10 | 60 | 0.60 | aborted | failed:unexpected_error | - | - | 34.566 | 132.462 | 286.211 | 1.649 | 31.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.649m exceeded limit=1.600m |
| 10 | 65 | 0.65 | aborted | failed:unexpected_error | - | - | 38.432 | 191.473 | 233.074 | 1.637 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.637m exceeded limit=1.600m |
| 10 | 70 | 0.70 | aborted | failed:unexpected_error | - | - | 23.701 | 27.139 | 255.132 | 1.632 | 12.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.632m exceeded limit=1.600m |
| 10 | 75 | 0.75 | aborted | failed:unexpected_error | - | - | 24.992 | 28.692 | 288.679 | 1.606 | 10.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.606m exceeded limit=1.600m |
| 20 | 5 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 8.602 | 12.795 | 38.542 | 1.600 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.26s exceeded cutoff=3.24s |
| 20 | 10 | 0.20 | aborted | failed:unexpected_error | - | - | 21.613 | 33.807 | 46.199 | 1.600 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.600m |
| 20 | 15 | 0.30 | aborted | failed:unexpected_error | - | - | 31.804 | 59.943 | 84.539 | 1.686 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.686m exceeded limit=1.600m |
| 20 | 20 | 0.40 | aborted | failed:unexpected_error | - | - | 34.575 | 94.705 | 97.974 | 1.623 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.623m exceeded limit=1.600m |
| 20 | 25 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 7.543 | 11.423 | 80.454 | 0.017 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.42s |
| 20 | 30 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 8.807 | 12.763 | 72.508 | 0.017 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.88s exceeded cutoff=3.87s |
| 20 | 35 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 10.555 | 16.543 | 68.092 | 0.017 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.88s exceeded cutoff=3.87s |
| 20 | 40 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 12.566 | 19.061 | 81.794 | 0.017 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.26s exceeded cutoff=3.24s |
| 20 | 45 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 14.030 | 19.973 | 107.967 | 0.017 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.88s exceeded cutoff=3.87s |
| 20 | 50 | 1 | aborted | failed:unexpected_error | - | - | 29.903 | 131.322 | 133.047 | 1.751 | 70.9 | unexpected_error | early_abort_cart_limit: cart_pos=1.751m exceeded limit=1.600m |
| 20 | 55 | 1.10 | aborted | failed:unexpected_error | - | - | 17.448 | 21.309 | 153.282 | 1.637 | 2.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.637m exceeded limit=1.600m |
| 20 | 60 | 1.20 | success | feasible | 0.312 | 2.520 | 36.331 | 110.409 | 210.376 | 1.539 | 79.9 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.263 | 2.420 | 40.702 | 120.310 | 165.750 | 1.438 | 73.1 | none | - |
| 20 | 70 | 1.40 | aborted | failed:unexpected_error | - | 2.600 | 61.579 | 149.923 | 250.272 | 1.673 | 66.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.673m exceeded limit=1.600m |
| 20 | 75 | 1.50 | aborted | failed:unexpected_error | - | 2.960 | 64.872 | 173.333 | 389.214 | 1.613 | 61.9 | unexpected_error | early_abort_cart_limit: cart_pos=1.613m exceeded limit=1.600m |
| 30 | 5 | 0.15 | aborted | failed:unexpected_error | - | - | 8.508 | 14.339 | 16.656 | 1.600 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.600m |
| 30 | 10 | 0.30 | aborted | failed:unexpected_error | - | - | 29.435 | 67.215 | 95.537 | 1.976 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.976m exceeded limit=1.600m |
| 30 | 15 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 4.653 | 8.644 | 19.068 | 0.017 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.90s exceeded cutoff=3.87s |
| 30 | 20 | 0.60 | aborted | failed:unexpected_error | - | - | 13.404 | 52.717 | 74.566 | 1.804 | 51.1 | unexpected_error | early_abort_cart_limit: cart_pos=1.804m exceeded limit=1.600m |
| 30 | 25 | 0.75 | aborted | failed:unexpected_error | - | - | 41.272 | 94.096 | 102.364 | 1.763 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.763m exceeded limit=1.600m |
| 30 | 30 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 9.643 | 14.492 | 69.872 | 0.017 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.27s exceeded cutoff=3.24s |
| 30 | 35 | 1.05 | aborted | failed:early_abort_slow_convergence | - | - | 57.655 | 89.467 | 122.479 | 1.028 | 68.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.27s exceeded cutoff=3.24s |
| 30 | 40 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 12.247 | 18.074 | 69.111 | 0.017 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.27s exceeded cutoff=3.24s |
| 30 | 45 | 1.35 | aborted | failed:early_abort_slow_convergence | - | - | 14.647 | 22.070 | 91.183 | 0.017 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.90s exceeded cutoff=3.87s |
| 30 | 50 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 15.224 | 21.692 | 60.024 | 0.017 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.27s exceeded cutoff=3.24s |
| 30 | 55 | 1.65 | aborted | failed:unexpected_error | - | - | 32.031 | 105.259 | 135.408 | 1.703 | 56.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.703m exceeded limit=1.600m |
| 30 | 60 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 18.512 | 22.549 | 167.551 | 0.017 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.27s exceeded cutoff=3.24s |
| 30 | 65 | 1.95 | success | feasible | 0.675 | 3.240 | 70.836 | 139.556 | 346.152 | 1.598 | 70.3 | none | - |
| 30 | 70 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 21.721 | 27.431 | 190.690 | 0.017 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.90s exceeded cutoff=3.87s |
| 30 | 75 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 22.796 | 28.685 | 109.291 | 0.017 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.27s exceeded cutoff=3.24s |
| 40 | 5 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 21.414 | 32.927 | 40.718 | 1.587 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.24s |
| 40 | 10 | 0.40 | aborted | failed:unexpected_error | - | - | 45.105 | 74.769 | 84.398 | 1.690 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.690m exceeded limit=1.600m |
| 40 | 15 | 0.60 | aborted | failed:unexpected_error | - | - | 71.274 | 126.209 | 140.837 | 1.839 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-1.839m exceeded limit=1.600m |
| 40 | 20 | 0.80 | aborted | failed:unexpected_error | - | - | 103.900 | 154.616 | 176.504 | 1.616 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.616m exceeded limit=1.600m |
| 40 | 25 | 1 | aborted | failed:unexpected_error | - | - | 27.686 | 80.996 | 88.934 | 1.674 | 37.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.674m exceeded limit=1.600m |
| 40 | 30 | 1.20 | aborted | failed:unexpected_error | - | 2.040 | 51.511 | 124.373 | 150.165 | 1.750 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.750m exceeded limit=1.600m |
| 40 | 35 | 1.40 | aborted | failed:unexpected_error | - | - | 53.933 | 130.326 | 155.562 | 1.686 | 30.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.686m exceeded limit=1.600m |
| 40 | 40 | 1.60 | aborted | failed:unexpected_error | - | 2.560 | 62.142 | 157.671 | 200.721 | 1.671 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.671m exceeded limit=1.600m |
| 40 | 45 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 27.418 | 32.632 | 168.088 | 0.017 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.24s |
| 40 | 50 | 2 | aborted | failed:unexpected_error | - | - | 66.670 | 203.472 | 207.946 | 1.841 | 53.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.841m exceeded limit=1.600m |
| 40 | 55 | 2.20 | aborted | failed:unexpected_error | - | - | 52.253 | 155.470 | 216.634 | 1.650 | 22.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.650m exceeded limit=1.600m |
| 40 | 60 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 35.652 | 39.784 | 310.965 | 0.017 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.24s |
| 40 | 65 | 2.60 | aborted | failed:unexpected_error | - | - | 75.701 | 218.425 | 259.517 | 1.742 | 63.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.742m exceeded limit=1.600m |
| 40 | 70 | 2.80 | aborted | failed:unexpected_error | - | - | 62.840 | 260.651 | 281.467 | 1.671 | 63.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.671m exceeded limit=1.600m |
| 40 | 75 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 42.173 | 47.598 | 317.225 | 0.017 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.88s exceeded cutoff=3.87s |
| 50 | 5 | 0.25 | aborted | failed:unexpected_error | - | - | 47.248 | 89.474 | 110.439 | 1.600 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.600m exceeded limit=1.600m |
| 50 | 10 | 0.50 | aborted | failed:unexpected_error | - | - | 77.025 | 134.524 | 177.220 | 1.645 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.645m exceeded limit=1.600m |
| 50 | 15 | 0.75 | aborted | failed:unexpected_error | - | - | 63.085 | 120.437 | 126.738 | 1.670 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.670m exceeded limit=1.600m |
| 50 | 20 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 69.511 | 106.387 | 149.572 | 1.547 | 68.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 50 | 25 | 1.25 | aborted | failed:unexpected_error | - | 2.550 | 41.324 | 105.317 | 150.057 | 1.669 | 76.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.669m exceeded limit=1.600m |
| 50 | 30 | 1.50 | aborted | failed:unexpected_error | - | 2.600 | 54.360 | 118.639 | 152.346 | 1.684 | 56.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.684m exceeded limit=1.600m |
| 50 | 35 | 1.75 | success | feasible | 0.737 | 3.600 | 75.981 | 140.501 | 192.592 | 1.600 | 64.3 | none | - |
| 50 | 40 | 2 | success | feasible | 0.725 | 3.250 | 91.123 | 200.214 | 409.046 | 1.600 | 56.0 | none | - |
| 50 | 45 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 206.501 | 392.058 | 401.594 | 1.600 | 61.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 50 | 50 | 2.50 | aborted | failed:early_abort_slow_convergence | - | - | 161.544 | 178.516 | 193.720 | 0.651 | 25.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 50 | 55 | 2.75 | aborted | failed:early_abort_slow_convergence | - | - | 179.671 | 207.642 | 249.165 | 0.635 | 12.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 50 | 60 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 187.920 | 204.902 | 216.954 | 1.600 | 18.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 50 | 65 | 3.25 | aborted | failed:unexpected_error | - | - | 203.667 | 217.124 | 227.807 | 1.600 | 28.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.600m exceeded limit=1.600m |
| 50 | 70 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 217.700 | 241.232 | 252.228 | 1.600 | 38.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.45s exceeded cutoff=3.42s |
| 50 | 75 | 3.75 | aborted | failed:early_abort_slow_convergence | - | - | 239.489 | 257.886 | 305.519 | 1.600 | 33.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.24s |
| 60 | 5 | 0.30 | aborted | failed:unexpected_error | - | - | 16.331 | 23.176 | 29.091 | 1.600 | 18.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.600m |
| 60 | 10 | 0.60 | aborted | failed:unexpected_error | - | - | 47.630 | 80.262 | 97.843 | 1.733 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.733m exceeded limit=1.600m |
| 60 | 15 | 0.90 | aborted | failed:unexpected_error | - | - | 60.033 | 110.063 | 114.643 | 2.135 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-2.135m exceeded limit=1.600m |
| 60 | 20 | 1.20 | aborted | failed:unexpected_error | - | 2.100 | 37.454 | 89.731 | 122.544 | 1.639 | 66.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.639m exceeded limit=1.600m |
| 60 | 25 | 1.50 | aborted | failed:unexpected_error | - | 2.520 | 40.616 | 117.577 | 156.657 | 1.780 | 49.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.780m exceeded limit=1.600m |
| 60 | 30 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 103.226 | 151.312 | 158.691 | 1.600 | 59.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.24s |
| 60 | 35 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 159.629 | 315.124 | 331.021 | 1.150 | 54.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.24s |
| 60 | 40 | 2.40 | success | feasible | 0.494 | 3.060 | 98.560 | 304.704 | 369.407 | 1.600 | 56.1 | none | - |
| 60 | 45 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 252.270 | 409.208 | 476.173 | 1.600 | 55.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.24s |
| 60 | 50 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 263.715 | 443.132 | 464.689 | 1.600 | 53.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.24s |
| 60 | 55 | 3.30 | aborted | failed:early_abort_slow_convergence | - | - | 379.927 | 783.513 | 984.270 | 1.502 | 56.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.90s exceeded cutoff=3.87s |
| 60 | 60 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 434.233 | 1271.848 | 1515.418 | 1.600 | 32.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.90s exceeded cutoff=3.87s |
| 60 | 65 | 3.90 | aborted | failed:early_abort_slow_convergence | - | - | 222.058 | 253.677 | 275.026 | 1.600 | 19.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.90s exceeded cutoff=3.87s |
| 60 | 70 | 4.20 | aborted | failed:early_abort_slow_convergence | - | - | 229.542 | 254.351 | 275.343 | 1.600 | 20.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.90s exceeded cutoff=3.87s |
| 60 | 75 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 243.899 | 264.254 | 273.935 | 1.600 | 24.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.24s |
| 70 | 5 | 0.35 | aborted | failed:unexpected_error | - | - | 25.786 | 46.139 | 70.582 | 1.901 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.901m exceeded limit=1.600m |
| 70 | 10 | 0.70 | aborted | failed:unexpected_error | - | - | 40.106 | 97.272 | 126.886 | 1.607 | 76.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.607m exceeded limit=1.600m |
| 70 | 15 | 1.05 | aborted | failed:early_abort_slow_convergence | - | - | 70.189 | 98.214 | 120.397 | 1.053 | 75.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.24s |
| 70 | 20 | 1.40 | success | incomplete_hold | - | 2.240 | 37.137 | 121.734 | 168.719 | 1.242 | 72.4 | none | - |
| 70 | 25 | 1.75 | success | feasible | 0.250 | 2.870 | 88.309 | 208.066 | 283.058 | 0.976 | 61.6 | none | - |
| 70 | 30 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 208.432 | 399.611 | 441.331 | 1.338 | 44.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.24s |
| 70 | 35 | 2.45 | success | feasible | 0.738 | 3.080 | 133.948 | 439.010 | 475.993 | 1.600 | 46.2 | none | - |
| 70 | 40 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 320.297 | 545.050 | 569.406 | 1.600 | 52.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.24s |
| 70 | 45 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 503.025 | 1174.727 | 1225.704 | 1.600 | 46.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.24s |
| 70 | 50 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 682.883 | 1293.056 | 1808.712 | 1.594 | 32.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.24s |
| 70 | 55 | 3.85 | aborted | failed:early_abort_slow_convergence | - | - | 318.230 | 420.107 | 603.177 | 1.600 | 19.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.24s |
| 70 | 60 | 4.20 | aborted | failed:unexpected_error | - | - | 310.420 | 330.150 | 334.727 | 1.600 | 16.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.600m exceeded limit=1.600m |
| 70 | 65 | 4.55 | aborted | failed:early_abort_slow_convergence | - | - | 361.461 | 404.027 | 417.277 | 1.600 | 25.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.92s exceeded cutoff=3.87s |
| 70 | 70 | 4.90 | aborted | failed:unexpected_error | - | - | 434.344 | 827.327 | 845.238 | 1.600 | 34.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.600m |
| 70 | 75 | 5.25 | aborted | failed:unexpected_error | - | - | 916.449 | 2161.432 | 2593.425 | 1.600 | 30.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.600m |
| 80 | 5 | 0.40 | aborted | failed:unexpected_error | - | - | 28.775 | 48.773 | 57.792 | 1.912 | 56.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.912m exceeded limit=1.600m |
| 80 | 10 | 0.80 | aborted | failed:unexpected_error | - | - | 49.467 | 86.873 | 88.413 | 1.779 | 67.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.779m exceeded limit=1.600m |
| 80 | 15 | 1.20 | aborted | failed:unexpected_error | - | 3.120 | 39.060 | 105.332 | 147.379 | 1.623 | 49.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.623m exceeded limit=1.600m |
| 80 | 20 | 1.60 | success | incomplete_hold | - | 2.640 | 43.503 | 147.193 | 194.769 | 1.214 | 42.6 | none | - |
| 80 | 25 | 2 | aborted | failed:unexpected_error | - | - | 100.218 | 218.416 | 221.984 | 1.766 | 28.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.766m exceeded limit=1.600m |
| 80 | 30 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 208.972 | 394.428 | 409.737 | 1.362 | 49.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.24s |
| 80 | 35 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 301.689 | 470.325 | 511.740 | 1.221 | 36.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.24s |
| 80 | 40 | 3.20 | aborted | failed:early_abort_slow_convergence | - | - | 405.322 | 834.941 | 974.903 | 1.600 | 26.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.24s |
| 80 | 45 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 378.721 | 1083.313 | 1288.370 | 1.600 | 27.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.92s exceeded cutoff=3.87s |
| 80 | 50 | 4 | aborted | failed:unexpected_error | - | - | 287.933 | 337.759 | 352.889 | 1.600 | 17.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.600m exceeded limit=1.600m |
| 80 | 55 | 4.40 | aborted | failed:unexpected_error | - | - | 167.911 | 476.784 | 981.592 | 1.623 | 23.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.623m exceeded limit=1.600m |
| 80 | 60 | 4.80 | aborted | failed:unexpected_error | - | - | 156.909 | 383.605 | 580.716 | 1.668 | 29.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.668m exceeded limit=1.600m |
| 80 | 65 | 5.20 | aborted | failed:early_abort_slow_convergence | - | - | 483.739 | 981.256 | 1451.823 | 1.600 | 30.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.92s exceeded cutoff=3.87s |
| 80 | 70 | 5.60 | aborted | failed:unexpected_error | - | - | 160.693 | 293.101 | 332.088 | 1.670 | 28.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.670m exceeded limit=1.600m |
| 80 | 75 | 6 | aborted | failed:unexpected_error | - | - | 542.328 | 1417.996 | 1627.587 | 1.610 | 24.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.610m exceeded limit=1.600m |
| 90 | 5 | 0.45 | aborted | failed:unexpected_error | - | - | 23.790 | 54.504 | 56.304 | 2.375 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=2.375m exceeded limit=1.600m |
| 90 | 10 | 0.90 | aborted | failed:unexpected_error | - | - | 78.710 | 146.921 | 169.260 | 2.276 | 65.5 | unexpected_error | early_abort_cart_limit: cart_pos=2.276m exceeded limit=1.600m |
| 90 | 15 | 1.35 | success | incomplete_hold | - | 2.610 | 38.186 | 128.233 | 172.381 | 1.590 | 44.2 | none | - |
| 90 | 20 | 1.80 | aborted | failed:unexpected_error | - | - | 116.779 | 195.905 | 214.080 | 1.817 | 29.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.817m exceeded limit=1.600m |
| 90 | 25 | 2.25 | success | feasible | 0.306 | 3.060 | 90.169 | 213.144 | 400.493 | 1.600 | 45.8 | none | - |
| 90 | 30 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 346.101 | 578.029 | 658.922 | 1.335 | 32.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.33s exceeded cutoff=3.24s |
| 90 | 35 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 553.373 | 1038.908 | 1180.004 | 0.920 | 27.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.33s exceeded cutoff=3.24s |
| 90 | 40 | 3.60 | aborted | failed:unexpected_error | - | - | 374.564 | 1039.122 | 1124.663 | 2.112 | 24.1 | unexpected_error | early_abort_cart_limit: cart_pos=-2.112m exceeded limit=1.600m |
| 90 | 45 | 4.05 | aborted | failed:early_abort_slow_convergence | - | - | 684.449 | 1291.012 | 1521.389 | 1.600 | 27.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.33s exceeded cutoff=3.24s |
| 90 | 50 | 4.50 | aborted | failed:unexpected_error | - | - | 496.955 | 824.759 | 1671.524 | 1.946 | 58.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.946m exceeded limit=1.600m |
| 90 | 55 | 4.95 | aborted | failed:unexpected_error | - | - | 296.734 | 658.818 | 691.173 | 1.819 | 30.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.819m exceeded limit=1.600m |
| 90 | 60 | 5.40 | aborted | failed:unexpected_error | - | - | 624.745 | 1387.415 | 1471.338 | 1.600 | 22.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.600m |
| 90 | 65 | 5.85 | aborted | failed:unexpected_error | - | - | 769.387 | 1804.415 | 1817.374 | 1.632 | 12.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.632m exceeded limit=1.600m |
| 90 | 70 | 6.30 | aborted | failed:unexpected_error | - | - | 564.702 | 1188.922 | 1725.355 | 1.739 | 29.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.739m exceeded limit=1.600m |
| 90 | 75 | 6.75 | aborted | failed:early_abort_slow_convergence | - | - | 860.476 | 1890.236 | 2526.158 | 1.379 | 41.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.33s exceeded cutoff=3.24s |
| 100 | 5 | 0.50 | aborted | failed:unexpected_error | - | - | 43.055 | 66.698 | 75.626 | 1.682 | 71.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.682m exceeded limit=1.600m |
| 100 | 10 | 1 | aborted | failed:unexpected_error | - | - | 91.647 | 149.923 | 157.516 | 1.913 | 66.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.913m exceeded limit=1.600m |
| 100 | 15 | 1.50 | aborted | failed:unexpected_error | - | - | 104.490 | 183.788 | 191.217 | 1.774 | 27.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.774m exceeded limit=1.600m |
| 100 | 20 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 37.674 | 156.812 | 186.665 | 1.200 | 15.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.24s |
| 100 | 25 | 2.50 | aborted | failed:early_abort_slow_convergence | - | - | 302.604 | 459.201 | 600.811 | 1.452 | 34.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.24s |
| 100 | 30 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 626.559 | 974.173 | 998.157 | 1.525 | 58.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.90s exceeded cutoff=3.87s |
| 100 | 35 | 3.50 | aborted | failed:unexpected_error | - | - | 316.163 | 376.573 | 379.008 | 1.655 | 22.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.655m exceeded limit=1.600m |
| 100 | 40 | 4 | aborted | failed:unexpected_error | - | - | 465.642 | 874.133 | 1007.623 | 1.600 | 13.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.600m exceeded limit=1.600m |
| 100 | 45 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 436.692 | 951.538 | 1139.320 | 1.584 | 26.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.24s |
| 100 | 50 | 5 | aborted | failed:unexpected_error | - | - | 313.408 | 724.443 | 886.666 | 1.936 | 28.9 | unexpected_error | early_abort_cart_limit: cart_pos=1.936m exceeded limit=1.600m |
| 100 | 55 | 5.50 | aborted | failed:unexpected_error | - | - | 391.304 | 575.046 | 607.953 | 1.721 | 18.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.721m exceeded limit=1.600m |
| 100 | 60 | 6 | aborted | failed:unexpected_error | - | - | 416.730 | 1043.357 | 1381.467 | 1.788 | 25.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.788m exceeded limit=1.600m |
| 100 | 65 | 6.50 | aborted | failed:unexpected_error | - | - | 761.024 | 1264.694 | 1533.254 | 1.606 | 18.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.606m exceeded limit=1.600m |
| 100 | 70 | 7 | aborted | failed:unexpected_error | - | - | 364.139 | 824.865 | 1265.802 | 1.689 | 28.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.689m exceeded limit=1.600m |
| 100 | 75 | 7.50 | aborted | failed:unexpected_error | - | - | 769.710 | 1831.173 | 2266.174 | 1.942 | 67.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.942m exceeded limit=1.600m |
