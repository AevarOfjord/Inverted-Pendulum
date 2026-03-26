# Control-Interval Sweep Summary for 4 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 4 / 1 / 1
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 60 ms / H=15
- Feasibility context: feasible
- Control interval: 60 ms, Horizon: 15 (0.90 s)
- Score: 0
- Convergence time: 4.380 s
- Avg / P95 / Max solve: 3.852 / 9.461 / 13.458 ms
- Cart max displacement: 1.242 m
- Max force: 79.9 N

## Why This Won

- Ranked from 1 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 60 ms / H=15 with max solve time 13.458 ms.
- Smallest cart displacement among converged rows: 60 ms / H=15 with cart max 1.242 m.
- Feasible coverage is 0.007 of the explored grid; relaxed-feasible coverage is 0.007.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 60 ms / H=15 | feasible | 0 | 4.380 | 3.852 | 9.461 | 13.458 | 1.242 | 79.9 |

## Failure / Exclusion Breakdown

- `failed_run`: 146
- `nonfinite_convergence`: 3
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 1

## Best By Specialty

- Fastest convergence: 60 ms / H=15 (4.380 s)
- Lowest P95 solve time: 60 ms / H=15 (9.461 ms)
- Smallest cart displacement: 60 ms / H=15 (1.242 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=60 | nonfinite_convergence | - | - | 28.298 | 0.014 |
| 50 | 50 ms / H=5 | nonfinite_convergence | - | - | 12.053 | 1.500 |
| 60 | 60 ms / H=15 | feasible | 0 | 4.380 | 9.461 | 1.242 |
| 80 | 80 ms / H=25 | failed:track_limit_exceeded | - | 5.280 | 107.081 | 1.726 |
| 100 | 100 ms / H=20 | failed:track_limit_exceeded | - | 3 | 134.503 | 1.518 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 50 ms / H=5 | nonfinite_convergence | - | - | 12.053 | 1.500 |
| 15 | 60 ms / H=15 | feasible | 0 | 4.380 | 9.461 | 1.242 |
| 20 | 100 ms / H=20 | failed:track_limit_exceeded | - | 3 | 134.503 | 1.518 |
| 25 | 80 ms / H=25 | failed:track_limit_exceeded | - | 5.280 | 107.081 | 1.726 |
| 60 | 10 ms / H=60 | nonfinite_convergence | - | - | 28.298 | 0.014 |
| 70 | 10 ms / H=70 | nonfinite_convergence | - | - | 44.731 | 0.014 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 13.971 | 30.288 | 132.478 | 1.515 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.515m exceeded limit=1.500m |
| 10 | 10 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 11.924 | 19.881 | 45.028 | 1.540 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.540m exceeded limit=1.500m |
| 10 | 15 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 12.075 | 19.527 | 71.467 | 1.514 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.514m exceeded limit=1.500m |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 12.021 | 18.020 | 24.250 | 1.503 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.503m exceeded limit=1.500m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 26.698 | 60.551 | 63.648 | 1.566 | 74.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.566m exceeded limit=1.500m |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 16.225 | 26.513 | 51.274 | 1.584 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.584m exceeded limit=1.500m |
| 10 | 35 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 19.331 | 33.026 | 37.768 | 1.527 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.527m exceeded limit=1.500m |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 18.415 | 30.464 | 33.069 | 1.561 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.561m exceeded limit=1.500m |
| 10 | 45 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 26.373 | 52.600 | 128.620 | 1.518 | 11.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.518m exceeded limit=1.500m |
| 10 | 50 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 30.724 | 68.078 | 75.170 | 1.545 | 59.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.545m exceeded limit=1.500m |
| 10 | 55 | 0.55 | aborted | failed:slow_convergence | - | - | 20.201 | 30.121 | 54.226 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=5.39s exceeded cutoff=5.38s |
| 10 | 60 | 0.60 | success | nonfinite_convergence | - | - | 18.578 | 28.298 | 66.934 | 0.014 | 0 | none | - |
| 10 | 65 | 0.65 | aborted | failed:track_limit_exceeded | - | - | 36.260 | 112.487 | 135.946 | 1.512 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.512m exceeded limit=1.500m |
| 10 | 70 | 0.70 | success | nonfinite_convergence | - | - | 32.007 | 44.731 | 84.897 | 0.014 | 0 | none | - |
| 10 | 75 | 0.75 | aborted | failed:slow_convergence | - | - | 23.214 | 38.263 | 134.214 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=5.39s exceeded cutoff=5.38s |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 6.834 | 12.844 | 21.313 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=5.40s exceeded cutoff=5.38s |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 17.122 | 25.959 | 38.915 | 1.507 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.507m exceeded limit=1.500m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 18.690 | 29.557 | 34.921 | 1.695 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.695m exceeded limit=1.500m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 22.229 | 33.949 | 35.759 | 1.537 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.537m exceeded limit=1.500m |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 24.837 | 34.356 | 37.074 | 1.635 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.635m exceeded limit=1.500m |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 21.664 | 30.433 | 39.170 | 1.509 | 56.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.509m exceeded limit=1.500m |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 23.574 | 31.822 | 34.000 | 1.637 | 67.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.637m exceeded limit=1.500m |
| 20 | 40 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 30.045 | 46.571 | 56.470 | 1.543 | 34.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.543m exceeded limit=1.500m |
| 20 | 45 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 28.731 | 40.728 | 45.650 | 1.564 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.564m exceeded limit=1.500m |
| 20 | 50 | 1 | aborted | failed:track_limit_exceeded | - | - | 29.712 | 39.500 | 49.767 | 1.547 | 68.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.547m exceeded limit=1.500m |
| 20 | 55 | 1.10 | aborted | failed:track_limit_exceeded | - | - | 36.690 | 69.121 | 79.241 | 1.527 | 76.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.527m exceeded limit=1.500m |
| 20 | 60 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 33.725 | 47.249 | 64.448 | 1.588 | 69.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.588m exceeded limit=1.500m |
| 20 | 65 | 1.30 | aborted | failed:track_limit_exceeded | - | - | 31.544 | 54.781 | 57.780 | 1.597 | 41.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.597m exceeded limit=1.500m |
| 20 | 70 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 36.101 | 57.991 | 120.570 | 1.536 | 9.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.536m exceeded limit=1.500m |
| 20 | 75 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 57.682 | 154.565 | 258.596 | 1.568 | 20.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.568m exceeded limit=1.500m |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 21.100 | 56.466 | 106.727 | 1.572 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.572m exceeded limit=1.500m |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 16.836 | 29.934 | 48.315 | 1.810 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.810m exceeded limit=1.500m |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 17.200 | 33.666 | 37.104 | 1.679 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.679m exceeded limit=1.500m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 21.602 | 34.520 | 35.910 | 1.549 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.549m exceeded limit=1.500m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 30.456 | 41.373 | 61.931 | 1.671 | 60.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.671m exceeded limit=1.500m |
| 30 | 30 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 30.659 | 49.806 | 53.358 | 1.556 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.556m exceeded limit=1.500m |
| 30 | 35 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 33.924 | 45.170 | 53.233 | 1.787 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.787m exceeded limit=1.500m |
| 30 | 40 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 41.029 | 53.903 | 60.821 | 1.679 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.679m exceeded limit=1.500m |
| 30 | 45 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 41.958 | 64.376 | 74.819 | 1.522 | 20.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.522m exceeded limit=1.500m |
| 30 | 50 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 39.649 | 54.504 | 56.084 | 1.681 | 66.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.681m exceeded limit=1.500m |
| 30 | 55 | 1.65 | aborted | failed:track_limit_exceeded | - | - | 46.680 | 68.047 | 85.045 | 1.647 | 46.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.647m exceeded limit=1.500m |
| 30 | 60 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 41.349 | 63.623 | 72.264 | 1.518 | 9.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.518m exceeded limit=1.500m |
| 30 | 65 | 1.95 | aborted | failed:track_limit_exceeded | - | - | 37.845 | 46.265 | 54.216 | 1.540 | 36.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.540m exceeded limit=1.500m |
| 30 | 70 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 47.923 | 65.346 | 114.993 | 1.502 | 34.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.502m exceeded limit=1.500m |
| 30 | 75 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 47.016 | 68.753 | 80.957 | 1.564 | 12.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.564m exceeded limit=1.500m |
| 40 | 5 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 7.713 | 11.277 | 15.987 | 1.624 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.624m exceeded limit=1.500m |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 24.260 | 40.870 | 48.877 | 1.971 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.971m exceeded limit=1.500m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 26.411 | 44.188 | 48.412 | 1.749 | 41.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.749m exceeded limit=1.500m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 39.232 | 56.639 | 58.047 | 1.560 | 78.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.560m exceeded limit=1.500m |
| 40 | 25 | 1 | aborted | failed:track_limit_exceeded | - | - | 42.747 | 55.054 | 69.694 | 1.582 | 27.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.582m exceeded limit=1.500m |
| 40 | 30 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 45.900 | 69.534 | 75.741 | 1.554 | 30.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.554m exceeded limit=1.500m |
| 40 | 35 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 54.281 | 74.943 | 80.380 | 1.732 | 26.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.732m exceeded limit=1.500m |
| 40 | 40 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 52.654 | 74.298 | 83.753 | 1.531 | 15.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.531m exceeded limit=1.500m |
| 40 | 45 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 53.277 | 72.078 | 78.406 | 1.563 | 41.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.563m exceeded limit=1.500m |
| 40 | 50 | 2 | aborted | failed:track_limit_exceeded | - | - | 68.395 | 95.533 | 242.706 | 1.517 | 1.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.517m exceeded limit=1.500m |
| 40 | 55 | 2.20 | aborted | failed:track_limit_exceeded | - | - | 59.087 | 82.594 | 93.446 | 1.658 | 40.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.658m exceeded limit=1.500m |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 64.800 | 92.401 | 113.850 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=5.40s exceeded cutoff=5.38s |
| 40 | 65 | 2.60 | aborted | failed:track_limit_exceeded | - | - | 61.472 | 81.795 | 110.798 | 1.573 | 24.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.573m exceeded limit=1.500m |
| 40 | 70 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 73.130 | 117.121 | 137.323 | 1.631 | 35.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.631m exceeded limit=1.500m |
| 40 | 75 | 3 | aborted | failed:track_limit_exceeded | - | - | 78.357 | 170.481 | 173.653 | 1.793 | 48.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.793m exceeded limit=1.500m |
| 50 | 5 | 0.25 | success | nonfinite_convergence | - | - | 8.127 | 12.053 | 16.947 | 1.500 | 80 | none | - |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 39.850 | 53.391 | 54.354 | 1.731 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.731m exceeded limit=1.500m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 36.502 | 58.729 | 65.618 | 1.745 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.745m exceeded limit=1.500m |
| 50 | 20 | 1 | aborted | failed:track_limit_exceeded | - | - | 29.677 | 56.520 | 64.066 | 1.960 | 50.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.960m exceeded limit=1.500m |
| 50 | 25 | 1.25 | aborted | failed:track_limit_exceeded | - | - | 47.186 | 68.318 | 81.857 | 1.553 | 42.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.553m exceeded limit=1.500m |
| 50 | 30 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 61.422 | 90.472 | 100.904 | 1.656 | 56.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.656m exceeded limit=1.500m |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 60.816 | 80.027 | 123.560 | 1.765 | 42.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.765m exceeded limit=1.500m |
| 50 | 40 | 2 | aborted | failed:track_limit_exceeded | - | - | 58.919 | 75.834 | 81.453 | 1.683 | 51.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.683m exceeded limit=1.500m |
| 50 | 45 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 65.308 | 86.388 | 132.643 | 1.606 | 15.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.606m exceeded limit=1.500m |
| 50 | 50 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 68.346 | 103.564 | 140.951 | 1.648 | 19.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.648m exceeded limit=1.500m |
| 50 | 55 | 2.75 | aborted | failed:track_limit_exceeded | - | - | 69.881 | 97.932 | 106.721 | 1.616 | 17.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.616m exceeded limit=1.500m |
| 50 | 60 | 3 | aborted | failed:track_limit_exceeded | - | - | 83.034 | 133.131 | 157.962 | 1.677 | 28.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.677m exceeded limit=1.500m |
| 50 | 65 | 3.25 | aborted | failed:track_limit_exceeded | - | - | 84.283 | 117.728 | 119.589 | 1.728 | 37.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.728m exceeded limit=1.500m |
| 50 | 70 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 77.096 | 112.623 | 128.231 | 1.512 | 41.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.512m exceeded limit=1.500m |
| 50 | 75 | 3.75 | aborted | failed:track_limit_exceeded | - | - | 77.855 | 125.587 | 167.122 | 1.674 | 50.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.674m exceeded limit=1.500m |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 14.194 | 29.942 | 44.471 | 1.604 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.604m exceeded limit=1.500m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 42.216 | 67.007 | 76.150 | 1.886 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.886m exceeded limit=1.500m |
| 60 | 15 | 0.90 | success | feasible | 0 | 4.380 | 3.852 | 9.461 | 13.458 | 1.242 | 79.9 | none | - |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 42.832 | 74.394 | 91.354 | 1.797 | 57.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.797m exceeded limit=1.500m |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 53.370 | 85.952 | 87.003 | 2.199 | 71.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.199m exceeded limit=1.500m |
| 60 | 30 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 74.561 | 105.882 | 114.203 | 1.828 | 37.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.828m exceeded limit=1.500m |
| 60 | 35 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 62.631 | 68.979 | 69.199 | 1.803 | 51.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.803m exceeded limit=1.500m |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 80.653 | 106.389 | 156.728 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=5.40s exceeded cutoff=5.38s |
| 60 | 45 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 78.985 | 109.263 | 130.673 | 1.792 | 48.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.792m exceeded limit=1.500m |
| 60 | 50 | 3 | aborted | failed:track_limit_exceeded | - | - | 68.638 | 80.530 | 83.585 | 1.534 | 41.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.534m exceeded limit=1.500m |
| 60 | 55 | 3.30 | aborted | failed:track_limit_exceeded | - | - | 81.080 | 110.521 | 192.565 | 1.555 | 6.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.555m exceeded limit=1.500m |
| 60 | 60 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 87.335 | 103.060 | 108.210 | 1.749 | 34.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.749m exceeded limit=1.500m |
| 60 | 65 | 3.90 | aborted | failed:track_limit_exceeded | - | - | 96.125 | 153.388 | 163.207 | 1.547 | 29.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.547m exceeded limit=1.500m |
| 60 | 70 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 90.162 | 121.993 | 145.176 | 1.657 | 33.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.657m exceeded limit=1.500m |
| 60 | 75 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 92.214 | 143.067 | 157.927 | 1.627 | 7.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.627m exceeded limit=1.500m |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 22.488 | 44.075 | 50.139 | 1.573 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.573m exceeded limit=1.500m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 46.963 | 68.211 | 81.432 | 1.640 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.640m exceeded limit=1.500m |
| 70 | 15 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 48.980 | 84.174 | 90.601 | 1.669 | 58.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.669m exceeded limit=1.500m |
| 70 | 20 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 78.892 | 92.039 | 96.489 | 1.533 | 17.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.533m exceeded limit=1.500m |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 70.117 | 99.670 | 100.606 | 2.023 | 35.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.023m exceeded limit=1.500m |
| 70 | 30 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 86.595 | 146.452 | 174.632 | 1.701 | 19.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.701m exceeded limit=1.500m |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 83.849 | 117.409 | 142.906 | 1.580 | 8.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.580m exceeded limit=1.500m |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 98.033 | 133.242 | 165.602 | 0.163 | 1.3 | slow_convergence | early_abort_slow_convergence: sim_time=5.39s exceeded cutoff=5.38s |
| 70 | 45 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 99.019 | 140.438 | 152.440 | 1.775 | 34.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.775m exceeded limit=1.500m |
| 70 | 50 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 97.215 | 131.539 | 149.855 | 1.717 | 49.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.717m exceeded limit=1.500m |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 100.437 | 128.361 | 166.053 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=5.39s exceeded cutoff=5.38s |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 94.896 | 130.915 | 197.909 | 1.530 | 42.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.530m exceeded limit=1.500m |
| 70 | 65 | 4.55 | aborted | failed:track_limit_exceeded | - | - | 104.732 | 170.508 | 176.283 | 1.741 | 49.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.741m exceeded limit=1.500m |
| 70 | 70 | 4.90 | aborted | failed:track_limit_exceeded | - | - | 103.891 | 146.981 | 219.077 | 1.683 | 32.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.683m exceeded limit=1.500m |
| 70 | 75 | 5.25 | aborted | failed:track_limit_exceeded | - | - | 194.081 | 347.798 | 381.646 | 1.555 | 8.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.555m exceeded limit=1.500m |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 23.962 | 38.435 | 46.586 | 1.721 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.721m exceeded limit=1.500m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 41.212 | 70.901 | 78.746 | 1.681 | 77.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.681m exceeded limit=1.500m |
| 80 | 15 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 75.586 | 96.085 | 101.330 | 1.601 | 50.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.601m exceeded limit=1.500m |
| 80 | 20 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 80.412 | 96.651 | 101.813 | 1.590 | 45.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.590m exceeded limit=1.500m |
| 80 | 25 | 2 | aborted | failed:track_limit_exceeded | - | 5.280 | 74.787 | 107.081 | 175.936 | 1.726 | 43.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.726m exceeded limit=1.500m |
| 80 | 30 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 89.909 | 121.224 | 134.690 | 1.688 | 38.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.688m exceeded limit=1.500m |
| 80 | 35 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 90.810 | 151.695 | 162.499 | 1.545 | 3.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.545m exceeded limit=1.500m |
| 80 | 40 | 3.20 | aborted | failed:track_limit_exceeded | - | - | 111.151 | 173.806 | 263.804 | 1.521 | 8.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.521m exceeded limit=1.500m |
| 80 | 45 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 108.398 | 169.599 | 229.271 | 1.628 | 22.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.628m exceeded limit=1.500m |
| 80 | 50 | 4 | aborted | failed:track_limit_exceeded | - | - | 115.082 | 157.677 | 195.967 | 1.638 | 24.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.638m exceeded limit=1.500m |
| 80 | 55 | 4.40 | aborted | failed:track_limit_exceeded | - | - | 147.465 | 286.412 | 361.298 | 1.511 | 33.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.511m exceeded limit=1.500m |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 212.928 | 377.109 | 390.996 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.38s |
| 80 | 65 | 5.20 | aborted | failed:track_limit_exceeded | - | - | 121.799 | 174.608 | 180.803 | 1.589 | 10.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.589m exceeded limit=1.500m |
| 80 | 70 | 5.60 | aborted | failed:track_limit_exceeded | - | - | 99.705 | 130.134 | 138.610 | 1.993 | 31.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.993m exceeded limit=1.500m |
| 80 | 75 | 6 | aborted | failed:track_limit_exceeded | - | - | 112.351 | 163.771 | 170.327 | 1.611 | 24.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.611m exceeded limit=1.500m |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 52.401 | 118.746 | 133.783 | 1.512 | 71.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.512m exceeded limit=1.500m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 44.282 | 99.498 | 99.869 | 2.159 | 23.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.159m exceeded limit=1.500m |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 72.869 | 129.282 | 135.439 | 1.959 | 36.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.959m exceeded limit=1.500m |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 88.986 | 135.048 | 159.699 | 2.007 | 26.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.007m exceeded limit=1.500m |
| 90 | 25 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 108.669 | 152.382 | 164.261 | 1.503 | 6.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.503m exceeded limit=1.500m |
| 90 | 30 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 105.846 | 122.402 | 122.594 | 1.790 | 12.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.790m exceeded limit=1.500m |
| 90 | 35 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 94.612 | 112.895 | 115.901 | 1.814 | 16.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.814m exceeded limit=1.500m |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 110.233 | 153.809 | 175.151 | 1.533 | 0.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.533m exceeded limit=1.500m |
| 90 | 45 | 4.05 | aborted | failed:slow_convergence | - | - | 125.871 | 168.288 | 203.289 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=5.40s exceeded cutoff=5.38s |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 139.238 | 202.189 | 214.880 | 1.971 | 24.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.971m exceeded limit=1.500m |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 132.046 | 168.478 | 254.078 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=5.49s exceeded cutoff=5.38s |
| 90 | 60 | 5.40 | aborted | failed:track_limit_exceeded | - | - | 168.793 | 337.336 | 386.445 | 1.683 | 29.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.683m exceeded limit=1.500m |
| 90 | 65 | 5.85 | aborted | failed:slow_convergence | - | - | 138.265 | 165.941 | 221.650 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=5.40s exceeded cutoff=5.38s |
| 90 | 70 | 6.30 | aborted | failed:track_limit_exceeded | - | - | 140.069 | 186.788 | 212.957 | 1.548 | 18.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.548m exceeded limit=1.500m |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 156.752 | 193.577 | 497.629 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=5.40s exceeded cutoff=5.38s |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 25.751 | 56.631 | 70.899 | 2.072 | 52.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.072m exceeded limit=1.500m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 76.538 | 102.807 | 103.737 | 1.884 | 38.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.884m exceeded limit=1.500m |
| 100 | 15 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 75.061 | 119.355 | 131.159 | 1.857 | 15.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.857m exceeded limit=1.500m |
| 100 | 20 | 2 | aborted | failed:track_limit_exceeded | - | 3 | 84.259 | 134.503 | 167.703 | 1.518 | 35.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.518m exceeded limit=1.500m |
| 100 | 25 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 111.817 | 154.037 | 177.158 | 1.654 | 24.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.654m exceeded limit=1.500m |
| 100 | 30 | 3 | aborted | failed:track_limit_exceeded | - | - | 89.935 | 148.380 | 172.053 | 1.699 | 14.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.699m exceeded limit=1.500m |
| 100 | 35 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 128.956 | 184.460 | 202.550 | 2.004 | 20.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.004m exceeded limit=1.500m |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 137.090 | 174.100 | 174.521 | 1.725 | 5.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.725m exceeded limit=1.500m |
| 100 | 45 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 159.746 | 263.508 | 300.327 | 1.812 | 13.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.812m exceeded limit=1.500m |
| 100 | 50 | 5 | aborted | failed:track_limit_exceeded | - | - | 141.049 | 209.550 | 215.126 | 1.504 | 20.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.504m exceeded limit=1.500m |
| 100 | 55 | 5.50 | aborted | failed:slow_convergence | - | - | 137.483 | 198.312 | 253.864 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=5.40s exceeded cutoff=5.38s |
| 100 | 60 | 6 | aborted | failed:slow_convergence | - | - | 141.719 | 169.435 | 202.457 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=5.40s exceeded cutoff=5.38s |
| 100 | 65 | 6.50 | aborted | failed:slow_convergence | - | - | 154.548 | 204.989 | 229.637 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=5.40s exceeded cutoff=5.38s |
| 100 | 70 | 7 | aborted | failed:track_limit_exceeded | - | - | 127.822 | 189.462 | 227.234 | 1.714 | 5.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.714m exceeded limit=1.500m |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 163.886 | 228.278 | 284.995 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=5.40s exceeded cutoff=5.38s |
