# Control-Interval Sweep Summary for 6 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 17 / 16 / 14
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 50 ms / H=35
- Feasibility context: feasible
- Control interval: 50 ms, Horizon: 35 (1.75 s)
- Score: 0.162
- Convergence time: 2.400 s
- Avg / P95 / Max solve: 84.207 / 184.635 / 301.908 ms
- Cart max displacement: 1.253 m
- Max force: 51.2 N

## Why This Won

- Ranked from 14 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 60 ms / H=25 with max solve time 120.065 ms.
- Smallest cart displacement among converged rows: 20 ms / H=75 with cart max 1.252 m.
- Feasible coverage is 0.093 of the explored grid; relaxed-feasible coverage is 0.093.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 ms / H=35 | feasible | 0.162 | 2.400 | 84.207 | 184.635 | 301.908 | 1.253 | 51.2 |
| 2 | 40 ms / H=40 | feasible | 0.219 | 2.480 | 72.814 | 116.389 | 246.380 | 1.351 | 61.6 |
| 3 | 20 ms / H=75 | feasible | 0.265 | 2.480 | 67.238 | 112.402 | 222.971 | 1.252 | 66.8 |
| 4 | 70 ms / H=25 | feasible | 0.308 | 2.730 | 78.679 | 164.343 | 271.440 | 1.476 | 48.9 |
| 5 | 90 ms / H=20 | feasible | 0.338 | 2.880 | 82.329 | 178.581 | 288.380 | 1.453 | 67.0 |
| 6 | 60 ms / H=25 | feasible | 0.346 | 2.940 | 38.948 | 67.155 | 120.065 | 1.329 | 58.3 |
| 7 | 40 ms / H=45 | feasible | 0.369 | 2.560 | 112.784 | 299.557 | 413.969 | 1.427 | 56.3 |
| 8 | 80 ms / H=20 | feasible | 0.431 | 3.120 | 50.007 | 84.163 | 172.401 | 1.467 | 72.1 |

## Failure / Exclusion Breakdown

- `failed_run`: 133
- `nonfinite_convergence`: 1
- `incomplete_hold`: 2
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 14

## Best By Specialty

- Fastest convergence: 50 ms / H=35 (2.400 s)
- Lowest P95 solve time: 60 ms / H=25 (67.155 ms)
- Smallest cart displacement: 20 ms / H=75 (1.252 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=75 | feasible | 0.265 | 2.480 | 112.402 | 1.252 |
| 30 | 30 ms / H=45 | nonfinite_convergence | - | - | 33.019 | 0.021 |
| 40 | 40 ms / H=40 | feasible | 0.219 | 2.480 | 116.389 | 1.351 |
| 50 | 50 ms / H=35 | feasible | 0.162 | 2.400 | 184.635 | 1.253 |
| 60 | 60 ms / H=25 | feasible | 0.346 | 2.940 | 67.155 | 1.329 |
| 70 | 70 ms / H=25 | feasible | 0.308 | 2.730 | 164.343 | 1.476 |
| 80 | 80 ms / H=20 | feasible | 0.431 | 3.120 | 84.163 | 1.467 |
| 90 | 90 ms / H=20 | feasible | 0.338 | 2.880 | 178.581 | 1.453 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 15 | 90 ms / H=15 | feasible | 0.746 | 3.870 | 177.707 | 1.380 |
| 20 | 90 ms / H=20 | feasible | 0.338 | 2.880 | 178.581 | 1.453 |
| 25 | 70 ms / H=25 | feasible | 0.308 | 2.730 | 164.343 | 1.476 |
| 30 | 70 ms / H=30 | feasible | 0.792 | 3.570 | 599.493 | 1.500 |
| 35 | 50 ms / H=35 | feasible | 0.162 | 2.400 | 184.635 | 1.253 |
| 40 | 40 ms / H=40 | feasible | 0.219 | 2.480 | 116.389 | 1.351 |
| 45 | 40 ms / H=45 | feasible | 0.369 | 2.560 | 299.557 | 1.427 |
| 50 | 40 ms / H=50 | feasible | 0.715 | 3.160 | 337.827 | 1.500 |
| 60 | 40 ms / H=60 | feasible | 0.892 | 3.720 | 860.974 | 1.500 |
| 65 | 20 ms / H=65 | incomplete_hold | - | 3.400 | 201.934 | 1.370 |
| 70 | 20 ms / H=70 | failed:track_limit_exceeded | - | 3.020 | 179.788 | 1.502 |
| 75 | 20 ms / H=75 | feasible | 0.265 | 2.480 | 112.402 | 1.252 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:slow_convergence | - | - | 16.006 | 27.645 | 142.530 | 1.492 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 27.433 | 40.962 | 93.248 | 1.022 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.41s exceeded cutoff=3.40s |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 40.499 | 55.268 | 98.170 | 0.955 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.41s exceeded cutoff=3.40s |
| 10 | 20 | 0.20 | aborted | failed:slow_convergence | - | - | 58.276 | 85.331 | 192.212 | 0.798 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.89s exceeded cutoff=3.88s |
| 10 | 25 | 0.25 | aborted | failed:slow_convergence | - | - | 71.904 | 118.392 | 160.868 | 0.742 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.41s exceeded cutoff=3.40s |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 55.567 | 111.243 | 232.244 | 1.529 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.529m exceeded limit=1.500m |
| 10 | 35 | 0.35 | aborted | failed:slow_convergence | - | - | 98.692 | 135.818 | 302.707 | 1.114 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.41s exceeded cutoff=3.40s |
| 10 | 40 | 0.40 | aborted | failed:slow_convergence | - | - | 122.617 | 203.345 | 316.194 | 1.455 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.89s exceeded cutoff=3.88s |
| 10 | 45 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 158.669 | 309.648 | 375.523 | 1.556 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.556m exceeded limit=1.500m |
| 10 | 50 | 0.50 | aborted | failed:slow_convergence | - | - | 177.488 | 351.042 | 459.813 | 1.310 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.89s exceeded cutoff=3.88s |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 255.040 | 510.966 | 602.624 | 1.502 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.502m exceeded limit=1.500m |
| 10 | 60 | 0.60 | aborted | failed:slow_convergence | - | - | 23.071 | 32.981 | 160.983 | 0.021 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.41s exceeded cutoff=3.40s |
| 10 | 65 | 0.65 | aborted | failed:slow_convergence | - | - | 26.720 | 37.910 | 126.604 | 0.021 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 10 | 70 | 0.70 | aborted | failed:slow_convergence | - | - | 28.613 | 38.766 | 115.853 | 0.021 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.89s exceeded cutoff=3.88s |
| 10 | 75 | 0.75 | aborted | failed:slow_convergence | - | - | 32.796 | 53.408 | 177.862 | 0.021 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 13.991 | 21.656 | 34.727 | 0.856 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 20 | 10 | 0.20 | aborted | failed:slow_convergence | - | - | 29.041 | 42.264 | 77.755 | 0.871 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=5.26s exceeded cutoff=4.04s |
| 20 | 15 | 0.30 | aborted | failed:slow_convergence | - | - | 45.709 | 69.385 | 127.048 | 0.872 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 49.915 | 92.989 | 155.300 | 1.536 | 79.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.536m exceeded limit=1.500m |
| 20 | 25 | 0.50 | aborted | failed:slow_convergence | - | - | 11.118 | 20.146 | 45.317 | 0.021 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.58s exceeded cutoff=3.56s |
| 20 | 30 | 0.60 | aborted | failed:slow_convergence | - | - | 12.535 | 17.826 | 68.973 | 0.021 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 20 | 35 | 0.70 | aborted | failed:slow_convergence | - | - | 13.890 | 19.669 | 71.462 | 0.021 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 20 | 40 | 0.80 | aborted | failed:slow_convergence | - | - | 132.880 | 254.960 | 361.094 | 1.434 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 20 | 45 | 0.90 | aborted | failed:slow_convergence | - | - | 135.575 | 241.940 | 335.720 | 1.450 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 20 | 50 | 1 | aborted | failed:slow_convergence | - | - | 144.319 | 205.683 | 433.802 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.58s exceeded cutoff=3.56s |
| 20 | 55 | 1.10 | aborted | failed:slow_convergence | - | - | 154.122 | 292.854 | 399.216 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 20 | 60 | 1.20 | aborted | failed:slow_convergence | - | - | 153.190 | 219.596 | 350.896 | 1.390 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.92s exceeded cutoff=3.90s |
| 20 | 65 | 1.30 | success | incomplete_hold | - | 3.400 | 102.126 | 201.934 | 331.380 | 1.370 | 80.0 | none | - |
| 20 | 70 | 1.40 | aborted | failed:track_limit_exceeded | - | 3.020 | 68.251 | 179.788 | 434.322 | 1.502 | 76.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.502m exceeded limit=1.500m |
| 20 | 75 | 1.50 | success | feasible | 0.265 | 2.480 | 67.238 | 112.402 | 222.971 | 1.252 | 66.8 | none | - |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 11.599 | 21.681 | 38.410 | 1.515 | 68.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.515m exceeded limit=1.500m |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 33.622 | 61.837 | 75.210 | 1.671 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.671m exceeded limit=1.500m |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 49.594 | 117.394 | 137.856 | 1.579 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.579m exceeded limit=1.500m |
| 30 | 20 | 0.60 | aborted | failed:slow_convergence | - | - | 10.249 | 16.903 | 73.387 | 0.021 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.90s exceeded cutoff=3.88s |
| 30 | 25 | 0.75 | aborted | failed:slow_convergence | - | - | 11.409 | 18.238 | 64.354 | 0.021 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.90s exceeded cutoff=3.88s |
| 30 | 30 | 0.90 | aborted | failed:slow_convergence | - | - | 13.412 | 20.490 | 87.592 | 0.021 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 30 | 35 | 1.05 | aborted | failed:slow_convergence | - | - | 15.233 | 20.165 | 138.988 | 0.021 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 30 | 40 | 1.20 | aborted | failed:slow_convergence | - | - | 16.515 | 22.206 | 74.806 | 0.021 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 30 | 45 | 1.35 | success | nonfinite_convergence | - | - | 21.509 | 33.019 | 99.264 | 0.021 | 0 | none | - |
| 30 | 50 | 1.50 | aborted | failed:slow_convergence | - | - | 22.043 | 30.143 | 95.557 | 0.021 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 30 | 55 | 1.65 | aborted | failed:slow_convergence | - | - | 23.328 | 33.714 | 88.177 | 0.021 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 30 | 60 | 1.80 | aborted | failed:slow_convergence | - | - | 26.587 | 35.629 | 106.044 | 0.021 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.90s exceeded cutoff=3.88s |
| 30 | 65 | 1.95 | aborted | failed:slow_convergence | - | - | 27.370 | 34.258 | 107.545 | 0.021 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 31.075 | 42.020 | 126.238 | 0.021 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 30.555 | 37.435 | 154.182 | 0.021 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 28.304 | 48.311 | 78.951 | 0.903 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.40s |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 103.410 | 230.944 | 280.081 | 1.579 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.579m exceeded limit=1.500m |
| 40 | 15 | 0.60 | aborted | failed:slow_convergence | - | - | 13.740 | 21.412 | 95.467 | 0.021 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.40s |
| 40 | 20 | 0.80 | aborted | failed:slow_convergence | - | - | 79.967 | 284.943 | 318.984 | 1.423 | 79.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.40s |
| 40 | 25 | 1 | aborted | failed:slow_convergence | - | - | 21.216 | 26.339 | 239.767 | 0.021 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.92s exceeded cutoff=3.88s |
| 40 | 30 | 1.20 | aborted | failed:slow_convergence | - | - | 150.680 | 226.315 | 309.448 | 1.399 | 66.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.40s |
| 40 | 35 | 1.40 | aborted | failed:slow_convergence | - | - | 30.511 | 37.756 | 288.104 | 0.021 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 40 | 40 | 1.60 | success | feasible | 0.219 | 2.480 | 72.814 | 116.389 | 246.380 | 1.351 | 61.6 | none | - |
| 40 | 45 | 1.80 | success | feasible | 0.369 | 2.560 | 112.784 | 299.557 | 413.969 | 1.427 | 56.3 | none | - |
| 40 | 50 | 2 | success | feasible | 0.715 | 3.160 | 132.053 | 337.827 | 364.715 | 1.500 | 65.6 | none | - |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 499.299 | 869.535 | 1008.937 | 1.500 | 79.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.40s |
| 40 | 60 | 2.40 | success | feasible | 0.892 | 3.720 | 369.543 | 860.974 | 1083.204 | 1.500 | 75.4 | none | - |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 671.294 | 1038.123 | 1153.804 | 1.500 | 78.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.92s exceeded cutoff=3.88s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 781.794 | 1147.233 | 1327.895 | 1.491 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.92s exceeded cutoff=3.88s |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 1874.082 | 3187.213 | 3387.460 | 1.498 | 75.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 29.252 | 60.231 | 65.839 | 1.596 | 64.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.596m exceeded limit=1.500m |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 50.282 | 96.693 | 132.093 | 1.576 | 52.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.576m exceeded limit=1.500m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 89.894 | 225.117 | 269.855 | 1.613 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.613m exceeded limit=1.500m |
| 50 | 20 | 1 | aborted | failed:slow_convergence | - | - | 75.776 | 206.132 | 290.422 | 1.494 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.90s exceeded cutoff=3.88s |
| 50 | 25 | 1.25 | aborted | failed:slow_convergence | - | - | 124.640 | 169.198 | 294.500 | 1.415 | 66.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.40s |
| 50 | 30 | 1.50 | success | incomplete_hold | - | 2.900 | 89.041 | 177.345 | 301.217 | 1.383 | 62.0 | none | - |
| 50 | 35 | 1.75 | success | feasible | 0.162 | 2.400 | 84.207 | 184.635 | 301.908 | 1.253 | 51.2 | none | - |
| 50 | 40 | 2 | aborted | failed:track_limit_exceeded | - | - | 134.600 | 364.105 | 447.721 | 1.510 | 55.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.510m exceeded limit=1.500m |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 392.755 | 781.772 | 1022.211 | 1.500 | 58.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.90s exceeded cutoff=3.90s |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 508.355 | 788.332 | 854.060 | 1.500 | 57.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.40s |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 1183.031 | 2054.159 | 2289.653 | 1.486 | 55.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.90s exceeded cutoff=3.88s |
| 50 | 60 | 3 | aborted | failed:track_limit_exceeded | - | - | 605.470 | 2215.955 | 2331.851 | 1.523 | 29.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.523m exceeded limit=1.500m |
| 50 | 65 | 3.25 | aborted | failed:track_limit_exceeded | - | - | 844.957 | 2522.506 | 2747.236 | 1.576 | 26.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.576m exceeded limit=1.500m |
| 50 | 70 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 167.834 | 533.937 | 679.228 | 1.502 | 28.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.502m exceeded limit=1.500m |
| 50 | 75 | 3.75 | aborted | failed:track_limit_exceeded | - | - | 1174.132 | 2474.557 | 2632.299 | 1.530 | 25.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.530m exceeded limit=1.500m |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 23.831 | 40.298 | 48.463 | 1.565 | 30.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.565m exceeded limit=1.500m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 34.933 | 85.340 | 131.753 | 1.596 | 44.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.596m exceeded limit=1.500m |
| 60 | 15 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 98.454 | 164.381 | 171.088 | 1.858 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.858m exceeded limit=1.500m |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 107.210 | 182.510 | 304.784 | 1.653 | 61.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.653m exceeded limit=1.500m |
| 60 | 25 | 1.50 | success | feasible | 0.346 | 2.940 | 38.948 | 67.155 | 120.065 | 1.329 | 58.3 | none | - |
| 60 | 30 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 185.790 | 529.813 | 552.460 | 1.531 | 49.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.531m exceeded limit=1.500m |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 291.406 | 773.762 | 1548.057 | 1.500 | 62.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 370.518 | 686.901 | 1372.331 | 1.500 | 51.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.42s exceeded cutoff=3.40s |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 1121.672 | 1770.226 | 1983.618 | 1.480 | 54.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.90s exceeded cutoff=3.88s |
| 60 | 50 | 3 | aborted | failed:track_limit_exceeded | - | - | 1092.504 | 1971.002 | 1981.522 | 1.568 | 48.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.568m exceeded limit=1.500m |
| 60 | 55 | 3.30 | aborted | failed:track_limit_exceeded | - | - | 730.007 | 2136.086 | 2253.485 | 1.535 | 31.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.535m exceeded limit=1.500m |
| 60 | 60 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 81.071 | 363.074 | 513.554 | 1.568 | 29.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.568m exceeded limit=1.500m |
| 60 | 65 | 3.90 | aborted | failed:track_limit_exceeded | - | - | 760.339 | 2566.669 | 2756.537 | 1.959 | 33.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.959m exceeded limit=1.500m |
| 60 | 70 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 873.427 | 3930.406 | 4249.066 | 1.540 | 30.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.540m exceeded limit=1.500m |
| 60 | 75 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 913.025 | 2988.896 | 3214.873 | 1.617 | 48.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.617m exceeded limit=1.500m |
| 70 | 5 | 0.35 | aborted | failed:slow_convergence | - | - | 34.976 | 65.719 | 92.104 | 0.835 | 47.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.43s exceeded cutoff=3.40s |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 69.603 | 127.964 | 181.439 | 1.692 | 57.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.692m exceeded limit=1.500m |
| 70 | 15 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 79.965 | 217.031 | 296.415 | 1.687 | 70.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.687m exceeded limit=1.500m |
| 70 | 20 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 199.125 | 275.563 | 302.104 | 1.500 | 57.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 70 | 25 | 1.75 | success | feasible | 0.308 | 2.730 | 78.679 | 164.343 | 271.440 | 1.476 | 48.9 | none | - |
| 70 | 30 | 2.10 | success | feasible | 0.792 | 3.570 | 235.329 | 599.493 | 705.196 | 1.500 | 55.7 | none | - |
| 70 | 35 | 2.45 | success | feasible | 0.923 | 3.780 | 356.269 | 1253.325 | 1557.213 | 1.500 | 45.5 | none | - |
| 70 | 40 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 963.888 | 1782.039 | 1893.325 | 1.693 | 44.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.693m exceeded limit=1.500m |
| 70 | 45 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 440.079 | 1671.490 | 2069.448 | 1.577 | 29.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.577m exceeded limit=1.500m |
| 70 | 50 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 1026.620 | 2817.851 | 2848.614 | 1.580 | 29.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.580m exceeded limit=1.500m |
| 70 | 55 | 3.85 | aborted | failed:track_limit_exceeded | - | - | 852.902 | 2594.217 | 2631.676 | 1.541 | 32.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.541m exceeded limit=1.500m |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 901.625 | 2894.982 | 2974.567 | 1.513 | 35.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.513m exceeded limit=1.500m |
| 70 | 65 | 4.55 | aborted | failed:track_limit_exceeded | - | - | 865.478 | 2971.148 | 3102.718 | 1.693 | 29.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.693m exceeded limit=1.500m |
| 70 | 70 | 4.90 | aborted | failed:track_limit_exceeded | - | - | 858.490 | 3197.746 | 3447.569 | 1.918 | 56.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.918m exceeded limit=1.500m |
| 70 | 75 | 5.25 | aborted | failed:track_limit_exceeded | - | - | 1242.102 | 3193.980 | 3965.091 | 1.500 | 21.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 37.505 | 52.419 | 88.536 | 1.630 | 44.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.630m exceeded limit=1.500m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 77.809 | 120.200 | 219.582 | 2.023 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.023m exceeded limit=1.500m |
| 80 | 15 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 151.599 | 225.330 | 333.883 | 1.796 | 79.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.796m exceeded limit=1.500m |
| 80 | 20 | 1.60 | success | feasible | 0.431 | 3.120 | 50.007 | 84.163 | 172.401 | 1.467 | 72.1 | none | - |
| 80 | 25 | 2 | success | feasible | 0.492 | 3.040 | 93.089 | 225.352 | 323.007 | 1.498 | 51.7 | none | - |
| 80 | 30 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 446.923 | 734.340 | 761.905 | 1.500 | 31.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 280.074 | 1089.657 | 1604.584 | 1.474 | 34.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.40s |
| 80 | 40 | 3.20 | aborted | failed:track_limit_exceeded | - | - | 208.434 | 1468.425 | 2018.785 | 1.768 | 19.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.768m exceeded limit=1.500m |
| 80 | 45 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 498.669 | 1497.362 | 1817.815 | 1.661 | 28.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.661m exceeded limit=1.500m |
| 80 | 50 | 4 | aborted | failed:track_limit_exceeded | - | - | 617.280 | 1954.350 | 2433.758 | 1.520 | 26.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.520m exceeded limit=1.500m |
| 80 | 55 | 4.40 | aborted | failed:track_limit_exceeded | - | - | 804.470 | 2709.664 | 3699.099 | 1.925 | 52.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.925m exceeded limit=1.500m |
| 80 | 60 | 4.80 | aborted | failed:track_limit_exceeded | - | - | 735.214 | 2427.242 | 3023.057 | 1.641 | 32.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.641m exceeded limit=1.500m |
| 80 | 65 | 5.20 | aborted | failed:track_limit_exceeded | - | - | 946.638 | 2596.453 | 3052.988 | 1.539 | 23.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.539m exceeded limit=1.500m |
| 80 | 70 | 5.60 | aborted | failed:track_limit_exceeded | - | - | 573.131 | 1156.955 | 1187.401 | 1.644 | 18.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.644m exceeded limit=1.500m |
| 80 | 75 | 6 | aborted | failed:track_limit_exceeded | - | - | 1334.703 | 3514.857 | 3871.192 | 1.803 | 31.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.803m exceeded limit=1.500m |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 65.050 | 118.707 | 122.461 | 1.722 | 43.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.722m exceeded limit=1.500m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 143.803 | 231.669 | 237.196 | 1.679 | 78.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.679m exceeded limit=1.500m |
| 90 | 15 | 1.35 | success | feasible | 0.746 | 3.870 | 110.179 | 177.707 | 251.943 | 1.380 | 79.5 | none | - |
| 90 | 20 | 1.80 | success | feasible | 0.338 | 2.880 | 82.329 | 178.581 | 288.380 | 1.453 | 67.0 | none | - |
| 90 | 25 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 555.992 | 1304.880 | 1415.600 | 1.918 | 45.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.918m exceeded limit=1.500m |
| 90 | 30 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 715.879 | 1718.829 | 1922.528 | 2.232 | 41.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.232m exceeded limit=1.500m |
| 90 | 35 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 600.402 | 1713.953 | 1884.272 | 1.680 | 32.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.680m exceeded limit=1.500m |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 842.796 | 2370.002 | 2558.929 | 1.956 | 55.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.956m exceeded limit=1.500m |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 747.104 | 1953.812 | 1961.064 | 1.503 | 28.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.503m exceeded limit=1.500m |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 589.497 | 1839.882 | 2546.228 | 1.529 | 37.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.529m exceeded limit=1.500m |
| 90 | 55 | 4.95 | aborted | failed:track_limit_exceeded | - | - | 741.208 | 1419.577 | 2656.350 | 1.617 | 38.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.617m exceeded limit=1.500m |
| 90 | 60 | 5.40 | aborted | failed:track_limit_exceeded | - | - | 1406.564 | 3011.092 | 3405.957 | 1.545 | 17.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.545m exceeded limit=1.500m |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 997.249 | 2900.645 | 3492.472 | 2.001 | 24.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.001m exceeded limit=1.500m |
| 90 | 70 | 6.30 | aborted | failed:track_limit_exceeded | - | - | 645.789 | 1510.140 | 1801.479 | 1.596 | 23.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.596m exceeded limit=1.500m |
| 90 | 75 | 6.75 | aborted | failed:track_limit_exceeded | - | - | 1328.256 | 3607.153 | 4112.450 | 1.545 | 32.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.545m exceeded limit=1.500m |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 46.227 | 87.789 | 111.033 | 1.764 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.764m exceeded limit=1.500m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 112.751 | 206.787 | 275.869 | 1.519 | 51.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.519m exceeded limit=1.500m |
| 100 | 15 | 1.50 | aborted | failed:slow_convergence | - | - | 156.640 | 214.386 | 222.639 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.40s exceeded cutoff=3.40s |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 263.462 | 621.112 | 1070.656 | 1.500 | 54.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 100 | 25 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 316.169 | 794.200 | 1009.472 | 1.546 | 29.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.546m exceeded limit=1.500m |
| 100 | 30 | 3 | aborted | failed:track_limit_exceeded | - | - | 566.861 | 895.355 | 1147.203 | 1.530 | 18.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.530m exceeded limit=1.500m |
| 100 | 35 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 691.196 | 1673.016 | 1856.070 | 1.591 | 19.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.591m exceeded limit=1.500m |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 489.073 | 829.514 | 868.637 | 1.544 | 22.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.544m exceeded limit=1.500m |
| 100 | 45 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 279.179 | 900.422 | 1872.611 | 1.552 | 25.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.552m exceeded limit=1.500m |
| 100 | 50 | 5 | aborted | failed:track_limit_exceeded | - | - | 557.567 | 1635.524 | 1732.081 | 2.202 | 31.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.202m exceeded limit=1.500m |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 490.584 | 911.135 | 956.063 | 1.508 | 12.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.508m exceeded limit=1.500m |
| 100 | 60 | 6 | aborted | failed:track_limit_exceeded | - | - | 983.515 | 2806.577 | 3371.710 | 1.511 | 32.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.511m exceeded limit=1.500m |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 1064.045 | 2177.516 | 3563.086 | 1.716 | 74.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.716m exceeded limit=1.500m |
| 100 | 70 | 7 | aborted | failed:deadline_exceeded | - | - | 1539.096 | 4687.619 | 5719.724 | 0.538 | 23.7 | deadline_exceeded | early_abort_max_solve_time: solve_time=5.72s exceeded cutoff=5.00s |
| 100 | 75 | 7.50 | aborted | failed:track_limit_exceeded | - | - | 808.504 | 2988.502 | 3530.838 | 1.540 | 39.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.540m exceeded limit=1.500m |
