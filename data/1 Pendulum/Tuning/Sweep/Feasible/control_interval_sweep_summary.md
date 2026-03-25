# Control-Interval Sweep Summary for 1 Pendulum (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 53 / 53 / 18
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 60 ms / H=5
- Feasibility context: feasible
- Control interval: 60 ms, Horizon: 5 (0.30 s)
- Score: 0.112
- Convergence time: 1.200 s
- Avg / P95 / Max solve: 0.307 / 0.672 / 1.221 ms
- Cart max displacement: 0.579 m
- Max force: 80.0 N

## Why This Won

- Ranked from 18 scoreable candidates after `strict` filtering.
- It offers the best conservative tradeoff between convergence speed and P95 solve time.

## Landscape Insights

- Best latency headroom row: 60 ms / H=5 with max solve time 1.221 ms.
- Smallest cart displacement among converged rows: 10 ms / H=75 with cart max 0.290 m.
- Feasible coverage is 0.120 of the explored grid; relaxed-feasible coverage is 0.120.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 60 ms / H=5 | feasible | 0.112 | 1.200 | 0.307 | 0.672 | 1.221 | 0.579 | 80.0 |
| 2 | 80 ms / H=5 | feasible | 0.124 | 1.440 | 0.401 | 0.560 | 8.671 | 0.575 | 72.2 |
| 3 | 90 ms / H=5 | feasible | 0.135 | 1.350 | 0.406 | 0.741 | 3.021 | 0.797 | 69.7 |
| 4 | 70 ms / H=5 | feasible | 0.141 | 0.980 | 1.098 | 1.513 | 45.806 | 0.587 | 74.7 |
| 5 | 50 ms / H=15 | feasible | 0.288 | 1.450 | 0.506 | 0.691 | 11.519 | 0.459 | 80 |
| 6 | 70 ms / H=10 | feasible | 0.294 | 1.470 | 0.589 | 0.888 | 7.401 | 0.303 | 77.6 |
| 7 | 80 ms / H=10 | feasible | 0.365 | 1.680 | 0.422 | 0.615 | 3.015 | 0.655 | 54.2 |
| 8 | 100 ms / H=10 | feasible | 0.388 | 1.700 | 0.812 | 0.715 | 32.561 | 0.437 | 48.5 |

## Failure / Exclusion Breakdown

- `failed_run`: 97
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 35
- `feasible`: 18

## Best By Specialty

- Fastest convergence: 70 ms / H=5 (0.980 s)
- Lowest P95 solve time: 80 ms / H=5 (0.560 ms)
- Smallest cart displacement: 10 ms / H=75 (0.290 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=35 | deadline_missed | - | 1.060 | 3.822 | 0.624 |
| 20 | 20 ms / H=20 | deadline_missed | - | 1.120 | 4.412 | 0.533 |
| 30 | 30 ms / H=30 | feasible | 0.782 | 1.890 | 2.335 | 0.472 |
| 40 | 40 ms / H=20 | feasible | 0.406 | 1.520 | 1.019 | 0.390 |
| 50 | 50 ms / H=15 | feasible | 0.288 | 1.450 | 0.691 | 0.459 |
| 60 | 60 ms / H=5 | feasible | 0.112 | 1.200 | 0.672 | 0.579 |
| 70 | 70 ms / H=5 | feasible | 0.141 | 0.980 | 1.513 | 0.587 |
| 80 | 80 ms / H=5 | feasible | 0.124 | 1.440 | 0.560 | 0.575 |
| 90 | 90 ms / H=5 | feasible | 0.135 | 1.350 | 0.741 | 0.797 |
| 100 | 100 ms / H=10 | feasible | 0.388 | 1.700 | 0.715 | 0.437 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 60 ms / H=5 | feasible | 0.112 | 1.200 | 0.672 | 0.579 |
| 10 | 70 ms / H=10 | feasible | 0.294 | 1.470 | 0.888 | 0.303 |
| 15 | 50 ms / H=15 | feasible | 0.288 | 1.450 | 0.691 | 0.459 |
| 20 | 40 ms / H=20 | feasible | 0.406 | 1.520 | 1.019 | 0.390 |
| 25 | 10 ms / H=25 | deadline_missed | - | 1.090 | 4.602 | 0.640 |
| 30 | 30 ms / H=30 | feasible | 0.782 | 1.890 | 2.335 | 0.472 |
| 35 | 10 ms / H=35 | deadline_missed | - | 1.060 | 3.822 | 0.624 |
| 40 | 10 ms / H=40 | deadline_missed | - | 1.090 | 3.568 | 0.638 |
| 45 | 10 ms / H=45 | deadline_missed | - | 1.240 | 3.868 | 0.626 |
| 50 | 10 ms / H=50 | deadline_missed | - | 1.200 | 4.242 | 0.373 |
| 55 | 10 ms / H=55 | deadline_missed | - | 1.230 | 5.626 | 0.353 |
| 60 | 10 ms / H=60 | deadline_missed | - | 1.360 | 14.061 | 0.407 |
| 65 | 10 ms / H=65 | deadline_missed | - | 1.360 | 7.658 | 0.336 |
| 70 | 60 ms / H=70 | feasible | 0.941 | 5.220 | 6.435 | 0.401 |
| 75 | 60 ms / H=75 | feasible | 1 | 5.520 | 9.873 | 0.408 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 0.856 | 2.230 | 10.984 | 1.501 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.501m exceeded limit=1.500m |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 0.904 | 1.635 | 56.372 | 1.363 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.13s exceeded cutoff=2.12s |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 0.882 | 2.437 | 12.612 | 0.641 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.13s exceeded cutoff=2.12s |
| 10 | 20 | 0.20 | aborted | failed:slow_convergence | - | - | 1.150 | 3.144 | 20.078 | 0.642 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=1.99s exceeded cutoff=1.98s |
| 10 | 25 | 0.25 | success | deadline_missed | - | 1.090 | 1.551 | 4.602 | 67.547 | 0.640 | 80 | none | - |
| 10 | 30 | 0.30 | success | deadline_missed | - | 1.150 | 1.265 | 2.793 | 71.587 | 0.630 | 80 | none | - |
| 10 | 35 | 0.35 | success | deadline_missed | - | 1.060 | 1.631 | 3.822 | 88.211 | 0.624 | 80 | none | - |
| 10 | 40 | 0.40 | success | deadline_missed | - | 1.090 | 1.645 | 3.568 | 80.424 | 0.638 | 80 | none | - |
| 10 | 45 | 0.45 | success | deadline_missed | - | 1.240 | 1.644 | 3.868 | 64.421 | 0.626 | 80 | none | - |
| 10 | 50 | 0.50 | success | deadline_missed | - | 1.200 | 1.690 | 4.242 | 60.452 | 0.373 | 80 | none | - |
| 10 | 55 | 0.55 | success | deadline_missed | - | 1.230 | 2.194 | 5.626 | 76.447 | 0.353 | 80 | none | - |
| 10 | 60 | 0.60 | success | deadline_missed | - | 1.360 | 3.820 | 14.061 | 111.966 | 0.407 | 80 | none | - |
| 10 | 65 | 0.65 | success | deadline_missed | - | 1.360 | 2.331 | 7.658 | 80.041 | 0.336 | 80 | none | - |
| 10 | 70 | 0.70 | success | deadline_missed | - | 1.410 | 2.699 | 7.696 | 93.663 | 0.322 | 80 | none | - |
| 10 | 75 | 0.75 | success | deadline_missed | - | 1.450 | 2.517 | 6.036 | 73.755 | 0.290 | 80 | none | - |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 0.850 | 1.641 | 29.664 | 1.456 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.14s exceeded cutoff=2.12s |
| 20 | 10 | 0.20 | aborted | failed:slow_convergence | - | - | 0.625 | 1.050 | 11.654 | 0.637 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 20 | 15 | 0.30 | success | deadline_missed | - | 1.140 | 0.751 | 1.629 | 23.501 | 0.622 | 80 | none | - |
| 20 | 20 | 0.40 | success | deadline_missed | - | 1.120 | 1.758 | 4.412 | 97.648 | 0.533 | 80 | none | - |
| 20 | 25 | 0.50 | success | deadline_missed | - | 1.260 | 1.220 | 3.534 | 54.767 | 0.582 | 80 | none | - |
| 20 | 30 | 0.60 | success | deadline_missed | - | 1.360 | 1.111 | 2.199 | 59.116 | 0.460 | 80 | none | - |
| 20 | 35 | 0.70 | success | deadline_missed | - | 1.400 | 1.872 | 5.592 | 105.693 | 0.312 | 80 | none | - |
| 20 | 40 | 0.80 | success | deadline_missed | - | 1.540 | 1.477 | 4.527 | 24.011 | 0.291 | 80 | none | - |
| 20 | 45 | 0.90 | success | deadline_missed | - | 1.740 | 3.263 | 13.830 | 96.172 | 0.307 | 80 | none | - |
| 20 | 50 | 1 | success | deadline_missed | - | 1.860 | 2.508 | 7.562 | 81.002 | 0.302 | 80.0 | none | - |
| 20 | 55 | 1.10 | success | deadline_missed | - | 1.560 | 1.870 | 3.360 | 77.228 | 0.401 | 80 | none | - |
| 20 | 60 | 1.20 | success | deadline_missed | - | 2.100 | 2.001 | 4.281 | 38.357 | 0.452 | 80.0 | none | - |
| 20 | 65 | 1.30 | aborted | failed:slow_convergence | - | - | 1.888 | 2.478 | 49.766 | 0.464 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 20 | 70 | 1.40 | success | deadline_missed | - | 2.360 | 3.704 | 13.545 | 146.099 | 0.442 | 80.0 | none | - |
| 20 | 75 | 1.50 | aborted | failed:slow_convergence | - | - | 3.473 | 7.573 | 56.396 | 0.416 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.48s exceeded cutoff=2.47s |
| 30 | 5 | 0.15 | aborted | failed:slow_convergence | - | - | 0.780 | 1.903 | 22.190 | 0.845 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.13s exceeded cutoff=2.12s |
| 30 | 10 | 0.30 | success | deadline_missed | - | 1.350 | 1.239 | 3.137 | 67.195 | 0.608 | 80 | none | - |
| 30 | 15 | 0.45 | success | deadline_missed | - | 1.200 | 1.099 | 2.529 | 37.714 | 0.620 | 80 | none | - |
| 30 | 20 | 0.60 | success | deadline_missed | - | 1.350 | 1.290 | 2.210 | 97.734 | 0.529 | 80 | none | - |
| 30 | 25 | 0.75 | success | deadline_missed | - | 1.440 | 1.575 | 4.535 | 45.850 | 0.437 | 80.0 | none | - |
| 30 | 30 | 0.90 | success | feasible | 0.782 | 1.890 | 0.989 | 2.335 | 23.734 | 0.472 | 80 | none | - |
| 30 | 35 | 1.05 | success | deadline_missed | - | 1.920 | 2.014 | 6.664 | 61.167 | 0.340 | 80 | none | - |
| 30 | 40 | 1.20 | aborted | failed:slow_convergence | - | - | 1.277 | 3.244 | 8.499 | 0.470 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.01s exceeded cutoff=1.98s |
| 30 | 45 | 1.35 | success | deadline_missed | - | 2.310 | 2.789 | 7.666 | 87.837 | 0.465 | 80.0 | none | - |
| 30 | 50 | 1.50 | aborted | failed:slow_convergence | - | - | 1.566 | 3.133 | 12.889 | 0.429 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.01s exceeded cutoff=1.98s |
| 30 | 55 | 1.65 | aborted | failed:slow_convergence | - | - | 2.228 | 3.600 | 27.732 | 0.426 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.13s exceeded cutoff=2.12s |
| 30 | 60 | 1.80 | aborted | failed:slow_convergence | - | - | 3.070 | 14.930 | 32.695 | 0.444 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.01s exceeded cutoff=1.98s |
| 30 | 65 | 1.95 | aborted | failed:slow_convergence | - | - | 3.811 | 8.219 | 80.112 | 0.439 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.49s exceeded cutoff=2.47s |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 3.573 | 7.485 | 57.354 | 0.427 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.01s exceeded cutoff=1.98s |
| 30 | 75 | 2.25 | success | deadline_missed | - | 3.300 | 3.617 | 12.734 | 111.989 | 0.418 | 80.0 | none | - |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 0.724 | 1.691 | 14.297 | 0.754 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.40s exceeded cutoff=2.36s |
| 40 | 10 | 0.40 | success | deadline_missed | - | 1.160 | 1.480 | 3.621 | 44.986 | 0.563 | 80 | none | - |
| 40 | 15 | 0.60 | success | deadline_missed | - | 1.400 | 1.704 | 6.917 | 48.374 | 0.427 | 80 | none | - |
| 40 | 20 | 0.80 | success | feasible | 0.406 | 1.520 | 0.647 | 1.019 | 19.608 | 0.390 | 80 | none | - |
| 40 | 25 | 1 | success | deadline_missed | - | 1.800 | 1.784 | 4.416 | 62.098 | 0.300 | 72.4 | none | - |
| 40 | 30 | 1.20 | aborted | failed:slow_convergence | - | - | 2.086 | 5.911 | 32.618 | 0.496 | 72.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 35 | 1.40 | aborted | failed:slow_convergence | - | - | 1.779 | 3.838 | 12.286 | 0.470 | 72.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 40 | 1.60 | aborted | failed:slow_convergence | - | - | 1.631 | 4.883 | 6.527 | 0.423 | 72.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 40 | 45 | 1.80 | aborted | failed:slow_convergence | - | - | 2.072 | 4.974 | 12.242 | 0.445 | 72.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 3.525 | 16.948 | 36.444 | 0.436 | 72.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 4.234 | 22.587 | 26.260 | 0.423 | 72.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 3.299 | 9.832 | 27.648 | 0.412 | 29.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 6.578 | 31.900 | 73.289 | 0.413 | 33.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.40s exceeded cutoff=2.36s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 2.527 | 4.492 | 8.946 | 0.390 | 12.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 6.012 | 14.214 | 122.705 | 0.348 | 11.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 50 | 5 | 0.25 | aborted | failed:slow_convergence | - | - | 0.481 | 0.913 | 1.371 | 0.758 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.15s exceeded cutoff=2.12s |
| 50 | 10 | 0.50 | success | deadline_missed | - | 1.350 | 1.088 | 1.579 | 65.935 | 0.609 | 80.0 | none | - |
| 50 | 15 | 0.75 | success | feasible | 0.288 | 1.450 | 0.506 | 0.691 | 11.519 | 0.459 | 80 | none | - |
| 50 | 20 | 1 | success | feasible | 0.718 | 1.750 | 1.592 | 5.244 | 45.263 | 0.310 | 64.3 | none | - |
| 50 | 25 | 1.25 | aborted | failed:slow_convergence | - | - | 1.209 | 2.331 | 7.485 | 0.496 | 65.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 30 | 1.50 | aborted | failed:slow_convergence | - | - | 1.259 | 2.524 | 7.429 | 0.429 | 65.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.40s exceeded cutoff=2.36s |
| 50 | 35 | 1.75 | aborted | failed:slow_convergence | - | - | 1.540 | 3.944 | 4.518 | 0.432 | 65.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 40 | 2 | aborted | failed:slow_convergence | - | - | 5.082 | 12.989 | 71.676 | 0.439 | 65.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.40s exceeded cutoff=2.36s |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 1.800 | 3.109 | 11.621 | 0.424 | 65.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.15s exceeded cutoff=2.12s |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 1.627 | 2.882 | 3.969 | 0.411 | 27.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 3.655 | 14.613 | 35.663 | 0.409 | 29.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.15s exceeded cutoff=2.12s |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 1.825 | 2.514 | 4.106 | 0.157 | 10.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 2.568 | 5.058 | 15.555 | 0.130 | 12.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 4.570 | 15.599 | 50.339 | 0.131 | 11.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.40s exceeded cutoff=2.36s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 4.304 | 11.115 | 51.529 | 0.124 | 7.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 60 | 5 | 0.30 | success | feasible | 0.112 | 1.200 | 0.307 | 0.672 | 1.221 | 0.579 | 80.0 | none | - |
| 60 | 10 | 0.60 | success | deadline_missed | - | 1.620 | 1.490 | 2.490 | 117.561 | 0.821 | 80.0 | none | - |
| 60 | 15 | 0.90 | success | feasible | 0.394 | 1.620 | 0.516 | 0.804 | 4.737 | 0.406 | 61.4 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.829 | 2.040 | 1.459 | 3.229 | 58.190 | 0.478 | 58.7 | none | - |
| 60 | 25 | 1.50 | aborted | failed:slow_convergence | - | - | 5.236 | 8.888 | 126.912 | 0.397 | 58.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 60 | 30 | 1.80 | aborted | failed:slow_convergence | - | - | 1.023 | 1.740 | 3.642 | 0.425 | 58.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=1.98s |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 1.092 | 1.699 | 2.392 | 0.440 | 58.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=1.98s |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 3.089 | 6.887 | 48.704 | 0.416 | 27.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=1.98s |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 1.877 | 3.381 | 6.946 | 0.413 | 29.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 1.576 | 2.577 | 5.380 | 0.162 | 10.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=1.98s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 3.475 | 4.654 | 59.403 | 0.133 | 12.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 2.606 | 4.709 | 22.757 | 0.132 | 7.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=1.98s |
| 60 | 65 | 3.90 | aborted | failed:slow_convergence | - | - | 2.679 | 5.457 | 20.227 | 0.114 | 7.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=1.98s |
| 60 | 70 | 4.20 | success | feasible | 0.941 | 5.220 | 2.831 | 6.435 | 50.512 | 0.401 | 58.3 | none | - |
| 60 | 75 | 4.50 | success | feasible | 1 | 5.520 | 3.467 | 9.873 | 50.036 | 0.408 | 58.5 | none | - |
| 70 | 5 | 0.35 | success | feasible | 0.141 | 0.980 | 1.098 | 1.513 | 45.806 | 0.587 | 74.7 | none | - |
| 70 | 10 | 0.70 | success | feasible | 0.294 | 1.470 | 0.589 | 0.888 | 7.401 | 0.303 | 77.6 | none | - |
| 70 | 15 | 1.05 | success | feasible | 0.671 | 1.820 | 1.066 | 2.269 | 13.362 | 0.435 | 53.8 | none | - |
| 70 | 20 | 1.40 | aborted | failed:slow_convergence | - | - | 1.367 | 3.420 | 10.558 | 0.456 | 53.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 70 | 25 | 1.75 | aborted | failed:slow_convergence | - | - | 1.600 | 4.449 | 4.847 | 0.417 | 53.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 1.755 | 3.464 | 9.851 | 0.432 | 53.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 70 | 35 | 2.45 | aborted | failed:slow_convergence | - | - | 2.349 | 9.077 | 12.600 | 0.415 | 29.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 2.778 | 7.259 | 21.493 | 0.407 | 11.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 2.249 | 5.583 | 7.221 | 0.181 | 10.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.17s exceeded cutoff=2.12s |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 2.395 | 5.019 | 5.420 | 0.128 | 8.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 2.895 | 6.168 | 16.008 | 0.127 | 8.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.17s exceeded cutoff=2.12s |
| 70 | 60 | 4.20 | aborted | failed:slow_convergence | - | - | 3.699 | 8.538 | 15.808 | 0.111 | 7.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.38s exceeded cutoff=2.36s |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 2.992 | 4.879 | 6.629 | 0.109 | 7.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 3.892 | 6.523 | 20.840 | 0.107 | 7.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.17s exceeded cutoff=2.12s |
| 70 | 75 | 5.25 | success | deadline_missed | - | 6.300 | 4.379 | 12.486 | 75.953 | 0.407 | 53.4 | none | - |
| 80 | 5 | 0.40 | success | feasible | 0.124 | 1.440 | 0.401 | 0.560 | 8.671 | 0.575 | 72.2 | none | - |
| 80 | 10 | 0.80 | success | feasible | 0.365 | 1.680 | 0.422 | 0.615 | 3.015 | 0.655 | 54.2 | none | - |
| 80 | 15 | 1.20 | success | feasible | 0.806 | 2 | 1.529 | 5.163 | 29.025 | 0.536 | 49.6 | none | - |
| 80 | 20 | 1.60 | aborted | failed:slow_convergence | - | - | 2.482 | 10.203 | 11.661 | 0.381 | 49.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 25 | 2 | aborted | failed:slow_convergence | - | - | 1.718 | 3.306 | 3.403 | 0.418 | 49.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 80 | 30 | 2.40 | aborted | failed:slow_convergence | - | - | 1.324 | 2.287 | 2.693 | 0.400 | 29.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 1.692 | 3.274 | 4.394 | 0.392 | 9.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 3.992 | 5.268 | 54.034 | 0.131 | 9.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 5.414 | 20.133 | 62.776 | 0.126 | 8.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 80 | 50 | 4 | aborted | failed:slow_convergence | - | - | 3.069 | 9.712 | 14.282 | 0.109 | 7.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 3.429 | 6.251 | 6.756 | 0.112 | 7.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 2.331 | 3.615 | 4.814 | 0.108 | 7.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 8.722 | 24.117 | 97.712 | 0.107 | 7.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.40s exceeded cutoff=2.36s |
| 80 | 70 | 5.60 | aborted | failed:slow_convergence | - | - | 4.716 | 5.897 | 42.507 | 0.110 | 6.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 75 | 6 | aborted | failed:slow_convergence | - | - | 2.203 | 2.745 | 6.215 | 0.107 | 6.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 90 | 5 | 0.45 | success | feasible | 0.135 | 1.350 | 0.406 | 0.741 | 3.021 | 0.797 | 69.7 | none | - |
| 90 | 10 | 0.90 | success | feasible | 0.606 | 1.710 | 1.292 | 3.121 | 30.628 | 0.494 | 47.4 | none | - |
| 90 | 15 | 1.35 | aborted | failed:slow_convergence | - | - | 2.698 | 2.827 | 41.203 | 0.526 | 45.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 90 | 20 | 1.80 | aborted | failed:slow_convergence | - | - | 5.187 | 35.392 | 48.231 | 0.392 | 45.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 90 | 25 | 2.25 | aborted | failed:slow_convergence | - | - | 1.728 | 4.723 | 5.846 | 0.384 | 45.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 2.349 | 5.606 | 13.470 | 0.372 | 26.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 1.910 | 4.379 | 6.541 | 0.144 | 10.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 90 | 40 | 3.60 | aborted | failed:slow_convergence | - | - | 2.191 | 3.621 | 11.696 | 0.137 | 7.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 45 | 4.05 | aborted | failed:slow_convergence | - | - | 1.975 | 2.771 | 3.083 | 0.115 | 6.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 50 | 4.50 | aborted | failed:slow_convergence | - | - | 2.974 | 4.027 | 15.661 | 0.112 | 6.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 5.219 | 7.236 | 60.747 | 0.107 | 7.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.52s exceeded cutoff=2.47s |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 4.042 | 10.637 | 18.339 | 0.103 | 4.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 65 | 5.85 | aborted | failed:slow_convergence | - | - | 4.080 | 13.326 | 14.987 | 0.102 | 7.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 90 | 70 | 6.30 | aborted | failed:slow_convergence | - | - | 6.856 | 22.820 | 29.010 | 0.114 | 6.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 8.927 | 26.338 | 81.967 | 0.101 | 5.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.52s exceeded cutoff=2.47s |
| 100 | 5 | 0.50 | aborted | failed:slow_convergence | - | - | 0.562 | 1.227 | 1.367 | 1.499 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 10 | 1 | success | feasible | 0.388 | 1.700 | 0.812 | 0.715 | 32.561 | 0.437 | 48.5 | none | - |
| 100 | 15 | 1.50 | aborted | failed:slow_convergence | - | - | 1.185 | 1.994 | 3.464 | 0.409 | 42.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.20s exceeded cutoff=2.12s |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 2.751 | 9.518 | 18.049 | 0.382 | 44.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.20s exceeded cutoff=2.12s |
| 100 | 25 | 2.50 | aborted | failed:slow_convergence | - | - | 1.575 | 2.710 | 7.472 | 0.369 | 31.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 1.622 | 2.170 | 3.230 | 0.133 | 15.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 4.433 | 8.827 | 58.913 | 0.126 | 10.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.50s exceeded cutoff=2.47s |
| 100 | 40 | 4 | aborted | failed:slow_convergence | - | - | 2.138 | 4.192 | 5.356 | 0.102 | 7.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.20s exceeded cutoff=2.12s |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 2.544 | 5.475 | 6.838 | 0.106 | 7.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 5.344 | 8.250 | 52.166 | 0.108 | 6.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.20s exceeded cutoff=2.12s |
| 100 | 55 | 5.50 | aborted | failed:slow_convergence | - | - | 5.195 | 13.876 | 27.384 | 0.099 | 5.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.20s exceeded cutoff=2.12s |
| 100 | 60 | 6 | aborted | failed:slow_convergence | - | - | 2.815 | 4.079 | 4.806 | 0.094 | 5.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 65 | 6.50 | aborted | failed:slow_convergence | - | - | 3.628 | 8.274 | 8.464 | 0.033 | 3.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 70 | 7 | aborted | failed:slow_convergence | - | - | 4.411 | 6.177 | 31.256 | 0.076 | 3.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.20s exceeded cutoff=2.12s |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 4.021 | 8.600 | 10.826 | 0.026 | 1.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
