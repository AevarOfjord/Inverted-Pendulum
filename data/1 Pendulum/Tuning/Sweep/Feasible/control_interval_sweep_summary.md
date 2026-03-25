# Control-Interval Sweep Summary for 1 Pendulum (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 54 / 54 / 14
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 70 ms / H=5
- Feasibility context: feasible
- Control interval: 70 ms, Horizon: 5 (0.35 s)
- Score: 0.023
- Convergence time: 0.980 s
- Avg / P95 / Max solve: 0.451 / 0.857 / 3.507 ms
- Cart max displacement: 0.587 m
- Max force: 74.7 N

## Why This Won

- Ranked from 14 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 90 ms / H=5 with max solve time 1.017 ms.
- Smallest cart displacement among converged rows: 40 ms / H=25 with cart max 0.300 m.
- Feasible coverage is 0.093 of the explored grid; relaxed-feasible coverage is 0.093.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms / H=5 | feasible | 0.023 | 0.980 | 0.451 | 0.857 | 3.507 | 0.587 | 74.7 |
| 2 | 90 ms / H=5 | feasible | 0.054 | 1.350 | 0.403 | 0.671 | 1.017 | 0.797 | 69.7 |
| 3 | 50 ms / H=10 | feasible | 0.200 | 1.350 | 0.413 | 0.777 | 1.636 | 0.609 | 80.0 |
| 4 | 80 ms / H=5 | feasible | 0.323 | 1.440 | 0.930 | 1.686 | 29.206 | 0.575 | 72.2 |
| 5 | 70 ms / H=10 | feasible | 0.385 | 1.470 | 0.767 | 1.241 | 11.240 | 0.303 | 77.6 |
| 6 | 50 ms / H=15 | feasible | 0.423 | 1.450 | 0.797 | 1.538 | 3.950 | 0.459 | 80 |
| 7 | 80 ms / H=10 | feasible | 0.477 | 1.680 | 0.956 | 1.072 | 40.403 | 0.655 | 54.2 |
| 8 | 60 ms / H=10 | feasible | 0.488 | 1.620 | 0.652 | 1.178 | 1.762 | 0.821 | 80.0 |

## Failure / Exclusion Breakdown

- `failed_run`: 96
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 40
- `feasible`: 14

## Best By Specialty

- Fastest convergence: 70 ms / H=5 (0.980 s)
- Lowest P95 solve time: 90 ms / H=5 (0.671 ms)
- Smallest cart displacement: 40 ms / H=25 (0.300 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=35 | deadline_missed | - | 1.060 | 5.035 | 0.626 |
| 20 | 20 ms / H=20 | deadline_missed | - | 1.100 | 4.846 | 0.520 |
| 30 | 30 ms / H=15 | deadline_missed | - | 1.230 | 14.513 | 0.682 |
| 40 | 40 ms / H=10 | deadline_missed | - | 1.160 | 3.332 | 0.563 |
| 50 | 50 ms / H=10 | feasible | 0.200 | 1.350 | 0.777 | 0.609 |
| 60 | 60 ms / H=10 | feasible | 0.488 | 1.620 | 1.178 | 0.821 |
| 70 | 70 ms / H=5 | feasible | 0.023 | 0.980 | 0.857 | 0.587 |
| 80 | 80 ms / H=5 | feasible | 0.323 | 1.440 | 1.686 | 0.575 |
| 90 | 90 ms / H=5 | feasible | 0.054 | 1.350 | 0.671 | 0.797 |
| 100 | 100 ms / H=10 | feasible | 0.554 | 1.700 | 1.371 | 0.437 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 70 ms / H=5 | feasible | 0.023 | 0.980 | 0.857 | 0.587 |
| 10 | 50 ms / H=10 | feasible | 0.200 | 1.350 | 0.777 | 0.609 |
| 15 | 50 ms / H=15 | feasible | 0.423 | 1.450 | 1.538 | 0.459 |
| 20 | 50 ms / H=20 | feasible | 0.892 | 1.750 | 11.724 | 0.310 |
| 25 | 10 ms / H=25 | deadline_missed | - | 1.070 | 4.712 | 0.640 |
| 30 | 10 ms / H=30 | deadline_missed | - | 1.140 | 9.530 | 0.630 |
| 35 | 10 ms / H=35 | deadline_missed | - | 1.060 | 5.035 | 0.626 |
| 40 | 10 ms / H=40 | deadline_missed | - | 1.090 | 6.441 | 0.638 |
| 45 | 10 ms / H=45 | deadline_missed | - | 1.170 | 10.369 | 0.617 |
| 50 | 10 ms / H=50 | deadline_missed | - | 1.190 | 10.306 | 0.362 |
| 55 | 10 ms / H=55 | deadline_missed | - | 1.230 | 10.965 | 0.356 |
| 60 | 10 ms / H=60 | deadline_missed | - | 1.230 | 13.467 | 0.308 |
| 65 | 10 ms / H=65 | deadline_missed | - | 1.360 | 10.774 | 0.312 |
| 70 | 10 ms / H=70 | deadline_missed | - | 1.410 | 14.437 | 0.324 |
| 75 | 10 ms / H=75 | deadline_missed | - | 1.460 | 3.736 | 0.304 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 0.774 | 1.601 | 20.583 | 1.506 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.506m exceeded limit=1.500m |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 1.482 | 2.416 | 66.196 | 1.135 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=1.99s exceeded cutoff=1.98s |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 1.167 | 3.432 | 20.031 | 0.641 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=1.99s exceeded cutoff=1.98s |
| 10 | 20 | 0.20 | aborted | failed:slow_convergence | - | - | 2.331 | 4.046 | 146.956 | 0.976 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.14s exceeded cutoff=2.14s |
| 10 | 25 | 0.25 | success | deadline_missed | - | 1.070 | 1.705 | 4.712 | 48.307 | 0.640 | 80 | none | - |
| 10 | 30 | 0.30 | success | deadline_missed | - | 1.140 | 2.877 | 9.530 | 96.351 | 0.630 | 80 | none | - |
| 10 | 35 | 0.35 | success | deadline_missed | - | 1.060 | 2.122 | 5.035 | 102.773 | 0.626 | 80 | none | - |
| 10 | 40 | 0.40 | success | deadline_missed | - | 1.090 | 1.953 | 6.441 | 65.763 | 0.638 | 80 | none | - |
| 10 | 45 | 0.45 | success | deadline_missed | - | 1.170 | 2.844 | 10.369 | 53.905 | 0.617 | 80 | none | - |
| 10 | 50 | 0.50 | success | deadline_missed | - | 1.190 | 3.466 | 10.306 | 75.921 | 0.362 | 80 | none | - |
| 10 | 55 | 0.55 | success | deadline_missed | - | 1.230 | 3.013 | 10.965 | 65.969 | 0.356 | 80 | none | - |
| 10 | 60 | 0.60 | success | deadline_missed | - | 1.230 | 3.422 | 13.467 | 73.438 | 0.308 | 80 | none | - |
| 10 | 65 | 0.65 | success | deadline_missed | - | 1.360 | 3.277 | 10.774 | 96.162 | 0.312 | 80 | none | - |
| 10 | 70 | 0.70 | success | deadline_missed | - | 1.410 | 3.842 | 14.437 | 145.521 | 0.324 | 80 | none | - |
| 10 | 75 | 0.75 | success | deadline_missed | - | 1.460 | 2.162 | 3.736 | 67.439 | 0.304 | 80 | none | - |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 0.729 | 1.206 | 15.894 | 1.456 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 20 | 10 | 0.20 | aborted | failed:slow_convergence | - | - | 0.782 | 2.783 | 11.872 | 0.637 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 20 | 15 | 0.30 | success | deadline_missed | - | 1.140 | 1.261 | 2.867 | 61.320 | 0.622 | 80 | none | - |
| 20 | 20 | 0.40 | success | deadline_missed | - | 1.100 | 1.801 | 4.846 | 63.319 | 0.520 | 80 | none | - |
| 20 | 25 | 0.50 | success | deadline_missed | - | 1.280 | 1.506 | 3.531 | 57.465 | 0.582 | 80 | none | - |
| 20 | 30 | 0.60 | success | deadline_missed | - | 1.360 | 1.387 | 3.770 | 41.748 | 0.460 | 80 | none | - |
| 20 | 35 | 0.70 | success | deadline_missed | - | 1.400 | 4.149 | 12.678 | 59.328 | 0.312 | 80 | none | - |
| 20 | 40 | 0.80 | success | deadline_missed | - | 1.560 | 2.357 | 8.102 | 104.377 | 0.357 | 80 | none | - |
| 20 | 45 | 0.90 | success | deadline_missed | - | 1.740 | 3.185 | 9.936 | 51.586 | 0.307 | 80 | none | - |
| 20 | 50 | 1 | success | deadline_missed | - | 1.860 | 3.454 | 11.787 | 63.380 | 0.302 | 80.0 | none | - |
| 20 | 55 | 1.10 | success | deadline_missed | - | 1.680 | 3.134 | 10.411 | 59.717 | 0.399 | 80 | none | - |
| 20 | 60 | 1.20 | success | deadline_missed | - | 2.080 | 3.524 | 12.854 | 99.449 | 0.476 | 80.0 | none | - |
| 20 | 65 | 1.30 | aborted | failed:slow_convergence | - | - | 4.962 | 11.356 | 26.392 | 0.461 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 20 | 70 | 1.40 | aborted | failed:slow_convergence | - | - | 4.509 | 18.397 | 50.687 | 0.450 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 20 | 75 | 1.50 | aborted | failed:slow_convergence | - | - | 4.168 | 15.218 | 95.232 | 0.416 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.24s exceeded cutoff=2.23s |
| 30 | 5 | 0.15 | aborted | failed:slow_convergence | - | - | 0.506 | 1.653 | 3.166 | 0.830 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.01s exceeded cutoff=1.98s |
| 30 | 10 | 0.30 | success | deadline_missed | - | 1.350 | 1.139 | 2.544 | 43.954 | 0.608 | 80 | none | - |
| 30 | 15 | 0.45 | success | deadline_missed | - | 1.230 | 4.524 | 14.513 | 148.329 | 0.682 | 80 | none | - |
| 30 | 20 | 0.60 | success | deadline_missed | - | 1.350 | 1.487 | 3.848 | 64.058 | 0.529 | 80 | none | - |
| 30 | 25 | 0.75 | success | deadline_missed | - | 1.440 | 1.996 | 4.231 | 64.870 | 0.437 | 80.0 | none | - |
| 30 | 30 | 0.90 | success | deadline_missed | - | 1.710 | 1.494 | 3.685 | 36.444 | 0.358 | 80 | none | - |
| 30 | 35 | 1.05 | success | deadline_missed | - | 1.920 | 3.249 | 10.238 | 58.836 | 0.340 | 80 | none | - |
| 30 | 40 | 1.20 | aborted | failed:slow_convergence | - | - | 2.155 | 6.297 | 25.566 | 0.470 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.01s exceeded cutoff=1.98s |
| 30 | 45 | 1.35 | aborted | failed:slow_convergence | - | - | 1.863 | 6.191 | 12.401 | 0.465 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.01s exceeded cutoff=1.98s |
| 30 | 50 | 1.50 | aborted | failed:slow_convergence | - | - | 2.541 | 7.939 | 15.721 | 0.429 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.01s exceeded cutoff=1.98s |
| 30 | 55 | 1.65 | aborted | failed:slow_convergence | - | - | 2.941 | 7.808 | 46.306 | 0.426 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.01s exceeded cutoff=1.98s |
| 30 | 60 | 1.80 | aborted | failed:slow_convergence | - | - | 6.053 | 11.775 | 53.807 | 0.440 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.01s exceeded cutoff=1.98s |
| 30 | 65 | 1.95 | aborted | failed:slow_convergence | - | - | 6.516 | 24.450 | 82.023 | 0.439 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=2.06s |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 4.109 | 12.989 | 47.645 | 0.427 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.01s exceeded cutoff=1.98s |
| 30 | 75 | 2.25 | success | deadline_missed | - | 3.270 | 6.394 | 25.481 | 127.098 | 0.417 | 80.0 | none | - |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 1.050 | 2.178 | 23.257 | 0.754 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 10 | 0.40 | success | deadline_missed | - | 1.160 | 1.347 | 3.332 | 70.482 | 0.563 | 80 | none | - |
| 40 | 15 | 0.60 | success | deadline_missed | - | 1.400 | 1.612 | 4.957 | 44.260 | 0.427 | 80 | none | - |
| 40 | 20 | 0.80 | success | deadline_missed | - | 1.520 | 1.794 | 3.652 | 75.355 | 0.390 | 80 | none | - |
| 40 | 25 | 1 | success | deadline_missed | - | 1.800 | 2.998 | 9.106 | 68.931 | 0.300 | 72.4 | none | - |
| 40 | 30 | 1.20 | aborted | failed:slow_convergence | - | - | 1.236 | 2.316 | 4.615 | 0.496 | 72.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 35 | 1.40 | aborted | failed:slow_convergence | - | - | 2.185 | 7.693 | 20.807 | 0.470 | 72.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 40 | 1.60 | aborted | failed:slow_convergence | - | - | 2.694 | 8.908 | 24.182 | 0.423 | 72.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 45 | 1.80 | aborted | failed:slow_convergence | - | - | 2.805 | 4.978 | 33.568 | 0.445 | 72.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 4.345 | 13.292 | 46.371 | 0.435 | 72.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 2.772 | 5.103 | 21.686 | 0.423 | 33.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 4.792 | 19.796 | 39.570 | 0.412 | 29.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 6.007 | 20.867 | 80.430 | 0.410 | 33.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 70 | 2.80 | success | deadline_missed | - | 3.800 | 6.883 | 20.838 | 205.193 | 0.407 | 72.5 | none | - |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 5.268 | 18.741 | 35.197 | 0.167 | 11.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 5 | 0.25 | aborted | failed:slow_convergence | - | - | 4.715 | 10.034 | 18.777 | 0.758 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 10 | 0.50 | success | feasible | 0.200 | 1.350 | 0.413 | 0.777 | 1.636 | 0.609 | 80.0 | none | - |
| 50 | 15 | 0.75 | success | feasible | 0.423 | 1.450 | 0.797 | 1.538 | 3.950 | 0.459 | 80 | none | - |
| 50 | 20 | 1 | success | feasible | 0.892 | 1.750 | 3.786 | 11.724 | 46.738 | 0.310 | 64.3 | none | - |
| 50 | 25 | 1.25 | aborted | failed:slow_convergence | - | - | 2.239 | 10.654 | 21.339 | 0.496 | 65.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 30 | 1.50 | aborted | failed:slow_convergence | - | - | 4.657 | 4.794 | 92.909 | 0.443 | 65.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 35 | 1.75 | aborted | failed:slow_convergence | - | - | 3.835 | 19.062 | 48.149 | 0.432 | 65.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 40 | 2 | success | deadline_missed | - | 2.900 | 7.406 | 33.042 | 126.616 | 0.439 | 65.0 | none | - |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 2.137 | 3.696 | 16.039 | 0.424 | 36.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 7.007 | 26.383 | 78.168 | 0.436 | 30.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.06s |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 5.165 | 23.535 | 32.826 | 0.409 | 21.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 7.919 | 13.812 | 96.912 | 0.276 | 10.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.06s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 6.837 | 12.618 | 21.029 | 0.130 | 12.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 10.768 | 47.213 | 153.089 | 0.130 | 8.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 3.353 | 10.484 | 16.991 | 0.124 | 7.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 60 | 5 | 0.30 | success | deadline_missed | - | 1.200 | 1.209 | 1.871 | 65.936 | 0.579 | 80.0 | none | - |
| 60 | 10 | 0.60 | success | feasible | 0.488 | 1.620 | 0.652 | 1.178 | 1.762 | 0.821 | 80.0 | none | - |
| 60 | 15 | 0.90 | success | feasible | 0.535 | 1.620 | 0.794 | 1.317 | 11.704 | 0.406 | 61.4 | none | - |
| 60 | 20 | 1.20 | success | deadline_missed | - | 2.040 | 2.040 | 4.156 | 91.890 | 0.478 | 58.7 | none | - |
| 60 | 25 | 1.50 | aborted | failed:slow_convergence | - | - | 2.220 | 4.078 | 29.744 | 0.397 | 58.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.28s exceeded cutoff=2.23s |
| 60 | 30 | 1.80 | aborted | failed:slow_convergence | - | - | 2.788 | 6.110 | 45.125 | 0.425 | 58.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=1.98s |
| 60 | 35 | 2.10 | success | deadline_missed | - | 3.120 | 5.858 | 21.177 | 106.719 | 0.440 | 58.5 | none | - |
| 60 | 40 | 2.40 | success | deadline_missed | - | 3.420 | 6.364 | 26.133 | 110.568 | 0.401 | 58.3 | none | - |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 3.403 | 8.268 | 28.331 | 0.413 | 29.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.06s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 2.638 | 5.404 | 13.631 | 0.225 | 10.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.06s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 4.020 | 8.981 | 51.409 | 0.133 | 12.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.28s exceeded cutoff=2.23s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 5.220 | 18.030 | 50.379 | 0.132 | 7.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=1.98s |
| 60 | 65 | 3.90 | success | deadline_missed | - | 4.920 | 8.594 | 41.195 | 153.803 | 0.408 | 58.5 | none | - |
| 60 | 70 | 4.20 | aborted | failed:slow_convergence | - | - | 6.339 | 38.421 | 46.472 | 0.113 | 7.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.28s exceeded cutoff=2.23s |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 6.242 | 17.710 | 52.579 | 0.115 | 7.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.28s exceeded cutoff=2.23s |
| 70 | 5 | 0.35 | success | feasible | 0.023 | 0.980 | 0.451 | 0.857 | 3.507 | 0.587 | 74.7 | none | - |
| 70 | 10 | 0.70 | success | feasible | 0.385 | 1.470 | 0.767 | 1.241 | 11.240 | 0.303 | 77.6 | none | - |
| 70 | 15 | 1.05 | success | feasible | 0.923 | 1.820 | 2.547 | 12.036 | 50.768 | 0.435 | 53.8 | none | - |
| 70 | 20 | 1.40 | aborted | failed:slow_convergence | - | - | 2.304 | 8.686 | 13.056 | 0.456 | 53.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.24s exceeded cutoff=2.23s |
| 70 | 25 | 1.75 | aborted | failed:slow_convergence | - | - | 1.924 | 6.597 | 7.753 | 0.417 | 53.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 2.096 | 3.716 | 20.482 | 0.432 | 53.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 70 | 35 | 2.45 | aborted | failed:slow_convergence | - | - | 4.260 | 15.709 | 48.421 | 0.415 | 29.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 2.196 | 3.364 | 5.894 | 0.407 | 11.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 5.268 | 17.598 | 18.327 | 0.131 | 10.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.06s |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 7.995 | 40.007 | 76.398 | 0.128 | 11.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.24s exceeded cutoff=2.23s |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 5.254 | 15.923 | 37.946 | 0.109 | 6.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 70 | 60 | 4.20 | aborted | failed:slow_convergence | - | - | 6.216 | 24.821 | 27.448 | 0.111 | 7.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.06s |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 10.250 | 18.056 | 48.948 | 0.109 | 7.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 8.157 | 28.866 | 38.124 | 0.105 | 7.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.06s |
| 70 | 75 | 5.25 | aborted | failed:slow_convergence | - | - | 7.276 | 27.657 | 50.915 | 0.114 | 7.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 80 | 5 | 0.40 | success | feasible | 0.323 | 1.440 | 0.930 | 1.686 | 29.206 | 0.575 | 72.2 | none | - |
| 80 | 10 | 0.80 | success | feasible | 0.477 | 1.680 | 0.956 | 1.072 | 40.403 | 0.655 | 54.2 | none | - |
| 80 | 15 | 1.20 | success | feasible | 0.954 | 2 | 1.501 | 3.394 | 30.627 | 0.536 | 49.6 | none | - |
| 80 | 20 | 1.60 | aborted | failed:slow_convergence | - | - | 4.061 | 15.192 | 47.727 | 0.381 | 49.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.08s exceeded cutoff=2.06s |
| 80 | 25 | 2 | aborted | failed:slow_convergence | - | - | 1.502 | 3.074 | 3.289 | 0.418 | 49.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 30 | 2.40 | aborted | failed:slow_convergence | - | - | 3.920 | 7.099 | 55.861 | 0.400 | 27.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 4.029 | 12.250 | 15.788 | 0.392 | 9.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 4.228 | 13.579 | 41.704 | 0.131 | 9.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 4.636 | 17.063 | 35.886 | 0.126 | 8.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 50 | 4 | aborted | failed:slow_convergence | - | - | 11.005 | 21.380 | 48.949 | 0.109 | 7.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 4.400 | 6.989 | 46.205 | 0.112 | 7.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 3.520 | 9.948 | 12.183 | 0.108 | 7.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 4.380 | 11.690 | 22.604 | 0.108 | 7.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.24s exceeded cutoff=2.23s |
| 80 | 70 | 5.60 | aborted | failed:slow_convergence | - | - | 5.918 | 16.532 | 17.948 | 0.110 | 6.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 75 | 6 | aborted | failed:slow_convergence | - | - | 5.724 | 16.336 | 16.790 | 0.107 | 6.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 90 | 5 | 0.45 | success | feasible | 0.054 | 1.350 | 0.403 | 0.671 | 1.017 | 0.797 | 69.7 | none | - |
| 90 | 10 | 0.90 | success | feasible | 0.769 | 1.710 | 1.168 | 2.848 | 15.827 | 0.494 | 47.4 | none | - |
| 90 | 15 | 1.35 | aborted | failed:slow_convergence | - | - | 0.827 | 1.302 | 1.430 | 0.526 | 45.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 20 | 1.80 | aborted | failed:slow_convergence | - | - | 3.846 | 9.531 | 51.923 | 0.392 | 45.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.25s exceeded cutoff=2.23s |
| 90 | 25 | 2.25 | aborted | failed:slow_convergence | - | - | 1.696 | 3.530 | 4.847 | 0.384 | 27.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 5.326 | 26.278 | 32.299 | 0.372 | 26.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=2.06s |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 3.815 | 5.770 | 36.442 | 0.144 | 10.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 40 | 3.60 | aborted | failed:slow_convergence | - | - | 7.294 | 8.301 | 47.319 | 0.137 | 7.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 45 | 4.05 | aborted | failed:slow_convergence | - | - | 7.779 | 28.047 | 47.485 | 0.115 | 6.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 50 | 4.50 | aborted | failed:slow_convergence | - | - | 10.585 | 29.374 | 67.028 | 0.112 | 6.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 3.434 | 5.761 | 8.077 | 0.107 | 6.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 9.322 | 33.881 | 70.943 | 0.105 | 7.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.25s exceeded cutoff=2.23s |
| 90 | 65 | 5.85 | aborted | failed:slow_convergence | - | - | 10.012 | 20.989 | 48.438 | 0.102 | 5.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 70 | 6.30 | aborted | failed:slow_convergence | - | - | 9.132 | 18.521 | 66.858 | 0.114 | 6.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 7.925 | 19.404 | 69.565 | 0.093 | 5.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.25s exceeded cutoff=2.23s |
| 100 | 5 | 0.50 | aborted | failed:slow_convergence | - | - | 0.629 | 1.276 | 1.499 | 1.499 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 10 | 1 | success | feasible | 0.554 | 1.700 | 0.823 | 1.371 | 2.351 | 0.437 | 48.5 | none | - |
| 100 | 15 | 1.50 | aborted | failed:slow_convergence | - | - | 5.976 | 32.519 | 60.443 | 0.409 | 42.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.30s exceeded cutoff=2.23s |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 1.943 | 3.630 | 6.628 | 0.382 | 44.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 25 | 2.50 | success | deadline_missed | - | 3.600 | 10.558 | 51.926 | 134.420 | 0.369 | 42.1 | none | - |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 2.229 | 4.613 | 5.359 | 0.133 | 15.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 4.499 | 16.579 | 19.785 | 0.126 | 7.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 40 | 4 | aborted | failed:slow_convergence | - | - | 6.113 | 25.129 | 30.990 | 0.102 | 7.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 7.585 | 15.360 | 78.630 | 0.106 | 7.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 6.106 | 16.803 | 43.131 | 0.108 | 6.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 55 | 5.50 | aborted | failed:slow_convergence | - | - | 5.267 | 18.851 | 19.631 | 0.099 | 5.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 60 | 6 | aborted | failed:slow_convergence | - | - | 7.804 | 24.280 | 48.346 | 0.094 | 5.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 65 | 6.50 | aborted | failed:slow_convergence | - | - | 5.066 | 10.068 | 10.143 | 0.033 | 3.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 70 | 7 | aborted | failed:slow_convergence | - | - | 8.635 | 31.395 | 32.922 | 0.057 | 3.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.06s |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 6.122 | 14.168 | 33.273 | 0.056 | 1.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.30s exceeded cutoff=2.23s |
