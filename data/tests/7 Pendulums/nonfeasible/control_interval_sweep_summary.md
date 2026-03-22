# Control-Interval Sweep Summary for 7 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 18 / 5 / 5
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 40 ms / H=35
- Feasibility context: feasible
- Control interval: 40 ms, Horizon: 35 (1.40 s)
- Score: 0
- Convergence time: 2.400 s
- Avg / P95 / Max solve: 219.293 / 499.828 / 698.175 ms
- Cart max displacement: 1.178 m
- Max force: 80.0 N

## Why This Won

- Ranked from 5 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 40 ms / H=35 with max solve time 698.175 ms.
- Smallest cart displacement among converged rows: 40 ms / H=35 with cart max 1.178 m.
- Feasible coverage is 0.033 of the explored grid; relaxed-feasible coverage is 0.033.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 40 ms / H=35 | feasible | 0 | 2.400 | 219.293 | 499.828 | 698.175 | 1.178 | 80.0 |
| 2 | 20 ms / H=75 | feasible | 0.400 | 2.740 | 314.531 | 1079.836 | 1356.944 | 1.731 | 80.0 |
| 3 | 20 ms / H=65 | feasible | 0.425 | 2.880 | 229.119 | 542.240 | 1326.980 | 1.983 | 80.0 |
| 4 | 20 ms / H=70 | feasible | 0.675 | 3.120 | 267.414 | 831.078 | 1129.305 | 1.993 | 80.0 |
| 5 | 40 ms / H=55 | feasible | 1 | 4.160 | 369.755 | 2172.114 | 2968.927 | 1.983 | 63.2 |

## Failure / Exclusion Breakdown

- `failed_run`: 132
- `nonfinite_convergence`: 13
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 5

## Best By Specialty

- Fastest convergence: 40 ms / H=35 (2.400 s)
- Lowest P95 solve time: 40 ms / H=35 (499.828 ms)
- Smallest cart displacement: 40 ms / H=35 (1.178 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=45 | nonfinite_convergence | - | - | 46.822 | 0.025 |
| 20 | 20 ms / H=75 | feasible | 0.400 | 2.740 | 1079.836 | 1.731 |
| 40 | 40 ms / H=35 | feasible | 0 | 2.400 | 499.828 | 1.178 |
| 50 | 50 ms / H=25 | nonfinite_convergence | - | - | 52.635 | 0.025 |
| 60 | 60 ms / H=75 | nonfinite_convergence | - | - | 106.171 | 0.025 |
| 80 | 80 ms / H=20 | nonfinite_convergence | - | - | 63.562 | 0.025 |
| 90 | 90 ms / H=20 | nonfinite_convergence | - | - | 75.538 | 0.025 |
| 100 | 100 ms / H=30 | nonfinite_convergence | - | - | 98.989 | 0.025 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 15 | 20 ms / H=15 | nonfinite_convergence | - | - | 20.394 | 0.025 |
| 20 | 80 ms / H=20 | nonfinite_convergence | - | - | 63.562 | 0.025 |
| 25 | 50 ms / H=25 | nonfinite_convergence | - | - | 52.635 | 0.025 |
| 30 | 100 ms / H=30 | nonfinite_convergence | - | - | 98.989 | 0.025 |
| 35 | 40 ms / H=35 | feasible | 0 | 2.400 | 499.828 | 1.178 |
| 40 | 50 ms / H=40 | nonfinite_convergence | - | - | 83.596 | 0.025 |
| 45 | 10 ms / H=45 | nonfinite_convergence | - | - | 46.822 | 0.025 |
| 50 | 100 ms / H=50 | nonfinite_convergence | - | - | 183.292 | 0.025 |
| 55 | 40 ms / H=55 | feasible | 1 | 4.160 | 2172.114 | 1.983 |
| 65 | 20 ms / H=65 | feasible | 0.425 | 2.880 | 542.240 | 1.983 |
| 70 | 20 ms / H=70 | feasible | 0.675 | 3.120 | 831.078 | 1.993 |
| 75 | 20 ms / H=75 | feasible | 0.400 | 2.740 | 1079.836 | 1.731 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:unexpected_error | - | - | 28.450 | 47.728 | 72.277 | 2.007 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=2.007m exceeded limit=2.000m |
| 10 | 10 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 79.616 | 131.671 | 348.504 | 2.000 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.41s exceeded cutoff=3.40s |
| 10 | 15 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 113.368 | 182.007 | 255.402 | 2.000 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.13s exceeded cutoff=4.12s |
| 10 | 20 | 0.20 | aborted | failed:unexpected_error | - | - | 173.508 | 255.542 | 315.692 | 2.000 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=2.000m exceeded limit=2.000m |
| 10 | 25 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 230.362 | 353.315 | 479.542 | 2.000 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.13s exceeded cutoff=4.12s |
| 10 | 30 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 272.706 | 418.867 | 582.696 | 2.000 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.13s exceeded cutoff=4.12s |
| 10 | 35 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 23.815 | 32.713 | 77.156 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.13s exceeded cutoff=4.12s |
| 10 | 40 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 25.132 | 31.459 | 103.699 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.17s exceeded cutoff=5.16s |
| 10 | 45 | 0.45 | success | nonfinite_convergence | - | - | 25.277 | 46.822 | 79.614 | 0.025 | 0 | none | - |
| 10 | 50 | 0.50 | aborted | failed:unexpected_error | - | - | 562.135 | 816.577 | 1004.027 | 2.000 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-2.000m exceeded limit=2.000m |
| 10 | 55 | 0.55 | aborted | failed:unexpected_error | - | - | 329.433 | 716.532 | 767.246 | 2.125 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-2.125m exceeded limit=2.000m |
| 10 | 60 | 0.60 | aborted | failed:unexpected_error | - | - | 565.456 | 901.458 | 1191.853 | 2.053 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-2.053m exceeded limit=2.000m |
| 10 | 65 | 0.65 | aborted | failed:unexpected_error | - | - | 622.092 | 1091.509 | 1411.541 | 2.124 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-2.124m exceeded limit=2.000m |
| 10 | 70 | 0.70 | aborted | failed:unexpected_error | - | - | 830.129 | 1221.210 | 2790.387 | 2.000 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-2.000m exceeded limit=2.000m |
| 10 | 75 | 0.75 | aborted | failed:unexpected_error | - | - | 652.352 | 1080.494 | 1242.457 | 2.059 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-2.059m exceeded limit=2.000m |
| 20 | 5 | 0.10 | aborted | failed:unexpected_error | - | - | 22.448 | 36.155 | 51.976 | 2.000 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-2.000m exceeded limit=2.000m |
| 20 | 10 | 0.20 | aborted | failed:unexpected_error | - | - | 68.280 | 115.288 | 171.487 | 2.001 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=2.001m exceeded limit=2.000m |
| 20 | 15 | 0.30 | success | nonfinite_convergence | - | - | 10.977 | 20.394 | 34.437 | 0.025 | 0 | none | - |
| 20 | 20 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 13.632 | 19.949 | 45.925 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.14s exceeded cutoff=4.12s |
| 20 | 25 | 0.50 | aborted | failed:unexpected_error | - | - | 22.284 | 43.648 | 68.709 | 2.038 | 4.6 | unexpected_error | early_abort_cart_limit: cart_pos=-2.038m exceeded limit=2.000m |
| 20 | 30 | 0.60 | aborted | failed:unexpected_error | - | - | 325.433 | 603.648 | 928.278 | 2.013 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-2.013m exceeded limit=2.000m |
| 20 | 35 | 0.70 | aborted | failed:unexpected_error | - | - | 416.835 | 609.855 | 734.848 | 2.077 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=2.077m exceeded limit=2.000m |
| 20 | 40 | 0.80 | aborted | failed:unexpected_error | - | - | 250.677 | 414.058 | 500.424 | 2.069 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=2.069m exceeded limit=2.000m |
| 20 | 45 | 0.90 | aborted | failed:unexpected_error | - | - | 552.483 | 931.236 | 1281.045 | 2.033 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=2.033m exceeded limit=2.000m |
| 20 | 50 | 1 | aborted | failed:unexpected_error | - | - | 581.107 | 847.279 | 2237.804 | 2.037 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-2.037m exceeded limit=2.000m |
| 20 | 55 | 1.10 | aborted | failed:unexpected_error | - | - | 343.735 | 561.647 | 648.482 | 2.016 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-2.016m exceeded limit=2.000m |
| 20 | 60 | 1.20 | aborted | failed:unexpected_error | - | - | 535.857 | 997.386 | 1378.161 | 2.190 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-2.190m exceeded limit=2.000m |
| 20 | 65 | 1.30 | success | feasible | 0.425 | 2.880 | 229.119 | 542.240 | 1326.980 | 1.983 | 80.0 | none | - |
| 20 | 70 | 1.40 | success | feasible | 0.675 | 3.120 | 267.414 | 831.078 | 1129.305 | 1.993 | 80.0 | none | - |
| 20 | 75 | 1.50 | success | feasible | 0.400 | 2.740 | 314.531 | 1079.836 | 1356.944 | 1.731 | 80.0 | none | - |
| 30 | 5 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 35.977 | 60.590 | 73.980 | 2.000 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 30 | 10 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 8.546 | 14.288 | 23.753 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 30 | 15 | 0.45 | aborted | failed:unexpected_error | - | - | 102.081 | 197.616 | 212.114 | 2.165 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-2.165m exceeded limit=2.000m |
| 30 | 20 | 0.60 | aborted | failed:unexpected_error | - | - | 79.551 | 215.820 | 219.607 | 2.242 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=2.242m exceeded limit=2.000m |
| 30 | 25 | 0.75 | aborted | failed:unexpected_error | - | - | 130.635 | 334.281 | 360.071 | 2.344 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-2.344m exceeded limit=2.000m |
| 30 | 30 | 0.90 | aborted | failed:unexpected_error | - | - | 216.885 | 500.537 | 526.463 | 2.103 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-2.103m exceeded limit=2.000m |
| 30 | 35 | 1.05 | aborted | failed:unexpected_error | - | - | 153.952 | 361.449 | 493.032 | 2.240 | 61.7 | unexpected_error | early_abort_cart_limit: cart_pos=-2.240m exceeded limit=2.000m |
| 30 | 40 | 1.20 | aborted | failed:unexpected_error | - | - | 265.723 | 855.159 | 911.018 | 2.164 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-2.164m exceeded limit=2.000m |
| 30 | 45 | 1.35 | aborted | failed:unexpected_error | - | - | 100.168 | 380.807 | 393.773 | 2.017 | 79.9 | unexpected_error | early_abort_cart_limit: cart_pos=2.017m exceeded limit=2.000m |
| 30 | 50 | 1.50 | aborted | failed:unexpected_error | - | - | 76.403 | 230.272 | 311.527 | 2.123 | 79.7 | unexpected_error | early_abort_cart_limit: cart_pos=2.123m exceeded limit=2.000m |
| 30 | 55 | 1.65 | aborted | failed:unexpected_error | - | - | 349.681 | 851.283 | 2752.173 | 2.127 | 72.7 | unexpected_error | early_abort_cart_limit: cart_pos=2.127m exceeded limit=2.000m |
| 30 | 60 | 1.80 | aborted | failed:unexpected_error | - | - | 441.377 | 1460.136 | 2723.324 | 2.203 | 48.5 | unexpected_error | early_abort_cart_limit: cart_pos=-2.203m exceeded limit=2.000m |
| 30 | 65 | 1.95 | aborted | failed:early_abort_slow_convergence | - | - | 275.969 | 410.521 | 684.204 | 2 | 28.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 30 | 70 | 2.10 | aborted | failed:early_abort_max_solve_time | - | - | 866.735 | 2021.988 | 5002.345 | 2.000 | 49.2 | early_abort_max_solve_time | early_abort_max_solve_time: solve_time=5.00s exceeded cutoff=5.00s |
| 30 | 75 | 2.25 | aborted | failed:unexpected_error | - | - | 113.503 | 333.136 | 672.020 | 2.049 | 65.5 | unexpected_error | early_abort_cart_limit: cart_pos=-2.049m exceeded limit=2.000m |
| 40 | 5 | 0.20 | aborted | failed:unexpected_error | - | - | 52.955 | 94.009 | 132.497 | 2.419 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=2.419m exceeded limit=2.000m |
| 40 | 10 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 22.286 | 53.280 | 152.925 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.40s |
| 40 | 15 | 0.60 | aborted | failed:unexpected_error | - | - | 170.305 | 302.241 | 361.684 | 2.314 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-2.314m exceeded limit=2.000m |
| 40 | 20 | 0.80 | aborted | failed:unexpected_error | - | - | 86.430 | 434.925 | 530.168 | 2.039 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=2.039m exceeded limit=2.000m |
| 40 | 25 | 1 | aborted | failed:unexpected_error | - | - | 400.459 | 689.353 | 727.202 | 2.198 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-2.198m exceeded limit=2.000m |
| 40 | 30 | 1.20 | aborted | failed:unexpected_error | - | - | 304.422 | 659.708 | 863.982 | 2.026 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=2.026m exceeded limit=2.000m |
| 40 | 35 | 1.40 | success | feasible | 0 | 2.400 | 219.293 | 499.828 | 698.175 | 1.178 | 80.0 | none | - |
| 40 | 40 | 1.60 | aborted | failed:unexpected_error | - | - | 341.458 | 696.112 | 1160.481 | 2.378 | 74.4 | unexpected_error | early_abort_cart_limit: cart_pos=-2.378m exceeded limit=2.000m |
| 40 | 45 | 1.80 | aborted | failed:unexpected_error | - | - | 94.037 | 415.014 | 511.478 | 2.072 | 11.6 | unexpected_error | early_abort_cart_limit: cart_pos=-2.072m exceeded limit=2.000m |
| 40 | 50 | 2 | aborted | failed:unexpected_error | - | - | 574.064 | 669.362 | 770.531 | 2.000 | 47.6 | unexpected_error | early_abort_cart_limit: cart_pos=-2.000m exceeded limit=2.000m |
| 40 | 55 | 2.20 | success | feasible | 1 | 4.160 | 369.755 | 2172.114 | 2968.927 | 1.983 | 63.2 | none | - |
| 40 | 60 | 2.40 | aborted | failed:early_abort_max_solve_time | - | - | 1588.547 | 4431.249 | 5116.333 | 1.975 | 51.9 | early_abort_max_solve_time | early_abort_max_solve_time: solve_time=5.12s exceeded cutoff=5.00s |
| 40 | 65 | 2.60 | aborted | failed:early_abort_max_solve_time | - | - | 1691.437 | 3543.664 | 5721.944 | 1.930 | 77.5 | early_abort_max_solve_time | early_abort_max_solve_time: solve_time=5.72s exceeded cutoff=5.00s |
| 40 | 70 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 748.163 | 823.326 | 922.428 | 1.493 | 73.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
| 40 | 75 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 914.782 | 1155.707 | 1924.031 | 0.538 | 15.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.40s |
| 50 | 5 | 0.25 | aborted | failed:unexpected_error | - | - | 64.079 | 123.325 | 170.654 | 2.267 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=2.267m exceeded limit=2.000m |
| 50 | 10 | 0.50 | aborted | failed:unexpected_error | - | - | 75.331 | 229.655 | 284.720 | 2.058 | 41.4 | unexpected_error | early_abort_cart_limit: cart_pos=2.058m exceeded limit=2.000m |
| 50 | 15 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 24.352 | 38.381 | 89.439 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.40s |
| 50 | 20 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 35.072 | 57.190 | 129.830 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.40s |
| 50 | 25 | 1.25 | success | nonfinite_convergence | - | - | 34.327 | 52.635 | 132.753 | 0.025 | 0 | none | - |
| 50 | 30 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 43.620 | 55.099 | 187.995 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.75s exceeded cutoff=3.74s |
| 50 | 35 | 1.75 | aborted | failed:early_abort_max_solve_time | - | - | 1228.454 | 2750.909 | 5876.387 | 1.562 | 19.5 | early_abort_max_solve_time | early_abort_max_solve_time: solve_time=5.88s exceeded cutoff=5.00s |
| 50 | 40 | 2 | success | nonfinite_convergence | - | - | 55.795 | 83.596 | 171.019 | 0.025 | 0 | none | - |
| 50 | 45 | 2.25 | success | nonfinite_convergence | - | - | 72.144 | 91.752 | 551.097 | 0.025 | 0 | none | - |
| 50 | 50 | 2.50 | aborted | failed:early_abort_slow_convergence | - | - | 62.282 | 68.823 | 274.432 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
| 50 | 55 | 2.75 | success | nonfinite_convergence | - | - | 72.911 | 96.724 | 194.694 | 0.025 | 0 | none | - |
| 50 | 60 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 77.561 | 92.530 | 249.393 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
| 50 | 65 | 3.25 | aborted | failed:early_abort_slow_convergence | - | - | 157.695 | 423.506 | 725.112 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.40s |
| 50 | 70 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 85.410 | 95.244 | 138.394 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
| 50 | 75 | 3.75 | success | nonfinite_convergence | - | - | 120.937 | 152.531 | 497.573 | 0.025 | 0 | none | - |
| 60 | 5 | 0.30 | aborted | failed:unexpected_error | - | - | 60.753 | 119.488 | 127.077 | 2.479 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-2.479m exceeded limit=2.000m |
| 60 | 10 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 16.201 | 29.150 | 66.519 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.14s exceeded cutoff=4.12s |
| 60 | 15 | 0.90 | aborted | failed:unexpected_error | - | - | 76.918 | 284.385 | 307.883 | 2.030 | 61.5 | unexpected_error | early_abort_cart_limit: cart_pos=2.030m exceeded limit=2.000m |
| 60 | 20 | 1.20 | aborted | failed:unexpected_error | - | - | 301.596 | 776.179 | 1107.067 | 2.094 | 47.5 | unexpected_error | early_abort_cart_limit: cart_pos=2.094m exceeded limit=2.000m |
| 60 | 25 | 1.50 | aborted | failed:unexpected_error | - | - | 153.771 | 598.597 | 1069.337 | 2.022 | 76.7 | unexpected_error | early_abort_cart_limit: cart_pos=2.022m exceeded limit=2.000m |
| 60 | 30 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 43.027 | 55.824 | 196.278 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.14s exceeded cutoff=4.12s |
| 60 | 35 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 48.336 | 52.213 | 327.144 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.78s exceeded cutoff=3.74s |
| 60 | 40 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 80.121 | 95.672 | 754.619 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 60 | 45 | 2.70 | aborted | failed:unexpected_error | - | - | 147.674 | 431.472 | 516.405 | 2.292 | 56.0 | unexpected_error | early_abort_cart_limit: cart_pos=-2.292m exceeded limit=2.000m |
| 60 | 50 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 864.507 | 1309.666 | 4716.867 | 1.827 | 57.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 60 | 55 | 3.30 | aborted | failed:early_abort_slow_convergence | - | - | 79.482 | 89.789 | 653.311 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.14s exceeded cutoff=4.12s |
| 60 | 60 | 3.60 | aborted | failed:unexpected_error | - | - | 151.916 | 516.124 | 942.059 | 2.005 | 3.7 | unexpected_error | early_abort_cart_limit: cart_pos=2.005m exceeded limit=2.000m |
| 60 | 65 | 3.90 | aborted | failed:unexpected_error | - | - | 164.389 | 579.435 | 683.658 | 2.255 | 19.1 | unexpected_error | early_abort_cart_limit: cart_pos=2.255m exceeded limit=2.000m |
| 60 | 70 | 4.20 | success | nonfinite_convergence | - | - | 100.605 | 125.807 | 518.132 | 0.025 | 0 | none | - |
| 60 | 75 | 4.50 | success | nonfinite_convergence | - | - | 68.505 | 106.171 | 201.344 | 0.025 | 0 | none | - |
| 70 | 5 | 0.35 | aborted | failed:unexpected_error | - | - | 147.809 | 210.743 | 212.764 | 2.000 | 17.8 | unexpected_error | early_abort_cart_limit: cart_pos=-2.000m exceeded limit=2.000m |
| 70 | 10 | 0.70 | aborted | failed:unexpected_error | - | - | 59.123 | 249.490 | 318.997 | 2.081 | 47.6 | unexpected_error | early_abort_cart_limit: cart_pos=-2.081m exceeded limit=2.000m |
| 70 | 15 | 1.05 | aborted | failed:unexpected_error | - | - | 162.177 | 544.546 | 559.497 | 2.170 | 62.0 | unexpected_error | early_abort_cart_limit: cart_pos=2.170m exceeded limit=2.000m |
| 70 | 20 | 1.40 | aborted | failed:unexpected_error | - | - | 172.826 | 617.813 | 652.069 | 2.317 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-2.317m exceeded limit=2.000m |
| 70 | 25 | 1.75 | aborted | failed:unexpected_error | - | - | 395.841 | 796.385 | 895.035 | 2.114 | 19.4 | unexpected_error | early_abort_cart_limit: cart_pos=2.114m exceeded limit=2.000m |
| 70 | 30 | 2.10 | aborted | failed:unexpected_error | - | - | 817.405 | 2868.499 | 3160.049 | 2.402 | 40.5 | unexpected_error | early_abort_cart_limit: cart_pos=-2.402m exceeded limit=2.000m |
| 70 | 35 | 2.45 | aborted | failed:unexpected_error | - | - | 1021.323 | 1643.694 | 2232.976 | 2.062 | 44.2 | unexpected_error | early_abort_cart_limit: cart_pos=-2.062m exceeded limit=2.000m |
| 70 | 40 | 2.80 | aborted | failed:unexpected_error | - | - | 893.002 | 1573.530 | 1590.490 | 2.195 | 48.9 | unexpected_error | early_abort_cart_limit: cart_pos=-2.195m exceeded limit=2.000m |
| 70 | 45 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 921.316 | 1481.815 | 1880.528 | 1.689 | 35.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.13s exceeded cutoff=4.12s |
| 70 | 50 | 3.50 | aborted | failed:unexpected_error | - | - | 1238.514 | 1747.528 | 1854.652 | 2.000 | 32.0 | unexpected_error | early_abort_cart_limit: cart_pos=2.000m exceeded limit=2.000m |
| 70 | 55 | 3.85 | aborted | failed:unexpected_error | - | - | 1125.205 | 1811.087 | 2156.774 | 2.057 | 40.5 | unexpected_error | early_abort_cart_limit: cart_pos=2.057m exceeded limit=2.000m |
| 70 | 60 | 4.20 | aborted | failed:early_abort_max_solve_time | - | - | 2510.430 | 4328.437 | 6323.800 | 0.911 | 25.3 | early_abort_max_solve_time | early_abort_max_solve_time: solve_time=6.32s exceeded cutoff=5.00s |
| 70 | 65 | 4.55 | aborted | failed:unexpected_error | - | - | 1129.734 | 2141.296 | 2260.526 | 2.331 | 20.0 | unexpected_error | early_abort_cart_limit: cart_pos=2.331m exceeded limit=2.000m |
| 70 | 70 | 4.90 | aborted | failed:unexpected_error | - | - | 2167.152 | 3457.375 | 3934.247 | 2.024 | 29.9 | unexpected_error | early_abort_cart_limit: cart_pos=-2.024m exceeded limit=2.000m |
| 70 | 75 | 5.25 | aborted | failed:early_abort_max_solve_time | - | - | 2253.082 | 4259.778 | 5597.740 | 1.563 | 45.3 | early_abort_max_solve_time | early_abort_max_solve_time: solve_time=5.60s exceeded cutoff=5.00s |
| 80 | 5 | 0.40 | aborted | failed:unexpected_error | - | - | 82.371 | 159.469 | 209.446 | 2.404 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=2.404m exceeded limit=2.000m |
| 80 | 10 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 21.528 | 30.240 | 76.677 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
| 80 | 15 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 32.078 | 43.893 | 88.993 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.40s |
| 80 | 20 | 1.60 | success | nonfinite_convergence | - | - | 39.940 | 63.562 | 145.255 | 0.025 | 0 | none | - |
| 80 | 25 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 48.796 | 58.070 | 170.837 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
| 80 | 30 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 56.998 | 72.923 | 178.087 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
| 80 | 35 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 71.081 | 78.094 | 351.064 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.16s exceeded cutoff=4.12s |
| 80 | 40 | 3.20 | aborted | failed:early_abort_slow_convergence | - | - | 88.279 | 102.987 | 302.291 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.76s exceeded cutoff=3.74s |
| 80 | 45 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 96.729 | 109.444 | 529.389 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.76s exceeded cutoff=3.74s |
| 80 | 50 | 4 | aborted | failed:early_abort_slow_convergence | - | - | 96.272 | 106.691 | 304.218 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
| 80 | 55 | 4.40 | aborted | failed:early_abort_slow_convergence | - | - | 179.348 | 283.256 | 1109.898 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.40s |
| 80 | 60 | 4.80 | aborted | failed:early_abort_slow_convergence | - | - | 132.763 | 158.768 | 433.982 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.76s exceeded cutoff=3.74s |
| 80 | 65 | 5.20 | aborted | failed:early_abort_slow_convergence | - | - | 295.891 | 567.713 | 941.547 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.40s |
| 80 | 70 | 5.60 | aborted | failed:early_abort_slow_convergence | - | - | 184.672 | 265.313 | 885.381 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.40s |
| 80 | 75 | 6 | aborted | failed:early_abort_slow_convergence | - | - | 141.819 | 154.753 | 536.558 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
| 90 | 5 | 0.45 | aborted | failed:unexpected_error | - | - | 116.648 | 213.148 | 242.291 | 2.398 | 70.5 | unexpected_error | early_abort_cart_limit: cart_pos=2.398m exceeded limit=2.000m |
| 90 | 10 | 0.90 | aborted | failed:unexpected_error | - | - | 114.921 | 376.567 | 509.941 | 2.348 | 28.4 | unexpected_error | early_abort_cart_limit: cart_pos=2.348m exceeded limit=2.000m |
| 90 | 15 | 1.35 | aborted | failed:early_abort_slow_convergence | - | - | 38.413 | 43.470 | 140.821 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.14s exceeded cutoff=4.12s |
| 90 | 20 | 1.80 | success | nonfinite_convergence | - | - | 54.906 | 75.538 | 215.550 | 0.025 | 0 | none | - |
| 90 | 25 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 56.793 | 86.810 | 241.361 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 90 | 30 | 2.70 | aborted | failed:unexpected_error | - | - | 324.644 | 988.215 | 1172.265 | 2.210 | 37.3 | unexpected_error | early_abort_cart_limit: cart_pos=2.210m exceeded limit=2.000m |
| 90 | 35 | 3.15 | aborted | failed:unexpected_error | - | - | 706.152 | 1750.708 | 1917.858 | 2.215 | 15.6 | unexpected_error | early_abort_cart_limit: cart_pos=-2.215m exceeded limit=2.000m |
| 90 | 40 | 3.60 | aborted | failed:unexpected_error | - | - | 475.845 | 874.342 | 938.576 | 2.469 | 25.7 | unexpected_error | early_abort_cart_limit: cart_pos=-2.469m exceeded limit=2.000m |
| 90 | 45 | 4.05 | aborted | failed:unexpected_error | - | - | 1007.936 | 2015.037 | 2674.905 | 2.554 | 52.9 | unexpected_error | early_abort_cart_limit: cart_pos=-2.554m exceeded limit=2.000m |
| 90 | 50 | 4.50 | aborted | failed:unexpected_error | - | - | 1535.198 | 3170.126 | 4529.181 | 2.081 | 76.2 | unexpected_error | early_abort_cart_limit: cart_pos=2.081m exceeded limit=2.000m |
| 90 | 55 | 4.95 | aborted | failed:early_abort_max_solve_time | - | - | 2613.669 | 4083.236 | 6136.452 | 1.631 | 17.2 | early_abort_max_solve_time | early_abort_max_solve_time: solve_time=6.14s exceeded cutoff=5.00s |
| 90 | 60 | 5.40 | aborted | failed:unexpected_error | - | - | 2014.525 | 4397.374 | 4624.989 | 2.157 | 31.8 | unexpected_error | early_abort_cart_limit: cart_pos=-2.157m exceeded limit=2.000m |
| 90 | 65 | 5.85 | aborted | failed:early_abort_max_solve_time | - | - | 2674.366 | 4678.046 | 5068.443 | 2.000 | 32.3 | early_abort_max_solve_time | early_abort_max_solve_time: solve_time=5.07s exceeded cutoff=5.00s |
| 90 | 70 | 6.30 | aborted | failed:unexpected_error | - | - | 1426.739 | 2716.875 | 2722.569 | 2.240 | 13.8 | unexpected_error | early_abort_cart_limit: cart_pos=-2.240m exceeded limit=2.000m |
| 90 | 75 | 6.75 | aborted | failed:unexpected_error | - | - | 566.915 | 2514.599 | 3191.195 | 2.117 | 8.5 | unexpected_error | early_abort_cart_limit: cart_pos=-2.117m exceeded limit=2.000m |
| 100 | 5 | 0.50 | aborted | failed:unexpected_error | - | - | 116.753 | 264.843 | 303.454 | 2.034 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=-2.034m exceeded limit=2.000m |
| 100 | 10 | 1 | aborted | failed:unexpected_error | - | - | 234.860 | 458.609 | 476.081 | 2.014 | 49.8 | unexpected_error | early_abort_cart_limit: cart_pos=-2.014m exceeded limit=2.000m |
| 100 | 15 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 37.631 | 46.409 | 140.541 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
| 100 | 20 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 86.236 | 120.864 | 356.600 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.40s |
| 100 | 25 | 2.50 | aborted | failed:early_abort_slow_convergence | - | - | 59.291 | 72.550 | 225.341 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.40s |
| 100 | 30 | 3 | success | nonfinite_convergence | - | - | 60.758 | 98.989 | 135.744 | 0.025 | 0 | none | - |
| 100 | 35 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 108.015 | 123.428 | 464.349 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.80s exceeded cutoff=3.74s |
| 100 | 40 | 4 | aborted | failed:early_abort_slow_convergence | - | - | 107.385 | 117.027 | 385.014 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.20s exceeded cutoff=4.12s |
| 100 | 45 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 111.620 | 158.890 | 442.121 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.40s |
| 100 | 50 | 5 | success | nonfinite_convergence | - | - | 155.154 | 183.292 | 506.312 | 0.025 | 0 | none | - |
| 100 | 55 | 5.50 | aborted | failed:early_abort_slow_convergence | - | - | 168.966 | 196.963 | 706.419 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.40s |
| 100 | 60 | 6 | aborted | failed:early_abort_slow_convergence | - | - | 151.396 | 157.158 | 541.421 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
| 100 | 65 | 6.50 | aborted | failed:early_abort_slow_convergence | - | - | 172.523 | 182.029 | 664.545 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.80s exceeded cutoff=3.74s |
| 100 | 70 | 7 | aborted | failed:early_abort_slow_convergence | - | - | 184.888 | 203.132 | 693.756 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=4.20s exceeded cutoff=4.12s |
| 100 | 75 | 7.50 | aborted | failed:early_abort_slow_convergence | - | - | 193.830 | 206.002 | 680.474 | 0.025 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.80s exceeded cutoff=3.74s |
