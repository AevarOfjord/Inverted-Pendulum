# Control-Interval Sweep Summary for 1 Pendulum (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 55 / 55 / 55
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 70 ms / H=5
- Feasibility context: feasible
- Control interval: 70 ms, Horizon: 5 (0.35 s)
- Score: 0
- Convergence time: 0.980 s
- Avg / P95 / Max solve: 0.395 / 0.553 / 6.939 ms
- Cart max displacement: 0.587 m
- Max force: 74.7 N

## Why This Won

- Ranked from 55 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 60 ms / H=5 with max solve time 2.459 ms.
- Smallest cart displacement among converged rows: 20 ms / H=40 with cart max 0.291 m.
- Feasible coverage is 0.367 of the explored grid; relaxed-feasible coverage is 0.367.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms / H=5 | feasible | 0 | 0.980 | 0.395 | 0.553 | 6.939 | 0.587 | 74.7 |
| 2 | 40 ms / H=10 | feasible | 0.101 | 1.160 | 0.411 | 0.605 | 26.326 | 0.563 | 80 |
| 3 | 20 ms / H=20 | feasible | 0.107 | 1.120 | 0.336 | 0.601 | 2.780 | 0.533 | 80 |
| 4 | 60 ms / H=5 | feasible | 0.135 | 1.200 | 0.284 | 0.554 | 2.459 | 0.579 | 80.0 |
| 5 | 10 ms / H=25 | feasible | 0.149 | 1.090 | 0.451 | 0.670 | 16.641 | 0.640 | 80 |
| 6 | 20 ms / H=15 | feasible | 0.151 | 1.160 | 0.407 | 0.703 | 23.192 | 0.619 | 80 |
| 7 | 10 ms / H=35 | feasible | 0.185 | 1.060 | 0.686 | 1.168 | 43.062 | 0.624 | 80 |
| 8 | 10 ms / H=30 | feasible | 0.187 | 1.150 | 0.482 | 0.677 | 24.369 | 0.630 | 80 |

## Failure / Exclusion Breakdown

- `failed_run`: 95
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 55

## Best By Specialty

- Fastest convergence: 70 ms / H=5 (0.980 s)
- Lowest P95 solve time: 70 ms / H=5 (0.553 ms)
- Smallest cart displacement: 20 ms / H=40 (0.291 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=25 | feasible | 0.149 | 1.090 | 0.670 | 0.640 |
| 20 | 20 ms / H=20 | feasible | 0.107 | 1.120 | 0.601 | 0.533 |
| 30 | 30 ms / H=15 | feasible | 0.213 | 1.200 | 1.449 | 0.620 |
| 40 | 40 ms / H=10 | feasible | 0.101 | 1.160 | 0.605 | 0.563 |
| 50 | 50 ms / H=10 | feasible | 0.277 | 1.350 | 1.410 | 0.609 |
| 60 | 60 ms / H=5 | feasible | 0.135 | 1.200 | 0.554 | 0.579 |
| 70 | 70 ms / H=5 | feasible | 0 | 0.980 | 0.553 | 0.587 |
| 80 | 80 ms / H=5 | feasible | 0.329 | 1.440 | 0.917 | 0.575 |
| 90 | 90 ms / H=5 | feasible | 0.300 | 1.350 | 4.972 | 0.797 |
| 100 | 100 ms / H=10 | feasible | 0.474 | 1.700 | 2.011 | 0.437 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 70 ms / H=5 | feasible | 0 | 0.980 | 0.553 | 0.587 |
| 10 | 40 ms / H=10 | feasible | 0.101 | 1.160 | 0.605 | 0.563 |
| 15 | 20 ms / H=15 | feasible | 0.151 | 1.160 | 0.703 | 0.619 |
| 20 | 20 ms / H=20 | feasible | 0.107 | 1.120 | 0.601 | 0.533 |
| 25 | 10 ms / H=25 | feasible | 0.149 | 1.090 | 0.670 | 0.640 |
| 30 | 10 ms / H=30 | feasible | 0.187 | 1.150 | 0.677 | 0.630 |
| 35 | 10 ms / H=35 | feasible | 0.185 | 1.060 | 1.168 | 0.624 |
| 40 | 10 ms / H=40 | feasible | 0.194 | 1.090 | 1.083 | 0.638 |
| 45 | 10 ms / H=45 | feasible | 0.270 | 1.180 | 1.085 | 0.617 |
| 50 | 10 ms / H=50 | feasible | 0.374 | 1.200 | 2.361 | 0.373 |
| 55 | 10 ms / H=55 | feasible | 0.433 | 1.240 | 4.837 | 0.357 |
| 60 | 10 ms / H=60 | feasible | 0.516 | 1.350 | 6.285 | 0.421 |
| 65 | 10 ms / H=65 | feasible | 0.536 | 1.360 | 5.841 | 0.322 |
| 70 | 10 ms / H=70 | feasible | 0.598 | 1.410 | 7.781 | 0.322 |
| 75 | 10 ms / H=75 | feasible | 0.631 | 1.450 | 6.430 | 0.296 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 2.683 | 8.534 | 52.319 | 1.508 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.508m exceeded limit=1.500m |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 0.656 | 1.347 | 18.458 | 1.363 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.13s exceeded cutoff=2.12s |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 0.685 | 1.313 | 19.971 | 0.641 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.37s exceeded cutoff=2.36s |
| 10 | 20 | 0.20 | aborted | failed:slow_convergence | - | - | 0.972 | 2.183 | 19.268 | 0.642 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=1.99s exceeded cutoff=1.98s |
| 10 | 25 | 0.25 | success | feasible | 0.149 | 1.090 | 0.451 | 0.670 | 16.641 | 0.640 | 80 | none | - |
| 10 | 30 | 0.30 | success | feasible | 0.187 | 1.150 | 0.482 | 0.677 | 24.369 | 0.630 | 80 | none | - |
| 10 | 35 | 0.35 | success | feasible | 0.185 | 1.060 | 0.686 | 1.168 | 43.062 | 0.624 | 80 | none | - |
| 10 | 40 | 0.40 | success | feasible | 0.194 | 1.090 | 0.741 | 1.083 | 52.586 | 0.638 | 80 | none | - |
| 10 | 45 | 0.45 | success | feasible | 0.270 | 1.180 | 0.674 | 1.085 | 35.403 | 0.617 | 80 | none | - |
| 10 | 50 | 0.50 | success | feasible | 0.374 | 1.200 | 1.256 | 2.361 | 44.394 | 0.373 | 80 | none | - |
| 10 | 55 | 0.55 | success | feasible | 0.433 | 1.240 | 1.769 | 4.837 | 65.394 | 0.357 | 80 | none | - |
| 10 | 60 | 0.60 | success | feasible | 0.516 | 1.350 | 2.006 | 6.285 | 45.233 | 0.421 | 80 | none | - |
| 10 | 65 | 0.65 | success | feasible | 0.536 | 1.360 | 2.032 | 5.841 | 67.071 | 0.322 | 80 | none | - |
| 10 | 70 | 0.70 | success | feasible | 0.598 | 1.410 | 2.375 | 7.781 | 62.846 | 0.322 | 80 | none | - |
| 10 | 75 | 0.75 | success | feasible | 0.631 | 1.450 | 2.237 | 6.430 | 65.815 | 0.296 | 80 | none | - |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 0.359 | 0.787 | 2.559 | 1.456 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.14s exceeded cutoff=2.12s |
| 20 | 10 | 0.20 | aborted | failed:slow_convergence | - | - | 0.397 | 0.945 | 1.700 | 0.637 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 20 | 15 | 0.30 | success | feasible | 0.151 | 1.160 | 0.407 | 0.703 | 23.192 | 0.619 | 80 | none | - |
| 20 | 20 | 0.40 | success | feasible | 0.107 | 1.120 | 0.336 | 0.601 | 2.780 | 0.533 | 80 | none | - |
| 20 | 25 | 0.50 | success | feasible | 0.346 | 1.260 | 1.195 | 2.455 | 51.757 | 0.582 | 80 | none | - |
| 20 | 30 | 0.60 | success | feasible | 0.475 | 1.360 | 1.313 | 3.965 | 37.901 | 0.460 | 80 | none | - |
| 20 | 35 | 0.70 | success | feasible | 0.540 | 1.400 | 1.736 | 5.586 | 57.584 | 0.312 | 80 | none | - |
| 20 | 40 | 0.80 | success | feasible | 0.600 | 1.540 | 1.375 | 3.468 | 33.962 | 0.291 | 80 | none | - |
| 20 | 45 | 0.90 | success | feasible | 0.733 | 1.740 | 1.908 | 6.419 | 52.938 | 0.307 | 80 | none | - |
| 20 | 50 | 1 | success | feasible | 0.752 | 1.860 | 1.719 | 4.368 | 60.665 | 0.302 | 80.0 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.785 | 1.980 | 1.613 | 4.156 | 34.564 | 0.401 | 80 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.852 | 2.100 | 1.846 | 5.157 | 29.302 | 0.452 | 80.0 | none | - |
| 20 | 65 | 1.30 | aborted | failed:slow_convergence | - | - | 2.428 | 6.196 | 37.303 | 0.464 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 20 | 70 | 1.40 | success | feasible | 0.894 | 2.360 | 2.483 | 7.190 | 101.949 | 0.442 | 80.0 | none | - |
| 20 | 75 | 1.50 | aborted | failed:slow_convergence | - | - | 3.306 | 15.849 | 49.686 | 0.416 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.48s exceeded cutoff=2.47s |
| 30 | 5 | 0.15 | aborted | failed:slow_convergence | - | - | 0.250 | 0.448 | 0.744 | 0.845 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.13s exceeded cutoff=2.12s |
| 30 | 10 | 0.30 | success | feasible | 0.306 | 1.350 | 0.795 | 1.857 | 34.234 | 0.608 | 80 | none | - |
| 30 | 15 | 0.45 | success | feasible | 0.213 | 1.200 | 0.741 | 1.449 | 32.514 | 0.620 | 80 | none | - |
| 30 | 20 | 0.60 | success | feasible | 0.283 | 1.350 | 0.809 | 1.489 | 26.407 | 0.529 | 80 | none | - |
| 30 | 25 | 0.75 | success | feasible | 0.462 | 1.440 | 1.014 | 2.779 | 25.623 | 0.437 | 80.0 | none | - |
| 30 | 30 | 0.90 | success | feasible | 0.720 | 1.890 | 1.193 | 4.162 | 15.722 | 0.472 | 80 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.728 | 1.920 | 1.430 | 4.130 | 47.646 | 0.340 | 80 | none | - |
| 30 | 40 | 1.20 | aborted | failed:slow_convergence | - | - | 1.308 | 3.127 | 15.181 | 0.470 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.01s exceeded cutoff=1.98s |
| 30 | 45 | 1.35 | success | feasible | 0.826 | 2.310 | 1.969 | 5.865 | 92.871 | 0.465 | 80.0 | none | - |
| 30 | 50 | 1.50 | aborted | failed:slow_convergence | - | - | 2.114 | 9.853 | 15.958 | 0.429 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.13s exceeded cutoff=2.12s |
| 30 | 55 | 1.65 | aborted | failed:slow_convergence | - | - | 1.779 | 3.189 | 21.148 | 0.426 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.13s exceeded cutoff=2.12s |
| 30 | 60 | 1.80 | aborted | failed:slow_convergence | - | - | 2.613 | 6.040 | 27.654 | 0.444 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.01s exceeded cutoff=1.98s |
| 30 | 65 | 1.95 | aborted | failed:slow_convergence | - | - | 3.207 | 9.970 | 59.359 | 0.439 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.49s exceeded cutoff=2.47s |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 2.813 | 7.559 | 18.536 | 0.427 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.01s exceeded cutoff=1.98s |
| 30 | 75 | 2.25 | success | feasible | 0.898 | 3.300 | 2.816 | 7.215 | 84.987 | 0.418 | 80.0 | none | - |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 0.444 | 1.183 | 1.683 | 0.754 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.48s exceeded cutoff=2.47s |
| 40 | 10 | 0.40 | success | feasible | 0.101 | 1.160 | 0.411 | 0.605 | 26.326 | 0.563 | 80 | none | - |
| 40 | 15 | 0.60 | success | feasible | 0.412 | 1.400 | 0.926 | 2.791 | 23.716 | 0.427 | 80 | none | - |
| 40 | 20 | 0.80 | success | feasible | 0.515 | 1.520 | 1.145 | 3.291 | 36.712 | 0.390 | 80 | none | - |
| 40 | 25 | 1 | success | feasible | 0.593 | 1.800 | 1.295 | 2.199 | 25.734 | 0.300 | 72.4 | none | - |
| 40 | 30 | 1.20 | aborted | failed:slow_convergence | - | - | 1.846 | 6.068 | 19.073 | 0.496 | 72.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 35 | 1.40 | aborted | failed:slow_convergence | - | - | 1.980 | 8.320 | 17.652 | 0.470 | 72.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 40 | 1.60 | aborted | failed:slow_convergence | - | - | 1.867 | 7.638 | 9.882 | 0.423 | 72.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 40 | 45 | 1.80 | aborted | failed:slow_convergence | - | - | 1.772 | 3.602 | 7.815 | 0.445 | 72.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 2.393 | 10.181 | 14.032 | 0.436 | 72.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 1.959 | 3.883 | 11.500 | 0.423 | 72.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.40s exceeded cutoff=2.36s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 3.378 | 8.377 | 60.553 | 0.412 | 29.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 3.094 | 10.382 | 18.084 | 0.411 | 33.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.40s exceeded cutoff=2.36s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 3.024 | 8.993 | 24.034 | 0.390 | 12.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 2.711 | 4.552 | 17.450 | 0.348 | 11.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 50 | 5 | 0.25 | aborted | failed:slow_convergence | - | - | 0.413 | 0.866 | 1.846 | 0.758 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.15s exceeded cutoff=2.12s |
| 50 | 10 | 0.50 | success | feasible | 0.277 | 1.350 | 0.580 | 1.410 | 8.277 | 0.609 | 80.0 | none | - |
| 50 | 15 | 0.75 | success | feasible | 0.411 | 1.450 | 0.754 | 1.661 | 16.136 | 0.459 | 80 | none | - |
| 50 | 20 | 1 | success | feasible | 0.607 | 1.750 | 1.563 | 3.472 | 58.112 | 0.310 | 64.3 | none | - |
| 50 | 25 | 1.25 | aborted | failed:slow_convergence | - | - | 2.952 | 9.875 | 61.059 | 0.496 | 65.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 30 | 1.50 | success | feasible | 0.874 | 2.450 | 2.467 | 11.149 | 46.174 | 0.429 | 65.0 | none | - |
| 50 | 35 | 1.75 | aborted | failed:slow_convergence | - | - | 1.427 | 4.253 | 6.585 | 0.432 | 65.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 40 | 2 | aborted | failed:slow_convergence | - | - | 2.184 | 7.867 | 27.651 | 0.439 | 65.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.50s exceeded cutoff=2.47s |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 1.820 | 4.166 | 12.486 | 0.424 | 65.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.15s exceeded cutoff=2.12s |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 1.954 | 3.924 | 14.467 | 0.411 | 27.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 3.231 | 7.633 | 35.145 | 0.409 | 29.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.15s exceeded cutoff=2.12s |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 2.700 | 10.321 | 16.705 | 0.157 | 10.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 2.447 | 4.876 | 14.883 | 0.130 | 12.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 4.266 | 14.334 | 46.607 | 0.156 | 11.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.50s exceeded cutoff=2.47s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 2.946 | 8.463 | 24.000 | 0.124 | 7.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 60 | 5 | 0.30 | success | feasible | 0.135 | 1.200 | 0.284 | 0.554 | 2.459 | 0.579 | 80.0 | none | - |
| 60 | 10 | 0.60 | success | feasible | 0.481 | 1.620 | 0.918 | 2.117 | 22.432 | 0.821 | 80.0 | none | - |
| 60 | 15 | 0.90 | success | feasible | 0.503 | 1.620 | 1.324 | 3.005 | 55.336 | 0.406 | 61.4 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.661 | 2.040 | 1.504 | 2.790 | 55.958 | 0.478 | 58.7 | none | - |
| 60 | 25 | 1.50 | aborted | failed:slow_convergence | - | - | 0.976 | 2.039 | 2.957 | 0.397 | 58.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 60 | 30 | 1.80 | aborted | failed:slow_convergence | - | - | 1.003 | 2.262 | 4.842 | 0.425 | 58.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=1.98s |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 1.296 | 2.429 | 2.994 | 0.440 | 58.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=1.98s |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 2.042 | 6.380 | 15.755 | 0.416 | 27.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=1.98s |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 2.125 | 5.659 | 16.308 | 0.413 | 29.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 2.717 | 7.711 | 26.317 | 0.297 | 10.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 1.936 | 3.987 | 6.495 | 0.133 | 12.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 3.978 | 13.129 | 43.060 | 0.132 | 7.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=1.98s |
| 60 | 65 | 3.90 | aborted | failed:slow_convergence | - | - | 2.338 | 3.807 | 10.024 | 0.114 | 7.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=1.98s |
| 60 | 70 | 4.20 | success | feasible | 0.880 | 5.220 | 2.890 | 9.556 | 56.151 | 0.401 | 58.3 | none | - |
| 60 | 75 | 4.50 | success | feasible | 0.881 | 5.520 | 2.877 | 8.615 | 76.133 | 0.408 | 58.5 | none | - |
| 70 | 5 | 0.35 | success | feasible | 0 | 0.980 | 0.395 | 0.553 | 6.939 | 0.587 | 74.7 | none | - |
| 70 | 10 | 0.70 | success | feasible | 0.519 | 1.470 | 1.918 | 7.578 | 54.949 | 0.303 | 77.6 | none | - |
| 70 | 15 | 1.05 | success | feasible | 0.544 | 1.820 | 0.730 | 1.423 | 6.552 | 0.435 | 53.8 | none | - |
| 70 | 20 | 1.40 | aborted | failed:slow_convergence | - | - | 1.783 | 4.022 | 20.417 | 0.456 | 53.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 70 | 25 | 1.75 | aborted | failed:slow_convergence | - | - | 1.696 | 4.573 | 18.141 | 0.417 | 53.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 1.698 | 2.108 | 15.243 | 0.432 | 53.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 70 | 35 | 2.45 | aborted | failed:slow_convergence | - | - | 2.118 | 5.880 | 9.870 | 0.415 | 29.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 1.769 | 3.867 | 7.868 | 0.407 | 30.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.17s exceeded cutoff=2.12s |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 2.376 | 7.453 | 13.246 | 0.181 | 10.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.17s exceeded cutoff=2.12s |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 2.455 | 6.580 | 9.479 | 0.128 | 8.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 3.386 | 6.960 | 32.964 | 0.127 | 8.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.17s exceeded cutoff=2.12s |
| 70 | 60 | 4.20 | aborted | failed:slow_convergence | - | - | 2.918 | 6.176 | 10.483 | 0.111 | 7.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.38s exceeded cutoff=2.36s |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 5.636 | 14.352 | 49.157 | 0.109 | 7.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=1.98s |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 3.093 | 5.779 | 20.051 | 0.107 | 7.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.17s exceeded cutoff=2.12s |
| 70 | 75 | 5.25 | success | feasible | 0.900 | 6.300 | 3.179 | 10.628 | 34.253 | 0.407 | 53.4 | none | - |
| 80 | 5 | 0.40 | success | feasible | 0.329 | 1.440 | 0.499 | 0.917 | 11.269 | 0.575 | 72.2 | none | - |
| 80 | 10 | 0.80 | success | feasible | 0.456 | 1.680 | 0.794 | 1.572 | 12.134 | 0.655 | 54.2 | none | - |
| 80 | 15 | 1.20 | success | feasible | 0.615 | 2 | 1.054 | 1.891 | 29.073 | 0.536 | 49.6 | none | - |
| 80 | 20 | 1.60 | aborted | failed:slow_convergence | - | - | 2.367 | 7.843 | 21.037 | 0.381 | 49.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 25 | 2 | aborted | failed:slow_convergence | - | - | 1.463 | 3.273 | 12.218 | 0.418 | 49.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.40s exceeded cutoff=2.36s |
| 80 | 30 | 2.40 | aborted | failed:slow_convergence | - | - | 1.971 | 2.714 | 21.092 | 0.400 | 29.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 2.287 | 9.791 | 15.106 | 0.392 | 9.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 1.407 | 2.133 | 3.481 | 0.131 | 9.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 2.560 | 7.766 | 16.023 | 0.126 | 8.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 80 | 50 | 4 | aborted | failed:slow_convergence | - | - | 5.935 | 19.709 | 79.307 | 0.109 | 7.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 2.557 | 3.960 | 10.647 | 0.112 | 7.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.40s exceeded cutoff=2.36s |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 2.915 | 7.331 | 17.685 | 0.108 | 7.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 8.919 | 30.244 | 66.080 | 0.108 | 7.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.48s exceeded cutoff=2.47s |
| 80 | 70 | 5.60 | aborted | failed:slow_convergence | - | - | 4.248 | 13.342 | 31.965 | 0.110 | 6.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 80 | 75 | 6 | aborted | failed:slow_convergence | - | - | 2.638 | 3.520 | 4.739 | 0.107 | 6.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 90 | 5 | 0.45 | success | feasible | 0.300 | 1.350 | 1.293 | 4.972 | 37.962 | 0.797 | 69.7 | none | - |
| 90 | 10 | 0.90 | success | feasible | 0.476 | 1.710 | 0.844 | 1.637 | 7.201 | 0.494 | 47.4 | none | - |
| 90 | 15 | 1.35 | aborted | failed:slow_convergence | - | - | 0.836 | 1.427 | 1.774 | 0.526 | 45.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 90 | 20 | 1.80 | aborted | failed:slow_convergence | - | - | 1.875 | 9.876 | 14.420 | 0.392 | 45.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 90 | 25 | 2.25 | aborted | failed:slow_convergence | - | - | 1.557 | 3.427 | 6.117 | 0.384 | 45.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 1.969 | 6.187 | 7.461 | 0.372 | 26.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 4.323 | 12.055 | 56.067 | 0.144 | 10.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 90 | 40 | 3.60 | aborted | failed:slow_convergence | - | - | 1.925 | 3.944 | 4.526 | 0.137 | 7.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 45 | 4.05 | aborted | failed:slow_convergence | - | - | 3.961 | 16.003 | 25.493 | 0.115 | 6.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 50 | 4.50 | aborted | failed:slow_convergence | - | - | 4.057 | 7.444 | 22.774 | 0.112 | 6.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 4.135 | 17.542 | 27.280 | 0.107 | 7.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.52s exceeded cutoff=2.47s |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 3.673 | 13.515 | 16.733 | 0.103 | 4.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 65 | 5.85 | aborted | failed:slow_convergence | - | - | 3.822 | 9.639 | 10.022 | 0.102 | 7.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.16s exceeded cutoff=2.12s |
| 90 | 70 | 6.30 | aborted | failed:slow_convergence | - | - | 4.284 | 14.700 | 16.029 | 0.114 | 6.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=1.98s |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 8.284 | 23.395 | 102.683 | 0.101 | 5.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.52s exceeded cutoff=2.47s |
| 100 | 5 | 0.50 | aborted | failed:slow_convergence | - | - | 0.671 | 1.548 | 3.880 | 1.499 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 10 | 1 | success | feasible | 0.474 | 1.700 | 1.150 | 2.011 | 17.716 | 0.437 | 48.5 | none | - |
| 100 | 15 | 1.50 | aborted | failed:slow_convergence | - | - | 1.034 | 1.660 | 4.882 | 0.409 | 42.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.20s exceeded cutoff=2.12s |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 2.410 | 6.521 | 22.947 | 0.382 | 44.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.40s exceeded cutoff=2.36s |
| 100 | 25 | 2.50 | aborted | failed:slow_convergence | - | - | 3.658 | 20.308 | 21.817 | 0.369 | 31.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 1.577 | 3.636 | 5.219 | 0.133 | 15.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 35 | 3.50 | success | feasible | 0.811 | 4.500 | 3.181 | 10.157 | 45.303 | 0.363 | 42.1 | none | - |
| 100 | 40 | 4 | aborted | failed:slow_convergence | - | - | 2.302 | 4.150 | 7.699 | 0.102 | 7.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.20s exceeded cutoff=2.12s |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 3.834 | 16.253 | 22.139 | 0.106 | 7.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 4.599 | 13.440 | 18.102 | 0.108 | 7.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.40s exceeded cutoff=2.36s |
| 100 | 55 | 5.50 | aborted | failed:slow_convergence | - | - | 2.483 | 4.433 | 5.338 | 0.099 | 5.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.20s exceeded cutoff=2.12s |
| 100 | 60 | 6 | aborted | failed:slow_convergence | - | - | 3.522 | 6.133 | 7.901 | 0.094 | 5.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
| 100 | 65 | 6.50 | aborted | failed:slow_convergence | - | - | 3.740 | 7.227 | 15.050 | 0.077 | 3.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.20s exceeded cutoff=2.12s |
| 100 | 70 | 7 | aborted | failed:slow_convergence | - | - | 4.308 | 12.850 | 18.849 | 0.076 | 3.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.20s exceeded cutoff=2.12s |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 4.840 | 12.595 | 12.995 | 0.026 | 1.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.00s exceeded cutoff=1.98s |
