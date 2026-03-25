# Control-Interval Sweep Summary for 1 Pendulum (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 48 / 47 / 47
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 50 ms / H=5
- Feasibility context: feasible
- Control interval: 50 ms, Horizon: 5 (0.25 s)
- Score: 0.060
- Convergence time: 0.950 s
- Avg / P95 / Max solve: 0.467 / 0.839 / 5.995 ms
- Cart max displacement: 0.604 m
- Max force: 80 N

## Why This Won

- Ranked from 47 scoreable candidates after `strict` filtering.
- It offers the best conservative tradeoff between convergence speed and P95 solve time.

## Landscape Insights

- Best latency headroom row: 60 ms / H=5 with max solve time 3.919 ms.
- Smallest cart displacement among converged rows: 20 ms / H=40 with cart max 0.286 m.
- Feasible coverage is 0.313 of the explored grid; relaxed-feasible coverage is 0.313.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 ms / H=5 | feasible | 0.060 | 0.950 | 0.467 | 0.839 | 5.995 | 0.604 | 80 |
| 2 | 60 ms / H=5 | feasible | 0.076 | 0.960 | 0.499 | 0.830 | 3.919 | 0.567 | 80 |
| 3 | 30 ms / H=10 | feasible | 0.168 | 1.020 | 0.519 | 0.876 | 6.722 | 0.586 | 80 |
| 4 | 10 ms / H=20 | feasible | 0.176 | 0.840 | 0.749 | 1.291 | 35.467 | 0.624 | 80 |
| 5 | 20 ms / H=15 | feasible | 0.191 | 1 | 0.560 | 0.981 | 21.039 | 0.605 | 80 |
| 6 | 10 ms / H=30 | feasible | 0.242 | 0.950 | 0.912 | 1.335 | 28.206 | 0.612 | 80 |
| 7 | 10 ms / H=35 | feasible | 0.245 | 0.940 | 1.139 | 1.739 | 58.074 | 0.606 | 80 |
| 8 | 10 ms / H=25 | feasible | 0.264 | 0.940 | 1.073 | 1.841 | 46.581 | 0.613 | 80 |

## Failure / Exclusion Breakdown

- `failed_run`: 102
- `nonfinite_convergence`: 1
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 47

## Best By Specialty

- Fastest convergence: 10 ms / H=20 (0.840 s)
- Lowest P95 solve time: 60 ms / H=5 (0.830 ms)
- Smallest cart displacement: 20 ms / H=40 (0.286 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=20 | feasible | 0.176 | 0.840 | 1.291 | 0.624 |
| 20 | 20 ms / H=15 | feasible | 0.191 | 1 | 0.981 | 0.605 |
| 30 | 30 ms / H=10 | feasible | 0.168 | 1.020 | 0.876 | 0.586 |
| 40 | 40 ms / H=10 | feasible | 0.274 | 1.120 | 1.990 | 0.504 |
| 50 | 50 ms / H=5 | feasible | 0.060 | 0.950 | 0.839 | 0.604 |
| 60 | 60 ms / H=5 | feasible | 0.076 | 0.960 | 0.830 | 0.567 |
| 70 | 70 ms / H=5 | feasible | 0.272 | 1.330 | 1.219 | 0.725 |
| 80 | 80 ms / H=10 | feasible | 0.489 | 1.600 | 1.911 | 0.344 |
| 90 | 90 ms / H=10 | feasible | 0.665 | 2.070 | 1.772 | 0.422 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 50 ms / H=5 | feasible | 0.060 | 0.950 | 0.839 | 0.604 |
| 10 | 30 ms / H=10 | feasible | 0.168 | 1.020 | 0.876 | 0.586 |
| 15 | 20 ms / H=15 | feasible | 0.191 | 1 | 0.981 | 0.605 |
| 20 | 10 ms / H=20 | feasible | 0.176 | 0.840 | 1.291 | 0.624 |
| 25 | 10 ms / H=25 | feasible | 0.264 | 0.940 | 1.841 | 0.613 |
| 30 | 10 ms / H=30 | feasible | 0.242 | 0.950 | 1.335 | 0.612 |
| 35 | 10 ms / H=35 | feasible | 0.245 | 0.940 | 1.739 | 0.606 |
| 40 | 10 ms / H=40 | feasible | 0.320 | 0.970 | 1.748 | 0.615 |
| 45 | 10 ms / H=45 | feasible | 0.384 | 1.020 | 2.230 | 0.624 |
| 50 | 10 ms / H=50 | feasible | 0.441 | 1.080 | 3.202 | 0.626 |
| 55 | 10 ms / H=55 | feasible | 0.478 | 1.160 | 3.799 | 0.702 |
| 60 | 10 ms / H=60 | feasible | 0.561 | 1.350 | 4.097 | 0.311 |
| 65 | 10 ms / H=65 | feasible | 0.589 | 1.360 | 5.840 | 0.308 |
| 70 | 10 ms / H=70 | feasible | 0.567 | 1.420 | 2.057 | 0.317 |
| 75 | 10 ms / H=75 | feasible | 0.697 | 1.470 | 5.120 | 0.297 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 0.599 | 1.268 | 18.967 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 0.462 | 1.041 | 6.192 | 1.230 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 0.626 | 0.899 | 7.918 | 0.640 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 10 | 20 | 0.20 | success | feasible | 0.176 | 0.840 | 0.749 | 1.291 | 35.467 | 0.624 | 80 | none | - |
| 10 | 25 | 0.25 | success | feasible | 0.264 | 0.940 | 1.073 | 1.841 | 46.581 | 0.613 | 80 | none | - |
| 10 | 30 | 0.30 | success | feasible | 0.242 | 0.950 | 0.912 | 1.335 | 28.206 | 0.612 | 80 | none | - |
| 10 | 35 | 0.35 | success | feasible | 0.245 | 0.940 | 1.139 | 1.739 | 58.074 | 0.606 | 80 | none | - |
| 10 | 40 | 0.40 | success | feasible | 0.320 | 0.970 | 1.153 | 1.748 | 61.708 | 0.615 | 80 | none | - |
| 10 | 45 | 0.45 | success | feasible | 0.384 | 1.020 | 1.536 | 2.230 | 63.535 | 0.624 | 80 | none | - |
| 10 | 50 | 0.50 | success | feasible | 0.441 | 1.080 | 1.265 | 3.202 | 17.721 | 0.626 | 80 | none | - |
| 10 | 55 | 0.55 | success | feasible | 0.478 | 1.160 | 1.468 | 3.799 | 54.389 | 0.702 | 80 | none | - |
| 10 | 60 | 0.60 | success | feasible | 0.561 | 1.350 | 1.606 | 4.097 | 62.802 | 0.311 | 80 | none | - |
| 10 | 65 | 0.65 | success | feasible | 0.589 | 1.360 | 1.910 | 5.840 | 20.403 | 0.308 | 80 | none | - |
| 10 | 70 | 0.70 | success | feasible | 0.567 | 1.420 | 1.024 | 2.057 | 22.328 | 0.317 | 80 | none | - |
| 10 | 75 | 0.75 | success | feasible | 0.697 | 1.470 | 1.904 | 5.120 | 15.546 | 0.297 | 80 | none | - |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 0.370 | 0.672 | 3.813 | 1.116 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 20 | 10 | 0.20 | success | feasible | 0.809 | 1.720 | 1.435 | 4.478 | 70.484 | 0.624 | 80 | none | - |
| 20 | 15 | 0.30 | success | feasible | 0.191 | 1 | 0.560 | 0.981 | 21.039 | 0.605 | 80 | none | - |
| 20 | 20 | 0.40 | success | feasible | 0.296 | 1.060 | 0.742 | 1.642 | 9.965 | 0.594 | 80 | none | - |
| 20 | 25 | 0.50 | success | feasible | 0.392 | 1.300 | 0.801 | 2.054 | 10.263 | 0.656 | 80 | none | - |
| 20 | 30 | 0.60 | success | feasible | 0.533 | 1.440 | 1.111 | 2.597 | 26.710 | 0.604 | 80 | none | - |
| 20 | 35 | 0.70 | success | feasible | 0.520 | 1.400 | 1.108 | 3.383 | 14.180 | 0.319 | 80 | none | - |
| 20 | 40 | 0.80 | success | feasible | 0.676 | 1.560 | 1.363 | 3.681 | 27.801 | 0.286 | 80 | none | - |
| 20 | 45 | 0.90 | success | feasible | 0.741 | 1.700 | 1.282 | 3.250 | 58.483 | 0.325 | 80 | none | - |
| 20 | 50 | 1 | success | feasible | 0.876 | 1.840 | 1.549 | 4.647 | 32.473 | 0.319 | 80 | none | - |
| 20 | 55 | 1.10 | aborted | failed:slow_convergence | - | - | 1.437 | 3.622 | 6.551 | 0.411 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 20 | 60 | 1.20 | aborted | failed:slow_convergence | - | - | 2.419 | 7.527 | 35.182 | 0.484 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=2.02s |
| 20 | 65 | 1.30 | aborted | failed:slow_convergence | - | - | 2.533 | 6.525 | 20.765 | 0.508 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=2.02s |
| 20 | 70 | 1.40 | aborted | failed:slow_convergence | - | - | 2.228 | 5.294 | 12.550 | 0.468 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 20 | 75 | 1.50 | aborted | failed:slow_convergence | - | - | 2.065 | 5.103 | 11.997 | 0.438 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 30 | 5 | 0.15 | aborted | failed:slow_convergence | - | - | 0.294 | 0.464 | 2.584 | 0.620 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 30 | 10 | 0.30 | success | feasible | 0.168 | 1.020 | 0.519 | 0.876 | 6.722 | 0.586 | 80 | none | - |
| 30 | 15 | 0.45 | success | feasible | 0.330 | 1.230 | 0.732 | 1.811 | 8.258 | 0.656 | 80 | none | - |
| 30 | 20 | 0.60 | success | feasible | 0.415 | 1.440 | 0.692 | 1.232 | 17.130 | 0.522 | 80 | none | - |
| 30 | 25 | 0.75 | success | feasible | 0.534 | 1.470 | 0.880 | 1.912 | 13.778 | 0.394 | 80 | none | - |
| 30 | 30 | 0.90 | success | feasible | 0.639 | 1.650 | 0.925 | 2.083 | 18.587 | 0.318 | 80 | none | - |
| 30 | 35 | 1.05 | aborted | failed:slow_convergence | - | - | 0.950 | 1.403 | 7.165 | 0.368 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 30 | 40 | 1.20 | aborted | failed:slow_convergence | - | - | 1.053 | 1.780 | 5.626 | 0.502 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 30 | 45 | 1.35 | aborted | failed:slow_convergence | - | - | 1.587 | 3.958 | 20.709 | 0.510 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 30 | 50 | 1.50 | aborted | failed:slow_convergence | - | - | 1.284 | 3.445 | 4.448 | 0.436 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 30 | 55 | 1.65 | aborted | failed:slow_convergence | - | - | 1.930 | 5.949 | 12.352 | 0.426 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 30 | 60 | 1.80 | aborted | failed:slow_convergence | - | - | 1.789 | 3.013 | 13.253 | 0.439 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=2.02s |
| 30 | 65 | 1.95 | aborted | failed:slow_convergence | - | - | 1.775 | 3.661 | 10.680 | 0.435 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 1.758 | 3.080 | 7.598 | 0.435 | 45.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 1.955 | 4.243 | 7.622 | 0.435 | 45.9 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 40 | 5 | 0.20 | success | nonfinite_convergence | - | - | 1.533 | 5.196 | 29.508 | 0.638 | 80 | none | - |
| 40 | 10 | 0.40 | success | feasible | 0.274 | 1.120 | 0.647 | 1.990 | 9.460 | 0.504 | 80 | none | - |
| 40 | 15 | 0.60 | success | feasible | 0.409 | 1.440 | 0.735 | 1.435 | 14.420 | 0.484 | 80 | none | - |
| 40 | 20 | 0.80 | success | feasible | 0.478 | 1.520 | 0.715 | 1.304 | 5.889 | 0.422 | 80 | none | - |
| 40 | 25 | 1 | success | feasible | 0.695 | 1.800 | 1.103 | 2.449 | 9.549 | 0.330 | 72.9 | none | - |
| 40 | 30 | 1.20 | aborted | failed:slow_convergence | - | - | 0.865 | 1.203 | 2.031 | 0.499 | 73.6 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 40 | 35 | 1.40 | aborted | failed:slow_convergence | - | - | 2.918 | 6.419 | 63.577 | 0.489 | 73.2 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 40 | 40 | 1.60 | aborted | failed:slow_convergence | - | - | 2.254 | 9.420 | 17.438 | 0.425 | 73.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=2.02s |
| 40 | 45 | 1.80 | aborted | failed:slow_convergence | - | - | 1.886 | 6.029 | 15.127 | 0.434 | 73.4 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 2.453 | 8.615 | 14.933 | 0.426 | 73.4 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 2.107 | 6.697 | 8.614 | 0.427 | 44.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 40 | 60 | 2.40 | success | feasible | 0.857 | 3.360 | 2.677 | 6.263 | 113.166 | 0.430 | 73.4 | none | - |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 3.127 | 8.075 | 11.381 | 0.420 | 43.7 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 3.078 | 8.900 | 10.782 | 0.220 | 27.9 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 2.997 | 6.365 | 15.856 | 0.239 | 28.2 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 50 | 5 | 0.25 | success | feasible | 0.060 | 0.950 | 0.467 | 0.839 | 5.995 | 0.604 | 80 | none | - |
| 50 | 10 | 0.50 | success | feasible | 0.308 | 1.300 | 0.651 | 2.110 | 6.538 | 0.652 | 76.2 | none | - |
| 50 | 15 | 0.75 | success | feasible | 0.485 | 1.450 | 1.155 | 2.743 | 52.805 | 0.363 | 80 | none | - |
| 50 | 20 | 1 | success | feasible | 0.668 | 1.800 | 1.136 | 2.611 | 51.075 | 0.351 | 65.7 | none | - |
| 50 | 25 | 1.25 | aborted | failed:slow_convergence | - | - | 1.063 | 1.165 | 11.167 | 0.571 | 66.2 | slow_convergence | early_abort_slow_convergence: sim_time=1.85s exceeded cutoff=1.84s |
| 50 | 30 | 1.50 | aborted | failed:slow_convergence | - | - | 1.453 | 1.979 | 18.487 | 0.445 | 65.6 | slow_convergence | early_abort_slow_convergence: sim_time=1.85s exceeded cutoff=1.84s |
| 50 | 35 | 1.75 | aborted | failed:slow_convergence | - | - | 1.369 | 3.635 | 5.004 | 0.428 | 65.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.05s exceeded cutoff=2.02s |
| 50 | 40 | 2 | aborted | failed:slow_convergence | - | - | 2.569 | 10.026 | 16.473 | 0.425 | 65.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.05s exceeded cutoff=2.02s |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 1.523 | 2.831 | 3.059 | 0.425 | 41.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.85s exceeded cutoff=1.84s |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 3.328 | 11.173 | 32.632 | 0.423 | 41.6 | slow_convergence | early_abort_slow_convergence: sim_time=1.85s exceeded cutoff=1.84s |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 1.553 | 2.235 | 5.773 | 0.283 | 26.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.85s exceeded cutoff=1.84s |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 1.802 | 2.900 | 5.329 | 0.238 | 24.5 | slow_convergence | early_abort_slow_convergence: sim_time=1.85s exceeded cutoff=1.84s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 2.287 | 5.048 | 9.992 | 0.220 | 21.8 | slow_convergence | early_abort_slow_convergence: sim_time=1.85s exceeded cutoff=1.84s |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 2.501 | 4.854 | 11.302 | 0.246 | 22.6 | slow_convergence | early_abort_slow_convergence: sim_time=1.85s exceeded cutoff=1.84s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 3.056 | 7.485 | 9.373 | 0.238 | 21.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.85s exceeded cutoff=1.84s |
| 60 | 5 | 0.30 | success | feasible | 0.076 | 0.960 | 0.499 | 0.830 | 3.919 | 0.567 | 80 | none | - |
| 60 | 10 | 0.60 | success | feasible | 0.507 | 1.620 | 0.529 | 1.150 | 5.386 | 0.448 | 74.2 | none | - |
| 60 | 15 | 0.90 | success | feasible | 0.596 | 1.680 | 0.791 | 2.659 | 10.164 | 0.329 | 57.3 | none | - |
| 60 | 20 | 1.20 | aborted | failed:slow_convergence | - | - | 0.857 | 1.042 | 6.654 | 0.541 | 59.3 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 60 | 25 | 1.50 | aborted | failed:slow_convergence | - | - | 1.091 | 2.514 | 3.996 | 0.444 | 59.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=2.02s |
| 60 | 30 | 1.80 | aborted | failed:slow_convergence | - | - | 1.138 | 2.501 | 5.599 | 0.422 | 58.8 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 1.768 | 4.746 | 7.181 | 0.426 | 58.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=2.02s |
| 60 | 40 | 2.40 | success | feasible | 0.833 | 3.420 | 2.261 | 6.320 | 38.737 | 0.425 | 58.9 | none | - |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 1.336 | 1.968 | 3.778 | 0.316 | 19.4 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 1.961 | 5.586 | 7.632 | 0.237 | 23.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 2.530 | 6.563 | 9.108 | 0.214 | 20.7 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 2.062 | 3.858 | 7.005 | 0.246 | 21.4 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 60 | 65 | 3.90 | aborted | failed:slow_convergence | - | - | 1.948 | 4.115 | 5.053 | 0.198 | 20.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 60 | 70 | 4.20 | success | feasible | 0.850 | 5.220 | 2.685 | 5.962 | 81.302 | 0.413 | 59.1 | none | - |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 3.477 | 7.415 | 9.600 | 0.235 | 20.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=2.02s |
| 70 | 5 | 0.35 | success | feasible | 0.272 | 1.330 | 0.483 | 1.219 | 7.440 | 0.725 | 80 | none | - |
| 70 | 10 | 0.70 | success | feasible | 0.583 | 1.610 | 1.058 | 4.058 | 27.802 | 0.447 | 49.0 | none | - |
| 70 | 15 | 1.05 | success | feasible | 0.639 | 1.820 | 0.865 | 2.069 | 6.673 | 0.429 | 53.2 | none | - |
| 70 | 20 | 1.40 | aborted | failed:slow_convergence | - | - | 1.383 | 2.909 | 13.670 | 0.548 | 53.8 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 70 | 25 | 1.75 | aborted | failed:slow_convergence | - | - | 1.461 | 3.555 | 4.479 | 0.411 | 53.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.03s exceeded cutoff=2.02s |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 2.041 | 6.446 | 15.853 | 0.419 | 35.4 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 70 | 35 | 2.45 | aborted | failed:slow_convergence | - | - | 1.368 | 1.951 | 4.059 | 0.422 | 35.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 2.227 | 4.387 | 13.326 | 0.250 | 23.7 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 1.796 | 4.365 | 5.582 | 0.228 | 23.6 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 2.603 | 6.298 | 11.715 | 0.220 | 20.5 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 2.446 | 5.273 | 11.984 | 0.222 | 18.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 70 | 60 | 4.20 | aborted | failed:slow_convergence | - | - | 2.472 | 4.317 | 6.052 | 0.229 | 20.3 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 2.462 | 3.445 | 5.029 | 0.241 | 18.3 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 4.116 | 10.349 | 11.038 | 0.224 | 20.5 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 70 | 75 | 5.25 | aborted | failed:slow_convergence | - | - | 2.693 | 3.953 | 6.112 | 0.211 | 19.8 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 80 | 5 | 0.40 | aborted | failed:slow_convergence | - | - | 0.452 | 0.727 | 1.264 | 1.183 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 80 | 10 | 0.80 | success | feasible | 0.489 | 1.600 | 0.963 | 1.911 | 26.365 | 0.344 | 46.9 | none | - |
| 80 | 15 | 1.20 | success | feasible | 0.820 | 2 | 2.063 | 10.763 | 38.027 | 0.558 | 49.9 | none | - |
| 80 | 20 | 1.60 | aborted | failed:slow_convergence | - | - | 1.425 | 5.804 | 7.060 | 0.379 | 49.6 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 80 | 25 | 2 | aborted | failed:slow_convergence | - | - | 1.938 | 3.900 | 16.568 | 0.408 | 49.6 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 80 | 30 | 2.40 | aborted | failed:slow_convergence | - | - | 1.405 | 2.354 | 2.368 | 0.413 | 34.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.08s exceeded cutoff=2.02s |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 1.399 | 1.663 | 4.815 | 0.225 | 20.7 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 1.510 | 2.461 | 4.352 | 0.222 | 18.8 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 2.371 | 6.052 | 7.826 | 0.212 | 19.6 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 80 | 50 | 4 | success | feasible | 0.854 | 4.960 | 2.990 | 9.324 | 45.536 | 0.401 | 49.6 | none | - |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 2.726 | 5.254 | 6.720 | 0.244 | 18.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.08s exceeded cutoff=2.02s |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 3.006 | 7.151 | 9.000 | 0.198 | 19.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.08s exceeded cutoff=2.02s |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 2.231 | 3.474 | 3.592 | 0.191 | 16.5 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 80 | 70 | 5.60 | aborted | failed:slow_convergence | - | - | 4.224 | 7.774 | 28.377 | 0.236 | 16.3 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 80 | 75 | 6 | aborted | failed:slow_convergence | - | - | 5.380 | 7.620 | 54.820 | 0.169 | 18.7 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 0.826 | 2.087 | 3.583 | 1.501 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.501m exceeded limit=1.500m |
| 90 | 10 | 0.90 | success | feasible | 0.665 | 2.070 | 0.814 | 1.772 | 7.849 | 0.422 | 69.2 | none | - |
| 90 | 15 | 1.35 | aborted | failed:slow_convergence | - | - | 1.270 | 1.827 | 9.111 | 0.566 | 46.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 90 | 20 | 1.80 | aborted | failed:slow_convergence | - | - | 1.280 | 3.092 | 6.218 | 0.379 | 46.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 90 | 25 | 2.25 | aborted | failed:slow_convergence | - | - | 2.561 | 6.540 | 13.895 | 0.388 | 32.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=2.02s |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 2.807 | 7.698 | 13.734 | 0.274 | 21.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 2.347 | 3.327 | 17.870 | 0.230 | 13.2 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 90 | 40 | 3.60 | aborted | failed:slow_convergence | - | - | 2.211 | 2.901 | 10.076 | 0.217 | 17.3 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 90 | 45 | 4.05 | aborted | failed:slow_convergence | - | - | 3.904 | 9.538 | 13.240 | 0.197 | 18.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 90 | 50 | 4.50 | aborted | failed:slow_convergence | - | - | 1.876 | 2.234 | 2.313 | 0.241 | 17.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 2.374 | 3.111 | 5.240 | 0.206 | 16.9 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 3.811 | 11.062 | 13.015 | 0.193 | 17.5 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 90 | 65 | 5.85 | aborted | failed:slow_convergence | - | - | 3.675 | 9.438 | 9.838 | 0.170 | 13.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 90 | 70 | 6.30 | aborted | failed:slow_convergence | - | - | 4.577 | 11.358 | 14.536 | 0.201 | 17.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 3.595 | 5.841 | 10.861 | 0.224 | 13.7 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 100 | 5 | 0.50 | aborted | failed:slow_convergence | - | - | 0.798 | 1.619 | 4.645 | 1.463 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.90s exceeded cutoff=1.84s |
| 100 | 10 | 1 | aborted | failed:slow_convergence | - | - | 1.116 | 2.325 | 3.035 | 0.853 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=1.90s exceeded cutoff=1.84s |
| 100 | 15 | 1.50 | aborted | failed:slow_convergence | - | - | 2.341 | 6.237 | 9.367 | 0.506 | 47.9 | slow_convergence | early_abort_slow_convergence: sim_time=1.90s exceeded cutoff=1.84s |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 1.372 | 3.618 | 3.720 | 0.388 | 46.7 | slow_convergence | early_abort_slow_convergence: sim_time=1.90s exceeded cutoff=1.84s |
| 100 | 25 | 2.50 | aborted | failed:slow_convergence | - | - | 1.726 | 3.928 | 7.359 | 0.414 | 31.8 | slow_convergence | early_abort_slow_convergence: sim_time=1.90s exceeded cutoff=1.84s |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 1.910 | 3.863 | 5.234 | 0.210 | 22.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.90s exceeded cutoff=1.84s |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 2.150 | 4.435 | 8.149 | 0.209 | 16.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.02s |
| 100 | 40 | 4 | aborted | failed:slow_convergence | - | - | 1.895 | 3.209 | 4.031 | 0.228 | 17.6 | slow_convergence | early_abort_slow_convergence: sim_time=1.90s exceeded cutoff=1.84s |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 2.447 | 4.653 | 6.424 | 0.224 | 15.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.90s exceeded cutoff=1.84s |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 2.301 | 4.004 | 4.486 | 0.196 | 12.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.90s exceeded cutoff=1.84s |
| 100 | 55 | 5.50 | aborted | failed:slow_convergence | - | - | 3.387 | 6.450 | 10.206 | 0.204 | 15.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.02s |
| 100 | 60 | 6 | aborted | failed:slow_convergence | - | - | 2.895 | 5.895 | 6.133 | 0.163 | 15.5 | slow_convergence | early_abort_slow_convergence: sim_time=1.90s exceeded cutoff=1.84s |
| 100 | 65 | 6.50 | aborted | failed:slow_convergence | - | - | 3.180 | 5.861 | 6.155 | 0.216 | 15.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.90s exceeded cutoff=1.84s |
| 100 | 70 | 7 | aborted | failed:slow_convergence | - | - | 4.694 | 8.318 | 15.798 | 0.156 | 13.9 | slow_convergence | early_abort_slow_convergence: sim_time=1.90s exceeded cutoff=1.84s |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 4.028 | 6.107 | 9.286 | 0.216 | 14.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.90s exceeded cutoff=1.84s |
