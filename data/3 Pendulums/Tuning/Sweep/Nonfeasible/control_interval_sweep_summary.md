# Control-Interval Sweep Summary for 3 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 14 / 14 / 13
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 30 ms / H=30
- Feasibility context: feasible
- Control interval: 30 ms, Horizon: 30 (0.90 s)
- Score: 0
- Convergence time: 1.920 s
- Avg / P95 / Max solve: 2.314 / 3.773 / 6.546 ms
- Cart max displacement: 1.034 m
- Max force: 80 N

## Why This Won

- Ranked from 13 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 30 ms / H=30 with max solve time 6.546 ms.
- Smallest cart displacement among converged rows: 30 ms / H=55 with cart max 0.705 m.
- Feasible coverage is 0.087 of the explored grid; relaxed-feasible coverage is 0.087.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 30 ms / H=30 | feasible | 0 | 1.920 | 2.314 | 3.773 | 6.546 | 1.034 | 80 |
| 2 | 20 ms / H=50 | feasible | 0.183 | 2.360 | 3.403 | 5.791 | 14.092 | 1.241 | 69.3 |
| 3 | 20 ms / H=45 | feasible | 0.217 | 2.380 | 3.105 | 4.970 | 17.194 | 1.100 | 80 |
| 4 | 20 ms / H=55 | feasible | 0.354 | 2.420 | 3.634 | 6.249 | 13.809 | 1.261 | 39.5 |
| 5 | 30 ms / H=55 | feasible | 0.371 | 2.490 | 3.724 | 5.809 | 13.753 | 0.705 | 51.1 |
| 6 | 30 ms / H=60 | feasible | 0.396 | 2.490 | 4.014 | 6.534 | 9.696 | 1.054 | 54.4 |
| 7 | 20 ms / H=70 | feasible | 0.404 | 2.420 | 4.608 | 7.394 | 29.103 | 0.991 | 52.1 |
| 8 | 30 ms / H=50 | feasible | 0.463 | 2.580 | 3.554 | 5.559 | 11.625 | 0.922 | 46.6 |

## Failure / Exclusion Breakdown

- `failed_run`: 136
- `nonfinite_convergence`: 0
- `incomplete_hold`: 1
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 13

## Best By Specialty

- Fastest convergence: 30 ms / H=30 (1.920 s)
- Lowest P95 solve time: 30 ms / H=30 (3.773 ms)
- Smallest cart displacement: 30 ms / H=55 (0.705 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=50 | feasible | 0.183 | 2.360 | 5.791 | 1.241 |
| 30 | 30 ms / H=30 | feasible | 0 | 1.920 | 3.773 | 1.034 |
| 40 | 40 ms / H=25 | failed:track_limit_exceeded | - | 1.800 | 18.681 | 1.546 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 25 | 40 ms / H=25 | failed:track_limit_exceeded | - | 1.800 | 18.681 | 1.546 |
| 30 | 30 ms / H=30 | feasible | 0 | 1.920 | 3.773 | 1.034 |
| 40 | 30 ms / H=40 | feasible | 0.858 | 2.640 | 24.999 | 1.272 |
| 45 | 20 ms / H=45 | feasible | 0.217 | 2.380 | 4.970 | 1.100 |
| 50 | 20 ms / H=50 | feasible | 0.183 | 2.360 | 5.791 | 1.241 |
| 55 | 20 ms / H=55 | feasible | 0.354 | 2.420 | 6.249 | 1.261 |
| 60 | 30 ms / H=60 | feasible | 0.396 | 2.490 | 6.534 | 1.054 |
| 65 | 20 ms / H=65 | feasible | 0.700 | 2.600 | 6.525 | 1.058 |
| 70 | 20 ms / H=70 | feasible | 0.404 | 2.420 | 7.394 | 0.991 |
| 75 | 20 ms / H=75 | feasible | 0.662 | 2.580 | 7.467 | 0.881 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 0.952 | 3.761 | 14.413 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 10 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 1.569 | 7.160 | 48.764 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 2.352 | 10.949 | 25.235 | 1.492 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.37s exceeded cutoff=3.36s |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 10.927 | 26.992 | 135.517 | 1.626 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.626m exceeded limit=1.500m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 4.408 | 16.083 | 73.595 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 5.517 | 18.167 | 38.393 | 1.566 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.566m exceeded limit=1.500m |
| 10 | 35 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 9.991 | 54.537 | 143.388 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 15.901 | 29.635 | 34.822 | 1.526 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.526m exceeded limit=1.500m |
| 10 | 45 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 14.529 | 47.473 | 86.594 | 1.507 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.507m exceeded limit=1.500m |
| 10 | 50 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 10.405 | 27.965 | 49.753 | 1.578 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.578m exceeded limit=1.500m |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 10.634 | 24.591 | 81.990 | 1.538 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.538m exceeded limit=1.500m |
| 10 | 60 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 15.983 | 32.168 | 44.742 | 1.510 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.510m exceeded limit=1.500m |
| 10 | 65 | 0.65 | aborted | failed:slow_convergence | - | - | 7.821 | 20.493 | 37.906 | 1.175 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.37s exceeded cutoff=3.36s |
| 10 | 70 | 0.70 | aborted | failed:slow_convergence | - | - | 7.881 | 18.276 | 41.784 | 0.775 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.37s exceeded cutoff=3.36s |
| 10 | 75 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 15.262 | 35.559 | 65.631 | 1.502 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.502m exceeded limit=1.500m |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 1.063 | 2.855 | 24.525 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 1.997 | 6.611 | 19.329 | 1.501 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.501m exceeded limit=1.500m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 12.525 | 29.613 | 44.044 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 4.093 | 13.730 | 29.325 | 1.566 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.566m exceeded limit=1.500m |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 5.073 | 19.880 | 31.438 | 1.568 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.568m exceeded limit=1.500m |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 7.084 | 19.985 | 37.847 | 1.517 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.517m exceeded limit=1.500m |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 5.933 | 17.007 | 26.290 | 1.675 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.675m exceeded limit=1.500m |
| 20 | 40 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 7.469 | 23.296 | 52.766 | 1.530 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.530m exceeded limit=1.500m |
| 20 | 45 | 0.90 | success | feasible | 0.217 | 2.380 | 3.105 | 4.970 | 17.194 | 1.100 | 80 | none | - |
| 20 | 50 | 1 | success | feasible | 0.183 | 2.360 | 3.403 | 5.791 | 14.092 | 1.241 | 69.3 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.354 | 2.420 | 3.634 | 6.249 | 13.809 | 1.261 | 39.5 | none | - |
| 20 | 60 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 16.559 | 60.157 | 64.598 | 1.523 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.523m exceeded limit=1.500m |
| 20 | 65 | 1.30 | success | feasible | 0.700 | 2.600 | 4.496 | 6.525 | 13.521 | 1.058 | 37.5 | none | - |
| 20 | 70 | 1.40 | success | feasible | 0.404 | 2.420 | 4.608 | 7.394 | 29.103 | 0.991 | 52.1 | none | - |
| 20 | 75 | 1.50 | success | feasible | 0.662 | 2.580 | 4.933 | 7.467 | 13.428 | 0.881 | 52.6 | none | - |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 1.538 | 9.904 | 25.821 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 15.239 | 35.506 | 85.594 | 1.502 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.502m exceeded limit=1.500m |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 2.689 | 8.522 | 14.029 | 1.597 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.597m exceeded limit=1.500m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 3.999 | 13.392 | 22.912 | 1.606 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.606m exceeded limit=1.500m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 6.188 | 15.099 | 26.572 | 1.636 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.636m exceeded limit=1.500m |
| 30 | 30 | 0.90 | success | feasible | 0 | 1.920 | 2.314 | 3.773 | 6.546 | 1.034 | 80 | none | - |
| 30 | 35 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 6.463 | 18.673 | 30.835 | 1.643 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.643m exceeded limit=1.500m |
| 30 | 40 | 1.20 | success | feasible | 0.858 | 2.640 | 6.224 | 24.999 | 73.934 | 1.272 | 37.9 | none | - |
| 30 | 45 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 17.171 | 33.138 | 93.084 | 1.558 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.558m exceeded limit=1.500m |
| 30 | 50 | 1.50 | success | feasible | 0.463 | 2.580 | 3.554 | 5.559 | 11.625 | 0.922 | 46.6 | none | - |
| 30 | 55 | 1.65 | success | feasible | 0.371 | 2.490 | 3.724 | 5.809 | 13.753 | 0.705 | 51.1 | none | - |
| 30 | 60 | 1.80 | success | feasible | 0.396 | 2.490 | 4.014 | 6.534 | 9.696 | 1.054 | 54.4 | none | - |
| 30 | 65 | 1.95 | aborted | failed:track_limit_exceeded | - | - | 15.733 | 36.919 | 45.306 | 1.632 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.632m exceeded limit=1.500m |
| 30 | 70 | 2.10 | success | feasible | 0.892 | 2.910 | 7.906 | 20.145 | 78.506 | 1.258 | 50.0 | none | - |
| 30 | 75 | 2.25 | success | feasible | 1 | 3.090 | 12.281 | 29.034 | 101.124 | 1.305 | 46.8 | none | - |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 2.212 | 9.064 | 36.044 | 1.463 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.92s |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 1.916 | 3.814 | 6.213 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 4.722 | 16.787 | 26.283 | 1.549 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.549m exceeded limit=1.500m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 4.321 | 12.875 | 20.025 | 1.700 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.700m exceeded limit=1.500m |
| 40 | 25 | 1 | aborted | failed:track_limit_exceeded | - | 1.800 | 7.216 | 18.681 | 60.906 | 1.546 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.546m exceeded limit=1.500m |
| 40 | 30 | 1.20 | success | incomplete_hold | - | 2.120 | 6.848 | 20.847 | 98.644 | 1.397 | 42.2 | none | - |
| 40 | 35 | 1.40 | aborted | failed:slow_convergence | - | - | 7.669 | 19.484 | 32.562 | 1.149 | 40.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.38s |
| 40 | 40 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 9.416 | 24.749 | 26.086 | 2.155 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.155m exceeded limit=1.500m |
| 40 | 45 | 1.80 | aborted | failed:slow_convergence | - | - | 8.372 | 19.131 | 29.118 | 1.473 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.36s |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 11.937 | 25.016 | 40.602 | 1.498 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.36s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 9.801 | 19.974 | 26.748 | 1.273 | 63.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.38s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 12.674 | 27.616 | 37.188 | 1.166 | 57.8 | slow_convergence | early_abort_slow_convergence: sim_time=4.44s exceeded cutoff=3.64s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 16.584 | 49.254 | 63.551 | 1.082 | 17.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.92s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 17.232 | 30.011 | 43.984 | 1.269 | 48.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.38s |
| 40 | 75 | 3 | aborted | failed:track_limit_exceeded | - | - | 15.313 | 30.128 | 32.490 | 1.500 | 19.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 1.317 | 3.015 | 16.793 | 1.564 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.564m exceeded limit=1.500m |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 4.532 | 13.159 | 20.042 | 1.747 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.747m exceeded limit=1.500m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 4.289 | 17.044 | 19.855 | 1.552 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.552m exceeded limit=1.500m |
| 50 | 20 | 1 | aborted | failed:track_limit_exceeded | - | - | 7.186 | 16.306 | 96.165 | 2.026 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.026m exceeded limit=1.500m |
| 50 | 25 | 1.25 | aborted | failed:track_limit_exceeded | - | - | 6.426 | 17.531 | 22.198 | 1.512 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.512m exceeded limit=1.500m |
| 50 | 30 | 1.50 | aborted | failed:slow_convergence | - | - | 7.441 | 23.539 | 33.580 | 0.905 | 39.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.38s |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 9.634 | 24.718 | 62.040 | 1.598 | 78.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.598m exceeded limit=1.500m |
| 50 | 40 | 2 | aborted | failed:track_limit_exceeded | - | - | 15.155 | 24.787 | 29.073 | 1.500 | 33.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 8.442 | 18.373 | 30.747 | 1.497 | 61.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.38s |
| 50 | 50 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 10.260 | 23.012 | 24.957 | 1.501 | 37.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.501m exceeded limit=1.500m |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 15.423 | 35.003 | 66.514 | 0.733 | 44.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.38s |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 20.666 | 67.436 | 88.004 | 1.454 | 30.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.95s exceeded cutoff=2.92s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 23.445 | 52.640 | 65.596 | 1.500 | 44.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.38s |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 24.546 | 43.457 | 47.806 | 1.500 | 25.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.36s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 23.043 | 46.215 | 53.243 | 1.500 | 39.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.38s |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.858 | 1.298 | 1.815 | 1.534 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.534m exceeded limit=1.500m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 11.042 | 49.858 | 108.198 | 1.508 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.508m exceeded limit=1.500m |
| 60 | 15 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 10.164 | 18.438 | 37.177 | 1.676 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.676m exceeded limit=1.500m |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 6.951 | 22.681 | 28.016 | 1.531 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.531m exceeded limit=1.500m |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 4.809 | 15.079 | 25.613 | 1.831 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.831m exceeded limit=1.500m |
| 60 | 30 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 6.966 | 20.931 | 26.326 | 1.548 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.548m exceeded limit=1.500m |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 8.667 | 16.280 | 52.721 | 1.475 | 76.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.36s |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 11.648 | 30.348 | 64.508 | 1.472 | 65.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=2.92s |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 21.436 | 70.667 | 101.048 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 60 | 50 | 3 | aborted | failed:track_limit_exceeded | - | - | 14.278 | 27.152 | 42.902 | 1.538 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.538m exceeded limit=1.500m |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 20.133 | 38.959 | 104.487 | 1.414 | 66.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.38s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 17.506 | 33.055 | 52.025 | 1.445 | 48.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.38s |
| 60 | 65 | 3.90 | aborted | failed:track_limit_exceeded | - | - | 15.888 | 31.702 | 33.173 | 1.500 | 16.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 60 | 70 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 12.877 | 26.670 | 28.965 | 1.500 | 21.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 60 | 75 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 20.992 | 38.623 | 44.726 | 1.500 | 19.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 11.759 | 27.479 | 34.686 | 1.781 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.781m exceeded limit=1.500m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 13.748 | 34.890 | 37.312 | 1.853 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.853m exceeded limit=1.500m |
| 70 | 15 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 6.336 | 19.032 | 46.094 | 1.725 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.725m exceeded limit=1.500m |
| 70 | 20 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 10.681 | 35.338 | 58.816 | 1.786 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.786m exceeded limit=1.500m |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 6.372 | 16.533 | 21.787 | 1.585 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.585m exceeded limit=1.500m |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 8.074 | 20.423 | 32.948 | 1.481 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.43s exceeded cutoff=3.38s |
| 70 | 35 | 2.45 | aborted | failed:slow_convergence | - | - | 12.339 | 32.514 | 37.558 | 1.465 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.36s exceeded cutoff=3.36s |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 15.000 | 28.031 | 28.554 | 1.499 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.36s exceeded cutoff=3.36s |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 13.670 | 28.811 | 32.848 | 1.304 | 41.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.36s exceeded cutoff=3.36s |
| 70 | 50 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 16.810 | 29.258 | 39.577 | 1.500 | 16.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 70 | 55 | 3.85 | aborted | failed:track_limit_exceeded | - | - | 11.711 | 19.579 | 21.370 | 1.500 | 16.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 18.998 | 41.539 | 73.804 | 1.500 | 19.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 17.406 | 28.136 | 119.695 | 1.385 | 17.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.36s exceeded cutoff=3.36s |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 14.537 | 24.773 | 84.644 | 1.500 | 35.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.36s exceeded cutoff=3.36s |
| 70 | 75 | 5.25 | aborted | failed:track_limit_exceeded | - | - | 16.098 | 31.909 | 38.433 | 1.500 | 18.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 1.053 | 1.472 | 3.123 | 2.256 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.256m exceeded limit=1.500m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 3.940 | 10.702 | 18.602 | 1.594 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.594m exceeded limit=1.500m |
| 80 | 15 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 4.781 | 15.015 | 28.910 | 1.806 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.806m exceeded limit=1.500m |
| 80 | 20 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 7.259 | 21.528 | 23.018 | 1.881 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.881m exceeded limit=1.500m |
| 80 | 25 | 2 | aborted | failed:slow_convergence | - | - | 7.059 | 15.809 | 23.231 | 1.499 | 57.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.38s |
| 80 | 30 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 8.592 | 19.831 | 23.510 | 1.613 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.613m exceeded limit=1.500m |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 10.983 | 27.467 | 35.927 | 1.432 | 47.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.92s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 13.820 | 27.322 | 40.106 | 1.088 | 48.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.36s |
| 80 | 45 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 8.840 | 17.945 | 18.570 | 1.500 | 15.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 80 | 50 | 4 | aborted | failed:track_limit_exceeded | - | - | 11.871 | 26.152 | 27.703 | 1.500 | 21.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 80 | 55 | 4.40 | aborted | failed:track_limit_exceeded | - | - | 11.431 | 31.387 | 59.011 | 1.500 | 18.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 80 | 60 | 4.80 | aborted | failed:track_limit_exceeded | - | - | 11.278 | 20.912 | 25.526 | 1.500 | 24.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 80 | 65 | 5.20 | aborted | failed:track_limit_exceeded | - | - | 20.424 | 35.336 | 42.113 | 1.500 | 18.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 80 | 70 | 5.60 | aborted | failed:track_limit_exceeded | - | - | 26.511 | 53.324 | 91.074 | 1.500 | 17.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 80 | 75 | 6 | aborted | failed:track_limit_exceeded | - | - | 20.329 | 35.955 | 46.106 | 1.500 | 21.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 4.160 | 24.591 | 37.885 | 2.539 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.539m exceeded limit=1.500m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 4.501 | 16.326 | 20.038 | 1.517 | 76.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.517m exceeded limit=1.500m |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 3.804 | 10.342 | 11.489 | 1.743 | 37.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.743m exceeded limit=1.500m |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 10.139 | 20.888 | 23.789 | 1.507 | 78.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.507m exceeded limit=1.500m |
| 90 | 25 | 2.25 | aborted | failed:slow_convergence | - | - | 6.900 | 17.342 | 24.244 | 1.289 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.38s |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 9.594 | 24.267 | 28.098 | 1.396 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.92s |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 13.897 | 29.308 | 39.643 | 1.154 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.36s |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 12.878 | 23.775 | 27.782 | 1.500 | 16.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 13.137 | 30.392 | 37.522 | 1.500 | 19.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 15.018 | 31.649 | 43.297 | 1.504 | 19.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.504m exceeded limit=1.500m |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 21.676 | 36.318 | 64.620 | 1.391 | 28.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.38s |
| 90 | 60 | 5.40 | aborted | failed:track_limit_exceeded | - | - | 20.729 | 47.664 | 69.205 | 1.500 | 20.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 16.392 | 29.845 | 34.239 | 1.500 | 19.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 70 | 6.30 | aborted | failed:track_limit_exceeded | - | - | 22.235 | 42.314 | 44.389 | 1.500 | 16.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 37.499 | 80.106 | 214.457 | 1.499 | 22.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.92s |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 2.312 | 9.322 | 15.038 | 2.154 | 67.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.154m exceeded limit=1.500m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 3.014 | 6.815 | 11.248 | 2.160 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.160m exceeded limit=1.500m |
| 100 | 15 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 5.307 | 13.882 | 28.824 | 1.681 | 66.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.681m exceeded limit=1.500m |
| 100 | 20 | 2 | aborted | failed:track_limit_exceeded | - | - | 7.278 | 12.920 | 13.386 | 1.500 | 20.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 25 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 8.323 | 19.573 | 21.467 | 1.507 | 28.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.507m exceeded limit=1.500m |
| 100 | 30 | 3 | aborted | failed:track_limit_exceeded | - | - | 8.619 | 16.835 | 32.512 | 1.500 | 21.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 14.704 | 26.321 | 28.292 | 1.399 | 54.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.36s |
| 100 | 40 | 4 | aborted | failed:slow_convergence | - | - | 17.089 | 31.302 | 40.357 | 1.500 | 23.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.38s |
| 100 | 45 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 21.490 | 34.543 | 41.194 | 1.500 | 18.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 23.643 | 51.495 | 66.376 | 1.264 | 32.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.00s exceeded cutoff=2.92s |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 17.363 | 25.896 | 28.045 | 1.500 | 15.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 60 | 6 | aborted | failed:track_limit_exceeded | - | - | 20.824 | 42.053 | 50.874 | 1.500 | 21.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 20.328 | 33.137 | 35.608 | 1.500 | 12.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 70 | 7 | aborted | failed:slow_convergence | - | - | 29.833 | 47.578 | 68.247 | 1.372 | 21.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.36s |
| 100 | 75 | 7.50 | aborted | failed:track_limit_exceeded | - | - | 40.071 | 66.450 | 113.402 | 1.500 | 31.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
