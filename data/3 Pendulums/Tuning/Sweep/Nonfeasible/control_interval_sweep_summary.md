# Control-Interval Sweep Summary for 3 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 33 / 33 / 33
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 30 ms / H=30
- Feasibility context: feasible
- Control interval: 30 ms, Horizon: 30 (0.90 s)
- Score: 0.031
- Convergence time: 1.740 s
- Avg / P95 / Max solve: 1.342 / 1.560 / 48.050 ms
- Cart max displacement: 0.762 m
- Max force: 80 N

## Why This Won

- Ranked from 33 scoreable candidates after `strict` filtering.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 100 ms / H=15 with max solve time 18.864 ms.
- Smallest cart displacement among converged rows: 80 ms / H=20 with cart max 0.482 m.
- Feasible coverage is 0.220 of the explored grid; relaxed-feasible coverage is 0.220.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 30 ms / H=30 | feasible | 0.031 | 1.740 | 1.342 | 1.560 | 48.050 | 0.762 | 80 |
| 2 | 20 ms / H=45 | feasible | 0.084 | 1.720 | 1.953 | 2.552 | 39.413 | 0.755 | 80 |
| 3 | 30 ms / H=35 | feasible | 0.138 | 1.860 | 1.752 | 2.031 | 50.519 | 0.862 | 36.4 |
| 4 | 40 ms / H=25 | feasible | 0.142 | 1.840 | 2.332 | 3.699 | 50.248 | 0.832 | 69.5 |
| 5 | 50 ms / H=20 | feasible | 0.150 | 1.900 | 1.776 | 2.696 | 49.725 | 0.872 | 37.0 |
| 6 | 20 ms / H=50 | feasible | 0.184 | 1.780 | 2.101 | 3.119 | 50.809 | 0.781 | 70.4 |
| 7 | 20 ms / H=55 | feasible | 0.189 | 1.840 | 2.235 | 2.977 | 29.870 | 0.886 | 36.0 |
| 8 | 100 ms / H=10 | feasible | 0.197 | 2 | 1.436 | 1.580 | 26.246 | 0.948 | 36.9 |

## Failure / Exclusion Breakdown

- `failed_run`: 117
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 33

## Best By Specialty

- Fastest convergence: 20 ms / H=45 (1.720 s)
- Lowest P95 solve time: 30 ms / H=30 (1.560 ms)
- Smallest cart displacement: 80 ms / H=20 (0.482 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=40 | failed:track_limit_exceeded | - | 1.070 | 11.011 | 1.506 |
| 20 | 20 ms / H=45 | feasible | 0.084 | 1.720 | 2.552 | 0.755 |
| 30 | 30 ms / H=30 | feasible | 0.031 | 1.740 | 1.560 | 0.762 |
| 40 | 40 ms / H=25 | feasible | 0.142 | 1.840 | 3.699 | 0.832 |
| 50 | 50 ms / H=20 | feasible | 0.150 | 1.900 | 2.696 | 0.872 |
| 60 | 60 ms / H=15 | feasible | 0.320 | 2.100 | 5.246 | 0.642 |
| 70 | 70 ms / H=20 | feasible | 0.562 | 2.380 | 9.289 | 0.833 |
| 80 | 80 ms / H=20 | feasible | 0.586 | 2.400 | 10.431 | 0.482 |
| 100 | 100 ms / H=10 | feasible | 0.197 | 2 | 1.580 | 0.948 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 100 ms / H=10 | feasible | 0.197 | 2 | 1.580 | 0.948 |
| 15 | 60 ms / H=15 | feasible | 0.320 | 2.100 | 5.246 | 0.642 |
| 20 | 50 ms / H=20 | feasible | 0.150 | 1.900 | 2.696 | 0.872 |
| 25 | 40 ms / H=25 | feasible | 0.142 | 1.840 | 3.699 | 0.832 |
| 30 | 30 ms / H=30 | feasible | 0.031 | 1.740 | 1.560 | 0.762 |
| 35 | 30 ms / H=35 | feasible | 0.138 | 1.860 | 2.031 | 0.862 |
| 40 | 30 ms / H=40 | feasible | 0.212 | 1.980 | 2.475 | 0.919 |
| 45 | 20 ms / H=45 | feasible | 0.084 | 1.720 | 2.552 | 0.755 |
| 50 | 20 ms / H=50 | feasible | 0.184 | 1.780 | 3.119 | 0.781 |
| 55 | 20 ms / H=55 | feasible | 0.189 | 1.840 | 2.977 | 0.886 |
| 60 | 20 ms / H=60 | feasible | 0.303 | 1.960 | 3.154 | 0.915 |
| 65 | 20 ms / H=65 | feasible | 0.541 | 2.060 | 17.022 | 0.932 |
| 70 | 20 ms / H=70 | feasible | 0.597 | 2.140 | 15.268 | 0.910 |
| 75 | 20 ms / H=75 | feasible | 0.634 | 2.220 | 8.707 | 0.767 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:slow_convergence | - | - | 0.736 | 1.173 | 37.016 | 0.243 | 16.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 1.041 | 1.455 | 30.059 | 0.505 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.75s exceeded cutoff=2.74s |
| 10 | 15 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 1.549 | 5.484 | 18.545 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 1.784 | 4.576 | 16.491 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 25 | 0.25 | aborted | failed:slow_convergence | - | - | 2.326 | 8.034 | 37.488 | 1.321 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 2.615 | 9.975 | 26.628 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 35 | 0.35 | aborted | failed:slow_convergence | - | - | 2.812 | 9.228 | 39.962 | 1.496 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | 1.070 | 3.981 | 11.011 | 61.856 | 1.506 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.506m exceeded limit=1.500m |
| 10 | 45 | 0.45 | aborted | failed:track_limit_exceeded | - | 1.160 | 4.425 | 14.000 | 65.683 | 1.517 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.517m exceeded limit=1.500m |
| 10 | 50 | 0.50 | aborted | failed:slow_convergence | - | - | 4.761 | 15.541 | 65.162 | 1.167 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 10 | 55 | 0.55 | aborted | failed:slow_convergence | - | - | 5.157 | 15.370 | 86.584 | 0.871 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.75s exceeded cutoff=2.74s |
| 10 | 60 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 7.727 | 22.427 | 56.285 | 1.507 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.507m exceeded limit=1.500m |
| 10 | 65 | 0.65 | aborted | failed:track_limit_exceeded | - | - | 11.649 | 31.226 | 56.778 | 1.546 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.546m exceeded limit=1.500m |
| 10 | 70 | 0.70 | aborted | failed:slow_convergence | - | - | 5.432 | 13.919 | 53.132 | 0.950 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 10 | 75 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 10.356 | 30.550 | 56.760 | 1.538 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.538m exceeded limit=1.500m |
| 20 | 5 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 0.796 | 1.166 | 20.887 | 1.589 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.589m exceeded limit=1.500m |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 1.129 | 3.044 | 8.230 | 1.502 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.502m exceeded limit=1.500m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.813 | 5.019 | 32.752 | 1.655 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.655m exceeded limit=1.500m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | 1.220 | 1.852 | 8.406 | 19.268 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 1.925 | 5.092 | 10.966 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 20 | 30 | 0.60 | aborted | failed:slow_convergence | - | - | 2.969 | 12.137 | 27.454 | 0.716 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 5.500 | 15.657 | 58.102 | 1.508 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.508m exceeded limit=1.500m |
| 20 | 40 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 6.055 | 16.772 | 23.025 | 1.593 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.593m exceeded limit=1.500m |
| 20 | 45 | 0.90 | success | feasible | 0.084 | 1.720 | 1.953 | 2.552 | 39.413 | 0.755 | 80 | none | - |
| 20 | 50 | 1 | success | feasible | 0.184 | 1.780 | 2.101 | 3.119 | 50.809 | 0.781 | 70.4 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.189 | 1.840 | 2.235 | 2.977 | 29.870 | 0.886 | 36.0 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.303 | 1.960 | 2.489 | 3.154 | 45.100 | 0.915 | 36.4 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.541 | 2.060 | 5.279 | 17.022 | 70.219 | 0.932 | 35.5 | none | - |
| 20 | 70 | 1.40 | success | feasible | 0.597 | 2.140 | 5.257 | 15.268 | 68.709 | 0.910 | 40.3 | none | - |
| 20 | 75 | 1.50 | success | feasible | 0.634 | 2.220 | 3.989 | 8.707 | 57.697 | 0.767 | 45.3 | none | - |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 1.007 | 4.290 | 12.489 | 1.501 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.501m exceeded limit=1.500m |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.470 | 4.337 | 17.469 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 2.354 | 7.466 | 30.176 | 1.519 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.519m exceeded limit=1.500m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 2.094 | 6.578 | 10.563 | 1.583 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.583m exceeded limit=1.500m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 3.994 | 11.830 | 29.183 | 1.661 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.661m exceeded limit=1.500m |
| 30 | 30 | 0.90 | success | feasible | 0.031 | 1.740 | 1.342 | 1.560 | 48.050 | 0.762 | 80 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.138 | 1.860 | 1.752 | 2.031 | 50.519 | 0.862 | 36.4 | none | - |
| 30 | 40 | 1.20 | success | feasible | 0.212 | 1.980 | 1.780 | 2.475 | 29.527 | 0.919 | 36.2 | none | - |
| 30 | 45 | 1.35 | success | feasible | 0.545 | 2.100 | 3.932 | 13.321 | 70.766 | 0.917 | 34.3 | none | - |
| 30 | 50 | 1.50 | success | feasible | 0.602 | 2.280 | 3.527 | 8.973 | 69.022 | 0.636 | 41.9 | none | - |
| 30 | 55 | 1.65 | success | feasible | 0.727 | 2.400 | 4.172 | 10.830 | 56.937 | 0.556 | 44.6 | none | - |
| 30 | 60 | 1.80 | success | feasible | 0.850 | 2.490 | 4.913 | 15.237 | 52.847 | 0.721 | 42.5 | none | - |
| 30 | 65 | 1.95 | aborted | failed:slow_convergence | - | - | 4.654 | 10.759 | 20.572 | 0.979 | 31.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.73s exceeded cutoff=2.72s |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 4.842 | 15.030 | 23.376 | 1.169 | 34.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.73s exceeded cutoff=2.72s |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 6.071 | 20.410 | 34.896 | 1.292 | 34.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.73s exceeded cutoff=2.72s |
| 40 | 5 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 1.119 | 4.199 | 13.774 | 1.595 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.595m exceeded limit=1.500m |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 1.914 | 6.303 | 10.983 | 1.584 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.584m exceeded limit=1.500m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 2.726 | 7.322 | 26.059 | 1.684 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.684m exceeded limit=1.500m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 5.260 | 14.217 | 60.914 | 1.730 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.730m exceeded limit=1.500m |
| 40 | 25 | 1 | success | feasible | 0.142 | 1.840 | 2.332 | 3.699 | 50.248 | 0.832 | 69.5 | none | - |
| 40 | 30 | 1.20 | success | feasible | 0.425 | 2.040 | 3.874 | 12.301 | 66.296 | 0.937 | 35.9 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.544 | 2.200 | 4.193 | 13.346 | 41.908 | 0.800 | 33.9 | none | - |
| 40 | 40 | 1.60 | success | feasible | 0.597 | 2.360 | 3.588 | 7.638 | 71.364 | 0.497 | 40.7 | none | - |
| 40 | 45 | 1.80 | success | feasible | 0.867 | 2.520 | 4.827 | 14.481 | 51.375 | 0.747 | 39.5 | none | - |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 5.209 | 12.626 | 40.412 | 1.108 | 29.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 5.031 | 13.596 | 17.724 | 1.303 | 31.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 7.224 | 15.730 | 48.633 | 1.487 | 34.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 10.766 | 31.729 | 51.455 | 1.499 | 35.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 9.458 | 20.775 | 79.494 | 1.488 | 32.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 8.590 | 23.138 | 28.927 | 0.892 | 26.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.76s exceeded cutoff=2.74s |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 2.382 | 7.845 | 43.512 | 1.516 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.516m exceeded limit=1.500m |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 1.374 | 3.181 | 3.295 | 1.998 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.998m exceeded limit=1.500m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 3.918 | 4.830 | 49.673 | 1.552 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.552m exceeded limit=1.500m |
| 50 | 20 | 1 | success | feasible | 0.150 | 1.900 | 1.776 | 2.696 | 49.725 | 0.872 | 37.0 | none | - |
| 50 | 25 | 1.25 | aborted | failed:track_limit_exceeded | - | - | 3.858 | 15.255 | 38.136 | 1.700 | 36.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.700m exceeded limit=1.500m |
| 50 | 30 | 1.50 | success | feasible | 0.759 | 2.500 | 3.615 | 10.502 | 59.584 | 0.767 | 46.3 | none | - |
| 50 | 35 | 1.75 | success | feasible | 0.734 | 2.450 | 4.014 | 10.861 | 48.442 | 0.595 | 37.6 | none | - |
| 50 | 40 | 2 | aborted | failed:slow_convergence | - | - | 3.392 | 5.790 | 17.447 | 1.113 | 33.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.75s exceeded cutoff=2.72s |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 5.652 | 16.483 | 27.636 | 1.415 | 30.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.75s exceeded cutoff=2.74s |
| 50 | 50 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 8.359 | 24.381 | 54.008 | 1.500 | 15.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 7.986 | 15.167 | 78.714 | 1.500 | 33.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.75s exceeded cutoff=2.74s |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 9.161 | 27.464 | 55.323 | 0.867 | 32.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=2.74s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 7.224 | 17.508 | 39.492 | 1.500 | 16.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.75s exceeded cutoff=2.72s |
| 50 | 70 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 9.959 | 22.091 | 59.858 | 1.500 | 13.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 8.722 | 18.242 | 57.026 | 1.500 | 17.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.75s exceeded cutoff=2.74s |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.699 | 1.147 | 2.241 | 1.827 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.827m exceeded limit=1.500m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 2.744 | 4.811 | 32.454 | 1.529 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.529m exceeded limit=1.500m |
| 60 | 15 | 0.90 | success | feasible | 0.320 | 2.100 | 1.883 | 5.246 | 19.172 | 0.642 | 40.4 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.480 | 2.280 | 2.348 | 6.571 | 45.971 | 1.011 | 34.4 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0.481 | 2.220 | 3.570 | 9.345 | 90.338 | 0.724 | 32.6 | none | - |
| 60 | 30 | 1.80 | success | feasible | 0.802 | 2.520 | 4.038 | 12.815 | 53.843 | 0.745 | 34.0 | none | - |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 3.600 | 8.682 | 22.946 | 1.283 | 31.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.76s exceeded cutoff=2.72s |
| 60 | 40 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 4.269 | 12.064 | 16.565 | 1.500 | 15.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 60 | 45 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 5.302 | 13.760 | 28.604 | 1.500 | 15.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 6.409 | 20.684 | 28.588 | 0.841 | 28.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.76s exceeded cutoff=2.74s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 8.097 | 22.868 | 61.245 | 1.500 | 17.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.76s exceeded cutoff=2.72s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 8.104 | 20.497 | 61.908 | 1.500 | 18.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.76s exceeded cutoff=2.72s |
| 60 | 65 | 3.90 | aborted | failed:slow_convergence | - | - | 8.581 | 20.350 | 69.334 | 1.500 | 13.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.76s exceeded cutoff=2.72s |
| 60 | 70 | 4.20 | aborted | failed:slow_convergence | - | - | 10.620 | 32.230 | 55.165 | 1.500 | 14.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.76s exceeded cutoff=2.74s |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 9.778 | 25.917 | 34.606 | 1.500 | 9.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.76s exceeded cutoff=2.72s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 2.416 | 5.711 | 32.714 | 1.648 | 57.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.648m exceeded limit=1.500m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 4.420 | 17.348 | 43.314 | 1.633 | 64.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.633m exceeded limit=1.500m |
| 70 | 15 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 7.822 | 42.018 | 64.402 | 1.738 | 68.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.738m exceeded limit=1.500m |
| 70 | 20 | 1.40 | success | feasible | 0.562 | 2.380 | 3.607 | 9.289 | 72.416 | 0.833 | 27.5 | none | - |
| 70 | 25 | 1.75 | success | feasible | 0.778 | 2.660 | 3.870 | 10.770 | 51.446 | 0.899 | 32.9 | none | - |
| 70 | 30 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 7.041 | 19.570 | 44.646 | 1.500 | 15.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 5.493 | 15.752 | 16.236 | 1.500 | 14.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 70 | 40 | 2.80 | success | feasible | 0.953 | 4.620 | 7.743 | 30.057 | 119.787 | 1.500 | 32.7 | none | - |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 8.767 | 23.468 | 68.350 | 1.254 | 14.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.73s exceeded cutoff=2.72s |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 8.015 | 18.082 | 22.730 | 1.500 | 18.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.73s exceeded cutoff=2.72s |
| 70 | 55 | 3.85 | aborted | failed:track_limit_exceeded | - | - | 9.063 | 20.617 | 24.663 | 1.500 | 13.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 12.000 | 30.474 | 50.181 | 1.500 | 14.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 12.631 | 28.175 | 103.592 | 1.333 | 15.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.73s exceeded cutoff=2.72s |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 11.122 | 27.228 | 41.623 | 0.982 | 15.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.73s exceeded cutoff=2.72s |
| 70 | 75 | 5.25 | aborted | failed:slow_convergence | - | - | 12.671 | 26.699 | 37.071 | 1.500 | 15.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.73s exceeded cutoff=2.72s |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 2.209 | 10.867 | 15.236 | 1.837 | 75.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.837m exceeded limit=1.500m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 1.862 | 2.748 | 13.666 | 1.781 | 74.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.781m exceeded limit=1.500m |
| 80 | 15 | 1.20 | aborted | failed:slow_convergence | - | - | 3.227 | 5.632 | 35.604 | 1.500 | 55.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 80 | 20 | 1.60 | success | feasible | 0.586 | 2.400 | 3.248 | 10.431 | 25.023 | 0.482 | 31.6 | none | - |
| 80 | 25 | 2 | success | feasible | 0.903 | 2.960 | 7.246 | 27.609 | 97.088 | 1.433 | 33.3 | none | - |
| 80 | 30 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 6.327 | 21.233 | 50.222 | 1.500 | 15.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 6.621 | 21.226 | 22.492 | 1.500 | 28.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 5.399 | 13.541 | 16.654 | 1.171 | 15.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.74s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 7.422 | 24.628 | 33.896 | 1.500 | 29.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.52s exceeded cutoff=2.74s |
| 80 | 50 | 4 | aborted | failed:track_limit_exceeded | - | - | 7.813 | 16.265 | 28.419 | 1.500 | 11.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 80 | 55 | 4.40 | aborted | failed:track_limit_exceeded | - | - | 9.110 | 19.697 | 59.857 | 1.500 | 11.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 10.096 | 23.107 | 39.079 | 1.092 | 15.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 80 | 65 | 5.20 | aborted | failed:track_limit_exceeded | - | - | 9.655 | 28.813 | 76.248 | 1.500 | 14.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 80 | 70 | 5.60 | aborted | failed:track_limit_exceeded | - | - | 8.950 | 16.259 | 31.164 | 1.500 | 9.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 80 | 75 | 6 | aborted | failed:slow_convergence | - | - | 10.911 | 18.975 | 55.666 | 1.500 | 9.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 0.954 | 1.536 | 1.948 | 1.809 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.809m exceeded limit=1.500m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 4.319 | 9.276 | 20.908 | 1.978 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.978m exceeded limit=1.500m |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 3.779 | 10.116 | 19.012 | 1.637 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.637m exceeded limit=1.500m |
| 90 | 20 | 1.80 | aborted | failed:slow_convergence | - | - | 3.784 | 12.147 | 17.845 | 1.388 | 29.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.79s exceeded cutoff=2.74s |
| 90 | 25 | 2.25 | aborted | failed:slow_convergence | - | - | 5.821 | 16.857 | 55.084 | 1.495 | 32.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.79s exceeded cutoff=2.74s |
| 90 | 30 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 6.781 | 20.611 | 23.703 | 1.500 | 16.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 35 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 8.907 | 24.128 | 31.855 | 1.500 | 17.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 40 | 3.60 | aborted | failed:slow_convergence | - | - | 5.774 | 9.795 | 26.231 | 1.500 | 19.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.79s exceeded cutoff=2.74s |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 5.535 | 18.566 | 21.643 | 1.500 | 11.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 50 | 4.50 | aborted | failed:slow_convergence | - | - | 10.853 | 28.967 | 38.071 | 1.500 | 13.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.79s exceeded cutoff=2.74s |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 13.916 | 27.333 | 97.390 | 0.847 | 15.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.79s exceeded cutoff=2.74s |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 11.915 | 25.240 | 33.532 | 1.500 | 15.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.79s exceeded cutoff=2.74s |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 22.024 | 42.626 | 61.415 | 1.500 | 8.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 70 | 6.30 | aborted | failed:track_limit_exceeded | - | - | 20.965 | 47.768 | 71.558 | 1.500 | 8.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 75 | 6.75 | aborted | failed:track_limit_exceeded | - | - | 17.622 | 39.457 | 50.471 | 1.500 | 8.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 1.278 | 4.530 | 5.327 | 1.517 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.517m exceeded limit=1.500m |
| 100 | 10 | 1 | success | feasible | 0.197 | 2 | 1.436 | 1.580 | 26.246 | 0.948 | 36.9 | none | - |
| 100 | 15 | 1.50 | success | feasible | 0.581 | 2.400 | 2.932 | 9.168 | 18.864 | 0.550 | 31.1 | none | - |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 4.692 | 11.923 | 18.528 | 1.394 | 35.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.72s |
| 100 | 25 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 7.294 | 19.954 | 52.824 | 1.500 | 15.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 5.051 | 13.112 | 17.666 | 1.500 | 26.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.72s |
| 100 | 35 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 8.689 | 26.288 | 35.520 | 1.500 | 12.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 8.129 | 18.501 | 33.049 | 1.500 | 9.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 10.888 | 28.636 | 34.762 | 1.500 | 13.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.74s |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 11.306 | 27.860 | 32.683 | 0.810 | 16.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.74s |
| 100 | 55 | 5.50 | aborted | failed:slow_convergence | - | - | 13.240 | 26.279 | 103.161 | 1.500 | 9.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.72s |
| 100 | 60 | 6 | aborted | failed:track_limit_exceeded | - | - | 11.389 | 22.831 | 33.920 | 1.500 | 8.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 15.881 | 31.788 | 81.336 | 1.500 | 8.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 70 | 7 | aborted | failed:track_limit_exceeded | - | - | 29.845 | 72.052 | 121.041 | 1.500 | 8.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 75 | 7.50 | aborted | failed:track_limit_exceeded | - | - | 30.222 | 69.675 | 93.159 | 1.500 | 12.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
