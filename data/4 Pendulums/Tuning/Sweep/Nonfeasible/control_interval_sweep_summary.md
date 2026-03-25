# Control-Interval Sweep Summary for 4 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 29 / 27 / 25
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 50 ms / H=20
- Feasibility context: feasible
- Control interval: 50 ms, Horizon: 20 (1 s)
- Score: 0.027
- Convergence time: 1.800 s
- Avg / P95 / Max solve: 5.827 / 18.440 / 35.825 ms
- Cart max displacement: 0.779 m
- Max force: 60.1 N

## Why This Won

- Ranked from 25 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 50 ms / H=25 with max solve time 28.989 ms.
- Smallest cart displacement among converged rows: 70 ms / H=15 with cart max 0.628 m.
- Feasible coverage is 0.167 of the explored grid; relaxed-feasible coverage is 0.167.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 ms / H=20 | feasible | 0.027 | 1.800 | 5.827 | 18.440 | 35.825 | 0.779 | 60.1 |
| 2 | 40 ms / H=25 | feasible | 0.077 | 1.800 | 6.777 | 23.523 | 65.529 | 0.693 | 74.9 |
| 3 | 30 ms / H=35 | feasible | 0.162 | 2.040 | 4.865 | 18.780 | 65.729 | 1.142 | 65.8 |
| 4 | 20 ms / H=45 | feasible | 0.183 | 1.900 | 6.749 | 23.374 | 57.757 | 0.629 | 80.0 |
| 5 | 50 ms / H=25 | feasible | 0.242 | 2.150 | 6.481 | 22.686 | 28.989 | 1.135 | 51.1 |
| 6 | 60 ms / H=20 | feasible | 0.262 | 2.220 | 5.668 | 20.800 | 29.793 | 1.264 | 55.4 |
| 7 | 20 ms / H=60 | feasible | 0.292 | 2.080 | 6.615 | 27.394 | 66.930 | 1.141 | 79.8 |
| 8 | 20 ms / H=50 | feasible | 0.296 | 2.100 | 6.202 | 24.890 | 54.105 | 1.227 | 80.0 |

## Failure / Exclusion Breakdown

- `failed_run`: 121
- `nonfinite_convergence`: 2
- `incomplete_hold`: 2
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 25

## Best By Specialty

- Fastest convergence: 50 ms / H=20 (1.800 s)
- Lowest P95 solve time: 50 ms / H=20 (18.440 ms)
- Smallest cart displacement: 70 ms / H=15 (0.628 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=75 | feasible | 0.738 | 2.490 | 60.358 | 0.902 |
| 20 | 20 ms / H=45 | feasible | 0.183 | 1.900 | 23.374 | 0.629 |
| 30 | 30 ms / H=35 | feasible | 0.162 | 2.040 | 18.780 | 1.142 |
| 40 | 40 ms / H=25 | feasible | 0.077 | 1.800 | 23.523 | 0.693 |
| 50 | 50 ms / H=20 | feasible | 0.027 | 1.800 | 18.440 | 0.779 |
| 60 | 60 ms / H=20 | feasible | 0.262 | 2.220 | 20.800 | 1.264 |
| 70 | 70 ms / H=15 | feasible | 0.575 | 2.800 | 40.385 | 0.628 |
| 80 | 80 ms / H=15 | feasible | 0.317 | 2.240 | 33.223 | 1.262 |
| 90 | 90 ms / H=25 | feasible | 0.608 | 2.790 | 104.954 | 1.150 |
| 100 | 100 ms / H=30 | feasible | 0.950 | 4.100 | 264.204 | 1.396 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 15 | 80 ms / H=15 | feasible | 0.317 | 2.240 | 33.223 | 1.262 |
| 20 | 50 ms / H=20 | feasible | 0.027 | 1.800 | 18.440 | 0.779 |
| 25 | 40 ms / H=25 | feasible | 0.077 | 1.800 | 23.523 | 0.693 |
| 30 | 40 ms / H=30 | feasible | 0.321 | 2.200 | 27.873 | 1.180 |
| 35 | 30 ms / H=35 | feasible | 0.162 | 2.040 | 18.780 | 1.142 |
| 40 | 30 ms / H=40 | feasible | 0.450 | 2.340 | 33.906 | 1.288 |
| 45 | 20 ms / H=45 | feasible | 0.183 | 1.900 | 23.374 | 0.629 |
| 50 | 20 ms / H=50 | feasible | 0.296 | 2.100 | 24.890 | 1.227 |
| 55 | 20 ms / H=55 | feasible | 0.337 | 2.140 | 25.627 | 1.228 |
| 60 | 20 ms / H=60 | feasible | 0.292 | 2.080 | 27.394 | 1.141 |
| 65 | 20 ms / H=65 | feasible | 0.583 | 2.320 | 55.040 | 1.235 |
| 70 | 20 ms / H=70 | feasible | 0.683 | 2.480 | 72.051 | 1.400 |
| 75 | 10 ms / H=75 | feasible | 0.738 | 2.490 | 60.358 | 0.902 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 10.876 | 18.292 | 47.529 | 1.409 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.409m exceeded limit=1.400m |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 9.192 | 15.422 | 23.117 | 1.400 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.14s |
| 10 | 15 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 11.711 | 18.361 | 44.462 | 1.400 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 10 | 20 | 0.20 | aborted | failed:slow_convergence | - | - | 21.599 | 36.856 | 107.350 | 1.399 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=4.21s exceeded cutoff=4.20s |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 17.923 | 29.352 | 70.119 | 1.532 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.532m exceeded limit=1.400m |
| 10 | 30 | 0.30 | aborted | failed:slow_convergence | - | - | 33.541 | 55.789 | 71.197 | 1.233 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.91s exceeded cutoff=2.90s |
| 10 | 35 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 32.243 | 47.247 | 62.551 | 1.400 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 10 | 40 | 0.40 | aborted | failed:slow_convergence | - | - | 36.726 | 61.059 | 113.517 | 1.400 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 45 | 0.45 | aborted | failed:slow_convergence | - | - | 48.412 | 80.063 | 104.929 | 1.400 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.91s exceeded cutoff=2.90s |
| 10 | 50 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 58.353 | 104.400 | 158.122 | 1.400 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 10 | 55 | 0.55 | aborted | failed:slow_convergence | - | - | 49.687 | 87.388 | 107.510 | 1.399 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 60 | 0.60 | aborted | failed:slow_convergence | - | - | 40.061 | 76.845 | 121.662 | 1.400 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 65 | 0.65 | aborted | failed:slow_convergence | - | - | 73.200 | 149.676 | 441.276 | 1.400 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.49s exceeded cutoff=3.14s |
| 10 | 70 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 77.481 | 112.204 | 145.718 | 1.400 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 10 | 75 | 0.75 | success | feasible | 0.738 | 2.490 | 20.137 | 60.358 | 134.334 | 0.902 | 80.0 | none | - |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 4.338 | 8.400 | 14.734 | 1.400 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.06s exceeded cutoff=3.04s |
| 20 | 10 | 0.20 | aborted | failed:slow_convergence | - | - | 9.894 | 16.875 | 22.816 | 1.400 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.06s exceeded cutoff=3.04s |
| 20 | 15 | 0.30 | aborted | failed:slow_convergence | - | - | 16.863 | 29.132 | 42.176 | 1.366 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.06s exceeded cutoff=3.04s |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 20.196 | 34.753 | 48.937 | 1.400 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.400m exceeded limit=1.400m |
| 20 | 25 | 0.50 | aborted | failed:slow_convergence | - | - | 30.588 | 56.234 | 65.725 | 1.400 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=3.06s exceeded cutoff=3.04s |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 30.902 | 46.916 | 58.255 | 1.400 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 35.564 | 63.325 | 75.770 | 1.430 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.430m exceeded limit=1.400m |
| 20 | 40 | 0.80 | aborted | failed:slow_convergence | - | - | 32.587 | 49.487 | 98.448 | 1.336 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=4.22s exceeded cutoff=4.20s |
| 20 | 45 | 0.90 | success | feasible | 0.183 | 1.900 | 6.749 | 23.374 | 57.757 | 0.629 | 80.0 | none | - |
| 20 | 50 | 1 | success | feasible | 0.296 | 2.100 | 6.202 | 24.890 | 54.105 | 1.227 | 80.0 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.337 | 2.140 | 6.275 | 25.627 | 89.719 | 1.228 | 80.0 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.292 | 2.080 | 6.615 | 27.394 | 66.930 | 1.141 | 79.8 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.583 | 2.320 | 12.463 | 55.040 | 81.870 | 1.235 | 54.6 | none | - |
| 20 | 70 | 1.40 | success | feasible | 0.683 | 2.480 | 17.352 | 72.051 | 120.266 | 1.400 | 80.0 | none | - |
| 20 | 75 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 83.268 | 123.748 | 428.496 | 1.400 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 5.178 | 9.360 | 13.183 | 1.400 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.400m exceeded limit=1.400m |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 11.279 | 19.842 | 29.440 | 1.400 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.400m exceeded limit=1.400m |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 19.404 | 34.136 | 34.544 | 1.513 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.513m exceeded limit=1.400m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 22.658 | 35.178 | 38.924 | 1.400 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 31.763 | 59.445 | 67.717 | 1.526 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.526m exceeded limit=1.400m |
| 30 | 30 | 0.90 | aborted | failed:slow_convergence | - | - | 18.301 | 33.178 | 40.965 | 0.806 | 77.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.14s |
| 30 | 35 | 1.05 | success | feasible | 0.162 | 2.040 | 4.865 | 18.780 | 65.729 | 1.142 | 65.8 | none | - |
| 30 | 40 | 1.20 | success | feasible | 0.450 | 2.340 | 9.159 | 33.906 | 50.735 | 1.288 | 57.6 | none | - |
| 30 | 45 | 1.35 | success | feasible | 0.667 | 2.730 | 11.149 | 42.544 | 63.185 | 1.282 | 49.3 | none | - |
| 30 | 50 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 38.977 | 62.446 | 104.770 | 1.400 | 28.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 30 | 55 | 1.65 | aborted | failed:slow_convergence | - | - | 44.546 | 52.825 | 60.970 | 1.343 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.06s exceeded cutoff=3.04s |
| 30 | 60 | 1.80 | aborted | failed:track_limit_exceeded | - | 2.790 | 33.244 | 96.975 | 137.753 | 1.407 | 49.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.407m exceeded limit=1.400m |
| 30 | 65 | 1.95 | aborted | failed:track_limit_exceeded | - | - | 63.501 | 82.687 | 122.137 | 1.424 | 44.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.424m exceeded limit=1.400m |
| 30 | 70 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 19.662 | 57.337 | 86.610 | 1.447 | 52.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.447m exceeded limit=1.400m |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 94.582 | 175.628 | 192.224 | 1.400 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.06s exceeded cutoff=3.04s |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 7.879 | 13.016 | 17.621 | 1.397 | 69.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.04s |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 19.647 | 36.236 | 43.849 | 1.587 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.587m exceeded limit=1.400m |
| 40 | 15 | 0.60 | aborted | failed:slow_convergence | - | - | 33.117 | 53.892 | 65.119 | 1.397 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.16s exceeded cutoff=3.14s |
| 40 | 20 | 0.80 | aborted | failed:slow_convergence | - | - | 30.829 | 44.156 | 52.157 | 1.255 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.16s exceeded cutoff=3.14s |
| 40 | 25 | 1 | success | feasible | 0.077 | 1.800 | 6.777 | 23.523 | 65.529 | 0.693 | 74.9 | none | - |
| 40 | 30 | 1.20 | success | feasible | 0.321 | 2.200 | 7.245 | 27.873 | 60.092 | 1.180 | 69.5 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.567 | 2.440 | 17.018 | 55.240 | 72.236 | 0.972 | 61.7 | none | - |
| 40 | 40 | 1.60 | aborted | failed:slow_convergence | - | - | 59.945 | 78.470 | 86.313 | 1.400 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.04s |
| 40 | 45 | 1.80 | aborted | failed:slow_convergence | - | - | 72.093 | 91.654 | 126.618 | 1.400 | 65.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.16s exceeded cutoff=3.14s |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 80.965 | 96.187 | 144.838 | 1.189 | 75.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.44s exceeded cutoff=3.14s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 79.265 | 87.730 | 94.022 | 0.722 | 38.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.92s exceeded cutoff=2.90s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 89.315 | 104.587 | 111.111 | 0.154 | 20.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.04s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 95.204 | 107.680 | 139.270 | 1.400 | 25.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.92s exceeded cutoff=2.90s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 100.978 | 110.719 | 115.993 | 1.400 | 28.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.04s |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 112.913 | 128.605 | 210.768 | 1.400 | 36.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.04s |
| 50 | 5 | 0.25 | aborted | failed:slow_convergence | - | - | 9.128 | 17.732 | 19.351 | 1.380 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 23.940 | 31.045 | 34.940 | 1.400 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 24.154 | 61.025 | 76.095 | 1.561 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.561m exceeded limit=1.400m |
| 50 | 20 | 1 | success | feasible | 0.027 | 1.800 | 5.827 | 18.440 | 35.825 | 0.779 | 60.1 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.242 | 2.150 | 6.481 | 22.686 | 28.989 | 1.135 | 51.1 | none | - |
| 50 | 30 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 43.599 | 56.960 | 59.689 | 1.400 | 19.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 50 | 35 | 1.75 | aborted | failed:slow_convergence | - | - | 52.194 | 71.711 | 80.755 | 1.340 | 48.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.05s exceeded cutoff=3.04s |
| 50 | 40 | 2 | aborted | failed:track_limit_exceeded | - | 3 | 37.164 | 81.257 | 177.088 | 1.410 | 40.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.410m exceeded limit=1.400m |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 65.931 | 76.178 | 89.204 | 0.554 | 32.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.05s exceeded cutoff=3.04s |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 78.435 | 88.383 | 101.325 | 0.566 | 16.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.05s exceeded cutoff=3.04s |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 86.016 | 100.562 | 105.647 | 1.400 | 20.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.05s exceeded cutoff=3.04s |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 89.586 | 101.087 | 109.761 | 1.400 | 28.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.90s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 97.392 | 116.107 | 119.333 | 1.400 | 28.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.90s |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 103.672 | 113.223 | 119.064 | 1.400 | 26.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 75 | 3.75 | success | nonfinite_convergence | - | - | 70.146 | 108.288 | 244.712 | 1.400 | 34.2 | none | - |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 8.294 | 15.510 | 16.630 | 1.556 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.556m exceeded limit=1.400m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 17.133 | 33.529 | 34.133 | 1.628 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.628m exceeded limit=1.400m |
| 60 | 15 | 0.90 | aborted | failed:slow_convergence | - | - | 18.210 | 32.175 | 35.970 | 1.228 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.06s exceeded cutoff=3.04s |
| 60 | 20 | 1.20 | success | feasible | 0.262 | 2.220 | 5.668 | 20.800 | 29.793 | 1.264 | 55.4 | none | - |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | 2.460 | 21.262 | 58.271 | 99.246 | 1.410 | 44.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.410m exceeded limit=1.400m |
| 60 | 30 | 1.80 | aborted | failed:track_limit_exceeded | - | 2.880 | 27.029 | 56.518 | 80.683 | 1.534 | 49.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.534m exceeded limit=1.400m |
| 60 | 35 | 2.10 | success | incomplete_hold | - | 2.940 | 30.525 | 63.063 | 80.067 | 1.362 | 47.1 | none | - |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 63.937 | 79.258 | 84.299 | 1.151 | 21.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 45 | 2.70 | success | nonfinite_convergence | - | - | 53.701 | 77.313 | 103.607 | 1.400 | 17.7 | none | - |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 135.535 | 225.581 | 466.159 | 1.400 | 25.2 | slow_convergence | early_abort_slow_convergence: sim_time=4.62s exceeded cutoff=4.60s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 91.766 | 102.931 | 115.200 | 1.400 | 25.2 | slow_convergence | early_abort_slow_convergence: sim_time=3.06s exceeded cutoff=3.04s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 95.864 | 109.292 | 111.474 | 1.400 | 19.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.06s exceeded cutoff=3.04s |
| 60 | 65 | 3.90 | aborted | failed:slow_convergence | - | - | 111.402 | 127.846 | 147.726 | 1.400 | 20.3 | slow_convergence | early_abort_slow_convergence: sim_time=3.18s exceeded cutoff=3.14s |
| 60 | 70 | 4.20 | aborted | failed:slow_convergence | - | - | 112.130 | 127.433 | 132.821 | 1.400 | 20.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 119.630 | 135.389 | 146.635 | 1.400 | 30.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 70 | 5 | 0.35 | aborted | failed:slow_convergence | - | - | 14.836 | 20.798 | 22.328 | 1.400 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.04s |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 24.131 | 41.969 | 46.836 | 1.900 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.900m exceeded limit=1.400m |
| 70 | 15 | 1.05 | success | feasible | 0.575 | 2.800 | 13.144 | 40.385 | 56.943 | 0.628 | 61.6 | none | - |
| 70 | 20 | 1.40 | aborted | failed:track_limit_exceeded | - | 2.170 | 25.534 | 70.886 | 86.612 | 1.417 | 42.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.417m exceeded limit=1.400m |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | 2.940 | 36.825 | 78.562 | 89.711 | 1.405 | 44.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.405m exceeded limit=1.400m |
| 70 | 30 | 2.10 | success | feasible | 0.692 | 2.870 | 42.866 | 83.426 | 104.565 | 1.400 | 48.5 | none | - |
| 70 | 35 | 2.45 | aborted | failed:slow_convergence | - | - | 90.141 | 106.300 | 117.358 | 0.026 | 7.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.04s |
| 70 | 40 | 2.80 | success | feasible | 0.958 | 3.920 | 99.735 | 267.219 | 472.571 | 1.399 | 42.7 | none | - |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 137.227 | 274.680 | 279.770 | 1.400 | 42.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.90s |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 119.975 | 146.216 | 172.256 | 1.400 | 22.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 135.249 | 158.497 | 166.726 | 1.400 | 19.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.90s |
| 70 | 60 | 4.20 | aborted | failed:slow_convergence | - | - | 163.300 | 269.824 | 363.846 | 1.400 | 24.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.90s |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 160.283 | 204.460 | 221.370 | 1.400 | 26.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.90s |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 172.273 | 201.064 | 215.091 | 1.400 | 25.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=2.90s |
| 70 | 75 | 5.25 | aborted | failed:slow_convergence | - | - | 197.249 | 260.915 | 287.223 | 1.317 | 24.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.08s exceeded cutoff=3.04s |
| 80 | 5 | 0.40 | aborted | failed:slow_convergence | - | - | 14.816 | 21.536 | 27.242 | 1.373 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.04s |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 28.698 | 47.983 | 48.595 | 1.438 | 79.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.438m exceeded limit=1.400m |
| 80 | 15 | 1.20 | success | feasible | 0.317 | 2.240 | 12.015 | 33.223 | 69.631 | 1.262 | 49.9 | none | - |
| 80 | 20 | 1.60 | aborted | failed:track_limit_exceeded | - | 2.880 | 37.548 | 87.368 | 115.465 | 1.530 | 37.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.530m exceeded limit=1.400m |
| 80 | 25 | 2 | success | incomplete_hold | - | 3.040 | 29.991 | 56.647 | 86.274 | 0.906 | 36.4 | none | - |
| 80 | 30 | 2.40 | success | feasible | 0.821 | 3.200 | 68.000 | 171.196 | 425.307 | 1.294 | 37.8 | none | - |
| 80 | 35 | 2.80 | success | feasible | 0.854 | 3.600 | 48.084 | 123.994 | 141.163 | 1.076 | 31.3 | none | - |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 133.094 | 252.298 | 255.116 | 1.400 | 38.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.90s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 148.632 | 279.855 | 299.305 | 1.400 | 32.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.14s |
| 80 | 50 | 4 | aborted | failed:slow_convergence | - | - | 191.728 | 330.098 | 354.161 | 1.400 | 25.6 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.14s |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 177.873 | 354.792 | 501.238 | 1.387 | 21.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.90s |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 232.554 | 384.626 | 391.432 | 1.400 | 25.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.04s |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 266.614 | 714.193 | 814.374 | 1.375 | 24.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.90s |
| 80 | 70 | 5.60 | aborted | failed:slow_convergence | - | - | 336.740 | 885.419 | 985.893 | 1.400 | 21.4 | slow_convergence | early_abort_slow_convergence: sim_time=3.12s exceeded cutoff=3.04s |
| 80 | 75 | 6 | aborted | failed:track_limit_exceeded | - | - | 291.784 | 919.496 | 1025.514 | 1.552 | 18.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.552m exceeded limit=1.400m |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 59.834 | 84.492 | 136.711 | 1.656 | 71.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.656m exceeded limit=1.400m |
| 90 | 10 | 0.90 | aborted | failed:slow_convergence | - | - | 29.647 | 49.356 | 49.895 | 0.933 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.06s exceeded cutoff=3.04s |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | 2.430 | 20.521 | 61.576 | 72.844 | 1.437 | 39.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.437m exceeded limit=1.400m |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | 2.880 | 36.604 | 89.934 | 114.454 | 1.456 | 31.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.456m exceeded limit=1.400m |
| 90 | 25 | 2.25 | success | feasible | 0.608 | 2.790 | 48.467 | 104.954 | 145.369 | 1.150 | 29.5 | none | - |
| 90 | 30 | 2.70 | success | feasible | 0.837 | 3.600 | 76.205 | 186.631 | 311.752 | 1.055 | 33.5 | none | - |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 118.571 | 167.567 | 174.143 | 1.400 | 37.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.90s |
| 90 | 40 | 3.60 | aborted | failed:slow_convergence | - | - | 163.092 | 324.197 | 343.399 | 1.400 | 37.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.06s exceeded cutoff=3.04s |
| 90 | 45 | 4.05 | aborted | failed:slow_convergence | - | - | 160.338 | 216.272 | 331.251 | 1.400 | 38.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.06s exceeded cutoff=3.04s |
| 90 | 50 | 4.50 | aborted | failed:slow_convergence | - | - | 261.548 | 356.053 | 361.476 | 1.169 | 24.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.15s exceeded cutoff=3.14s |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 293.256 | 626.485 | 645.990 | 1.400 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 612.241 | 999.458 | 1025.275 | 1.400 | 26.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.90s |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 260.659 | 327.575 | 344.415 | 1.400 | 15.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 90 | 70 | 6.30 | aborted | failed:track_limit_exceeded | - | - | 394.964 | 981.088 | 1066.745 | 1.400 | 19.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 90 | 75 | 6.75 | aborted | failed:track_limit_exceeded | - | - | 395.650 | 889.880 | 931.335 | 1.400 | 25.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 18.408 | 31.037 | 36.475 | 1.553 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.553m exceeded limit=1.400m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 45.150 | 67.624 | 73.884 | 1.400 | 70.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.400m exceeded limit=1.400m |
| 100 | 15 | 1.50 | aborted | failed:slow_convergence | - | - | 53.331 | 83.945 | 89.298 | 1.258 | 35.8 | slow_convergence | early_abort_slow_convergence: sim_time=3.20s exceeded cutoff=3.14s |
| 100 | 20 | 2 | aborted | failed:track_limit_exceeded | - | 2.700 | 31.767 | 67.839 | 93.912 | 1.478 | 38.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.478m exceeded limit=1.400m |
| 100 | 25 | 2.50 | aborted | failed:slow_convergence | - | - | 94.998 | 204.449 | 205.055 | 1.296 | 23.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.90s |
| 100 | 30 | 3 | success | feasible | 0.950 | 4.100 | 97.634 | 264.204 | 623.802 | 1.396 | 26.4 | none | - |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 132.826 | 280.651 | 295.681 | 1.400 | 43.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.90s |
| 100 | 40 | 4 | aborted | failed:slow_convergence | - | - | 212.404 | 338.579 | 349.562 | 1.400 | 22.9 | slow_convergence | early_abort_slow_convergence: sim_time=3.10s exceeded cutoff=3.04s |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 233.797 | 529.157 | 584.477 | 1.145 | 26.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.90s |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 327.410 | 635.017 | 679.609 | 1.400 | 25.5 | slow_convergence | early_abort_slow_convergence: sim_time=3.10s exceeded cutoff=3.04s |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 225.441 | 312.980 | 326.665 | 1.400 | 16.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 100 | 60 | 6 | aborted | failed:track_limit_exceeded | - | - | 303.568 | 636.742 | 729.007 | 1.400 | 17.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 249.096 | 321.389 | 336.762 | 1.400 | 18.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.400m exceeded limit=1.400m |
| 100 | 70 | 7 | aborted | failed:track_limit_exceeded | - | - | 168.676 | 331.821 | 437.464 | 2.019 | 23.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.019m exceeded limit=1.400m |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 390.696 | 844.266 | 897.957 | 1.400 | 66.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.90s |
