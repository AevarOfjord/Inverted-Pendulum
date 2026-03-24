# Control-Interval Sweep Summary for 3 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 14 / 13 / 8
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 30 ms / H=30
- Feasibility context: feasible
- Control interval: 30 ms, Horizon: 30 (0.90 s)
- Score: 0
- Convergence time: 1.920 s
- Avg / P95 / Max solve: 0.474 / 0.630 / 14.986 ms
- Cart max displacement: 1.034 m
- Max force: 80.0 N

## Why This Won

- Ranked from 8 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 20 ms / H=45 with max solve time 1.392 ms.
- Smallest cart displacement among converged rows: 30 ms / H=55 with cart max 0.705 m.
- Feasible coverage is 0.053 of the explored grid; relaxed-feasible coverage is 0.053.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 30 ms / H=30 | feasible | 0 | 1.920 | 0.474 | 0.630 | 14.986 | 1.034 | 80.0 |
| 2 | 20 ms / H=45 | feasible | 0.271 | 2.380 | 0.829 | 1.028 | 1.392 | 1.100 | 80.0 |
| 3 | 20 ms / H=55 | feasible | 0.507 | 2.420 | 1.179 | 1.783 | 13.898 | 1.261 | 39.5 |
| 4 | 20 ms / H=70 | feasible | 0.550 | 2.420 | 1.417 | 1.839 | 4.941 | 0.993 | 51.4 |
| 5 | 30 ms / H=60 | feasible | 0.579 | 2.490 | 1.121 | 1.399 | 2.260 | 1.054 | 54.4 |
| 6 | 30 ms / H=50 | feasible | 0.643 | 2.580 | 0.982 | 1.265 | 1.955 | 0.922 | 46.6 |
| 7 | 30 ms / H=55 | feasible | 0.664 | 2.490 | 1.233 | 1.784 | 11.866 | 0.705 | 51.1 |
| 8 | 30 ms / H=40 | feasible | 0.786 | 2.640 | 0.878 | 1.270 | 2.348 | 1.272 | 37.9 |

## Failure / Exclusion Breakdown

- `failed_run`: 136
- `nonfinite_convergence`: 1
- `incomplete_hold`: 1
- `track_limit_exceeded`: 0
- `deadline_missed`: 4
- `feasible`: 8

## Best By Specialty

- Fastest convergence: 30 ms / H=30 (1.920 s)
- Lowest P95 solve time: 30 ms / H=30 (0.630 ms)
- Smallest cart displacement: 30 ms / H=55 (0.705 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=60 | deadline_missed | - | 2.230 | 24.288 | 1.220 |
| 20 | 20 ms / H=45 | feasible | 0.271 | 2.380 | 1.028 | 1.100 |
| 30 | 30 ms / H=30 | feasible | 0 | 1.920 | 0.630 | 1.034 |
| 40 | 40 ms / H=25 | failed:track_limit_exceeded | - | 1.800 | 17.547 | 1.572 |
| 80 | 80 ms / H=25 | nonfinite_convergence | - | - | 9.695 | 1.499 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 25 | 40 ms / H=25 | failed:track_limit_exceeded | - | 1.800 | 17.547 | 1.572 |
| 30 | 30 ms / H=30 | feasible | 0 | 1.920 | 0.630 | 1.034 |
| 40 | 30 ms / H=40 | feasible | 0.786 | 2.640 | 1.270 | 1.272 |
| 45 | 20 ms / H=45 | feasible | 0.271 | 2.380 | 1.028 | 1.100 |
| 50 | 30 ms / H=50 | feasible | 0.643 | 2.580 | 1.265 | 0.922 |
| 55 | 20 ms / H=55 | feasible | 0.507 | 2.420 | 1.783 | 1.261 |
| 60 | 30 ms / H=60 | feasible | 0.579 | 2.490 | 1.399 | 1.054 |
| 65 | 20 ms / H=65 | deadline_missed | - | 2.600 | 2.243 | 1.059 |
| 70 | 20 ms / H=70 | feasible | 0.550 | 2.420 | 1.839 | 0.993 |
| 75 | 20 ms / H=75 | deadline_missed | - | 2.720 | 26.160 | 0.889 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 1.260 | 1.760 | 49.674 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 10 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 0.786 | 1.178 | 29.142 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 15 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 3.145 | 14.936 | 38.468 | 1.505 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.505m exceeded limit=1.500m |
| 10 | 20 | 0.20 | aborted | failed:slow_convergence | - | - | 3.651 | 16.201 | 39.390 | 1.494 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.93s exceeded cutoff=2.92s |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 3.618 | 14.915 | 86.812 | 1.542 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.542m exceeded limit=1.500m |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 6.658 | 27.496 | 48.718 | 1.515 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.515m exceeded limit=1.500m |
| 10 | 35 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 6.949 | 26.010 | 76.713 | 1.523 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.523m exceeded limit=1.500m |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 8.588 | 30.297 | 44.512 | 1.587 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.587m exceeded limit=1.500m |
| 10 | 45 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 3.005 | 8.271 | 27.524 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 50 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 7.805 | 25.166 | 50.718 | 1.538 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.538m exceeded limit=1.500m |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 6.856 | 16.778 | 113.420 | 1.506 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.506m exceeded limit=1.500m |
| 10 | 60 | 0.60 | success | deadline_missed | - | 2.230 | 6.685 | 24.288 | 75.634 | 1.220 | 80 | none | - |
| 10 | 65 | 0.65 | aborted | failed:slow_convergence | - | - | 7.179 | 28.499 | 73.969 | 1.076 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.93s exceeded cutoff=2.92s |
| 10 | 70 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 7.639 | 26.644 | 96.496 | 1.506 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.506m exceeded limit=1.500m |
| 10 | 75 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 13.196 | 43.662 | 68.520 | 1.524 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.524m exceeded limit=1.500m |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 0.692 | 1.347 | 22.850 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 0.849 | 1.941 | 5.166 | 1.706 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.706m exceeded limit=1.500m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 2.767 | 11.619 | 38.516 | 1.515 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.515m exceeded limit=1.500m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 1.975 | 5.841 | 9.115 | 1.501 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.501m exceeded limit=1.500m |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 4.765 | 17.046 | 65.588 | 1.628 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.628m exceeded limit=1.500m |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 2.366 | 6.083 | 9.405 | 1.696 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.696m exceeded limit=1.500m |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 8.100 | 23.595 | 48.068 | 1.521 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.521m exceeded limit=1.500m |
| 20 | 40 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 8.892 | 36.063 | 58.893 | 1.576 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.576m exceeded limit=1.500m |
| 20 | 45 | 0.90 | success | feasible | 0.271 | 2.380 | 0.829 | 1.028 | 1.392 | 1.100 | 80.0 | none | - |
| 20 | 50 | 1 | aborted | failed:track_limit_exceeded | - | - | 7.048 | 18.729 | 37.594 | 1.677 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.677m exceeded limit=1.500m |
| 20 | 55 | 1.10 | success | feasible | 0.507 | 2.420 | 1.179 | 1.783 | 13.898 | 1.261 | 39.5 | none | - |
| 20 | 60 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 11.297 | 39.447 | 63.351 | 1.511 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.511m exceeded limit=1.500m |
| 20 | 65 | 1.30 | success | deadline_missed | - | 2.600 | 1.462 | 2.243 | 27.074 | 1.059 | 37.5 | none | - |
| 20 | 70 | 1.40 | success | feasible | 0.550 | 2.420 | 1.417 | 1.839 | 4.941 | 0.993 | 51.4 | none | - |
| 20 | 75 | 1.50 | success | deadline_missed | - | 2.720 | 7.807 | 26.160 | 69.216 | 0.889 | 52.6 | none | - |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 0.776 | 1.882 | 14.722 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.999 | 2.584 | 3.352 | 1.568 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.568m exceeded limit=1.500m |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 1.496 | 3.287 | 5.815 | 1.515 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.515m exceeded limit=1.500m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 2.257 | 9.687 | 17.200 | 1.632 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.632m exceeded limit=1.500m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 1.137 | 1.957 | 2.328 | 1.568 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.568m exceeded limit=1.500m |
| 30 | 30 | 0.90 | success | feasible | 0 | 1.920 | 0.474 | 0.630 | 14.986 | 1.034 | 80.0 | none | - |
| 30 | 35 | 1.05 | aborted | failed:slow_convergence | - | - | 6.010 | 23.363 | 45.582 | 1.353 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 30 | 40 | 1.20 | success | feasible | 0.786 | 2.640 | 0.878 | 1.270 | 2.348 | 1.272 | 37.9 | none | - |
| 30 | 45 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 5.901 | 17.829 | 29.238 | 1.746 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.746m exceeded limit=1.500m |
| 30 | 50 | 1.50 | success | feasible | 0.643 | 2.580 | 0.982 | 1.265 | 1.955 | 0.922 | 46.6 | none | - |
| 30 | 55 | 1.65 | success | feasible | 0.664 | 2.490 | 1.233 | 1.784 | 11.866 | 0.705 | 51.1 | none | - |
| 30 | 60 | 1.80 | success | feasible | 0.579 | 2.490 | 1.121 | 1.399 | 2.260 | 1.054 | 54.4 | none | - |
| 30 | 65 | 1.95 | aborted | failed:slow_convergence | - | - | 17.036 | 52.951 | 141.675 | 1.305 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 4.646 | 12.196 | 33.502 | 1.258 | 55.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.66s exceeded cutoff=3.64s |
| 30 | 75 | 2.25 | success | deadline_missed | - | 3.090 | 1.537 | 2.026 | 31.502 | 1.307 | 46.8 | none | - |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 1.156 | 2.005 | 20.904 | 1.463 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.16s exceeded cutoff=3.12s |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 0.986 | 1.418 | 1.848 | 1.627 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.627m exceeded limit=1.500m |
| 40 | 15 | 0.60 | aborted | failed:slow_convergence | - | - | 4.214 | 15.749 | 41.304 | 1.495 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.92s |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 2.256 | 4.527 | 8.093 | 1.626 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.626m exceeded limit=1.500m |
| 40 | 25 | 1 | aborted | failed:track_limit_exceeded | - | 1.800 | 5.842 | 17.547 | 37.547 | 1.572 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.572m exceeded limit=1.500m |
| 40 | 30 | 1.20 | success | incomplete_hold | - | 2.120 | 5.135 | 18.033 | 43.358 | 1.397 | 42.2 | none | - |
| 40 | 35 | 1.40 | aborted | failed:slow_convergence | - | - | 3.592 | 7.953 | 15.757 | 1.149 | 40.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.16s exceeded cutoff=3.12s |
| 40 | 40 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 3.852 | 7.881 | 13.435 | 1.863 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.863m exceeded limit=1.500m |
| 40 | 45 | 1.80 | aborted | failed:slow_convergence | - | - | 11.212 | 38.656 | 88.780 | 1.473 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.92s |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 9.807 | 32.277 | 64.267 | 1.463 | 70.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.92s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 9.303 | 25.765 | 34.819 | 1.268 | 64.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.92s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 10.749 | 28.758 | 43.692 | 1.166 | 57.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.42s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 12.641 | 36.891 | 83.510 | 1.083 | 17.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.92s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 17.630 | 60.326 | 106.804 | 1.268 | 48.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.92s |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 14.655 | 61.969 | 82.555 | 1.500 | 42.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.16s exceeded cutoff=3.12s |
| 50 | 5 | 0.25 | aborted | failed:slow_convergence | - | - | 1.327 | 2.375 | 29.901 | 1.454 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 1.474 | 2.731 | 3.245 | 1.845 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.845m exceeded limit=1.500m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 3.027 | 12.323 | 13.036 | 1.505 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.505m exceeded limit=1.500m |
| 50 | 20 | 1 | aborted | failed:track_limit_exceeded | - | - | 1.949 | 3.982 | 8.533 | 1.602 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.602m exceeded limit=1.500m |
| 50 | 25 | 1.25 | aborted | failed:track_limit_exceeded | - | - | 5.489 | 26.635 | 53.473 | 1.524 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.524m exceeded limit=1.500m |
| 50 | 30 | 1.50 | aborted | failed:slow_convergence | - | - | 7.316 | 34.878 | 56.666 | 0.905 | 39.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.95s exceeded cutoff=2.92s |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 4.899 | 17.684 | 20.906 | 1.508 | 43.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.508m exceeded limit=1.500m |
| 50 | 40 | 2 | aborted | failed:track_limit_exceeded | - | - | 3.237 | 7.038 | 10.011 | 1.500 | 33.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 6.698 | 17.297 | 56.118 | 1.497 | 40.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.95s exceeded cutoff=2.92s |
| 50 | 50 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 10.845 | 24.220 | 31.050 | 1.501 | 37.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.501m exceeded limit=1.500m |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 6.263 | 12.565 | 21.792 | 0.733 | 44.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.10s exceeded cutoff=4.09s |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 20.018 | 62.221 | 111.898 | 1.454 | 26.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.95s exceeded cutoff=2.92s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 16.334 | 46.636 | 57.307 | 1.500 | 44.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.65s exceeded cutoff=3.64s |
| 50 | 70 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 8.597 | 20.220 | 35.541 | 1.709 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.709m exceeded limit=1.500m |
| 50 | 75 | 3.75 | aborted | failed:track_limit_exceeded | - | - | 9.572 | 18.991 | 29.960 | 1.500 | 19.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.570 | 0.827 | 0.899 | 1.515 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.515m exceeded limit=1.500m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 2.812 | 16.259 | 17.977 | 1.713 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.713m exceeded limit=1.500m |
| 60 | 15 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 2.584 | 6.248 | 32.888 | 1.676 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.676m exceeded limit=1.500m |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 3.662 | 13.018 | 15.257 | 1.748 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.748m exceeded limit=1.500m |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 2.951 | 5.954 | 30.958 | 1.787 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.787m exceeded limit=1.500m |
| 60 | 30 | 1.80 | aborted | failed:slow_convergence | - | - | 8.402 | 21.560 | 115.092 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 9.131 | 39.787 | 54.328 | 1.432 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 14.565 | 61.711 | 136.235 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 60 | 45 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 9.734 | 27.203 | 44.171 | 1.502 | 23.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.502m exceeded limit=1.500m |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 13.543 | 35.314 | 57.550 | 1.175 | 52.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 60 | 55 | 3.30 | aborted | failed:track_limit_exceeded | - | - | 10.619 | 26.447 | 40.392 | 1.653 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.653m exceeded limit=1.500m |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 5.587 | 13.200 | 28.405 | 1.500 | 32.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 60 | 65 | 3.90 | aborted | failed:track_limit_exceeded | - | - | 18.415 | 49.638 | 127.399 | 1.500 | 24.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 60 | 70 | 4.20 | aborted | failed:slow_convergence | - | - | 23.686 | 79.790 | 92.666 | 1.500 | 24.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.12s |
| 60 | 75 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 14.810 | 46.109 | 78.426 | 1.507 | 19.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.507m exceeded limit=1.500m |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 0.695 | 1.074 | 1.132 | 1.781 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.781m exceeded limit=1.500m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 1.850 | 3.493 | 12.958 | 1.734 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.734m exceeded limit=1.500m |
| 70 | 15 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 3.077 | 8.268 | 16.969 | 1.776 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.776m exceeded limit=1.500m |
| 70 | 20 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 6.656 | 18.207 | 64.803 | 1.503 | 37.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.503m exceeded limit=1.500m |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 2.336 | 3.739 | 3.806 | 1.554 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.554m exceeded limit=1.500m |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 3.383 | 5.510 | 8.480 | 1.469 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 5.309 | 10.778 | 16.425 | 1.525 | 37.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.525m exceeded limit=1.500m |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 11.463 | 44.147 | 64.316 | 1.499 | 79.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 14.860 | 48.602 | 64.240 | 1.304 | 40.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 70 | 50 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 10.742 | 27.391 | 30.583 | 1.500 | 16.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 70 | 55 | 3.85 | aborted | failed:track_limit_exceeded | - | - | 16.681 | 39.620 | 59.709 | 1.504 | 18.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.504m exceeded limit=1.500m |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 14.336 | 30.888 | 44.375 | 1.500 | 17.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 70 | 65 | 4.55 | aborted | failed:track_limit_exceeded | - | - | 19.617 | 48.991 | 68.998 | 1.505 | 32.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.505m exceeded limit=1.500m |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 15.251 | 41.441 | 55.295 | 1.451 | 30.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 70 | 75 | 5.25 | aborted | failed:slow_convergence | - | - | 25.802 | 52.422 | 86.743 | 1.500 | 23.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.92s |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 0.898 | 1.432 | 3.256 | 1.824 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.824m exceeded limit=1.500m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 4.796 | 21.566 | 25.336 | 1.662 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.662m exceeded limit=1.500m |
| 80 | 15 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 5.798 | 16.036 | 19.346 | 1.523 | 74.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.523m exceeded limit=1.500m |
| 80 | 20 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 5.998 | 21.971 | 24.630 | 1.566 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.566m exceeded limit=1.500m |
| 80 | 25 | 2 | success | nonfinite_convergence | - | - | 4.978 | 9.695 | 64.095 | 1.499 | 57.5 | none | - |
| 80 | 30 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 15.632 | 70.469 | 74.303 | 1.500 | 23.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 5.192 | 9.036 | 12.537 | 1.087 | 64.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.12s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 5.528 | 9.678 | 11.136 | 1.088 | 75.2 | slow_convergence | early_abort_slow_convergence: sim_time=4.16s exceeded cutoff=4.09s |
| 80 | 45 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 6.148 | 12.959 | 17.844 | 1.500 | 15.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 80 | 50 | 4 | aborted | failed:slow_convergence | - | - | 19.232 | 67.484 | 84.844 | 1.500 | 43.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.92s |
| 80 | 55 | 4.40 | aborted | failed:track_limit_exceeded | - | - | 7.129 | 13.498 | 43.651 | 1.500 | 18.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 80 | 60 | 4.80 | aborted | failed:track_limit_exceeded | - | - | 15.475 | 49.801 | 86.580 | 1.536 | 22.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.536m exceeded limit=1.500m |
| 80 | 65 | 5.20 | aborted | failed:track_limit_exceeded | - | - | 19.366 | 52.924 | 81.394 | 1.504 | 18.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.504m exceeded limit=1.500m |
| 80 | 70 | 5.60 | aborted | failed:track_limit_exceeded | - | - | 17.205 | 53.226 | 80.507 | 1.528 | 17.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.528m exceeded limit=1.500m |
| 80 | 75 | 6 | aborted | failed:track_limit_exceeded | - | - | 9.243 | 18.988 | 24.666 | 1.500 | 21.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 0.953 | 1.782 | 4.850 | 1.634 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.634m exceeded limit=1.500m |
| 90 | 10 | 0.90 | aborted | failed:slow_convergence | - | - | 4.157 | 13.806 | 21.929 | 1.421 | 76.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.92s |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 5.226 | 18.774 | 24.578 | 1.571 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.571m exceeded limit=1.500m |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 4.322 | 19.074 | 23.458 | 1.507 | 78.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.507m exceeded limit=1.500m |
| 90 | 25 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 5.311 | 12.243 | 20.842 | 1.861 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.861m exceeded limit=1.500m |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 4.572 | 6.975 | 7.803 | 1.500 | 48.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.92s |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 11.290 | 30.947 | 41.305 | 1.154 | 48.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.12s |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 10.195 | 19.762 | 25.818 | 1.500 | 16.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 12.193 | 41.328 | 66.617 | 1.500 | 19.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 10.347 | 22.254 | 40.907 | 1.500 | 19.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 11.345 | 30.932 | 50.850 | 1.391 | 28.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.92s |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 18.184 | 50.063 | 65.139 | 1.500 | 20.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.69s exceeded cutoff=3.64s |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 17.145 | 32.667 | 34.919 | 1.500 | 19.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 70 | 6.30 | aborted | failed:track_limit_exceeded | - | - | 6.686 | 9.809 | 10.749 | 1.500 | 16.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 30.121 | 84.096 | 87.839 | 1.499 | 22.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.92s |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 3.195 | 6.349 | 50.422 | 1.562 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.562m exceeded limit=1.500m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 2.282 | 3.848 | 18.778 | 1.545 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.545m exceeded limit=1.500m |
| 100 | 15 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 4.703 | 11.044 | 20.625 | 1.597 | 59.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.597m exceeded limit=1.500m |
| 100 | 20 | 2 | aborted | failed:track_limit_exceeded | - | - | 2.859 | 5.981 | 8.156 | 1.500 | 20.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 25 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 3.619 | 6.907 | 8.186 | 1.978 | 70.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.978m exceeded limit=1.500m |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 11.462 | 39.079 | 47.160 | 1.060 | 61.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.00s exceeded cutoff=2.92s |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 5.546 | 11.527 | 16.345 | 1.409 | 36.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.12s |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 7.842 | 16.132 | 17.249 | 1.500 | 16.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 45 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 10.449 | 24.686 | 34.648 | 1.501 | 18.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.501m exceeded limit=1.500m |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 16.451 | 53.497 | 68.065 | 1.272 | 34.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.12s |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 15.743 | 52.826 | 54.170 | 1.500 | 15.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 60 | 6 | aborted | failed:track_limit_exceeded | - | - | 5.704 | 18.267 | 23.990 | 1.500 | 21.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 22.689 | 43.553 | 50.098 | 1.500 | 12.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 70 | 7 | aborted | failed:slow_convergence | - | - | 32.378 | 71.855 | 92.220 | 1.375 | 22.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.50s exceeded cutoff=3.42s |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 20.064 | 52.552 | 59.728 | 1.500 | 33.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.00s exceeded cutoff=2.92s |
