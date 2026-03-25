# Control-Interval Sweep Summary for 5 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 63 / 0 / 0
- Sweep mode: `deadline_enforced`
- Recommendation mode: `no_viable_config`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- No viable config found: 87 failed, 63 never converged.

## Why This Won

- No row remained scoreable after feasibility filtering.

## Landscape Insights

- Feasible coverage is 0 of the explored grid; relaxed-feasible coverage is 0.

## Failure / Exclusion Breakdown

- `failed_run`: 87
- `nonfinite_convergence`: 63
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 0

## Best By Specialty


## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=5 | nonfinite_convergence | - | - | 27.273 | 1.109 |
| 20 | 20 ms / H=30 | nonfinite_convergence | - | - | 71.027 | 0.017 |
| 30 | 30 ms / H=40 | nonfinite_convergence | - | - | 91.415 | 0.017 |
| 40 | 40 ms / H=35 | nonfinite_convergence | - | - | 123.729 | 0.017 |
| 50 | 50 ms / H=75 | nonfinite_convergence | - | - | 179.088 | 0.017 |
| 60 | 60 ms / H=70 | nonfinite_convergence | - | - | 194.791 | 0.017 |
| 70 | 70 ms / H=50 | nonfinite_convergence | - | - | 213.974 | 0.017 |
| 80 | 80 ms / H=45 | nonfinite_convergence | - | - | 206.153 | 0.017 |
| 90 | 90 ms / H=65 | nonfinite_convergence | - | - | 236.591 | 0.017 |
| 100 | 100 ms / H=50 | nonfinite_convergence | - | - | 175.751 | 0.017 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 10 ms / H=5 | nonfinite_convergence | - | - | 27.273 | 1.109 |
| 30 | 10 ms / H=30 | nonfinite_convergence | - | - | 66.202 | 0.017 |
| 35 | 10 ms / H=35 | nonfinite_convergence | - | - | 61.771 | 0.017 |
| 40 | 20 ms / H=40 | nonfinite_convergence | - | - | 91.329 | 0.017 |
| 45 | 10 ms / H=45 | nonfinite_convergence | - | - | 77.395 | 0.017 |
| 50 | 10 ms / H=50 | nonfinite_convergence | - | - | 78.423 | 0.017 |
| 55 | 10 ms / H=55 | nonfinite_convergence | - | - | 83.579 | 0.017 |
| 60 | 10 ms / H=60 | nonfinite_convergence | - | - | 82.314 | 0.017 |
| 65 | 10 ms / H=65 | nonfinite_convergence | - | - | 92.512 | 0.017 |
| 70 | 10 ms / H=70 | nonfinite_convergence | - | - | 93.809 | 0.017 |
| 75 | 10 ms / H=75 | nonfinite_convergence | - | - | 94.549 | 0.017 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | success | nonfinite_convergence | - | - | 12.585 | 27.273 | 80.450 | 1.109 | 80.0 | none | - |
| 10 | 10 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 14.558 | 33.604 | 104.270 | 1.501 | 64.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.501m exceeded limit=1.500m |
| 10 | 15 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 18.630 | 51.563 | 106.802 | 1.505 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.505m exceeded limit=1.500m |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 17.164 | 36.567 | 54.252 | 1.545 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.545m exceeded limit=1.500m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 23.630 | 53.663 | 101.829 | 1.518 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.518m exceeded limit=1.500m |
| 10 | 30 | 0.30 | success | nonfinite_convergence | - | - | 25.259 | 66.202 | 202.893 | 0.017 | 0 | none | - |
| 10 | 35 | 0.35 | success | nonfinite_convergence | - | - | 26.968 | 61.771 | 126.237 | 0.017 | 0 | none | - |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 28.805 | 56.184 | 123.711 | 1.544 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.544m exceeded limit=1.500m |
| 10 | 45 | 0.45 | success | nonfinite_convergence | - | - | 32.115 | 77.395 | 153.667 | 0.017 | 0 | none | - |
| 10 | 50 | 0.50 | success | nonfinite_convergence | - | - | 32.172 | 78.423 | 144.111 | 0.017 | 0 | none | - |
| 10 | 55 | 0.55 | success | nonfinite_convergence | - | - | 33.741 | 83.579 | 229.013 | 0.017 | 0 | none | - |
| 10 | 60 | 0.60 | success | nonfinite_convergence | - | - | 35.817 | 82.314 | 149.219 | 0.017 | 0 | none | - |
| 10 | 65 | 0.65 | success | nonfinite_convergence | - | - | 38.888 | 92.512 | 174.683 | 0.017 | 0 | none | - |
| 10 | 70 | 0.70 | success | nonfinite_convergence | - | - | 38.890 | 93.809 | 318.482 | 0.017 | 0 | none | - |
| 10 | 75 | 0.75 | success | nonfinite_convergence | - | - | 41.492 | 94.549 | 249.556 | 0.017 | 0 | none | - |
| 20 | 5 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 16.225 | 38.408 | 78.543 | 1.510 | 73.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.510m exceeded limit=1.500m |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 21.260 | 30.030 | 95.078 | 1.637 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.637m exceeded limit=1.500m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 25.862 | 47.655 | 56.708 | 1.537 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.537m exceeded limit=1.500m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 26.682 | 41.012 | 62.965 | 1.527 | 50.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.527m exceeded limit=1.500m |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 31.629 | 54.817 | 94.547 | 1.511 | 23.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.511m exceeded limit=1.500m |
| 20 | 30 | 0.60 | success | nonfinite_convergence | - | - | 36.176 | 71.027 | 133.369 | 0.017 | 0 | none | - |
| 20 | 35 | 0.70 | success | nonfinite_convergence | - | - | 37.891 | 82.083 | 129.005 | 0.017 | 0 | none | - |
| 20 | 40 | 0.80 | success | nonfinite_convergence | - | - | 42.147 | 91.329 | 229.022 | 0.017 | 0 | none | - |
| 20 | 45 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 44.661 | 86.030 | 88.633 | 1.544 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.544m exceeded limit=1.500m |
| 20 | 50 | 1 | aborted | failed:track_limit_exceeded | - | - | 49.371 | 80.819 | 118.981 | 1.600 | 25.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.600m exceeded limit=1.500m |
| 20 | 55 | 1.10 | aborted | failed:track_limit_exceeded | - | - | 38.916 | 92.852 | 154.653 | 1.582 | 35.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.582m exceeded limit=1.500m |
| 20 | 60 | 1.20 | success | nonfinite_convergence | - | - | 50.827 | 106.558 | 246.447 | 0.017 | 0 | none | - |
| 20 | 65 | 1.30 | aborted | failed:track_limit_exceeded | - | - | 65.268 | 136.349 | 155.124 | 1.639 | 74.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.639m exceeded limit=1.500m |
| 20 | 70 | 1.40 | success | nonfinite_convergence | - | - | 52.781 | 99.840 | 224.522 | 0.017 | 0 | none | - |
| 20 | 75 | 1.50 | success | nonfinite_convergence | - | - | 56.741 | 112.939 | 159.250 | 0.017 | 0 | none | - |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 18.191 | 39.443 | 104.721 | 1.503 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.503m exceeded limit=1.500m |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 28.001 | 38.843 | 42.714 | 1.561 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.561m exceeded limit=1.500m |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 30.996 | 58.576 | 87.516 | 1.596 | 11.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.596m exceeded limit=1.500m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 32.856 | 62.472 | 67.191 | 1.552 | 12.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.552m exceeded limit=1.500m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 44.737 | 98.427 | 122.914 | 1.582 | 51.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.582m exceeded limit=1.500m |
| 30 | 30 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 44.703 | 81.017 | 84.190 | 1.584 | 17.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.584m exceeded limit=1.500m |
| 30 | 35 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 56.644 | 143.842 | 229.785 | 1.632 | 26.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.632m exceeded limit=1.500m |
| 30 | 40 | 1.20 | success | nonfinite_convergence | - | - | 52.275 | 91.415 | 161.065 | 0.017 | 0 | none | - |
| 30 | 45 | 1.35 | success | nonfinite_convergence | - | - | 54.663 | 109.461 | 152.875 | 0.017 | 0 | none | - |
| 30 | 50 | 1.50 | success | nonfinite_convergence | - | - | 56.775 | 104.160 | 195.271 | 0.017 | 0 | none | - |
| 30 | 55 | 1.65 | aborted | failed:track_limit_exceeded | - | - | 63.696 | 113.119 | 201.551 | 1.592 | 62.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.592m exceeded limit=1.500m |
| 30 | 60 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 55.352 | 84.684 | 92.180 | 1.639 | 33.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.639m exceeded limit=1.500m |
| 30 | 65 | 1.95 | aborted | failed:track_limit_exceeded | - | - | 75.739 | 169.346 | 450.520 | 1.544 | 3.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.544m exceeded limit=1.500m |
| 30 | 70 | 2.10 | success | nonfinite_convergence | - | - | 65.220 | 117.228 | 189.309 | 0.017 | 0 | none | - |
| 30 | 75 | 2.25 | success | nonfinite_convergence | - | - | 75.716 | 136.861 | 286.883 | 0.017 | 0 | none | - |
| 40 | 5 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 34.897 | 66.867 | 71.062 | 1.504 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.504m exceeded limit=1.500m |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 44.760 | 83.140 | 95.076 | 1.536 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.536m exceeded limit=1.500m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 44.518 | 73.052 | 77.781 | 1.621 | 54.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.621m exceeded limit=1.500m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 57.639 | 91.966 | 101.791 | 1.772 | 50.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.772m exceeded limit=1.500m |
| 40 | 25 | 1 | aborted | failed:track_limit_exceeded | - | - | 66.524 | 124.528 | 126.017 | 1.602 | 25.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.602m exceeded limit=1.500m |
| 40 | 30 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 72.411 | 136.892 | 191.002 | 1.667 | 31.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.667m exceeded limit=1.500m |
| 40 | 35 | 1.40 | success | nonfinite_convergence | - | - | 74.415 | 123.729 | 194.552 | 0.017 | 0 | none | - |
| 40 | 40 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 70.125 | 121.585 | 125.148 | 1.501 | 23.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.501m exceeded limit=1.500m |
| 40 | 45 | 1.80 | success | nonfinite_convergence | - | - | 82.811 | 149.484 | 336.599 | 0.017 | 0 | none | - |
| 40 | 50 | 2 | success | nonfinite_convergence | - | - | 85.301 | 142.877 | 234.889 | 0.017 | 0 | none | - |
| 40 | 55 | 2.20 | success | nonfinite_convergence | - | - | 86.228 | 139.664 | 198.989 | 0.017 | 0 | none | - |
| 40 | 60 | 2.40 | success | nonfinite_convergence | - | - | 96.217 | 167.700 | 208.878 | 0.017 | 0 | none | - |
| 40 | 65 | 2.60 | success | nonfinite_convergence | - | - | 98.581 | 161.135 | 244.435 | 0.017 | 0 | none | - |
| 40 | 70 | 2.80 | success | nonfinite_convergence | - | - | 75.684 | 124.916 | 217.561 | 0.017 | 0 | none | - |
| 40 | 75 | 3 | success | nonfinite_convergence | - | - | 190.622 | 684.358 | 787.993 | 0.017 | 0 | none | - |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 28.742 | 52.117 | 57.478 | 1.574 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.574m exceeded limit=1.500m |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 46.025 | 86.753 | 100.001 | 1.716 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.716m exceeded limit=1.500m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 63.393 | 107.038 | 111.329 | 1.515 | 43.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.515m exceeded limit=1.500m |
| 50 | 20 | 1 | aborted | failed:track_limit_exceeded | - | - | 75.197 | 122.248 | 141.123 | 1.672 | 39.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.672m exceeded limit=1.500m |
| 50 | 25 | 1.25 | aborted | failed:track_limit_exceeded | - | - | 66.730 | 98.935 | 108.650 | 1.616 | 14.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.616m exceeded limit=1.500m |
| 50 | 30 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 78.323 | 122.515 | 152.721 | 1.529 | 5.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.529m exceeded limit=1.500m |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 102.426 | 149.022 | 176.813 | 1.714 | 50.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.714m exceeded limit=1.500m |
| 50 | 40 | 2 | aborted | failed:track_limit_exceeded | - | - | 98.976 | 158.293 | 312.681 | 1.594 | 5.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.594m exceeded limit=1.500m |
| 50 | 45 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 101.130 | 213.842 | 334.484 | 1.517 | 5.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.517m exceeded limit=1.500m |
| 50 | 50 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 109.483 | 217.284 | 556.820 | 1.558 | 7.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.558m exceeded limit=1.500m |
| 50 | 55 | 2.75 | success | nonfinite_convergence | - | - | 117.413 | 286.972 | 739.618 | 0.017 | 0 | none | - |
| 50 | 60 | 3 | aborted | failed:track_limit_exceeded | - | - | 172.126 | 538.826 | 628.485 | 1.600 | 5.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.500m |
| 50 | 65 | 3.25 | aborted | failed:track_limit_exceeded | - | - | 262.794 | 625.166 | 727.988 | 1.504 | 0.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.504m exceeded limit=1.500m |
| 50 | 70 | 3.50 | success | nonfinite_convergence | - | - | 216.845 | 722.122 | 891.102 | 1.317 | 0.2 | none | - |
| 50 | 75 | 3.75 | success | nonfinite_convergence | - | - | 122.186 | 179.088 | 977.983 | 0.017 | 0 | none | - |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 19.915 | 39.402 | 54.843 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 53.452 | 91.437 | 103.724 | 1.954 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.954m exceeded limit=1.500m |
| 60 | 15 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 59.345 | 91.050 | 103.620 | 1.925 | 38.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.925m exceeded limit=1.500m |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 76.720 | 140.980 | 160.532 | 1.688 | 11.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.688m exceeded limit=1.500m |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 82.388 | 128.211 | 158.788 | 1.811 | 29.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.811m exceeded limit=1.500m |
| 60 | 30 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 75.112 | 90.257 | 93.083 | 1.721 | 17.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.721m exceeded limit=1.500m |
| 60 | 35 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 104.567 | 179.642 | 209.683 | 1.542 | 18.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.542m exceeded limit=1.500m |
| 60 | 40 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 107.925 | 182.800 | 221.844 | 1.557 | 16.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.557m exceeded limit=1.500m |
| 60 | 45 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 124.918 | 308.987 | 454.035 | 1.608 | 3.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.608m exceeded limit=1.500m |
| 60 | 50 | 3 | success | nonfinite_convergence | - | - | 130.530 | 364.502 | 462.579 | 0.924 | 4.9 | none | - |
| 60 | 55 | 3.30 | success | nonfinite_convergence | - | - | 301.524 | 603.376 | 696.049 | 0.516 | 0.1 | none | - |
| 60 | 60 | 3.60 | success | nonfinite_convergence | - | - | 224.302 | 662.543 | 784.747 | 0.017 | 0 | none | - |
| 60 | 65 | 3.90 | aborted | failed:track_limit_exceeded | - | - | 124.932 | 195.240 | 218.605 | 1.547 | 1.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.547m exceeded limit=1.500m |
| 60 | 70 | 4.20 | success | nonfinite_convergence | - | - | 124.366 | 194.791 | 278.925 | 0.017 | 0 | none | - |
| 60 | 75 | 4.50 | success | nonfinite_convergence | - | - | 144.423 | 206.874 | 1076.089 | 0.017 | 0 | none | - |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 48.009 | 88.177 | 90.545 | 1.961 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.961m exceeded limit=1.500m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 68.431 | 98.522 | 130.189 | 2.290 | 74.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.290m exceeded limit=1.500m |
| 70 | 15 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 85.954 | 132.841 | 170.982 | 1.625 | 75.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.625m exceeded limit=1.500m |
| 70 | 20 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 90.192 | 125.125 | 142.968 | 1.648 | 19.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.648m exceeded limit=1.500m |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 113.065 | 174.498 | 208.903 | 1.572 | 14.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.572m exceeded limit=1.500m |
| 70 | 30 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 118.942 | 202.620 | 275.826 | 1.737 | 13.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.737m exceeded limit=1.500m |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 127.735 | 225.394 | 407.691 | 1.608 | 3.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.608m exceeded limit=1.500m |
| 70 | 40 | 2.80 | success | nonfinite_convergence | - | - | 151.545 | 352.237 | 458.765 | 0.017 | 0 | none | - |
| 70 | 45 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 182.964 | 449.013 | 494.940 | 1.607 | 3.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.607m exceeded limit=1.500m |
| 70 | 50 | 3.50 | success | nonfinite_convergence | - | - | 141.678 | 213.974 | 322.587 | 0.017 | 0 | none | - |
| 70 | 55 | 3.85 | aborted | failed:track_limit_exceeded | - | - | 215.562 | 672.781 | 842.502 | 1.527 | 1.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.527m exceeded limit=1.500m |
| 70 | 60 | 4.20 | success | nonfinite_convergence | - | - | 151.313 | 217.789 | 375.890 | 0.017 | 0 | none | - |
| 70 | 65 | 4.55 | success | nonfinite_convergence | - | - | 150.909 | 219.745 | 377.436 | 0.017 | 0 | none | - |
| 70 | 70 | 4.90 | success | nonfinite_convergence | - | - | 156.331 | 228.884 | 354.891 | 0.017 | 0 | none | - |
| 70 | 75 | 5.25 | success | nonfinite_convergence | - | - | 162.564 | 222.811 | 408.730 | 0.017 | 0 | none | - |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 30.322 | 60.283 | 72.085 | 2.179 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.179m exceeded limit=1.500m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 58.382 | 100.623 | 109.466 | 1.882 | 55.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.882m exceeded limit=1.500m |
| 80 | 15 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 101.138 | 167.873 | 244.349 | 1.619 | 8.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.619m exceeded limit=1.500m |
| 80 | 20 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 99.874 | 145.567 | 164.205 | 1.501 | 1.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.501m exceeded limit=1.500m |
| 80 | 25 | 2 | aborted | failed:track_limit_exceeded | - | - | 114.448 | 157.435 | 269.827 | 1.598 | 8.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.598m exceeded limit=1.500m |
| 80 | 30 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 157.582 | 341.448 | 383.589 | 1.642 | 15.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.642m exceeded limit=1.500m |
| 80 | 35 | 2.80 | success | nonfinite_convergence | - | - | 144.524 | 332.596 | 525.152 | 0.017 | 0.3 | none | - |
| 80 | 40 | 3.20 | aborted | failed:track_limit_exceeded | - | - | 131.050 | 188.872 | 268.523 | 1.611 | 5.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.611m exceeded limit=1.500m |
| 80 | 45 | 3.60 | success | nonfinite_convergence | - | - | 144.519 | 206.153 | 242.645 | 0.017 | 0 | none | - |
| 80 | 50 | 4 | success | nonfinite_convergence | - | - | 185.735 | 479.151 | 670.637 | 0.017 | 0 | none | - |
| 80 | 55 | 4.40 | success | nonfinite_convergence | - | - | 153.714 | 218.072 | 338.915 | 0.017 | 0 | none | - |
| 80 | 60 | 4.80 | aborted | failed:track_limit_exceeded | - | - | 186.391 | 709.140 | 803.984 | 1.522 | 1.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.522m exceeded limit=1.500m |
| 80 | 65 | 5.20 | success | nonfinite_convergence | - | - | 162.526 | 236.637 | 342.342 | 0.017 | 0 | none | - |
| 80 | 70 | 5.60 | success | nonfinite_convergence | - | - | 167.859 | 233.619 | 711.704 | 0.864 | 0.1 | none | - |
| 80 | 75 | 6 | success | nonfinite_convergence | - | - | 300.603 | 924.630 | 1108.638 | 0.017 | 0.0 | none | - |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 57.102 | 119.177 | 136.876 | 1.523 | 69.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.523m exceeded limit=1.500m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 103.496 | 137.723 | 145.213 | 2.006 | 79.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.006m exceeded limit=1.500m |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 109.500 | 179.779 | 205.415 | 1.557 | 2.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.557m exceeded limit=1.500m |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 136.864 | 210.068 | 216.339 | 1.580 | 2.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.580m exceeded limit=1.500m |
| 90 | 25 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 136.075 | 201.210 | 228.262 | 1.517 | 6.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.517m exceeded limit=1.500m |
| 90 | 30 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 122.143 | 163.787 | 208.450 | 1.553 | 4.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.553m exceeded limit=1.500m |
| 90 | 35 | 3.15 | success | nonfinite_convergence | - | - | 194.454 | 434.339 | 512.295 | 0.017 | 0 | none | - |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 154.167 | 268.302 | 281.478 | 1.673 | 5.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.673m exceeded limit=1.500m |
| 90 | 45 | 4.05 | success | nonfinite_convergence | - | - | 177.379 | 256.217 | 565.803 | 0.017 | 0 | none | - |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 225.420 | 467.610 | 610.745 | 1.516 | 1.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.516m exceeded limit=1.500m |
| 90 | 55 | 4.95 | aborted | failed:track_limit_exceeded | - | - | 143.756 | 260.227 | 347.402 | 1.507 | 1.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.507m exceeded limit=1.500m |
| 90 | 60 | 5.40 | success | nonfinite_convergence | - | - | 187.256 | 473.164 | 719.672 | 0.017 | 0 | none | - |
| 90 | 65 | 5.85 | success | nonfinite_convergence | - | - | 159.970 | 236.591 | 485.258 | 0.017 | 0 | none | - |
| 90 | 70 | 6.30 | success | nonfinite_convergence | - | - | 262.138 | 703.693 | 876.949 | 0.017 | 0 | none | - |
| 90 | 75 | 6.75 | success | nonfinite_convergence | - | - | 237.842 | 410.672 | 754.752 | 0.017 | 0 | none | - |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 46.477 | 106.371 | 109.100 | 1.566 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.566m exceeded limit=1.500m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 86.938 | 115.697 | 117.352 | 2.046 | 79.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.046m exceeded limit=1.500m |
| 100 | 15 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 115.387 | 159.241 | 176.586 | 1.664 | 3.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.664m exceeded limit=1.500m |
| 100 | 20 | 2 | aborted | failed:track_limit_exceeded | - | - | 132.249 | 174.665 | 205.612 | 1.569 | 4.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.569m exceeded limit=1.500m |
| 100 | 25 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 147.789 | 210.765 | 297.370 | 1.859 | 19.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.859m exceeded limit=1.500m |
| 100 | 30 | 3 | aborted | failed:track_limit_exceeded | - | - | 93.214 | 163.940 | 197.307 | 1.591 | 4.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.591m exceeded limit=1.500m |
| 100 | 35 | 3.50 | success | nonfinite_convergence | - | - | 160.113 | 242.519 | 272.699 | 0.017 | 0 | none | - |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 139.980 | 227.654 | 291.999 | 1.547 | 5.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.547m exceeded limit=1.500m |
| 100 | 45 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 173.422 | 230.510 | 256.199 | 1.540 | 0.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.540m exceeded limit=1.500m |
| 100 | 50 | 5 | success | nonfinite_convergence | - | - | 133.046 | 175.751 | 223.831 | 0.017 | 0 | none | - |
| 100 | 55 | 5.50 | success | nonfinite_convergence | - | - | 155.394 | 243.907 | 369.853 | 0.017 | 0 | none | - |
| 100 | 60 | 6 | success | nonfinite_convergence | - | - | 200.783 | 377.664 | 520.307 | 0.017 | 0 | none | - |
| 100 | 65 | 6.50 | success | nonfinite_convergence | - | - | 180.017 | 320.329 | 482.618 | 0.017 | 0 | none | - |
| 100 | 70 | 7 | success | nonfinite_convergence | - | - | 164.177 | 223.687 | 249.346 | 0.017 | 0 | none | - |
| 100 | 75 | 7.50 | success | nonfinite_convergence | - | - | 152.101 | 186.252 | 231.971 | 0.017 | 0 | none | - |
