# Control-Interval Sweep Summary for 4 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 49 / 0 / 0
- Sweep mode: `deadline_enforced`
- Recommendation mode: `no_viable_config`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- No viable config found: 101 failed, 49 never converged.

## Why This Won

- No row remained scoreable after feasibility filtering.

## Landscape Insights

- Feasible coverage is 0 of the explored grid; relaxed-feasible coverage is 0.

## Failure / Exclusion Breakdown

- `failed_run`: 101
- `nonfinite_convergence`: 49
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 0

## Best By Specialty


## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=60 | nonfinite_convergence | - | - | 73.535 | 0.014 |
| 20 | 20 ms / H=45 | nonfinite_convergence | - | - | 82.070 | 0.014 |
| 40 | 40 ms / H=45 | nonfinite_convergence | - | - | 124.341 | 0.014 |
| 50 | 50 ms / H=65 | nonfinite_convergence | - | - | 121.765 | 0.014 |
| 60 | 60 ms / H=55 | nonfinite_convergence | - | - | 185.790 | 0.014 |
| 70 | 70 ms / H=65 | nonfinite_convergence | - | - | 184.930 | 0.014 |
| 80 | 80 ms / H=60 | nonfinite_convergence | - | - | 225.191 | 0.014 |
| 90 | 90 ms / H=40 | nonfinite_convergence | - | - | 160.993 | 80.244 |
| 100 | 100 ms / H=35 | nonfinite_convergence | - | - | 124.293 | 149.400 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 35 | 100 ms / H=35 | nonfinite_convergence | - | - | 124.293 | 149.400 |
| 40 | 40 ms / H=40 | nonfinite_convergence | - | - | 151.298 | 0.014 |
| 45 | 20 ms / H=45 | nonfinite_convergence | - | - | 82.070 | 0.014 |
| 50 | 10 ms / H=50 | nonfinite_convergence | - | - | 90.059 | 0.014 |
| 55 | 10 ms / H=55 | nonfinite_convergence | - | - | 110.225 | 0.014 |
| 60 | 10 ms / H=60 | nonfinite_convergence | - | - | 73.535 | 0.014 |
| 65 | 10 ms / H=65 | nonfinite_convergence | - | - | 92.212 | 0.014 |
| 70 | 10 ms / H=70 | nonfinite_convergence | - | - | 127.001 | 0.014 |
| 75 | 10 ms / H=75 | nonfinite_convergence | - | - | 118.690 | 0.014 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 10.463 | 31.050 | 61.848 | 1.509 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.509m exceeded limit=1.500m |
| 10 | 10 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 16.090 | 42.650 | 81.592 | 1.503 | 45.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.503m exceeded limit=1.500m |
| 10 | 15 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 19.328 | 49.188 | 148.548 | 1.554 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.554m exceeded limit=1.500m |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 20.696 | 54.488 | 105.750 | 1.581 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.581m exceeded limit=1.500m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 23.555 | 37.807 | 88.147 | 1.530 | 64.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.530m exceeded limit=1.500m |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 31.833 | 96.280 | 173.301 | 1.562 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.562m exceeded limit=1.500m |
| 10 | 35 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 19.325 | 45.566 | 73.435 | 1.506 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.506m exceeded limit=1.500m |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 24.381 | 66.552 | 109.000 | 1.621 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.621m exceeded limit=1.500m |
| 10 | 45 | 0.45 | success | nonfinite_convergence | - | - | 29.597 | 83.208 | 173.501 | 0.014 | 0 | none | - |
| 10 | 50 | 0.50 | success | nonfinite_convergence | - | - | 31.655 | 90.059 | 270.582 | 0.014 | 0 | none | - |
| 10 | 55 | 0.55 | success | nonfinite_convergence | - | - | 43.638 | 110.225 | 255.970 | 0.014 | 0 | none | - |
| 10 | 60 | 0.60 | success | nonfinite_convergence | - | - | 38.921 | 73.535 | 195.568 | 0.014 | 0 | none | - |
| 10 | 65 | 0.65 | success | nonfinite_convergence | - | - | 36.083 | 92.212 | 149.589 | 0.014 | 0 | none | - |
| 10 | 70 | 0.70 | success | nonfinite_convergence | - | - | 56.438 | 127.001 | 295.579 | 0.014 | 0 | none | - |
| 10 | 75 | 0.75 | success | nonfinite_convergence | - | - | 50.236 | 118.690 | 235.794 | 0.014 | 0 | none | - |
| 20 | 5 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 11.598 | 27.383 | 102.569 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 24.855 | 66.154 | 115.546 | 1.502 | 28.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.502m exceeded limit=1.500m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 35.956 | 93.436 | 148.618 | 1.599 | 29.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.599m exceeded limit=1.500m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 49.361 | 100.766 | 145.866 | 1.563 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.563m exceeded limit=1.500m |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 29.708 | 59.256 | 73.561 | 1.546 | 76.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.546m exceeded limit=1.500m |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 39.387 | 94.472 | 111.901 | 1.541 | 75.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.541m exceeded limit=1.500m |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 46.389 | 128.430 | 162.427 | 1.625 | 48.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.625m exceeded limit=1.500m |
| 20 | 40 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 38.215 | 66.310 | 79.172 | 1.600 | 54.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.500m |
| 20 | 45 | 0.90 | success | nonfinite_convergence | - | - | 38.576 | 82.070 | 132.944 | 0.014 | 0 | none | - |
| 20 | 50 | 1 | aborted | failed:track_limit_exceeded | - | - | 54.889 | 123.813 | 166.030 | 1.633 | 49.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.633m exceeded limit=1.500m |
| 20 | 55 | 1.10 | aborted | failed:track_limit_exceeded | - | - | 54.165 | 110.685 | 137.163 | 1.510 | 35.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.510m exceeded limit=1.500m |
| 20 | 60 | 1.20 | success | nonfinite_convergence | - | - | 60.673 | 131.873 | 258.517 | 0.014 | 0 | none | - |
| 20 | 65 | 1.30 | success | nonfinite_convergence | - | - | 51.413 | 94.357 | 174.389 | 0.014 | 0 | none | - |
| 20 | 70 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 51.002 | 107.943 | 199.761 | 1.520 | 4.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.520m exceeded limit=1.500m |
| 20 | 75 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 78.907 | 188.529 | 232.449 | 1.600 | 53.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.600m exceeded limit=1.500m |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 15.633 | 44.734 | 74.641 | 1.546 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.546m exceeded limit=1.500m |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 28.354 | 63.776 | 88.997 | 1.668 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.668m exceeded limit=1.500m |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 27.058 | 50.283 | 57.727 | 1.533 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.533m exceeded limit=1.500m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 43.699 | 91.999 | 105.552 | 1.755 | 71.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.755m exceeded limit=1.500m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 43.272 | 78.533 | 132.055 | 1.644 | 42.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.644m exceeded limit=1.500m |
| 30 | 30 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 60.332 | 107.196 | 128.618 | 1.715 | 46.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.715m exceeded limit=1.500m |
| 30 | 35 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 43.002 | 69.845 | 107.861 | 1.687 | 43.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.687m exceeded limit=1.500m |
| 30 | 40 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 53.367 | 113.880 | 140.662 | 1.561 | 40.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.561m exceeded limit=1.500m |
| 30 | 45 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 52.488 | 80.898 | 94.924 | 1.532 | 18.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.532m exceeded limit=1.500m |
| 30 | 50 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 54.716 | 82.112 | 184.279 | 1.563 | 20.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.563m exceeded limit=1.500m |
| 30 | 55 | 1.65 | aborted | failed:track_limit_exceeded | - | - | 63.663 | 118.402 | 130.586 | 1.542 | 10.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.542m exceeded limit=1.500m |
| 30 | 60 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 71.923 | 130.755 | 152.629 | 1.587 | 12.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.587m exceeded limit=1.500m |
| 30 | 65 | 1.95 | aborted | failed:track_limit_exceeded | - | - | 56.136 | 91.243 | 104.931 | 1.504 | 16.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.504m exceeded limit=1.500m |
| 30 | 70 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 66.200 | 125.461 | 177.395 | 1.717 | 33.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.717m exceeded limit=1.500m |
| 30 | 75 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 67.035 | 119.774 | 179.812 | 1.502 | 8.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.502m exceeded limit=1.500m |
| 40 | 5 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 25.512 | 63.814 | 94.583 | 1.504 | 58.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.504m exceeded limit=1.500m |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 27.114 | 44.014 | 54.225 | 1.554 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.554m exceeded limit=1.500m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 51.357 | 92.462 | 99.165 | 1.676 | 78.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.676m exceeded limit=1.500m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 53.393 | 98.461 | 123.536 | 1.675 | 74.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.675m exceeded limit=1.500m |
| 40 | 25 | 1 | aborted | failed:track_limit_exceeded | - | - | 71.979 | 151.455 | 160.603 | 1.589 | 38.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.589m exceeded limit=1.500m |
| 40 | 30 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 56.564 | 90.414 | 116.906 | 1.646 | 38.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.646m exceeded limit=1.500m |
| 40 | 35 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 74.287 | 129.789 | 181.796 | 1.545 | 9.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.545m exceeded limit=1.500m |
| 40 | 40 | 1.60 | success | nonfinite_convergence | - | - | 83.521 | 151.298 | 244.978 | 0.014 | 0 | none | - |
| 40 | 45 | 1.80 | success | nonfinite_convergence | - | - | 78.968 | 124.341 | 441.898 | 0.014 | 0 | none | - |
| 40 | 50 | 2 | success | nonfinite_convergence | - | - | 102.692 | 206.826 | 351.237 | 0.014 | 0 | none | - |
| 40 | 55 | 2.20 | success | nonfinite_convergence | - | - | 88.692 | 166.474 | 219.630 | 0.014 | 0 | none | - |
| 40 | 60 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 80.541 | 160.180 | 177.898 | 1.545 | 7.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.545m exceeded limit=1.500m |
| 40 | 65 | 2.60 | success | nonfinite_convergence | - | - | 89.676 | 153.038 | 202.924 | 0.014 | 0 | none | - |
| 40 | 70 | 2.80 | success | nonfinite_convergence | - | - | 136.613 | 278.171 | 360.055 | 0.014 | 0 | none | - |
| 40 | 75 | 3 | success | nonfinite_convergence | - | - | 104.521 | 184.867 | 301.628 | 0.014 | 0 | none | - |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 17.939 | 41.957 | 69.919 | 1.500 | 64.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 42.330 | 84.151 | 118.427 | 1.718 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.718m exceeded limit=1.500m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 69.377 | 113.299 | 133.042 | 1.731 | 17.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.731m exceeded limit=1.500m |
| 50 | 20 | 1 | aborted | failed:track_limit_exceeded | - | - | 65.129 | 120.225 | 160.827 | 1.541 | 0.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.541m exceeded limit=1.500m |
| 50 | 25 | 1.25 | aborted | failed:track_limit_exceeded | - | - | 74.781 | 133.386 | 150.239 | 1.529 | 25.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.529m exceeded limit=1.500m |
| 50 | 30 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 87.009 | 168.388 | 235.462 | 1.528 | 7.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.528m exceeded limit=1.500m |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 97.427 | 193.976 | 264.920 | 1.579 | 9.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.579m exceeded limit=1.500m |
| 50 | 40 | 2 | aborted | failed:track_limit_exceeded | - | - | 97.923 | 164.215 | 177.514 | 1.685 | 28.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.685m exceeded limit=1.500m |
| 50 | 45 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 81.638 | 133.054 | 150.827 | 1.604 | 18.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.604m exceeded limit=1.500m |
| 50 | 50 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 98.618 | 148.881 | 203.688 | 1.531 | 0.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.531m exceeded limit=1.500m |
| 50 | 55 | 2.75 | success | nonfinite_convergence | - | - | 131.464 | 286.628 | 408.191 | 0.014 | 0 | none | - |
| 50 | 60 | 3 | aborted | failed:track_limit_exceeded | - | - | 90.146 | 165.181 | 203.710 | 1.689 | 12.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.689m exceeded limit=1.500m |
| 50 | 65 | 3.25 | success | nonfinite_convergence | - | - | 81.845 | 121.765 | 172.147 | 0.014 | 0 | none | - |
| 50 | 70 | 3.50 | success | nonfinite_convergence | - | - | 105.456 | 189.027 | 232.071 | 0.014 | 0 | none | - |
| 50 | 75 | 3.75 | success | nonfinite_convergence | - | - | 223.393 | 622.793 | 968.298 | 0.014 | 0 | none | - |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 40.772 | 83.691 | 102.696 | 1.880 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.880m exceeded limit=1.500m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 50.103 | 111.055 | 157.554 | 1.579 | 31.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.579m exceeded limit=1.500m |
| 60 | 15 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 71.192 | 128.375 | 133.978 | 1.578 | 60.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.578m exceeded limit=1.500m |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 65.364 | 96.754 | 105.275 | 1.657 | 46.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.657m exceeded limit=1.500m |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 85.156 | 115.631 | 128.411 | 1.547 | 22.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.547m exceeded limit=1.500m |
| 60 | 30 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 94.399 | 150.954 | 285.927 | 1.507 | 1.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.507m exceeded limit=1.500m |
| 60 | 35 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 97.790 | 196.471 | 212.292 | 1.913 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.913m exceeded limit=1.500m |
| 60 | 40 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 94.786 | 132.637 | 191.980 | 1.583 | 2.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.583m exceeded limit=1.500m |
| 60 | 45 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 97.559 | 142.692 | 148.243 | 1.551 | 5.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.551m exceeded limit=1.500m |
| 60 | 50 | 3 | aborted | failed:track_limit_exceeded | - | - | 95.521 | 146.564 | 147.802 | 1.579 | 5.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.579m exceeded limit=1.500m |
| 60 | 55 | 3.30 | success | nonfinite_convergence | - | - | 116.391 | 185.790 | 457.199 | 0.014 | 0 | none | - |
| 60 | 60 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 117.285 | 208.621 | 219.478 | 1.626 | 3.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.626m exceeded limit=1.500m |
| 60 | 65 | 3.90 | success | nonfinite_convergence | - | - | 134.507 | 233.992 | 275.418 | 0.014 | 0 | none | - |
| 60 | 70 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 141.648 | 211.708 | 212.442 | 1.642 | 11.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.642m exceeded limit=1.500m |
| 60 | 75 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 115.089 | 192.226 | 257.813 | 1.615 | 15.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.615m exceeded limit=1.500m |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 38.240 | 71.614 | 87.544 | 1.807 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.807m exceeded limit=1.500m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 83.179 | 148.274 | 189.691 | 1.800 | 46.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.800m exceeded limit=1.500m |
| 70 | 15 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 82.355 | 135.606 | 147.098 | 1.937 | 36.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.937m exceeded limit=1.500m |
| 70 | 20 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 98.373 | 174.979 | 210.386 | 1.536 | 6.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.536m exceeded limit=1.500m |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 91.668 | 108.093 | 109.333 | 1.773 | 16.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.773m exceeded limit=1.500m |
| 70 | 30 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 124.718 | 199.365 | 222.419 | 1.636 | 6.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.636m exceeded limit=1.500m |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 138.340 | 232.715 | 290.776 | 1.572 | 9.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.572m exceeded limit=1.500m |
| 70 | 40 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 117.757 | 177.280 | 261.966 | 1.667 | 5.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.667m exceeded limit=1.500m |
| 70 | 45 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 157.801 | 240.988 | 289.129 | 1.623 | 8.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.623m exceeded limit=1.500m |
| 70 | 50 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 163.137 | 299.085 | 385.498 | 1.509 | 2.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.509m exceeded limit=1.500m |
| 70 | 55 | 3.85 | success | nonfinite_convergence | - | - | 133.483 | 196.376 | 298.392 | 0.014 | 0 | none | - |
| 70 | 60 | 4.20 | success | nonfinite_convergence | - | - | 144.112 | 223.440 | 333.969 | 0.014 | 0 | none | - |
| 70 | 65 | 4.55 | success | nonfinite_convergence | - | - | 121.646 | 184.930 | 288.333 | 0.014 | 0 | none | - |
| 70 | 70 | 4.90 | success | nonfinite_convergence | - | - | 180.675 | 410.248 | 682.777 | 0.014 | 0 | none | - |
| 70 | 75 | 5.25 | success | nonfinite_convergence | - | - | 551.458 | 1068.153 | 1159.104 | 0.014 | 0 | none | - |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 75.941 | 151.571 | 167.884 | 1.881 | 58.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.881m exceeded limit=1.500m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 103.940 | 154.989 | 163.309 | 1.709 | 17.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.709m exceeded limit=1.500m |
| 80 | 15 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 81.541 | 148.022 | 158.808 | 1.838 | 16.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.838m exceeded limit=1.500m |
| 80 | 20 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 106.281 | 140.014 | 140.390 | 1.547 | 13.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.547m exceeded limit=1.500m |
| 80 | 25 | 2 | aborted | failed:track_limit_exceeded | - | - | 129.693 | 250.072 | 359.693 | 1.670 | 4.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.670m exceeded limit=1.500m |
| 80 | 30 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 107.180 | 144.421 | 171.909 | 1.503 | 5.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.503m exceeded limit=1.500m |
| 80 | 35 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 124.915 | 178.143 | 299.667 | 1.762 | 15.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.762m exceeded limit=1.500m |
| 80 | 40 | 3.20 | aborted | failed:track_limit_exceeded | - | - | 135.201 | 220.905 | 247.938 | 1.594 | 6.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.594m exceeded limit=1.500m |
| 80 | 45 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 127.123 | 189.422 | 222.611 | 1.628 | 2.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.628m exceeded limit=1.500m |
| 80 | 50 | 4 | success | nonfinite_convergence | - | - | 152.274 | 248.047 | 310.909 | 0.014 | 0 | none | - |
| 80 | 55 | 4.40 | success | nonfinite_convergence | - | - | 239.773 | 633.895 | 726.287 | 0.014 | 0 | none | - |
| 80 | 60 | 4.80 | success | nonfinite_convergence | - | - | 147.806 | 225.191 | 691.150 | 0.014 | 0 | none | - |
| 80 | 65 | 5.20 | success | nonfinite_convergence | - | - | 297.488 | 770.443 | 820.069 | 0.014 | 0 | none | - |
| 80 | 70 | 5.60 | success | nonfinite_convergence | - | - | 189.721 | 298.656 | 480.456 | 0.014 | 0 | none | - |
| 80 | 75 | 6 | success | nonfinite_convergence | - | - | 173.135 | 261.939 | 492.513 | 0.014 | 0 | none | - |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 51.642 | 120.061 | 133.247 | 2.020 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.020m exceeded limit=1.500m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 99.078 | 144.897 | 156.973 | 1.502 | 38.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.502m exceeded limit=1.500m |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 104.612 | 169.580 | 175.336 | 1.659 | 11.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.659m exceeded limit=1.500m |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 132.446 | 196.397 | 230.115 | 1.586 | 11.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.586m exceeded limit=1.500m |
| 90 | 25 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 140.980 | 207.412 | 227.897 | 1.728 | 12.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.728m exceeded limit=1.500m |
| 90 | 30 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 144.375 | 207.586 | 242.399 | 1.678 | 5.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.678m exceeded limit=1.500m |
| 90 | 35 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 162.954 | 293.714 | 553.704 | 1.708 | 13.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.708m exceeded limit=1.500m |
| 90 | 40 | 3.60 | success | nonfinite_convergence | - | - | 119.646 | 160.993 | 233.117 | 80.244 | 13.8 | none | - |
| 90 | 45 | 4.05 | success | nonfinite_convergence | - | - | 221.611 | 376.560 | 399.023 | 0.014 | 0 | none | - |
| 90 | 50 | 4.50 | success | nonfinite_convergence | - | - | 184.883 | 341.456 | 370.436 | 14.267 | 8.4 | none | - |
| 90 | 55 | 4.95 | success | nonfinite_convergence | - | - | 213.812 | 466.076 | 785.945 | 0.014 | 0 | none | - |
| 90 | 60 | 5.40 | success | nonfinite_convergence | - | - | 253.626 | 474.740 | 594.280 | 0.014 | 0 | none | - |
| 90 | 65 | 5.85 | success | nonfinite_convergence | - | - | 250.118 | 460.543 | 554.207 | 0.014 | 0 | none | - |
| 90 | 70 | 6.30 | success | nonfinite_convergence | - | - | 254.701 | 393.566 | 452.020 | 0.014 | 0 | none | - |
| 90 | 75 | 6.75 | success | nonfinite_convergence | - | - | 268.239 | 436.159 | 943.730 | 0.014 | 0 | none | - |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 60.891 | 131.786 | 134.723 | 1.500 | 66.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 105.011 | 136.325 | 138.488 | 1.564 | 21.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.564m exceeded limit=1.500m |
| 100 | 15 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 94.114 | 139.642 | 150.169 | 1.855 | 45.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.855m exceeded limit=1.500m |
| 100 | 20 | 2 | aborted | failed:track_limit_exceeded | - | - | 113.024 | 136.228 | 141.998 | 1.514 | 14.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.514m exceeded limit=1.500m |
| 100 | 25 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 141.449 | 238.855 | 268.073 | 1.833 | 18.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.833m exceeded limit=1.500m |
| 100 | 30 | 3 | aborted | failed:track_limit_exceeded | - | - | 182.290 | 342.873 | 467.040 | 1.708 | 5.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.708m exceeded limit=1.500m |
| 100 | 35 | 3.50 | success | nonfinite_convergence | - | - | 54.716 | 124.293 | 194.613 | 149.400 | 47.3 | none | - |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 156.009 | 213.963 | 260.279 | 1.576 | 0.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.576m exceeded limit=1.500m |
| 100 | 45 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 174.931 | 269.985 | 284.381 | 1.596 | 0.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.596m exceeded limit=1.500m |
| 100 | 50 | 5 | success | nonfinite_convergence | - | - | 125.672 | 164.359 | 225.044 | 99.757 | 15.6 | none | - |
| 100 | 55 | 5.50 | success | nonfinite_convergence | - | - | 155.851 | 241.411 | 274.167 | 0.014 | 0 | none | - |
| 100 | 60 | 6 | success | nonfinite_convergence | - | - | 154.063 | 217.536 | 275.788 | 0.014 | 0 | none | - |
| 100 | 65 | 6.50 | success | nonfinite_convergence | - | - | 165.170 | 237.568 | 314.677 | 0.014 | 0 | none | - |
| 100 | 70 | 7 | success | nonfinite_convergence | - | - | 170.877 | 299.030 | 595.260 | 0.014 | 0 | none | - |
| 100 | 75 | 7.50 | success | nonfinite_convergence | - | - | 237.366 | 546.687 | 736.313 | 0.014 | 0 | none | - |
