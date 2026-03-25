# Control-Interval Sweep Summary for 2 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 54 / 54 / 17
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 90 ms / H=10
- Feasibility context: feasible
- Control interval: 90 ms, Horizon: 10 (0.90 s)
- Score: 0.087
- Convergence time: 1.530 s
- Avg / P95 / Max solve: 0.738 / 0.910 / 1.196 ms
- Cart max displacement: 0.676 m
- Max force: 30.8 N

## Why This Won

- Ranked from 17 scoreable candidates after `strict` filtering.
- It offers the best conservative tradeoff between convergence speed and P95 solve time.

## Landscape Insights

- Best latency headroom row: 90 ms / H=10 with max solve time 1.196 ms.
- Smallest cart displacement among converged rows: 20 ms / H=55 with cart max 0.368 m.
- Feasible coverage is 0.113 of the explored grid; relaxed-feasible coverage is 0.113.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 90 ms / H=10 | feasible | 0.087 | 1.530 | 0.738 | 0.910 | 1.196 | 0.676 | 30.8 |
| 2 | 60 ms / H=15 | feasible | 0.131 | 1.440 | 1.076 | 1.594 | 42.029 | 0.609 | 29.2 |
| 3 | 50 ms / H=20 | feasible | 0.156 | 1.500 | 0.771 | 1.208 | 6.782 | 0.733 | 30.0 |
| 4 | 100 ms / H=10 | feasible | 0.169 | 1.600 | 0.940 | 1.369 | 10.612 | 0.731 | 27.8 |
| 5 | 60 ms / H=20 | feasible | 0.250 | 1.680 | 0.699 | 0.957 | 2.135 | 0.662 | 29.1 |
| 6 | 80 ms / H=10 | feasible | 0.303 | 1.760 | 0.722 | 0.837 | 9.058 | 0.683 | 29.0 |
| 7 | 70 ms / H=15 | feasible | 0.312 | 1.680 | 0.961 | 1.480 | 9.518 | 0.751 | 31.8 |
| 8 | 80 ms / H=15 | feasible | 0.428 | 1.840 | 0.928 | 1.120 | 22.606 | 0.691 | 29.4 |

## Failure / Exclusion Breakdown

- `failed_run`: 96
- `nonfinite_convergence`: 0
- `incomplete_hold`: 1
- `track_limit_exceeded`: 0
- `deadline_missed`: 36
- `feasible`: 17

## Best By Specialty

- Fastest convergence: 60 ms / H=15 (1.440 s)
- Lowest P95 solve time: 80 ms / H=10 (0.837 ms)
- Smallest cart displacement: 20 ms / H=55 (0.368 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=35 | failed:track_limit_exceeded | - | 1.050 | 6.255 | 1.500 |
| 20 | 20 ms / H=45 | deadline_missed | - | 1.420 | 9.145 | 0.605 |
| 30 | 30 ms / H=30 | deadline_missed | - | 1.440 | 6.247 | 0.576 |
| 40 | 40 ms / H=20 | feasible | 0.434 | 1.760 | 1.276 | 0.448 |
| 50 | 50 ms / H=20 | feasible | 0.156 | 1.500 | 1.208 | 0.733 |
| 60 | 60 ms / H=15 | feasible | 0.131 | 1.440 | 1.594 | 0.609 |
| 70 | 70 ms / H=15 | feasible | 0.312 | 1.680 | 1.480 | 0.751 |
| 80 | 80 ms / H=10 | feasible | 0.303 | 1.760 | 0.837 | 0.683 |
| 90 | 90 ms / H=10 | feasible | 0.087 | 1.530 | 0.910 | 0.676 |
| 100 | 100 ms / H=10 | feasible | 0.169 | 1.600 | 1.369 | 0.731 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 90 ms / H=10 | feasible | 0.087 | 1.530 | 0.910 | 0.676 |
| 15 | 60 ms / H=15 | feasible | 0.131 | 1.440 | 1.594 | 0.609 |
| 20 | 50 ms / H=20 | feasible | 0.156 | 1.500 | 1.208 | 0.733 |
| 25 | 60 ms / H=25 | feasible | 0.750 | 1.980 | 5.011 | 0.467 |
| 30 | 30 ms / H=30 | deadline_missed | - | 1.440 | 6.247 | 0.576 |
| 35 | 40 ms / H=35 | feasible | 0.578 | 1.840 | 3.135 | 0.480 |
| 40 | 80 ms / H=40 | feasible | 0.962 | 5.280 | 8.720 | 1.328 |
| 45 | 20 ms / H=45 | deadline_missed | - | 1.420 | 9.145 | 0.605 |
| 50 | 20 ms / H=50 | deadline_missed | - | 1.420 | 11.607 | 0.676 |
| 55 | 30 ms / H=55 | deadline_missed | - | 1.980 | 7.830 | 0.547 |
| 60 | 20 ms / H=60 | deadline_missed | - | 1.780 | 9.128 | 0.738 |
| 65 | 20 ms / H=65 | deadline_missed | - | 1.900 | 13.070 | 0.659 |
| 70 | 20 ms / H=70 | deadline_missed | - | 1.960 | 9.790 | 0.647 |
| 75 | 10 ms / H=75 | deadline_missed | - | 1.920 | 11.485 | 0.733 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 0.516 | 1.463 | 3.870 | 1.522 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.522m exceeded limit=1.500m |
| 10 | 10 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 1.306 | 1.707 | 45.687 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 1.454 | 2.521 | 47.145 | 1.191 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.43s exceeded cutoff=2.42s |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 0.883 | 1.381 | 2.143 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 2.600 | 4.708 | 52.074 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 30 | 0.30 | aborted | failed:slow_convergence | - | - | 2.163 | 4.426 | 47.736 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.43s exceeded cutoff=2.42s |
| 10 | 35 | 0.35 | aborted | failed:track_limit_exceeded | - | 1.050 | 2.600 | 6.255 | 50.587 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 40 | 0.40 | aborted | failed:slow_convergence | - | - | 2.337 | 5.279 | 58.467 | 1.043 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.43s exceeded cutoff=2.42s |
| 10 | 45 | 0.45 | aborted | failed:slow_convergence | - | - | 3.502 | 7.606 | 71.625 | 1.022 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.43s exceeded cutoff=2.42s |
| 10 | 50 | 0.50 | aborted | failed:slow_convergence | - | - | 3.391 | 8.419 | 53.502 | 0.876 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.43s exceeded cutoff=2.42s |
| 10 | 55 | 0.55 | success | deadline_missed | - | 2.040 | 3.002 | 8.086 | 85.593 | 0.806 | 80 | none | - |
| 10 | 60 | 0.60 | success | deadline_missed | - | 2.020 | 3.280 | 9.071 | 97.276 | 1.101 | 80 | none | - |
| 10 | 65 | 0.65 | success | deadline_missed | - | 1.970 | 4.084 | 13.136 | 84.529 | 0.530 | 80 | none | - |
| 10 | 70 | 0.70 | success | deadline_missed | - | 1.990 | 4.193 | 13.233 | 170.833 | 0.687 | 80 | none | - |
| 10 | 75 | 0.75 | success | deadline_missed | - | 1.920 | 4.111 | 11.485 | 98.264 | 0.733 | 77.4 | none | - |
| 20 | 5 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 0.458 | 0.942 | 2.430 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 10 | 0.20 | aborted | failed:slow_convergence | - | - | 1.219 | 2.251 | 53.673 | 1.488 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.44s exceeded cutoff=2.42s |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.342 | 4.719 | 14.416 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 20 | 20 | 0.40 | aborted | failed:slow_convergence | - | - | 1.310 | 3.673 | 16.666 | 1.360 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.44s exceeded cutoff=2.42s |
| 20 | 25 | 0.50 | aborted | failed:slow_convergence | - | - | 2.399 | 5.388 | 67.976 | 0.778 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.44s exceeded cutoff=2.42s |
| 20 | 30 | 0.60 | success | deadline_missed | - | 2.900 | 2.596 | 7.768 | 72.015 | 0.800 | 80 | none | - |
| 20 | 35 | 0.70 | success | deadline_missed | - | 2 | 2.343 | 6.685 | 54.379 | 0.688 | 80.0 | none | - |
| 20 | 40 | 0.80 | success | deadline_missed | - | 1.620 | 2.224 | 6.700 | 44.335 | 0.485 | 68.3 | none | - |
| 20 | 45 | 0.90 | success | deadline_missed | - | 1.420 | 2.706 | 9.145 | 70.530 | 0.605 | 33.9 | none | - |
| 20 | 50 | 1 | success | deadline_missed | - | 1.420 | 3.676 | 11.607 | 134.937 | 0.676 | 37.1 | none | - |
| 20 | 55 | 1.10 | success | deadline_missed | - | 2.280 | 3.154 | 8.018 | 95.966 | 0.368 | 80.0 | none | - |
| 20 | 60 | 1.20 | success | deadline_missed | - | 1.780 | 3.208 | 9.128 | 55.733 | 0.738 | 31.6 | none | - |
| 20 | 65 | 1.30 | success | deadline_missed | - | 1.900 | 4.235 | 13.070 | 100.301 | 0.659 | 30.6 | none | - |
| 20 | 70 | 1.40 | success | deadline_missed | - | 1.960 | 3.709 | 9.790 | 60.721 | 0.647 | 30.7 | none | - |
| 20 | 75 | 1.50 | success | deadline_missed | - | 1.980 | 4.149 | 11.789 | 95.396 | 0.533 | 33.4 | none | - |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 0.573 | 1.189 | 2.755 | 1.503 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.503m exceeded limit=1.500m |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.039 | 3.195 | 6.373 | 1.570 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.570m exceeded limit=1.500m |
| 30 | 15 | 0.45 | aborted | failed:slow_convergence | - | - | 1.316 | 3.615 | 19.528 | 1.031 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.43s exceeded cutoff=2.42s |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 1.242 | 1.874 | 2.448 | 1.895 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.895m exceeded limit=1.500m |
| 30 | 25 | 0.75 | success | deadline_missed | - | 1.860 | 0.871 | 0.982 | 41.383 | 0.441 | 38.3 | none | - |
| 30 | 30 | 0.90 | success | deadline_missed | - | 1.440 | 2.402 | 6.247 | 70.628 | 0.576 | 36.1 | none | - |
| 30 | 35 | 1.05 | success | deadline_missed | - | 1.620 | 2.259 | 6.837 | 50.684 | 0.801 | 34.7 | none | - |
| 30 | 40 | 1.20 | success | deadline_missed | - | 1.710 | 2.090 | 5.399 | 44.389 | 0.691 | 32.0 | none | - |
| 30 | 45 | 1.35 | success | deadline_missed | - | 1.830 | 3.483 | 10.009 | 129.343 | 0.585 | 31.0 | none | - |
| 30 | 50 | 1.50 | success | deadline_missed | - | 1.860 | 2.867 | 5.784 | 61.930 | 0.477 | 32.3 | none | - |
| 30 | 55 | 1.65 | success | deadline_missed | - | 1.980 | 3.146 | 7.830 | 84.541 | 0.547 | 32.4 | none | - |
| 30 | 60 | 1.80 | success | deadline_missed | - | 2.040 | 3.813 | 11.582 | 89.693 | 0.664 | 27.1 | none | - |
| 30 | 65 | 1.95 | success | deadline_missed | - | 2.160 | 4.111 | 12.231 | 86.812 | 0.659 | 26.8 | none | - |
| 30 | 70 | 2.10 | success | deadline_missed | - | 2.310 | 4.152 | 13.970 | 51.664 | 0.591 | 26.9 | none | - |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 4.421 | 13.240 | 34.010 | 0.465 | 26.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.43s exceeded cutoff=2.42s |
| 40 | 5 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 2.643 | 1.659 | 46.670 | 1.527 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.527m exceeded limit=1.500m |
| 40 | 10 | 0.40 | success | incomplete_hold | - | 1.360 | 1.110 | 1.987 | 49.133 | 1.262 | 80.0 | none | - |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 1.333 | 2.139 | 2.438 | 1.533 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.533m exceeded limit=1.500m |
| 40 | 20 | 0.80 | success | feasible | 0.434 | 1.760 | 0.954 | 1.276 | 19.742 | 0.448 | 34.2 | none | - |
| 40 | 25 | 1 | success | deadline_missed | - | 1.440 | 2.366 | 6.915 | 45.246 | 0.708 | 30.4 | none | - |
| 40 | 30 | 1.20 | success | deadline_missed | - | 1.880 | 3.371 | 11.064 | 72.296 | 0.746 | 30.6 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.578 | 1.840 | 2.114 | 3.135 | 33.474 | 0.480 | 30.2 | none | - |
| 40 | 40 | 1.60 | success | deadline_missed | - | 1.960 | 3.247 | 10.109 | 60.002 | 0.530 | 32.0 | none | - |
| 40 | 45 | 1.80 | success | deadline_missed | - | 2.320 | 3.606 | 10.294 | 75.708 | 0.731 | 26.2 | none | - |
| 40 | 50 | 2 | success | deadline_missed | - | 2.400 | 3.558 | 12.872 | 47.491 | 0.709 | 26.8 | none | - |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 3.934 | 9.120 | 36.238 | 0.544 | 27.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.44s exceeded cutoff=2.42s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 4.736 | 8.955 | 56.154 | 0.412 | 25.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.44s exceeded cutoff=2.42s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 7.118 | 25.314 | 64.604 | 0.638 | 25.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.44s exceeded cutoff=2.42s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 5.612 | 16.674 | 33.376 | 0.706 | 25.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.44s exceeded cutoff=2.42s |
| 40 | 75 | 3 | success | deadline_missed | - | 3.520 | 4.638 | 12.551 | 124.727 | 0.709 | 25.0 | none | - |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 0.656 | 1.507 | 1.873 | 1.508 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.508m exceeded limit=1.500m |
| 50 | 10 | 0.50 | aborted | failed:slow_convergence | - | - | 0.909 | 2.174 | 3.733 | 0.869 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.45s exceeded cutoff=2.42s |
| 50 | 15 | 0.75 | success | deadline_missed | - | 1.800 | 2.235 | 5.056 | 90.303 | 0.450 | 52.9 | none | - |
| 50 | 20 | 1 | success | feasible | 0.156 | 1.500 | 0.771 | 1.208 | 6.782 | 0.733 | 30.0 | none | - |
| 50 | 25 | 1.25 | success | deadline_missed | - | 1.800 | 2.399 | 6.281 | 63.364 | 0.640 | 29.5 | none | - |
| 50 | 30 | 1.50 | success | deadline_missed | - | 1.950 | 3.336 | 10.652 | 82.266 | 0.456 | 29.8 | none | - |
| 50 | 35 | 1.75 | success | deadline_missed | - | 2.300 | 3.929 | 23.277 | 56.566 | 0.750 | 25.9 | none | - |
| 50 | 40 | 2 | aborted | failed:slow_convergence | - | - | 2.025 | 3.181 | 4.968 | 0.768 | 26.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.45s exceeded cutoff=2.42s |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 4.205 | 9.299 | 56.953 | 0.499 | 25.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.45s exceeded cutoff=2.42s |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 5.374 | 16.520 | 88.054 | 0.556 | 24.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.45s exceeded cutoff=2.42s |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 4.021 | 10.078 | 15.991 | 0.730 | 24.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.45s exceeded cutoff=2.42s |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 5.595 | 21.399 | 46.826 | 0.791 | 24.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.45s exceeded cutoff=2.42s |
| 50 | 65 | 3.25 | success | deadline_missed | - | 5.200 | 5.399 | 21.736 | 110.991 | 1.447 | 27.4 | none | - |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 5.518 | 13.446 | 45.341 | 0.966 | 20.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.45s exceeded cutoff=2.42s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 6.845 | 14.240 | 116.813 | 1.040 | 18.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.45s exceeded cutoff=2.42s |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.904 | 1.469 | 4.168 | 1.501 | 69.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.501m exceeded limit=1.500m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 1.031 | 1.768 | 1.841 | 1.749 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.749m exceeded limit=1.500m |
| 60 | 15 | 0.90 | success | feasible | 0.131 | 1.440 | 1.076 | 1.594 | 42.029 | 0.609 | 29.2 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.250 | 1.680 | 0.699 | 0.957 | 2.135 | 0.662 | 29.1 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0.750 | 1.980 | 2.294 | 5.011 | 50.063 | 0.467 | 28.5 | none | - |
| 60 | 30 | 1.80 | aborted | failed:slow_convergence | - | - | 1.470 | 2.182 | 4.141 | 0.848 | 25.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.46s exceeded cutoff=2.42s |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 2.860 | 7.467 | 19.119 | 0.735 | 25.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.46s exceeded cutoff=2.42s |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 2.089 | 4.012 | 5.922 | 0.398 | 25.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.46s exceeded cutoff=2.42s |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 3.156 | 7.585 | 30.883 | 0.731 | 25.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.46s exceeded cutoff=2.42s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 3.951 | 7.871 | 53.651 | 0.857 | 26.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.46s exceeded cutoff=2.42s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 3.412 | 8.501 | 18.258 | 0.828 | 22.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.46s exceeded cutoff=2.42s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 4.028 | 10.356 | 18.435 | 0.995 | 18.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.46s exceeded cutoff=2.42s |
| 60 | 65 | 3.90 | aborted | failed:slow_convergence | - | - | 3.011 | 5.295 | 16.630 | 1.174 | 17.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.40s exceeded cutoff=2.36s |
| 60 | 70 | 4.20 | aborted | failed:slow_convergence | - | - | 5.180 | 13.534 | 40.057 | 1.404 | 18.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.46s exceeded cutoff=2.42s |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 5.698 | 12.506 | 47.759 | 1.461 | 18.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.46s exceeded cutoff=2.44s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 1.838 | 5.275 | 13.090 | 1.857 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.857m exceeded limit=1.500m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 1.822 | 5.734 | 6.241 | 1.739 | 57.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.739m exceeded limit=1.500m |
| 70 | 15 | 1.05 | success | feasible | 0.312 | 1.680 | 0.961 | 1.480 | 9.518 | 0.751 | 31.8 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.725 | 1.960 | 2.387 | 6.460 | 28.444 | 0.421 | 29.7 | none | - |
| 70 | 25 | 1.75 | success | feasible | 0.956 | 2.590 | 3.799 | 11.358 | 69.547 | 0.831 | 23.3 | none | - |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 1.823 | 2.918 | 3.582 | 0.766 | 24.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.45s exceeded cutoff=2.42s |
| 70 | 35 | 2.45 | aborted | failed:slow_convergence | - | - | 2.512 | 4.738 | 7.702 | 0.461 | 26.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.45s exceeded cutoff=2.42s |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 3.701 | 13.816 | 14.293 | 0.789 | 26.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.45s exceeded cutoff=2.42s |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 4.777 | 15.964 | 25.207 | 1.173 | 20.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.45s exceeded cutoff=2.42s |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 4.075 | 8.684 | 13.543 | 0.945 | 19.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.45s exceeded cutoff=2.42s |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 4.259 | 6.491 | 30.907 | 1.141 | 27.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.36s exceeded cutoff=3.30s |
| 70 | 60 | 4.20 | aborted | failed:slow_convergence | - | - | 4.397 | 9.476 | 10.167 | 1.424 | 17.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.45s exceeded cutoff=2.42s |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 5.708 | 14.053 | 23.218 | 1.470 | 18.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.45s exceeded cutoff=2.42s |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 4.880 | 10.648 | 17.696 | 1.446 | 18.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.45s exceeded cutoff=2.42s |
| 70 | 75 | 5.25 | aborted | failed:slow_convergence | - | - | 6.916 | 19.393 | 27.698 | 1.492 | 16.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.45s exceeded cutoff=2.42s |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 2.774 | 9.698 | 33.402 | 1.502 | 78.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.502m exceeded limit=1.500m |
| 80 | 10 | 0.80 | success | feasible | 0.303 | 1.760 | 0.722 | 0.837 | 9.058 | 0.683 | 29.0 | none | - |
| 80 | 15 | 1.20 | success | feasible | 0.428 | 1.840 | 0.928 | 1.120 | 22.606 | 0.691 | 29.4 | none | - |
| 80 | 20 | 1.60 | success | feasible | 0.756 | 2.080 | 2.168 | 5.387 | 44.914 | 0.659 | 27.4 | none | - |
| 80 | 25 | 2 | aborted | failed:slow_convergence | - | - | 1.070 | 1.325 | 1.922 | 0.918 | 26.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.40s exceeded cutoff=2.36s |
| 80 | 30 | 2.40 | aborted | failed:slow_convergence | - | - | 2.349 | 3.664 | 13.856 | 0.399 | 23.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.48s exceeded cutoff=2.42s |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 4.808 | 18.172 | 28.410 | 0.794 | 23.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.48s exceeded cutoff=2.42s |
| 80 | 40 | 3.20 | success | feasible | 0.962 | 5.280 | 3.931 | 8.720 | 79.502 | 1.328 | 26.8 | none | - |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 6.766 | 25.574 | 58.276 | 1.006 | 17.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.48s exceeded cutoff=2.42s |
| 80 | 50 | 4 | aborted | failed:slow_convergence | - | - | 3.189 | 6.662 | 7.818 | 1.350 | 17.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.48s exceeded cutoff=2.42s |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 4.725 | 12.083 | 22.233 | 1.485 | 17.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.48s exceeded cutoff=2.42s |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 4.866 | 10.067 | 22.425 | 1.471 | 18.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.48s exceeded cutoff=2.42s |
| 80 | 65 | 5.20 | aborted | failed:track_limit_exceeded | - | - | 10.160 | 40.110 | 94.936 | 1.519 | 10.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.519m exceeded limit=1.500m |
| 80 | 70 | 5.60 | aborted | failed:slow_convergence | - | - | 11.005 | 47.894 | 89.704 | 1.280 | 17.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.48s exceeded cutoff=2.42s |
| 80 | 75 | 6 | aborted | failed:slow_convergence | - | - | 7.370 | 14.919 | 83.199 | 1.249 | 14.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.48s exceeded cutoff=2.42s |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 0.955 | 1.679 | 2.966 | 1.555 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.555m exceeded limit=1.500m |
| 90 | 10 | 0.90 | success | feasible | 0.087 | 1.530 | 0.738 | 0.910 | 1.196 | 0.676 | 30.8 | none | - |
| 90 | 15 | 1.35 | success | feasible | 0.719 | 1.890 | 3.007 | 11.889 | 46.613 | 0.504 | 26.0 | none | - |
| 90 | 20 | 1.80 | aborted | failed:slow_convergence | - | - | 3.445 | 7.557 | 39.729 | 0.920 | 25.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.43s exceeded cutoff=2.42s |
| 90 | 25 | 2.25 | aborted | failed:slow_convergence | - | - | 4.821 | 10.280 | 49.336 | 0.541 | 22.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.43s exceeded cutoff=2.42s |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 6.095 | 18.187 | 39.148 | 0.847 | 25.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.43s exceeded cutoff=2.42s |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 5.202 | 8.873 | 69.879 | 1.426 | 25.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.10s |
| 90 | 40 | 3.60 | aborted | failed:slow_convergence | - | - | 4.053 | 15.189 | 20.814 | 1.086 | 14.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.43s exceeded cutoff=2.42s |
| 90 | 45 | 4.05 | aborted | failed:slow_convergence | - | - | 4.449 | 11.072 | 14.078 | 1.440 | 17.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.43s exceeded cutoff=2.42s |
| 90 | 50 | 4.50 | aborted | failed:slow_convergence | - | - | 5.692 | 19.435 | 24.527 | 1.496 | 18.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.43s exceeded cutoff=2.42s |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 4.761 | 8.040 | 9.236 | 1.489 | 18.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.43s exceeded cutoff=2.42s |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 8.175 | 19.833 | 35.284 | 1.500 | 15.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.33s exceeded cutoff=3.30s |
| 90 | 65 | 5.85 | aborted | failed:slow_convergence | - | - | 6.648 | 15.903 | 24.118 | 1.115 | 17.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.43s exceeded cutoff=2.42s |
| 90 | 70 | 6.30 | aborted | failed:slow_convergence | - | - | 14.454 | 32.731 | 165.693 | 1.500 | 12.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.43s exceeded cutoff=2.42s |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 7.366 | 15.269 | 20.828 | 1.500 | 11.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.43s exceeded cutoff=2.42s |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 1.309 | 3.206 | 9.710 | 1.947 | 66.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.947m exceeded limit=1.500m |
| 100 | 10 | 1 | success | feasible | 0.169 | 1.600 | 0.940 | 1.369 | 10.612 | 0.731 | 27.8 | none | - |
| 100 | 15 | 1.50 | success | feasible | 0.781 | 2.100 | 1.742 | 4.599 | 14.582 | 0.529 | 27.2 | none | - |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 1.625 | 1.883 | 4.814 | 0.920 | 26.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.50s exceeded cutoff=2.42s |
| 100 | 25 | 2.50 | aborted | failed:slow_convergence | - | - | 2.625 | 5.241 | 12.863 | 1.068 | 26.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.50s exceeded cutoff=2.44s |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 2.670 | 5.773 | 6.962 | 0.916 | 21.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.40s exceeded cutoff=2.36s |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 5.234 | 14.911 | 46.614 | 1.148 | 19.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.50s exceeded cutoff=2.42s |
| 100 | 40 | 4 | aborted | failed:slow_convergence | - | - | 6.223 | 24.193 | 36.378 | 1.488 | 15.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.50s exceeded cutoff=2.42s |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 5.714 | 16.973 | 24.428 | 1.500 | 13.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.50s exceeded cutoff=2.42s |
| 100 | 50 | 5 | aborted | failed:track_limit_exceeded | - | - | 5.334 | 9.178 | 32.767 | 1.500 | 10.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 4.847 | 7.585 | 21.836 | 1.500 | 14.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 60 | 6 | aborted | failed:slow_convergence | - | - | 5.854 | 15.281 | 17.226 | 1.037 | 18.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.50s exceeded cutoff=2.42s |
| 100 | 65 | 6.50 | aborted | failed:slow_convergence | - | - | 6.817 | 16.481 | 29.320 | 1.500 | 12.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.50s exceeded cutoff=2.42s |
| 100 | 70 | 7 | aborted | failed:track_limit_exceeded | - | - | 12.066 | 40.734 | 91.221 | 1.500 | 10.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 11.355 | 38.281 | 51.163 | 1.494 | 15.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.50s exceeded cutoff=2.42s |
