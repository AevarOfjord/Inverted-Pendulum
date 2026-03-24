# Control-Interval Sweep Summary for 4 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 21 / 21 / 18
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 50 ms / H=20
- Feasibility context: feasible
- Control interval: 50 ms, Horizon: 20 (1 s)
- Score: 0.038
- Convergence time: 1.800 s
- Avg / P95 / Max solve: 6.352 / 20.332 / 50.840 ms
- Cart max displacement: 0.779 m
- Max force: 60.5 N

## Why This Won

- Ranked from 18 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 60 ms / H=20 with max solve time 28.019 ms.
- Smallest cart displacement among converged rows: 70 ms / H=15 with cart max 0.628 m.
- Feasible coverage is 0.120 of the explored grid; relaxed-feasible coverage is 0.120.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 ms / H=20 | feasible | 0.038 | 1.800 | 6.352 | 20.332 | 50.840 | 0.779 | 60.5 |
| 2 | 40 ms / H=25 | feasible | 0.091 | 1.800 | 7.321 | 24.068 | 46.054 | 0.693 | 74.4 |
| 3 | 30 ms / H=35 | feasible | 0.118 | 2.040 | 3.720 | 14.420 | 46.144 | 1.158 | 65.8 |
| 4 | 50 ms / H=25 | feasible | 0.259 | 2.150 | 7.456 | 24.503 | 78.944 | 1.138 | 51.4 |
| 5 | 20 ms / H=45 | feasible | 0.288 | 2.120 | 7.446 | 25.672 | 71.204 | 0.742 | 80.0 |
| 6 | 60 ms / H=20 | feasible | 0.288 | 2.220 | 6.600 | 22.362 | 28.019 | 1.293 | 55.4 |
| 7 | 20 ms / H=60 | feasible | 0.300 | 2.080 | 7.162 | 27.681 | 61.642 | 1.153 | 78.5 |
| 8 | 40 ms / H=30 | feasible | 0.335 | 2.200 | 8.336 | 27.829 | 57.057 | 1.188 | 69.6 |

## Failure / Exclusion Breakdown

- `failed_run`: 129
- `nonfinite_convergence`: 0
- `incomplete_hold`: 3
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 18

## Best By Specialty

- Fastest convergence: 50 ms / H=20 (1.800 s)
- Lowest P95 solve time: 30 ms / H=35 (14.420 ms)
- Smallest cart displacement: 70 ms / H=15 (0.628 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=45 | feasible | 0.288 | 2.120 | 25.672 | 0.742 |
| 30 | 30 ms / H=35 | feasible | 0.118 | 2.040 | 14.420 | 1.158 |
| 40 | 40 ms / H=25 | feasible | 0.091 | 1.800 | 24.068 | 0.693 |
| 50 | 50 ms / H=20 | feasible | 0.038 | 1.800 | 20.332 | 0.779 |
| 60 | 60 ms / H=20 | feasible | 0.288 | 2.220 | 22.362 | 1.293 |
| 70 | 70 ms / H=15 | feasible | 0.765 | 2.800 | 49.329 | 0.628 |
| 80 | 80 ms / H=15 | incomplete_hold | - | 2.240 | 55.179 | 1.223 |
| 90 | 90 ms / H=25 | feasible | 0.847 | 2.790 | 145.015 | 1.262 |
| 100 | 100 ms / H=25 | feasible | 0.965 | 3.300 | 372.174 | 1.364 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 15 | 70 ms / H=15 | feasible | 0.765 | 2.800 | 49.329 | 0.628 |
| 20 | 50 ms / H=20 | feasible | 0.038 | 1.800 | 20.332 | 0.779 |
| 25 | 40 ms / H=25 | feasible | 0.091 | 1.800 | 24.068 | 0.693 |
| 30 | 40 ms / H=30 | feasible | 0.335 | 2.200 | 27.829 | 1.188 |
| 35 | 30 ms / H=35 | feasible | 0.118 | 2.040 | 14.420 | 1.158 |
| 40 | 30 ms / H=40 | feasible | 0.706 | 2.400 | 47.908 | 1.338 |
| 45 | 20 ms / H=45 | feasible | 0.288 | 2.120 | 25.672 | 0.742 |
| 50 | 20 ms / H=50 | feasible | 0.529 | 2.260 | 26.436 | 1.182 |
| 55 | 20 ms / H=55 | feasible | 0.524 | 2.220 | 30.531 | 1.278 |
| 60 | 20 ms / H=60 | feasible | 0.300 | 2.080 | 27.681 | 1.153 |
| 65 | 20 ms / H=65 | feasible | 0.694 | 2.320 | 75.195 | 1.254 |
| 70 | 20 ms / H=70 | feasible | 0.835 | 2.580 | 88.922 | 1.500 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 5.382 | 12.772 | 23.042 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 10 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 10.443 | 18.237 | 59.977 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 17.505 | 31.445 | 66.554 | 1.472 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 20 | 0.20 | aborted | failed:slow_convergence | - | - | 31.032 | 56.914 | 125.746 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 27.136 | 43.115 | 91.027 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 30 | 0.30 | aborted | failed:slow_convergence | - | - | 45.897 | 86.354 | 120.667 | 1.480 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 35 | 0.35 | aborted | failed:slow_convergence | - | - | 78.596 | 141.908 | 294.963 | 1.452 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 61.509 | 124.525 | 156.208 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 45 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 71.788 | 134.021 | 191.410 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 50 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 82.348 | 147.728 | 182.151 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 69.142 | 139.132 | 247.211 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 60 | 0.60 | aborted | failed:slow_convergence | - | - | 140.458 | 227.758 | 528.300 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 65 | 0.65 | aborted | failed:track_limit_exceeded | - | - | 148.718 | 235.603 | 387.645 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 70 | 0.70 | aborted | failed:slow_convergence | - | - | 67.712 | 124.217 | 214.307 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 75 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 159.786 | 276.797 | 361.369 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 5.163 | 10.636 | 37.298 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 20 | 10 | 0.20 | aborted | failed:slow_convergence | - | - | 13.701 | 23.424 | 39.323 | 1.484 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 20 | 15 | 0.30 | aborted | failed:slow_convergence | - | - | 32.524 | 57.545 | 110.945 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 28.087 | 56.148 | 85.661 | 1.512 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.512m exceeded limit=1.500m |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 40.876 | 75.048 | 95.866 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 53.499 | 86.290 | 115.279 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 106.194 | 198.427 | 269.139 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 40 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 46.169 | 69.820 | 113.238 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 45 | 0.90 | success | feasible | 0.288 | 2.120 | 7.446 | 25.672 | 71.204 | 0.742 | 80.0 | none | - |
| 20 | 50 | 1 | success | feasible | 0.529 | 2.260 | 6.915 | 26.436 | 72.786 | 1.182 | 80.0 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.524 | 2.220 | 7.218 | 30.531 | 76.906 | 1.278 | 80.0 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.300 | 2.080 | 7.162 | 27.681 | 61.642 | 1.153 | 78.5 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.694 | 2.320 | 19.270 | 75.195 | 135.381 | 1.254 | 53.0 | none | - |
| 20 | 70 | 1.40 | success | feasible | 0.835 | 2.580 | 23.032 | 88.922 | 181.207 | 1.500 | 80.0 | none | - |
| 20 | 75 | 1.50 | aborted | failed:slow_convergence | - | - | 91.298 | 126.542 | 192.175 | 1.500 | 79.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 12.272 | 29.564 | 67.179 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 30 | 10 | 0.30 | aborted | failed:slow_convergence | - | - | 17.490 | 34.896 | 74.039 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 23.753 | 45.604 | 46.310 | 1.548 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.548m exceeded limit=1.500m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 28.197 | 43.861 | 60.197 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 55.218 | 98.486 | 129.984 | 1.524 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.524m exceeded limit=1.500m |
| 30 | 30 | 0.90 | success | feasible | 0.594 | 2.340 | 11.692 | 39.453 | 133.189 | 0.970 | 77.8 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.118 | 2.040 | 3.720 | 14.420 | 46.144 | 1.158 | 65.8 | none | - |
| 30 | 40 | 1.20 | success | feasible | 0.706 | 2.400 | 13.018 | 47.908 | 119.836 | 1.338 | 57.4 | none | - |
| 30 | 45 | 1.35 | aborted | failed:slow_convergence | - | - | 70.264 | 109.394 | 141.694 | 1.276 | 51.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 50 | 1.50 | aborted | failed:slow_convergence | - | - | 57.332 | 89.454 | 159.309 | 1.500 | 44.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 55 | 1.65 | aborted | failed:slow_convergence | - | - | 86.640 | 129.428 | 189.165 | 1.432 | 78.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 60 | 1.80 | aborted | failed:slow_convergence | - | - | 72.862 | 105.161 | 134.425 | 1.500 | 79.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 65 | 1.95 | aborted | failed:track_limit_exceeded | - | - | 82.010 | 132.959 | 155.828 | 1.525 | 45.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.525m exceeded limit=1.500m |
| 30 | 70 | 2.10 | aborted | failed:track_limit_exceeded | - | 3.120 | 63.393 | 140.423 | 305.008 | 1.530 | 56.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.530m exceeded limit=1.500m |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 93.363 | 146.207 | 163.422 | 0.822 | 53.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 14.914 | 36.088 | 61.141 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 20.697 | 45.768 | 75.431 | 1.656 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.656m exceeded limit=1.500m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 49.787 | 83.165 | 135.464 | 1.531 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.531m exceeded limit=1.500m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 58.937 | 91.868 | 133.425 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 40 | 25 | 1 | success | feasible | 0.091 | 1.800 | 7.321 | 24.068 | 46.054 | 0.693 | 74.4 | none | - |
| 40 | 30 | 1.20 | success | feasible | 0.335 | 2.200 | 8.336 | 27.829 | 57.057 | 1.188 | 69.6 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.824 | 2.720 | 27.114 | 97.688 | 217.190 | 0.953 | 59.7 | none | - |
| 40 | 40 | 1.60 | aborted | failed:slow_convergence | - | - | 85.569 | 124.346 | 141.311 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 45 | 1.80 | aborted | failed:slow_convergence | - | - | 90.154 | 132.163 | 157.578 | 1.365 | 65.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 142.594 | 189.871 | 238.695 | 1.260 | 72.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.24s exceeded cutoff=3.22s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 115.231 | 170.504 | 193.834 | 0.841 | 40.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 181.610 | 299.295 | 417.770 | 0.028 | 20.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 130.485 | 168.288 | 197.372 | 1.499 | 22.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 107.337 | 187.368 | 318.740 | 1.498 | 26.1 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=3.22s |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 154.326 | 213.492 | 267.472 | 1.500 | 35.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 5 | 0.25 | aborted | failed:slow_convergence | - | - | 14.055 | 26.045 | 84.184 | 1.466 | 66.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 84.022 | 179.947 | 194.694 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 38.570 | 65.702 | 96.930 | 1.511 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.511m exceeded limit=1.500m |
| 50 | 20 | 1 | success | feasible | 0.038 | 1.800 | 6.352 | 20.332 | 50.840 | 0.779 | 60.5 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.259 | 2.150 | 7.456 | 24.503 | 78.944 | 1.138 | 51.4 | none | - |
| 50 | 30 | 1.50 | aborted | failed:slow_convergence | - | - | 62.411 | 84.948 | 115.118 | 1.500 | 33.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 35 | 1.75 | aborted | failed:slow_convergence | - | - | 102.519 | 155.225 | 178.054 | 1.479 | 43.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 40 | 2 | aborted | failed:slow_convergence | - | - | 130.099 | 192.090 | 376.745 | 1.324 | 50.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 97.229 | 133.825 | 154.331 | 0.675 | 34.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 137.137 | 185.021 | 205.310 | 0.416 | 13.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.25s exceeded cutoff=3.22s |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 115.163 | 175.020 | 183.130 | 1.499 | 22.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 137.929 | 200.079 | 236.070 | 1.500 | 28.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 104.220 | 189.564 | 274.869 | 1.500 | 26.9 | slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=3.22s |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 141.463 | 168.469 | 194.495 | 1.500 | 24.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 163.185 | 224.142 | 248.583 | 1.500 | 19.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 60 | 5 | 0.30 | aborted | failed:slow_convergence | - | - | 14.786 | 32.752 | 36.383 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 28.206 | 59.836 | 84.918 | 1.848 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.848m exceeded limit=1.500m |
| 60 | 15 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 13.752 | 38.698 | 62.984 | 1.519 | 43.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.519m exceeded limit=1.500m |
| 60 | 20 | 1.20 | success | feasible | 0.288 | 2.220 | 6.600 | 22.362 | 28.019 | 1.293 | 55.4 | none | - |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | 2.580 | 44.124 | 96.150 | 183.268 | 1.585 | 44.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.585m exceeded limit=1.500m |
| 60 | 30 | 1.80 | aborted | failed:slow_convergence | - | - | 64.441 | 98.386 | 158.503 | 1.484 | 55.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 76.837 | 117.191 | 142.974 | 1.500 | 47.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 122.130 | 168.065 | 206.443 | 1.255 | 22.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 139.586 | 195.727 | 203.080 | 1.500 | 19.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 116.070 | 160.808 | 204.531 | 1.497 | 25.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 123.921 | 164.763 | 306.087 | 1.500 | 23.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 133.098 | 183.058 | 231.805 | 1.500 | 20.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 65 | 3.90 | aborted | failed:slow_convergence | - | - | 161.115 | 219.003 | 283.950 | 1.500 | 20.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 70 | 4.20 | aborted | failed:slow_convergence | - | - | 217.215 | 251.338 | 355.657 | 1.500 | 23.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 168.405 | 203.966 | 242.323 | 1.500 | 27.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 19.910 | 41.063 | 57.877 | 1.630 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.630m exceeded limit=1.500m |
| 70 | 10 | 0.70 | aborted | failed:slow_convergence | - | - | 58.872 | 117.244 | 126.526 | 1.500 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 15 | 1.05 | success | feasible | 0.765 | 2.800 | 17.107 | 49.329 | 123.013 | 0.628 | 61.6 | none | - |
| 70 | 20 | 1.40 | aborted | failed:track_limit_exceeded | - | 2.240 | 37.816 | 90.257 | 113.583 | 1.645 | 39.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.645m exceeded limit=1.500m |
| 70 | 25 | 1.75 | aborted | failed:slow_convergence | - | - | 107.743 | 155.625 | 251.737 | 1.493 | 42.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 100.156 | 144.517 | 182.085 | 1.460 | 44.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 35 | 2.45 | aborted | failed:slow_convergence | - | - | 173.870 | 282.181 | 481.724 | 1.408 | 22.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 173.185 | 332.521 | 406.619 | 1.495 | 22.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 196.581 | 354.631 | 375.764 | 1.500 | 28.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 181.459 | 266.745 | 287.200 | 1.500 | 26.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 268.143 | 351.852 | 376.638 | 1.500 | 25.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 60 | 4.20 | aborted | failed:slow_convergence | - | - | 291.054 | 401.978 | 487.651 | 1.500 | 24.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.29s exceeded cutoff=3.22s |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 233.085 | 296.413 | 360.876 | 1.500 | 27.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 253.241 | 335.014 | 351.348 | 1.498 | 27.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 75 | 5.25 | aborted | failed:slow_convergence | - | - | 267.161 | 366.337 | 557.364 | 1.384 | 24.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 56.143 | 152.015 | 185.661 | 2.146 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.146m exceeded limit=1.500m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 52.279 | 95.093 | 101.366 | 1.708 | 75.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.708m exceeded limit=1.500m |
| 80 | 15 | 1.20 | success | incomplete_hold | - | 2.240 | 17.093 | 55.179 | 115.329 | 1.223 | 50.5 | none | - |
| 80 | 20 | 1.60 | aborted | failed:slow_convergence | - | - | 52.958 | 165.529 | 184.288 | 0.913 | 23.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 25 | 2 | aborted | failed:slow_convergence | - | - | 71.145 | 116.847 | 144.868 | 0.906 | 36.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 30 | 2.40 | aborted | failed:slow_convergence | - | - | 97.818 | 161.699 | 209.403 | 1.472 | 36.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 159.720 | 284.212 | 291.719 | 0.950 | 29.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 40 | 3.20 | aborted | failed:track_limit_exceeded | - | - | 139.559 | 294.593 | 297.512 | 1.537 | 21.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.537m exceeded limit=1.500m |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 341.904 | 656.585 | 677.977 | 1.500 | 26.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.28s exceeded cutoff=3.22s |
| 80 | 50 | 4 | aborted | failed:slow_convergence | - | - | 278.457 | 466.940 | 527.673 | 1.500 | 21.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 236.739 | 453.681 | 669.909 | 1.500 | 20.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 286.943 | 465.749 | 617.923 | 1.500 | 25.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 541.935 | 960.051 | 1123.303 | 1.500 | 29.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 70 | 5.60 | aborted | failed:slow_convergence | - | - | 649.825 | 1307.709 | 1436.773 | 1.500 | 17.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 75 | 6 | aborted | failed:track_limit_exceeded | - | - | 458.317 | 671.635 | 857.047 | 1.500 | 20.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 30.610 | 52.974 | 70.732 | 1.659 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.659m exceeded limit=1.500m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 63.533 | 105.319 | 116.641 | 1.787 | 79.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.787m exceeded limit=1.500m |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | 2.430 | 33.721 | 106.177 | 134.001 | 1.666 | 40.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.666m exceeded limit=1.500m |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | 2.700 | 71.304 | 158.167 | 239.211 | 1.612 | 43.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.612m exceeded limit=1.500m |
| 90 | 25 | 2.25 | success | feasible | 0.847 | 2.790 | 70.488 | 145.015 | 261.494 | 1.262 | 30.2 | none | - |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 262.511 | 457.464 | 518.137 | 1.146 | 26.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 165.020 | 285.769 | 321.376 | 1.500 | 34.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 40 | 3.60 | aborted | failed:slow_convergence | - | - | 239.942 | 451.654 | 696.489 | 1.500 | 32.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 45 | 4.05 | aborted | failed:slow_convergence | - | - | 269.718 | 464.667 | 557.466 | 1.500 | 44.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 50 | 4.50 | aborted | failed:slow_convergence | - | - | 288.042 | 495.841 | 527.616 | 1.378 | 20.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 584.796 | 1178.832 | 1290.529 | 1.500 | 26.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 867.759 | 1521.998 | 1731.264 | 1.500 | 22.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 411.722 | 624.014 | 731.178 | 1.500 | 14.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 70 | 6.30 | aborted | failed:slow_convergence | - | - | 743.608 | 1507.886 | 1570.684 | 1.500 | 21.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 598.494 | 1380.446 | 1542.959 | 1.475 | 29.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 100 | 5 | 0.50 | aborted | failed:slow_convergence | - | - | 33.226 | 79.058 | 93.539 | 1.500 | 76.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 10 | 1 | aborted | failed:slow_convergence | - | - | 61.715 | 99.321 | 122.390 | 1.453 | 70.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 15 | 1.50 | success | incomplete_hold | - | 2.600 | 26.257 | 84.107 | 153.338 | 1.188 | 44.5 | none | - |
| 100 | 20 | 2 | success | incomplete_hold | - | 2.700 | 43.670 | 116.113 | 170.355 | 1.032 | 38.6 | none | - |
| 100 | 25 | 2.50 | success | feasible | 0.965 | 3.300 | 127.689 | 372.174 | 460.733 | 1.364 | 23.3 | none | - |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 198.962 | 373.391 | 388.927 | 1.500 | 26.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 267.433 | 516.402 | 532.566 | 1.500 | 42.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 40 | 4 | aborted | failed:slow_convergence | - | - | 422.223 | 933.379 | 1075.294 | 1.500 | 24.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 743.097 | 1284.923 | 1384.288 | 1.500 | 23.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.30s exceeded cutoff=3.22s |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 412.926 | 889.603 | 951.620 | 1.500 | 26.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 176.989 | 341.348 | 402.095 | 1.761 | 15.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.761m exceeded limit=1.500m |
| 100 | 60 | 6 | aborted | failed:track_limit_exceeded | - | - | 368.945 | 656.139 | 767.604 | 1.500 | 19.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 355.370 | 912.157 | 1368.473 | 1.500 | 17.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 70 | 7 | aborted | failed:slow_convergence | - | - | 578.549 | 1155.899 | 1168.005 | 1.500 | 35.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 492.918 | 954.950 | 1212.370 | 1.500 | 26.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
