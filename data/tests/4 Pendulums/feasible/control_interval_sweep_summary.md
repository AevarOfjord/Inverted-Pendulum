# Control-Interval Sweep Summary for 4 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 3 / 2 / 2
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 90 ms / H=10
- Feasibility context: feasible
- Control interval: 90 ms, Horizon: 10 (0.90 s)
- Score: 0
- Convergence time: 1.890 s
- Avg / P95 / Max solve: 15.794 / 34.965 / 67.568 ms
- Cart max displacement: 0.884 m
- Max force: 80.0 N

## Why This Won

- Ranked from 2 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 90 ms / H=10 with max solve time 67.568 ms.
- Smallest cart displacement among converged rows: 90 ms / H=10 with cart max 0.884 m.
- Feasible coverage is 0.013 of the explored grid; relaxed-feasible coverage is 0.013.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 90 ms / H=10 | feasible | 0 | 1.890 | 15.794 | 34.965 | 67.568 | 0.884 | 80.0 |
| 2 | 80 ms / H=15 | feasible | 1 | 2.240 | 16.276 | 47.181 | 69.618 | 1.262 | 49.9 |

## Failure / Exclusion Breakdown

- `failed_run`: 147
- `nonfinite_convergence`: 1
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 2

## Best By Specialty

- Fastest convergence: 90 ms / H=10 (1.890 s)
- Lowest P95 solve time: 90 ms / H=10 (34.965 ms)
- Smallest cart displacement: 90 ms / H=10 (0.884 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 60 | 60 ms / H=20 | failed:unexpected_error | - | 2.280 | 61.613 | 1.406 |
| 80 | 80 ms / H=15 | feasible | 1 | 2.240 | 47.181 | 1.262 |
| 90 | 90 ms / H=10 | feasible | 0 | 1.890 | 34.965 | 0.884 |
| 100 | 100 ms / H=15 | failed:unexpected_error | - | 2.900 | 87.366 | 1.547 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 90 ms / H=10 | feasible | 0 | 1.890 | 34.965 | 0.884 |
| 15 | 80 ms / H=15 | feasible | 1 | 2.240 | 47.181 | 1.262 |
| 20 | 60 ms / H=20 | failed:unexpected_error | - | 2.280 | 61.613 | 1.406 |
| 75 | 100 ms / H=75 | nonfinite_convergence | - | - | 201.772 | 0.014 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:early_abort_slow_convergence | - | - | 5.222 | 10.646 | 19.059 | 1.399 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.89s exceeded cutoff=2.89s |
| 10 | 10 | 0.10 | aborted | failed:unexpected_error | - | - | 8.857 | 13.364 | 21.752 | 1.400 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 10 | 15 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 11.063 | 16.801 | 43.959 | 1.137 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.96s exceeded cutoff=2.89s |
| 10 | 20 | 0.20 | aborted | failed:unexpected_error | - | - | 11.060 | 18.698 | 24.769 | 1.428 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.428m exceeded limit=1.400m |
| 10 | 25 | 0.25 | aborted | failed:unexpected_error | - | - | 13.814 | 21.607 | 41.399 | 1.405 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.405m exceeded limit=1.400m |
| 10 | 30 | 0.30 | aborted | failed:unexpected_error | - | - | 14.440 | 23.169 | 61.222 | 1.463 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.463m exceeded limit=1.400m |
| 10 | 35 | 0.35 | aborted | failed:unexpected_error | - | - | 15.983 | 26.696 | 28.401 | 1.483 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.483m exceeded limit=1.400m |
| 10 | 40 | 0.40 | aborted | failed:unexpected_error | - | - | 16.491 | 22.199 | 26.833 | 1.468 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.468m exceeded limit=1.400m |
| 10 | 45 | 0.45 | aborted | failed:unexpected_error | - | - | 19.041 | 37.122 | 58.966 | 1.457 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.457m exceeded limit=1.400m |
| 10 | 50 | 0.50 | aborted | failed:unexpected_error | - | - | 16.509 | 36.747 | 49.092 | 1.424 | 61.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.424m exceeded limit=1.400m |
| 10 | 55 | 0.55 | aborted | failed:unexpected_error | - | - | 20.968 | 51.395 | 55.000 | 1.476 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.476m exceeded limit=1.400m |
| 10 | 60 | 0.60 | aborted | failed:unexpected_error | - | - | 18.787 | 31.994 | 36.648 | 1.401 | 40.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.401m exceeded limit=1.400m |
| 10 | 65 | 0.65 | aborted | failed:early_abort_slow_convergence | - | - | 18.375 | 35.785 | 99.318 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.89s exceeded cutoff=2.89s |
| 10 | 70 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 22.432 | 41.098 | 83.615 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.89s exceeded cutoff=2.89s |
| 10 | 75 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 24.020 | 49.536 | 75.486 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.89s exceeded cutoff=2.89s |
| 20 | 5 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 5.524 | 10.591 | 17.224 | 1.400 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.89s |
| 20 | 10 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 12.689 | 22.049 | 30.549 | 1.400 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.89s |
| 20 | 15 | 0.30 | aborted | failed:unexpected_error | - | - | 17.787 | 24.860 | 46.149 | 1.424 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.424m exceeded limit=1.400m |
| 20 | 20 | 0.40 | aborted | failed:unexpected_error | - | - | 19.903 | 27.199 | 28.747 | 1.408 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.408m exceeded limit=1.400m |
| 20 | 25 | 0.50 | aborted | failed:unexpected_error | - | - | 19.072 | 25.221 | 28.684 | 1.400 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 20 | 30 | 0.60 | aborted | failed:unexpected_error | - | - | 20.278 | 32.320 | 36.499 | 1.433 | 22.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.433m exceeded limit=1.400m |
| 20 | 35 | 0.70 | aborted | failed:unexpected_error | - | - | 22.082 | 27.700 | 28.922 | 1.447 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.447m exceeded limit=1.400m |
| 20 | 40 | 0.80 | aborted | failed:unexpected_error | - | - | 18.054 | 25.149 | 33.255 | 1.403 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.403m exceeded limit=1.400m |
| 20 | 45 | 0.90 | aborted | failed:unexpected_error | - | - | 24.342 | 29.584 | 31.824 | 1.455 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.455m exceeded limit=1.400m |
| 20 | 50 | 1 | aborted | failed:unexpected_error | - | - | 25.754 | 36.492 | 37.707 | 1.462 | 63.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.462m exceeded limit=1.400m |
| 20 | 55 | 1.10 | aborted | failed:unexpected_error | - | - | 30.794 | 47.898 | 62.732 | 1.582 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.582m exceeded limit=1.400m |
| 20 | 60 | 1.20 | aborted | failed:unexpected_error | - | - | 27.150 | 37.075 | 44.780 | 1.535 | 66.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.535m exceeded limit=1.400m |
| 20 | 65 | 1.30 | aborted | failed:unexpected_error | - | - | 36.726 | 103.018 | 134.329 | 1.534 | 51.1 | unexpected_error | early_abort_cart_limit: cart_pos=1.534m exceeded limit=1.400m |
| 20 | 70 | 1.40 | aborted | failed:unexpected_error | - | - | 28.050 | 36.709 | 83.556 | 1.428 | 78.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.428m exceeded limit=1.400m |
| 20 | 75 | 1.50 | aborted | failed:unexpected_error | - | - | 52.132 | 161.913 | 185.503 | 1.453 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.453m exceeded limit=1.400m |
| 30 | 5 | 0.15 | aborted | failed:unexpected_error | - | - | 5.419 | 8.968 | 34.671 | 1.400 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.400m exceeded limit=1.400m |
| 30 | 10 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 11.631 | 18.449 | 42.280 | 1.274 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.91s exceeded cutoff=2.89s |
| 30 | 15 | 0.45 | aborted | failed:unexpected_error | - | - | 12.136 | 24.828 | 32.701 | 1.779 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.779m exceeded limit=1.400m |
| 30 | 20 | 0.60 | aborted | failed:unexpected_error | - | - | 13.290 | 20.941 | 33.303 | 1.534 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.534m exceeded limit=1.400m |
| 30 | 25 | 0.75 | aborted | failed:unexpected_error | - | - | 21.146 | 35.518 | 52.837 | 1.416 | 79.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.416m exceeded limit=1.400m |
| 30 | 30 | 0.90 | aborted | failed:unexpected_error | - | - | 28.484 | 38.677 | 51.391 | 1.645 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.645m exceeded limit=1.400m |
| 30 | 35 | 1.05 | aborted | failed:unexpected_error | - | - | 42.309 | 63.554 | 77.888 | 1.446 | 65.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.446m exceeded limit=1.400m |
| 30 | 40 | 1.20 | aborted | failed:unexpected_error | - | - | 22.739 | 35.511 | 40.196 | 1.539 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.539m exceeded limit=1.400m |
| 30 | 45 | 1.35 | aborted | failed:unexpected_error | - | - | 32.817 | 46.687 | 60.991 | 1.403 | 12.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.403m exceeded limit=1.400m |
| 30 | 50 | 1.50 | aborted | failed:unexpected_error | - | - | 36.528 | 49.834 | 61.687 | 1.415 | 38.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.415m exceeded limit=1.400m |
| 30 | 55 | 1.65 | aborted | failed:unexpected_error | - | - | 35.626 | 57.054 | 66.585 | 1.524 | 45.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.524m exceeded limit=1.400m |
| 30 | 60 | 1.80 | aborted | failed:unexpected_error | - | - | 37.044 | 60.835 | 77.087 | 1.500 | 63.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.400m |
| 30 | 65 | 1.95 | aborted | failed:unexpected_error | - | - | 40.617 | 64.649 | 66.368 | 1.541 | 32.9 | unexpected_error | early_abort_cart_limit: cart_pos=1.541m exceeded limit=1.400m |
| 30 | 70 | 2.10 | aborted | failed:unexpected_error | - | - | 41.663 | 70.053 | 75.032 | 1.459 | 80 | unexpected_error | early_abort_cart_limit: cart_pos=1.459m exceeded limit=1.400m |
| 30 | 75 | 2.25 | aborted | failed:unexpected_error | - | - | 43.852 | 57.576 | 71.414 | 1.515 | 34.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.515m exceeded limit=1.400m |
| 40 | 5 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 8.589 | 14.455 | 17.990 | 1.396 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.92s exceeded cutoff=2.89s |
| 40 | 10 | 0.40 | aborted | failed:unexpected_error | - | - | 19.589 | 37.158 | 42.711 | 1.819 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.819m exceeded limit=1.400m |
| 40 | 15 | 0.60 | aborted | failed:unexpected_error | - | - | 23.494 | 42.145 | 44.262 | 1.940 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.940m exceeded limit=1.400m |
| 40 | 20 | 0.80 | aborted | failed:unexpected_error | - | - | 37.086 | 59.169 | 76.643 | 1.487 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.487m exceeded limit=1.400m |
| 40 | 25 | 1 | aborted | failed:unexpected_error | - | - | 28.567 | 46.491 | 53.883 | 1.426 | 77.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.426m exceeded limit=1.400m |
| 40 | 30 | 1.20 | aborted | failed:unexpected_error | - | - | 49.537 | 61.764 | 64.074 | 1.783 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.783m exceeded limit=1.400m |
| 40 | 35 | 1.40 | aborted | failed:unexpected_error | - | - | 47.740 | 56.139 | 62.557 | 1.679 | 74.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.679m exceeded limit=1.400m |
| 40 | 40 | 1.60 | aborted | failed:unexpected_error | - | - | 45.568 | 79.783 | 90.284 | 1.520 | 61.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.520m exceeded limit=1.400m |
| 40 | 45 | 1.80 | aborted | failed:unexpected_error | - | - | 48.707 | 67.567 | 97.135 | 1.537 | 45.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.537m exceeded limit=1.400m |
| 40 | 50 | 2 | aborted | failed:unexpected_error | - | - | 50.345 | 68.248 | 77.419 | 1.687 | 59.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.687m exceeded limit=1.400m |
| 40 | 55 | 2.20 | aborted | failed:unexpected_error | - | - | 56.160 | 92.922 | 103.405 | 1.625 | 55.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.625m exceeded limit=1.400m |
| 40 | 60 | 2.40 | aborted | failed:unexpected_error | - | - | 49.768 | 66.978 | 72.639 | 1.524 | 9.1 | unexpected_error | early_abort_cart_limit: cart_pos=1.524m exceeded limit=1.400m |
| 40 | 65 | 2.60 | aborted | failed:unexpected_error | - | - | 64.264 | 97.798 | 163.673 | 1.565 | 23.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.565m exceeded limit=1.400m |
| 40 | 70 | 2.80 | aborted | failed:unexpected_error | - | - | 54.825 | 73.653 | 102.866 | 1.589 | 33.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.589m exceeded limit=1.400m |
| 40 | 75 | 3 | aborted | failed:unexpected_error | - | - | 67.100 | 94.370 | 108.369 | 1.458 | 47.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.458m exceeded limit=1.400m |
| 50 | 5 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 10.994 | 21.478 | 26.254 | 1.380 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.89s |
| 50 | 10 | 0.50 | aborted | failed:unexpected_error | - | - | 24.619 | 44.070 | 50.095 | 1.781 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.781m exceeded limit=1.400m |
| 50 | 15 | 0.75 | aborted | failed:unexpected_error | - | - | 28.383 | 40.115 | 53.580 | 1.573 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.573m exceeded limit=1.400m |
| 50 | 20 | 1 | aborted | failed:unexpected_error | - | - | 36.476 | 59.021 | 65.729 | 1.559 | 50.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.559m exceeded limit=1.400m |
| 50 | 25 | 1.25 | aborted | failed:unexpected_error | - | - | 48.688 | 62.856 | 73.716 | 1.718 | 65.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.718m exceeded limit=1.400m |
| 50 | 30 | 1.50 | aborted | failed:unexpected_error | - | - | 52.811 | 75.587 | 116.516 | 1.404 | 60.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.404m exceeded limit=1.400m |
| 50 | 35 | 1.75 | aborted | failed:unexpected_error | - | - | 39.801 | 65.570 | 69.050 | 2.064 | 56.9 | unexpected_error | early_abort_cart_limit: cart_pos=2.064m exceeded limit=1.400m |
| 50 | 40 | 2 | aborted | failed:unexpected_error | - | - | 58.868 | 71.508 | 101.155 | 1.655 | 53.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.655m exceeded limit=1.400m |
| 50 | 45 | 2.25 | aborted | failed:unexpected_error | - | - | 58.046 | 88.340 | 99.213 | 1.426 | 33.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.426m exceeded limit=1.400m |
| 50 | 50 | 2.50 | aborted | failed:unexpected_error | - | - | 44.284 | 62.615 | 69.330 | 1.438 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.438m exceeded limit=1.400m |
| 50 | 55 | 2.75 | aborted | failed:unexpected_error | - | - | 48.332 | 60.997 | 64.247 | 1.474 | 30.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.474m exceeded limit=1.400m |
| 50 | 60 | 3 | aborted | failed:unexpected_error | - | - | 65.761 | 89.887 | 94.244 | 1.679 | 46.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.679m exceeded limit=1.400m |
| 50 | 65 | 3.25 | aborted | failed:unexpected_error | - | - | 62.400 | 82.868 | 88.538 | 1.434 | 37.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.434m exceeded limit=1.400m |
| 50 | 70 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 66.514 | 95.928 | 108.451 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.89s |
| 50 | 75 | 3.75 | aborted | failed:unexpected_error | - | - | 63.022 | 84.093 | 90.466 | 1.442 | 30.1 | unexpected_error | early_abort_cart_limit: cart_pos=1.442m exceeded limit=1.400m |
| 60 | 5 | 0.30 | aborted | failed:unexpected_error | - | - | 9.362 | 18.059 | 23.732 | 1.556 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.556m exceeded limit=1.400m |
| 60 | 10 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 28.721 | 54.818 | 75.297 | 1.381 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.89s |
| 60 | 15 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 25.313 | 34.339 | 41.732 | 1.217 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.89s |
| 60 | 20 | 1.20 | aborted | failed:unexpected_error | - | 2.280 | 19.336 | 61.613 | 78.331 | 1.406 | 55.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.406m exceeded limit=1.400m |
| 60 | 25 | 1.50 | aborted | failed:unexpected_error | - | - | 64.037 | 85.467 | 89.017 | 1.496 | 16.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.496m exceeded limit=1.400m |
| 60 | 30 | 1.80 | aborted | failed:unexpected_error | - | - | 59.649 | 71.596 | 72.433 | 1.522 | 28.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.522m exceeded limit=1.400m |
| 60 | 35 | 2.10 | aborted | failed:unexpected_error | - | - | 50.922 | 76.278 | 132.809 | 1.552 | 47.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.552m exceeded limit=1.400m |
| 60 | 40 | 2.40 | aborted | failed:unexpected_error | - | - | 49.279 | 74.505 | 112.746 | 1.587 | 26.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.587m exceeded limit=1.400m |
| 60 | 45 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 60.895 | 86.382 | 156.753 | 1.386 | 59.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.89s |
| 60 | 50 | 3 | aborted | failed:unexpected_error | - | - | 66.819 | 83.411 | 88.967 | 1.527 | 32.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.527m exceeded limit=1.400m |
| 60 | 55 | 3.30 | aborted | failed:unexpected_error | - | - | 75.044 | 127.617 | 184.510 | 1.597 | 60.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.597m exceeded limit=1.400m |
| 60 | 60 | 3.60 | aborted | failed:unexpected_error | - | - | 79.013 | 116.922 | 139.725 | 1.547 | 29.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.547m exceeded limit=1.400m |
| 60 | 65 | 3.90 | aborted | failed:unexpected_error | - | - | 79.227 | 112.879 | 117.547 | 1.627 | 20.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.627m exceeded limit=1.400m |
| 60 | 70 | 4.20 | aborted | failed:early_abort_slow_convergence | - | - | 77.089 | 108.361 | 125.321 | 0.173 | 0.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.89s |
| 60 | 75 | 4.50 | aborted | failed:unexpected_error | - | - | 89.043 | 128.298 | 146.498 | 1.526 | 29.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.526m exceeded limit=1.400m |
| 70 | 5 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 15.701 | 26.397 | 31.974 | 1.282 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.89s |
| 70 | 10 | 0.70 | aborted | failed:unexpected_error | - | - | 31.678 | 52.867 | 70.142 | 1.602 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.602m exceeded limit=1.400m |
| 70 | 15 | 1.05 | aborted | failed:early_abort_slow_convergence | - | - | 34.143 | 48.807 | 57.778 | 0.628 | 60.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.89s |
| 70 | 20 | 1.40 | aborted | failed:unexpected_error | - | - | 62.137 | 96.661 | 102.987 | 1.452 | 22.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.452m exceeded limit=1.400m |
| 70 | 25 | 1.75 | aborted | failed:unexpected_error | - | - | 73.943 | 91.248 | 112.372 | 1.482 | 35.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.482m exceeded limit=1.400m |
| 70 | 30 | 2.10 | aborted | failed:unexpected_error | - | - | 72.540 | 87.844 | 91.519 | 1.571 | 48.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.571m exceeded limit=1.400m |
| 70 | 35 | 2.45 | aborted | failed:unexpected_error | - | - | 77.185 | 115.165 | 117.246 | 1.472 | 68.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.472m exceeded limit=1.400m |
| 70 | 40 | 2.80 | aborted | failed:unexpected_error | - | - | 90.089 | 119.378 | 154.644 | 1.636 | 30.9 | unexpected_error | early_abort_cart_limit: cart_pos=1.636m exceeded limit=1.400m |
| 70 | 45 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 87.782 | 120.007 | 143.580 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.89s |
| 70 | 50 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 91.889 | 132.014 | 139.383 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.89s |
| 70 | 55 | 3.85 | aborted | failed:unexpected_error | - | - | 93.454 | 110.434 | 114.850 | 1.439 | 39.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.439m exceeded limit=1.400m |
| 70 | 60 | 4.20 | aborted | failed:unexpected_error | - | - | 81.762 | 108.738 | 129.381 | 1.416 | 10.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.416m exceeded limit=1.400m |
| 70 | 65 | 4.55 | aborted | failed:unexpected_error | - | - | 107.915 | 146.138 | 155.152 | 1.663 | 18.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.663m exceeded limit=1.400m |
| 70 | 70 | 4.90 | aborted | failed:unexpected_error | - | - | 94.005 | 126.081 | 146.020 | 1.493 | 28.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.493m exceeded limit=1.400m |
| 70 | 75 | 5.25 | aborted | failed:unexpected_error | - | - | 107.977 | 172.061 | 196.837 | 1.669 | 33.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.669m exceeded limit=1.400m |
| 80 | 5 | 0.40 | aborted | failed:unexpected_error | - | - | 16.555 | 28.680 | 36.737 | 1.608 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.608m exceeded limit=1.400m |
| 80 | 10 | 0.80 | aborted | failed:unexpected_error | - | - | 36.926 | 56.480 | 56.557 | 1.438 | 79.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.438m exceeded limit=1.400m |
| 80 | 15 | 1.20 | success | feasible | 1 | 2.240 | 16.276 | 47.181 | 69.618 | 1.262 | 49.9 | none | - |
| 80 | 20 | 1.60 | aborted | failed:unexpected_error | - | 2.800 | 44.130 | 94.792 | 148.025 | 1.499 | 36.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.499m exceeded limit=1.400m |
| 80 | 25 | 2 | aborted | failed:unexpected_error | - | - | 65.225 | 92.870 | 123.019 | 1.412 | 37.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.412m exceeded limit=1.400m |
| 80 | 30 | 2.40 | aborted | failed:unexpected_error | - | - | 85.260 | 111.261 | 119.082 | 1.632 | 42.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.632m exceeded limit=1.400m |
| 80 | 35 | 2.80 | aborted | failed:unexpected_error | - | - | 91.426 | 118.758 | 119.969 | 1.512 | 13.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.512m exceeded limit=1.400m |
| 80 | 40 | 3.20 | aborted | failed:unexpected_error | - | - | 98.763 | 127.069 | 129.009 | 1.772 | 27.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.772m exceeded limit=1.400m |
| 80 | 45 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 116.318 | 168.110 | 197.099 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.89s |
| 80 | 50 | 4 | aborted | failed:unexpected_error | - | - | 93.231 | 107.977 | 115.185 | 1.527 | 33.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.527m exceeded limit=1.400m |
| 80 | 55 | 4.40 | aborted | failed:unexpected_error | - | - | 104.061 | 122.797 | 139.100 | 1.590 | 35.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.590m exceeded limit=1.400m |
| 80 | 60 | 4.80 | aborted | failed:unexpected_error | - | - | 99.558 | 140.855 | 147.316 | 1.625 | 11.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.625m exceeded limit=1.400m |
| 80 | 65 | 5.20 | aborted | failed:early_abort_slow_convergence | - | - | 161.869 | 246.166 | 265.414 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.89s |
| 80 | 70 | 5.60 | aborted | failed:early_abort_slow_convergence | - | - | 120.649 | 203.214 | 248.240 | 1.006 | 10.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.89s |
| 80 | 75 | 6 | aborted | failed:unexpected_error | - | - | 145.099 | 308.398 | 395.470 | 1.423 | 30.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.423m exceeded limit=1.400m |
| 90 | 5 | 0.45 | aborted | failed:unexpected_error | - | - | 23.366 | 34.580 | 36.428 | 1.435 | 68.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.435m exceeded limit=1.400m |
| 90 | 10 | 0.90 | success | feasible | 0 | 1.890 | 15.794 | 34.965 | 67.568 | 0.884 | 80.0 | none | - |
| 90 | 15 | 1.35 | aborted | failed:unexpected_error | - | 2.520 | 34.529 | 90.288 | 113.878 | 1.535 | 39.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.535m exceeded limit=1.400m |
| 90 | 20 | 1.80 | aborted | failed:unexpected_error | - | - | 58.033 | 106.300 | 133.274 | 1.485 | 32.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.485m exceeded limit=1.400m |
| 90 | 25 | 2.25 | aborted | failed:unexpected_error | - | - | 93.910 | 113.583 | 116.875 | 1.571 | 26.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.571m exceeded limit=1.400m |
| 90 | 30 | 2.70 | aborted | failed:unexpected_error | - | - | 88.191 | 141.579 | 148.693 | 1.430 | 4.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.430m exceeded limit=1.400m |
| 90 | 35 | 3.15 | aborted | failed:unexpected_error | - | - | 107.718 | 125.467 | 127.227 | 1.427 | 16.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.427m exceeded limit=1.400m |
| 90 | 40 | 3.60 | aborted | failed:unexpected_error | - | - | 108.270 | 135.725 | 141.234 | 1.931 | 33.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.931m exceeded limit=1.400m |
| 90 | 45 | 4.05 | aborted | failed:early_abort_slow_convergence | - | - | 114.375 | 136.825 | 147.464 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.89s |
| 90 | 50 | 4.50 | aborted | failed:unexpected_error | - | - | 124.672 | 174.821 | 210.354 | 1.956 | 35.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.956m exceeded limit=1.400m |
| 90 | 55 | 4.95 | aborted | failed:unexpected_error | - | - | 63.142 | 95.729 | 98.024 | 1.400 | 44.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 90 | 60 | 5.40 | aborted | failed:early_abort_slow_convergence | - | - | 129.539 | 169.592 | 187.468 | 0.035 | 7.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.89s |
| 90 | 65 | 5.85 | aborted | failed:early_abort_slow_convergence | - | - | 119.703 | 168.870 | 188.332 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.89s |
| 90 | 70 | 6.30 | aborted | failed:unexpected_error | - | - | 131.272 | 200.237 | 207.573 | 1.455 | 24.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.455m exceeded limit=1.400m |
| 90 | 75 | 6.75 | aborted | failed:early_abort_slow_convergence | - | - | 227.743 | 404.784 | 419.213 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.89s |
| 100 | 5 | 0.50 | aborted | failed:unexpected_error | - | - | 15.940 | 30.360 | 34.901 | 1.471 | 45.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.471m exceeded limit=1.400m |
| 100 | 10 | 1 | aborted | failed:unexpected_error | - | - | 52.422 | 78.519 | 86.662 | 1.400 | 70.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.400m exceeded limit=1.400m |
| 100 | 15 | 1.50 | aborted | failed:unexpected_error | - | 2.900 | 41.818 | 87.366 | 131.850 | 1.547 | 40.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.547m exceeded limit=1.400m |
| 100 | 20 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 75.295 | 132.673 | 157.004 | 0.907 | 35.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.89s |
| 100 | 25 | 2.50 | aborted | failed:unexpected_error | - | - | 93.736 | 146.175 | 183.121 | 2.092 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=2.092m exceeded limit=1.400m |
| 100 | 30 | 3 | aborted | failed:unexpected_error | - | - | 115.304 | 137.417 | 138.827 | 1.498 | 48.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.498m exceeded limit=1.400m |
| 100 | 35 | 3.50 | aborted | failed:unexpected_error | - | - | 127.501 | 196.453 | 210.376 | 1.425 | 5.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.425m exceeded limit=1.400m |
| 100 | 40 | 4 | aborted | failed:unexpected_error | - | - | 107.809 | 163.448 | 174.680 | 1.525 | 5.9 | unexpected_error | early_abort_cart_limit: cart_pos=1.525m exceeded limit=1.400m |
| 100 | 45 | 4.50 | aborted | failed:unexpected_error | - | - | 124.879 | 201.144 | 260.208 | 1.506 | 10.9 | unexpected_error | early_abort_cart_limit: cart_pos=1.506m exceeded limit=1.400m |
| 100 | 50 | 5 | aborted | failed:unexpected_error | - | - | 127.861 | 196.656 | 206.597 | 1.499 | 31.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.499m exceeded limit=1.400m |
| 100 | 55 | 5.50 | aborted | failed:early_abort_slow_convergence | - | - | 173.522 | 261.393 | 340.145 | 0.014 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.89s |
| 100 | 60 | 6 | aborted | failed:unexpected_error | - | - | 143.040 | 199.704 | 209.231 | 1.509 | 11.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.509m exceeded limit=1.400m |
| 100 | 65 | 6.50 | aborted | failed:unexpected_error | - | - | 154.088 | 207.875 | 208.604 | 1.572 | 2.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.572m exceeded limit=1.400m |
| 100 | 70 | 7 | aborted | failed:unexpected_error | - | - | 129.729 | 172.443 | 180.226 | 1.490 | 10.8 | unexpected_error | early_abort_cart_limit: cart_pos=1.490m exceeded limit=1.400m |
| 100 | 75 | 7.50 | success | nonfinite_convergence | - | - | 140.443 | 201.772 | 265.569 | 0.014 | 0 | none | - |
