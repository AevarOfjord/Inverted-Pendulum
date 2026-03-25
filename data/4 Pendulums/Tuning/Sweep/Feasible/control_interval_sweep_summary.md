# Control-Interval Sweep Summary for 4 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 3 / 2 / 2
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 50 ms / H=20
- Feasibility context: feasible
- Control interval: 50 ms, Horizon: 20 (1 s)
- Score: 0.300
- Convergence time: 1.800 s
- Avg / P95 / Max solve: 6.947 / 22.186 / 41.087 ms
- Cart max displacement: 0.776 m
- Max force: 59.9 N

## Why This Won

- Ranked from 2 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 50 ms / H=20 with max solve time 41.087 ms.
- Smallest cart displacement among converged rows: 70 ms / H=15 with cart max 0.628 m.
- Feasible coverage is 0.013 of the explored grid; relaxed-feasible coverage is 0.013.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 ms / H=20 | feasible | 0.300 | 1.800 | 6.947 | 22.186 | 41.087 | 0.776 | 59.9 |
| 2 | 70 ms / H=15 | feasible | 0.700 | 3.360 | 6.780 | 15.176 | 69.929 | 0.628 | 60.8 |

## Failure / Exclusion Breakdown

- `failed_run`: 147
- `nonfinite_convergence`: 1
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 2

## Best By Specialty

- Fastest convergence: 50 ms / H=20 (1.800 s)
- Lowest P95 solve time: 70 ms / H=15 (15.176 ms)
- Smallest cart displacement: 70 ms / H=15 (0.628 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=75 | nonfinite_convergence | - | - | 47.749 | 0.014 |
| 50 | 50 ms / H=20 | feasible | 0.300 | 1.800 | 22.186 | 0.776 |
| 70 | 70 ms / H=15 | feasible | 0.700 | 3.360 | 15.176 | 0.628 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 15 | 70 ms / H=15 | feasible | 0.700 | 3.360 | 15.176 | 0.628 |
| 20 | 50 ms / H=20 | feasible | 0.300 | 1.800 | 22.186 | 0.776 |
| 75 | 10 ms / H=75 | nonfinite_convergence | - | - | 47.749 | 0.014 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 5.278 | 9.170 | 23.163 | 1.511 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.511m exceeded limit=1.500m |
| 10 | 10 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 10.849 | 20.031 | 84.380 | 1.508 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.508m exceeded limit=1.500m |
| 10 | 15 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 11.304 | 17.503 | 56.987 | 1.528 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.528m exceeded limit=1.500m |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 37.425 | 108.937 | 216.532 | 1.531 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.531m exceeded limit=1.500m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 16.931 | 30.458 | 40.049 | 1.541 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.541m exceeded limit=1.500m |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 22.122 | 61.249 | 103.840 | 1.528 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.528m exceeded limit=1.500m |
| 10 | 35 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 19.214 | 41.155 | 52.289 | 1.521 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.521m exceeded limit=1.500m |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 31.485 | 71.613 | 183.730 | 1.564 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.564m exceeded limit=1.500m |
| 10 | 45 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 19.754 | 41.394 | 49.325 | 1.563 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.563m exceeded limit=1.500m |
| 10 | 50 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 20.247 | 45.312 | 53.448 | 1.527 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.527m exceeded limit=1.500m |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 61.412 | 166.200 | 229.735 | 1.513 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.513m exceeded limit=1.500m |
| 10 | 60 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 38.709 | 122.890 | 201.344 | 1.533 | 63.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.533m exceeded limit=1.500m |
| 10 | 65 | 0.65 | aborted | failed:track_limit_exceeded | - | - | 27.039 | 58.436 | 74.131 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 70 | 0.70 | aborted | failed:slow_convergence | - | - | 15.598 | 30.004 | 92.634 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=2.91s exceeded cutoff=2.90s |
| 10 | 75 | 0.75 | success | nonfinite_convergence | - | - | 26.066 | 47.749 | 227.333 | 0.014 | 0 | none | - |
| 20 | 5 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 22.374 | 56.123 | 123.854 | 1.507 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.507m exceeded limit=1.500m |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 24.377 | 55.638 | 81.891 | 1.630 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.630m exceeded limit=1.500m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 15.941 | 22.000 | 25.095 | 1.502 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.502m exceeded limit=1.500m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 18.944 | 26.744 | 34.053 | 1.584 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.584m exceeded limit=1.500m |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 23.422 | 33.341 | 42.184 | 1.501 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.501m exceeded limit=1.500m |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 25.615 | 48.851 | 94.584 | 1.583 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.583m exceeded limit=1.500m |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 20.947 | 42.041 | 103.575 | 1.521 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.521m exceeded limit=1.500m |
| 20 | 40 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 24.773 | 36.887 | 66.115 | 1.728 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.728m exceeded limit=1.500m |
| 20 | 45 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 56.446 | 157.887 | 184.976 | 1.705 | 72.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.705m exceeded limit=1.500m |
| 20 | 50 | 1 | aborted | failed:track_limit_exceeded | - | - | 26.815 | 35.415 | 48.662 | 1.511 | 68.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.511m exceeded limit=1.500m |
| 20 | 55 | 1.10 | aborted | failed:track_limit_exceeded | - | - | 36.154 | 57.258 | 70.884 | 1.582 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.582m exceeded limit=1.500m |
| 20 | 60 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 28.282 | 51.005 | 58.755 | 1.569 | 76.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.569m exceeded limit=1.500m |
| 20 | 65 | 1.30 | aborted | failed:track_limit_exceeded | - | - | 51.609 | 136.966 | 332.779 | 1.571 | 21.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.571m exceeded limit=1.500m |
| 20 | 70 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 37.066 | 62.509 | 67.759 | 1.617 | 35.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.617m exceeded limit=1.500m |
| 20 | 75 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 25.379 | 40.092 | 72.918 | 1.573 | 44.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.573m exceeded limit=1.500m |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 7.051 | 16.935 | 29.293 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 14.520 | 30.609 | 38.931 | 1.513 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.513m exceeded limit=1.500m |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 38.735 | 65.759 | 77.926 | 1.575 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.575m exceeded limit=1.500m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 23.601 | 36.858 | 44.571 | 1.525 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.525m exceeded limit=1.500m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 20.753 | 37.019 | 124.413 | 1.571 | 75.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.571m exceeded limit=1.500m |
| 30 | 30 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 55.168 | 105.521 | 119.186 | 1.691 | 67.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.691m exceeded limit=1.500m |
| 30 | 35 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 38.094 | 63.119 | 100.374 | 1.561 | 59.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.561m exceeded limit=1.500m |
| 30 | 40 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 31.039 | 55.262 | 116.373 | 1.733 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.733m exceeded limit=1.500m |
| 30 | 45 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 53.926 | 126.368 | 141.280 | 1.843 | 45.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.843m exceeded limit=1.500m |
| 30 | 50 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 38.829 | 52.469 | 150.791 | 1.512 | 79.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.512m exceeded limit=1.500m |
| 30 | 55 | 1.65 | aborted | failed:track_limit_exceeded | - | - | 46.808 | 89.378 | 212.283 | 1.653 | 42.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.653m exceeded limit=1.500m |
| 30 | 60 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 39.707 | 51.418 | 55.224 | 1.567 | 47.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.567m exceeded limit=1.500m |
| 30 | 65 | 1.95 | aborted | failed:track_limit_exceeded | - | - | 71.270 | 158.862 | 239.797 | 1.629 | 17.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.629m exceeded limit=1.500m |
| 30 | 70 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 42.432 | 68.203 | 102.491 | 1.712 | 41.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.712m exceeded limit=1.500m |
| 30 | 75 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 41.071 | 59.574 | 103.420 | 1.645 | 77.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.645m exceeded limit=1.500m |
| 40 | 5 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 18.649 | 50.286 | 85.369 | 1.500 | 78.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 37.976 | 74.675 | 82.361 | 1.678 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.678m exceeded limit=1.500m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 26.451 | 47.110 | 49.544 | 1.511 | 75.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.511m exceeded limit=1.500m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 30.551 | 46.722 | 49.903 | 1.865 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.865m exceeded limit=1.500m |
| 40 | 25 | 1 | aborted | failed:track_limit_exceeded | - | - | 37.305 | 67.653 | 78.510 | 1.617 | 78.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.617m exceeded limit=1.500m |
| 40 | 30 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 34.490 | 46.768 | 50.035 | 1.741 | 67.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.741m exceeded limit=1.500m |
| 40 | 35 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 49.274 | 82.106 | 139.201 | 1.705 | 35.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.705m exceeded limit=1.500m |
| 40 | 40 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 51.432 | 73.129 | 79.822 | 1.550 | 42.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.550m exceeded limit=1.500m |
| 40 | 45 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 62.881 | 129.853 | 157.312 | 1.509 | 49.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.509m exceeded limit=1.500m |
| 40 | 50 | 2 | aborted | failed:track_limit_exceeded | - | - | 64.060 | 92.135 | 96.664 | 1.565 | 41.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.565m exceeded limit=1.500m |
| 40 | 55 | 2.20 | aborted | failed:track_limit_exceeded | - | - | 54.065 | 72.312 | 73.186 | 1.758 | 38.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.758m exceeded limit=1.500m |
| 40 | 60 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 59.365 | 90.689 | 110.045 | 1.848 | 36.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.848m exceeded limit=1.500m |
| 40 | 65 | 2.60 | aborted | failed:track_limit_exceeded | - | - | 60.797 | 91.626 | 114.943 | 1.665 | 52.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.665m exceeded limit=1.500m |
| 40 | 70 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 61.046 | 97.709 | 100.151 | 1.669 | 16.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.669m exceeded limit=1.500m |
| 40 | 75 | 3 | aborted | failed:track_limit_exceeded | - | - | 76.407 | 151.275 | 313.476 | 1.531 | 22.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.531m exceeded limit=1.500m |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 12.191 | 25.598 | 54.425 | 1.500 | 66.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 35.922 | 75.591 | 79.702 | 1.731 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.731m exceeded limit=1.500m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 31.035 | 60.440 | 99.234 | 1.625 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.625m exceeded limit=1.500m |
| 50 | 20 | 1 | success | feasible | 0.300 | 1.800 | 6.947 | 22.186 | 41.087 | 0.776 | 59.9 | none | - |
| 50 | 25 | 1.25 | aborted | failed:track_limit_exceeded | - | - | 54.448 | 69.338 | 72.391 | 1.718 | 47.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.718m exceeded limit=1.500m |
| 50 | 30 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 92.256 | 175.017 | 277.985 | 1.561 | 8.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.561m exceeded limit=1.500m |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 63.267 | 85.030 | 100.707 | 1.590 | 44.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.590m exceeded limit=1.500m |
| 50 | 40 | 2 | aborted | failed:track_limit_exceeded | - | - | 61.603 | 93.339 | 106.648 | 1.519 | 39.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.519m exceeded limit=1.500m |
| 50 | 45 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 98.264 | 168.371 | 194.123 | 1.752 | 50.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.752m exceeded limit=1.500m |
| 50 | 50 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 75.258 | 156.660 | 190.076 | 1.532 | 0.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.532m exceeded limit=1.500m |
| 50 | 55 | 2.75 | aborted | failed:track_limit_exceeded | - | - | 73.267 | 124.308 | 194.924 | 1.533 | 26.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.533m exceeded limit=1.500m |
| 50 | 60 | 3 | aborted | failed:track_limit_exceeded | - | - | 102.973 | 175.920 | 187.030 | 1.660 | 16.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.660m exceeded limit=1.500m |
| 50 | 65 | 3.25 | aborted | failed:track_limit_exceeded | - | - | 60.073 | 72.901 | 98.305 | 1.566 | 33.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.566m exceeded limit=1.500m |
| 50 | 70 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 80.116 | 137.878 | 162.090 | 1.577 | 43.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.577m exceeded limit=1.500m |
| 50 | 75 | 3.75 | aborted | failed:track_limit_exceeded | - | - | 78.866 | 121.267 | 152.049 | 1.871 | 53.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.871m exceeded limit=1.500m |
| 60 | 5 | 0.30 | aborted | failed:slow_convergence | - | - | 10.215 | 21.168 | 24.190 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.90s |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 29.458 | 70.754 | 101.701 | 1.816 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.816m exceeded limit=1.500m |
| 60 | 15 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 52.496 | 122.512 | 124.133 | 1.678 | 61.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.678m exceeded limit=1.500m |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 73.619 | 108.899 | 109.945 | 1.686 | 68.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.686m exceeded limit=1.500m |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 74.194 | 136.649 | 137.901 | 2.046 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.046m exceeded limit=1.500m |
| 60 | 30 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 51.999 | 71.105 | 91.639 | 1.773 | 41.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.773m exceeded limit=1.500m |
| 60 | 35 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 62.721 | 79.570 | 82.152 | 1.722 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.722m exceeded limit=1.500m |
| 60 | 40 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 67.562 | 94.301 | 103.306 | 2.232 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.232m exceeded limit=1.500m |
| 60 | 45 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 76.294 | 101.573 | 226.803 | 1.612 | 18.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.612m exceeded limit=1.500m |
| 60 | 50 | 3 | aborted | failed:track_limit_exceeded | - | - | 84.122 | 150.448 | 196.936 | 1.921 | 38.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.921m exceeded limit=1.500m |
| 60 | 55 | 3.30 | aborted | failed:track_limit_exceeded | - | - | 76.046 | 120.907 | 222.401 | 1.535 | 1.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.535m exceeded limit=1.500m |
| 60 | 60 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 72.549 | 86.669 | 87.534 | 1.913 | 38.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.913m exceeded limit=1.500m |
| 60 | 65 | 3.90 | aborted | failed:track_limit_exceeded | - | - | 66.152 | 86.469 | 124.834 | 1.584 | 20.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.584m exceeded limit=1.500m |
| 60 | 70 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 84.735 | 110.095 | 111.374 | 1.827 | 30.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.827m exceeded limit=1.500m |
| 60 | 75 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 82.573 | 123.830 | 223.040 | 1.677 | 11.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.677m exceeded limit=1.500m |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 18.688 | 37.184 | 52.704 | 1.573 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.573m exceeded limit=1.500m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 61.811 | 108.257 | 122.507 | 1.616 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.616m exceeded limit=1.500m |
| 70 | 15 | 1.05 | success | feasible | 0.700 | 3.360 | 6.780 | 15.176 | 69.929 | 0.628 | 60.8 | none | - |
| 70 | 20 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 67.604 | 90.057 | 99.502 | 1.801 | 35.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.801m exceeded limit=1.500m |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 81.780 | 105.129 | 107.265 | 1.582 | 61.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.582m exceeded limit=1.500m |
| 70 | 30 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 82.665 | 102.715 | 140.177 | 1.893 | 54.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.893m exceeded limit=1.500m |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 72.595 | 169.092 | 299.679 | 1.547 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.547m exceeded limit=1.500m |
| 70 | 40 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 91.657 | 136.286 | 141.978 | 1.858 | 20.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.858m exceeded limit=1.500m |
| 70 | 45 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 101.170 | 159.430 | 203.758 | 1.795 | 26.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.795m exceeded limit=1.500m |
| 70 | 50 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 100.592 | 146.260 | 200.502 | 1.598 | 47.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.598m exceeded limit=1.500m |
| 70 | 55 | 3.85 | aborted | failed:track_limit_exceeded | - | - | 85.741 | 175.653 | 176.625 | 1.575 | 40.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.575m exceeded limit=1.500m |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 100.392 | 150.717 | 160.964 | 1.510 | 9.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.510m exceeded limit=1.500m |
| 70 | 65 | 4.55 | aborted | failed:track_limit_exceeded | - | - | 100.481 | 133.678 | 137.698 | 1.687 | 24.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.687m exceeded limit=1.500m |
| 70 | 70 | 4.90 | aborted | failed:track_limit_exceeded | - | - | 110.031 | 155.660 | 165.223 | 1.670 | 33.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.670m exceeded limit=1.500m |
| 70 | 75 | 5.25 | aborted | failed:track_limit_exceeded | - | - | 111.030 | 136.254 | 138.110 | 1.633 | 32.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.633m exceeded limit=1.500m |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 20.046 | 33.325 | 44.714 | 1.721 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.721m exceeded limit=1.500m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 32.399 | 70.510 | 79.400 | 1.681 | 77.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.681m exceeded limit=1.500m |
| 80 | 15 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 53.592 | 93.472 | 172.528 | 1.525 | 50.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.525m exceeded limit=1.500m |
| 80 | 20 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 64.218 | 99.204 | 106.023 | 1.789 | 46.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.789m exceeded limit=1.500m |
| 80 | 25 | 2 | aborted | failed:track_limit_exceeded | - | - | 51.632 | 88.020 | 95.001 | 1.715 | 44.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.715m exceeded limit=1.500m |
| 80 | 30 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 93.064 | 121.157 | 124.513 | 1.681 | 41.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.681m exceeded limit=1.500m |
| 80 | 35 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 90.717 | 113.241 | 125.425 | 1.756 | 40.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.756m exceeded limit=1.500m |
| 80 | 40 | 3.20 | aborted | failed:track_limit_exceeded | - | - | 136.517 | 215.145 | 265.009 | 1.812 | 15.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.812m exceeded limit=1.500m |
| 80 | 45 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 100.511 | 133.454 | 206.189 | 1.548 | 13.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.548m exceeded limit=1.500m |
| 80 | 50 | 4 | aborted | failed:track_limit_exceeded | - | - | 130.730 | 234.902 | 290.543 | 1.574 | 28.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.574m exceeded limit=1.500m |
| 80 | 55 | 4.40 | aborted | failed:track_limit_exceeded | - | - | 137.950 | 216.766 | 249.041 | 1.540 | 29.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.540m exceeded limit=1.500m |
| 80 | 60 | 4.80 | aborted | failed:track_limit_exceeded | - | - | 116.585 | 214.459 | 259.287 | 1.655 | 18.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.655m exceeded limit=1.500m |
| 80 | 65 | 5.20 | aborted | failed:track_limit_exceeded | - | - | 112.269 | 169.095 | 179.672 | 1.742 | 23.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.742m exceeded limit=1.500m |
| 80 | 70 | 5.60 | aborted | failed:slow_convergence | - | - | 154.113 | 212.854 | 326.449 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.90s |
| 80 | 75 | 6 | aborted | failed:track_limit_exceeded | - | - | 166.090 | 277.404 | 337.229 | 1.630 | 47.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.630m exceeded limit=1.500m |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 23.636 | 32.680 | 37.884 | 2.416 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.416m exceeded limit=1.500m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 56.407 | 107.794 | 123.290 | 2.371 | 78.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.371m exceeded limit=1.500m |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 105.825 | 158.835 | 161.287 | 1.645 | 8.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.645m exceeded limit=1.500m |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 81.129 | 105.086 | 111.605 | 1.664 | 26.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.664m exceeded limit=1.500m |
| 90 | 25 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 128.619 | 247.005 | 267.367 | 1.544 | 27.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.544m exceeded limit=1.500m |
| 90 | 30 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 110.939 | 136.538 | 143.009 | 1.530 | 6.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.530m exceeded limit=1.500m |
| 90 | 35 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 80.374 | 101.392 | 103.230 | 1.500 | 29.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 119.379 | 166.143 | 192.459 | 1.583 | 16.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.583m exceeded limit=1.500m |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 129.406 | 233.379 | 257.758 | 1.724 | 29.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.724m exceeded limit=1.500m |
| 90 | 50 | 4.50 | aborted | failed:slow_convergence | - | - | 102.134 | 169.789 | 179.331 | 0.517 | 1.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.90s |
| 90 | 55 | 4.95 | aborted | failed:track_limit_exceeded | - | - | 96.614 | 123.039 | 131.434 | 1.872 | 35.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.872m exceeded limit=1.500m |
| 90 | 60 | 5.40 | aborted | failed:track_limit_exceeded | - | - | 208.133 | 377.365 | 413.760 | 1.740 | 44.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.740m exceeded limit=1.500m |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 150.723 | 280.281 | 550.093 | 1.772 | 21.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.772m exceeded limit=1.500m |
| 90 | 70 | 6.30 | aborted | failed:slow_convergence | - | - | 133.407 | 244.109 | 249.607 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=2.90s |
| 90 | 75 | 6.75 | aborted | failed:track_limit_exceeded | - | - | 130.154 | 177.825 | 178.432 | 1.609 | 6.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.609m exceeded limit=1.500m |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 31.377 | 73.798 | 76.634 | 2.072 | 52.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.072m exceeded limit=1.500m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 43.447 | 76.730 | 95.262 | 1.500 | 70.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 15 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 85.483 | 142.954 | 147.421 | 2.008 | 21.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.008m exceeded limit=1.500m |
| 100 | 20 | 2 | aborted | failed:track_limit_exceeded | - | - | 80.261 | 208.351 | 290.762 | 1.621 | 35.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.621m exceeded limit=1.500m |
| 100 | 25 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 110.094 | 134.384 | 135.092 | 1.578 | 9.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.578m exceeded limit=1.500m |
| 100 | 30 | 3 | aborted | failed:track_limit_exceeded | - | - | 110.951 | 159.485 | 200.148 | 1.557 | 15.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.557m exceeded limit=1.500m |
| 100 | 35 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 163.907 | 276.480 | 296.493 | 1.754 | 5.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.754m exceeded limit=1.500m |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 120.077 | 199.451 | 236.164 | 1.697 | 4.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.697m exceeded limit=1.500m |
| 100 | 45 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 102.581 | 160.326 | 173.840 | 1.796 | 6.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.796m exceeded limit=1.500m |
| 100 | 50 | 5 | aborted | failed:track_limit_exceeded | - | - | 223.321 | 465.867 | 547.079 | 1.512 | 5.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.512m exceeded limit=1.500m |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 189.967 | 341.505 | 749.085 | 1.691 | 3.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.691m exceeded limit=1.500m |
| 100 | 60 | 6 | aborted | failed:track_limit_exceeded | - | - | 132.187 | 187.169 | 219.276 | 1.585 | 0.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.585m exceeded limit=1.500m |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 156.619 | 276.430 | 328.466 | 1.511 | 3.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.511m exceeded limit=1.500m |
| 100 | 70 | 7 | aborted | failed:track_limit_exceeded | - | - | 172.800 | 287.669 | 390.767 | 1.955 | 27.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.955m exceeded limit=1.500m |
| 100 | 75 | 7.50 | aborted | failed:track_limit_exceeded | - | - | 200.123 | 486.285 | 735.737 | 1.816 | 17.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.816m exceeded limit=1.500m |
