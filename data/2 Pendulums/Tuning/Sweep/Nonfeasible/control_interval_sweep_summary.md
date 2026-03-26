# Control-Interval Sweep Summary for 2 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 35 / 35 / 35
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 70 ms / H=10
- Feasibility context: feasible
- Control interval: 70 ms, Horizon: 10 (0.70 s)
- Score: 0
- Convergence time: 1.820 s
- Avg / P95 / Max solve: 0.908 / 1.623 / 2.192 ms
- Cart max displacement: 0.532 m
- Max force: 50.3 N

## Why This Won

- Ranked from 35 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 70 ms / H=10 with max solve time 2.192 ms.
- Smallest cart displacement among converged rows: 90 ms / H=15 with cart max 0.432 m.
- Feasible coverage is 0.233 of the explored grid; relaxed-feasible coverage is 0.233.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms / H=10 | feasible | 0 | 1.820 | 0.908 | 1.623 | 2.192 | 0.532 | 50.3 |
| 2 | 70 ms / H=20 | feasible | 0.038 | 2.100 | 1.396 | 2.399 | 3.289 | 0.645 | 22.5 |
| 3 | 40 ms / H=35 | feasible | 0.103 | 2.120 | 1.791 | 2.877 | 3.911 | 0.760 | 28.7 |
| 4 | 60 ms / H=25 | feasible | 0.109 | 2.400 | 1.379 | 2.284 | 3.023 | 0.872 | 28.6 |
| 5 | 50 ms / H=30 | feasible | 0.138 | 2.450 | 1.546 | 2.491 | 4.109 | 0.885 | 28.1 |
| 6 | 50 ms / H=35 | feasible | 0.168 | 2.500 | 1.741 | 2.844 | 11.157 | 0.883 | 32.4 |
| 7 | 60 ms / H=15 | feasible | 0.194 | 2.640 | 1.028 | 1.920 | 2.572 | 0.966 | 39.0 |
| 8 | 20 ms / H=60 | feasible | 0.194 | 2.220 | 2.006 | 3.443 | 4.954 | 0.810 | 36.4 |

## Failure / Exclusion Breakdown

- `failed_run`: 115
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 35

## Best By Specialty

- Fastest convergence: 70 ms / H=10 (1.820 s)
- Lowest P95 solve time: 70 ms / H=10 (1.623 ms)
- Smallest cart displacement: 90 ms / H=15 (0.432 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=30 | failed:track_limit_exceeded | - | 2.530 | 9.064 | 1.500 |
| 20 | 20 ms / H=60 | feasible | 0.194 | 2.220 | 3.443 | 0.810 |
| 30 | 30 ms / H=30 | feasible | 0.197 | 2.550 | 1.830 | 0.973 |
| 40 | 40 ms / H=35 | feasible | 0.103 | 2.120 | 2.877 | 0.760 |
| 50 | 50 ms / H=30 | feasible | 0.138 | 2.450 | 2.491 | 0.885 |
| 60 | 60 ms / H=25 | feasible | 0.109 | 2.400 | 2.284 | 0.872 |
| 70 | 70 ms / H=10 | feasible | 0 | 1.820 | 1.623 | 0.532 |
| 80 | 80 ms / H=10 | feasible | 0.296 | 2.640 | 7.980 | 0.734 |
| 90 | 90 ms / H=15 | feasible | 0.435 | 2.700 | 11.698 | 0.432 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 70 ms / H=10 | feasible | 0 | 1.820 | 1.623 | 0.532 |
| 15 | 60 ms / H=15 | feasible | 0.194 | 2.640 | 1.920 | 0.966 |
| 20 | 70 ms / H=20 | feasible | 0.038 | 2.100 | 2.399 | 0.645 |
| 25 | 60 ms / H=25 | feasible | 0.109 | 2.400 | 2.284 | 0.872 |
| 30 | 50 ms / H=30 | feasible | 0.138 | 2.450 | 2.491 | 0.885 |
| 35 | 40 ms / H=35 | feasible | 0.103 | 2.120 | 2.877 | 0.760 |
| 40 | 30 ms / H=40 | feasible | 0.235 | 2.610 | 2.375 | 0.651 |
| 45 | 30 ms / H=45 | feasible | 0.506 | 2.670 | 10.541 | 1.052 |
| 50 | 30 ms / H=50 | feasible | 0.716 | 2.790 | 12.762 | 1.082 |
| 55 | 50 ms / H=55 | feasible | 0.862 | 4.800 | 14.666 | 1.476 |
| 60 | 20 ms / H=60 | feasible | 0.194 | 2.220 | 3.443 | 0.810 |
| 65 | 20 ms / H=65 | feasible | 0.804 | 2.800 | 14.569 | 1.151 |
| 70 | 60 ms / H=70 | feasible | 0.868 | 4.500 | 19.857 | 1.473 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 0.720 | 1.821 | 11.828 | 1.500 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 1.603 | 5.832 | 32.376 | 1.414 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 1.341 | 4.886 | 18.144 | 1.483 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 2.412 | 8.701 | 34.545 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 2.260 | 8.566 | 22.505 | 1.513 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.513m exceeded limit=1.500m |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | 2.530 | 2.814 | 9.064 | 49.187 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 35 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 2.297 | 8.550 | 12.278 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 4.835 | 19.406 | 51.481 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 45 | 0.45 | aborted | failed:slow_convergence | - | - | 2.779 | 9.856 | 27.175 | 0.843 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 50 | 0.50 | aborted | failed:slow_convergence | - | - | 3.305 | 11.306 | 31.995 | 0.975 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 6.508 | 17.277 | 23.849 | 1.616 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.616m exceeded limit=1.500m |
| 10 | 60 | 0.60 | aborted | failed:slow_convergence | - | - | 5.485 | 15.877 | 49.523 | 1.197 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 65 | 0.65 | aborted | failed:slow_convergence | - | - | 5.228 | 15.864 | 33.975 | 1.226 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 70 | 0.70 | aborted | failed:slow_convergence | - | - | 5.377 | 14.948 | 40.212 | 1.159 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 10 | 75 | 0.75 | aborted | failed:slow_convergence | - | - | 4.683 | 14.251 | 26.630 | 1.118 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.83s exceeded cutoff=2.82s |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 1.344 | 5.439 | 21.158 | 1.477 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 20 | 10 | 0.20 | aborted | failed:slow_convergence | - | - | 1.674 | 6.455 | 14.731 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.578 | 7.007 | 17.494 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 20 | 20 | 0.40 | aborted | failed:slow_convergence | - | - | 2.187 | 7.662 | 33.780 | 0.910 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 20 | 25 | 0.50 | aborted | failed:slow_convergence | - | - | 1.533 | 4.056 | 14.166 | 0.877 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 20 | 30 | 0.60 | aborted | failed:slow_convergence | - | - | 2.414 | 9.830 | 28.281 | 1.141 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 20 | 35 | 0.70 | aborted | failed:slow_convergence | - | - | 3.560 | 14.576 | 36.096 | 1.168 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 20 | 40 | 0.80 | aborted | failed:slow_convergence | - | - | 3.938 | 15.116 | 27.341 | 1.056 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 20 | 45 | 0.90 | aborted | failed:slow_convergence | - | - | 3.672 | 10.747 | 20.596 | 1.455 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 20 | 50 | 1 | success | feasible | 0.796 | 2.800 | 3.159 | 11.106 | 31.940 | 1.075 | 44.2 | none | - |
| 20 | 55 | 1.10 | aborted | failed:slow_convergence | - | - | 4.719 | 15.800 | 26.832 | 0.964 | 37.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 20 | 60 | 1.20 | success | feasible | 0.194 | 2.220 | 2.006 | 3.443 | 4.954 | 0.810 | 36.4 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.804 | 2.800 | 5.000 | 14.569 | 68.710 | 1.151 | 50.3 | none | - |
| 20 | 70 | 1.40 | aborted | failed:slow_convergence | - | - | 6.145 | 19.110 | 43.960 | 1.244 | 60.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 20 | 75 | 1.50 | aborted | failed:slow_convergence | - | - | 5.151 | 15.751 | 27.801 | 1.304 | 52.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 30 | 5 | 0.15 | aborted | failed:slow_convergence | - | - | 1.024 | 5.581 | 10.759 | 1.500 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.434 | 6.193 | 10.449 | 1.504 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.504m exceeded limit=1.500m |
| 30 | 15 | 0.45 | aborted | failed:slow_convergence | - | - | 0.889 | 0.900 | 13.191 | 1.037 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 30 | 20 | 0.60 | aborted | failed:slow_convergence | - | - | 1.668 | 4.263 | 13.646 | 0.732 | 43.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 30 | 25 | 0.75 | success | feasible | 0.628 | 2.790 | 2.227 | 7.380 | 24.071 | 0.961 | 61.0 | none | - |
| 30 | 30 | 0.90 | success | feasible | 0.197 | 2.550 | 1.124 | 1.830 | 9.912 | 0.973 | 54.3 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.659 | 2.760 | 2.377 | 10.983 | 19.011 | 1.063 | 46.5 | none | - |
| 30 | 40 | 1.20 | success | feasible | 0.235 | 2.610 | 1.367 | 2.375 | 4.332 | 0.651 | 33.9 | none | - |
| 30 | 45 | 1.35 | success | feasible | 0.506 | 2.670 | 3.514 | 10.541 | 36.635 | 1.052 | 40.7 | none | - |
| 30 | 50 | 1.50 | success | feasible | 0.716 | 2.790 | 4.125 | 12.762 | 34.208 | 1.082 | 41.0 | none | - |
| 30 | 55 | 1.65 | aborted | failed:slow_convergence | - | - | 4.303 | 11.260 | 30.193 | 1.075 | 37.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 30 | 60 | 1.80 | success | feasible | 0.849 | 2.850 | 4.018 | 13.407 | 35.198 | 1.017 | 38.7 | none | - |
| 30 | 65 | 1.95 | aborted | failed:slow_convergence | - | - | 3.477 | 11.328 | 18.641 | 1.043 | 30.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 3.966 | 12.299 | 26.519 | 1.254 | 42.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 5.269 | 15.234 | 30.504 | 1.386 | 38.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 1.447 | 3.743 | 18.245 | 1.351 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 2.718 | 11.486 | 14.314 | 1.599 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.599m exceeded limit=1.500m |
| 40 | 15 | 0.60 | aborted | failed:slow_convergence | - | - | 2.817 | 11.884 | 21.917 | 0.624 | 60.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 40 | 20 | 0.80 | success | feasible | 0.366 | 2.640 | 2.614 | 8.048 | 34.992 | 0.943 | 48.8 | none | - |
| 40 | 25 | 1 | success | feasible | 0.699 | 2.800 | 2.534 | 11.160 | 22.001 | 1.125 | 42.4 | none | - |
| 40 | 30 | 1.20 | success | feasible | 0.466 | 2.680 | 2.540 | 8.095 | 59.035 | 0.776 | 35.1 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.103 | 2.120 | 1.791 | 2.877 | 3.911 | 0.760 | 28.7 | none | - |
| 40 | 40 | 1.60 | aborted | failed:slow_convergence | - | - | 4.956 | 13.975 | 22.521 | 1.122 | 33.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 40 | 45 | 1.80 | success | feasible | 0.519 | 2.680 | 4.096 | 12.735 | 25.617 | 0.934 | 35.8 | none | - |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 4.700 | 15.164 | 19.470 | 1.293 | 44.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 5.626 | 14.187 | 39.537 | 1.412 | 37.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 6.489 | 16.642 | 17.587 | 1.499 | 64.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 7.432 | 20.910 | 38.379 | 1.137 | 36.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 6.062 | 17.192 | 29.554 | 1.474 | 41.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 6.863 | 19.221 | 50.411 | 1.031 | 45.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.84s exceeded cutoff=2.82s |
| 50 | 5 | 0.25 | aborted | failed:slow_convergence | - | - | 0.873 | 1.774 | 11.604 | 1.499 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 10 | 0.50 | aborted | failed:slow_convergence | - | - | 1.708 | 7.605 | 10.055 | 1.476 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 15 | 0.75 | aborted | failed:slow_convergence | - | - | 1.568 | 4.559 | 14.778 | 0.729 | 45.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 20 | 1 | success | feasible | 0.690 | 2.850 | 2.496 | 8.088 | 23.028 | 1.077 | 39.0 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.424 | 2.650 | 2.615 | 10.361 | 25.495 | 0.612 | 32.7 | none | - |
| 50 | 30 | 1.50 | success | feasible | 0.138 | 2.450 | 1.546 | 2.491 | 4.109 | 0.885 | 28.1 | none | - |
| 50 | 35 | 1.75 | success | feasible | 0.168 | 2.500 | 1.741 | 2.844 | 11.157 | 0.883 | 32.4 | none | - |
| 50 | 40 | 2 | aborted | failed:slow_convergence | - | - | 4.509 | 11.718 | 23.266 | 1.188 | 39.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 3.646 | 12.307 | 18.827 | 1.443 | 33.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 5.611 | 18.674 | 39.382 | 1.500 | 29.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 55 | 2.75 | success | feasible | 0.862 | 4.800 | 4.620 | 14.666 | 48.793 | 1.476 | 31.9 | none | - |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 6.626 | 25.500 | 37.170 | 0.856 | 47.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 10.205 | 22.360 | 30.457 | 1.292 | 45.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 6.693 | 21.302 | 31.009 | 1.376 | 33.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 8.689 | 22.805 | 38.183 | 1.500 | 37.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.85s exceeded cutoff=2.82s |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.336 | 3.767 | 15.228 | 1.981 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.981m exceeded limit=1.500m |
| 60 | 10 | 0.60 | aborted | failed:slow_convergence | - | - | 1.417 | 5.185 | 15.810 | 0.973 | 54.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 60 | 15 | 0.90 | success | feasible | 0.194 | 2.640 | 1.028 | 1.920 | 2.572 | 0.966 | 39.0 | none | - |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 3.886 | 8.256 | 19.142 | 1.746 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.746m exceeded limit=1.500m |
| 60 | 25 | 1.50 | success | feasible | 0.109 | 2.400 | 1.379 | 2.284 | 3.023 | 0.872 | 28.6 | none | - |
| 60 | 30 | 1.80 | success | feasible | 0.756 | 2.880 | 3.214 | 12.116 | 33.304 | 1.001 | 30.7 | none | - |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 3.820 | 13.718 | 21.878 | 1.359 | 37.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 60 | 40 | 2.40 | success | feasible | 0.829 | 4.380 | 4.181 | 17.825 | 57.078 | 1.467 | 36.9 | none | - |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 5.815 | 16.231 | 22.248 | 1.351 | 51.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 4.850 | 12.543 | 13.616 | 0.945 | 47.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 4.169 | 12.390 | 15.333 | 1.246 | 36.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 6.965 | 16.345 | 28.018 | 1.402 | 34.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 60 | 65 | 3.90 | aborted | failed:slow_convergence | - | - | 5.549 | 15.101 | 17.640 | 1.487 | 38.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 60 | 70 | 4.20 | success | feasible | 0.868 | 4.500 | 6.155 | 19.857 | 70.579 | 1.473 | 39.7 | none | - |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 9.006 | 23.150 | 34.216 | 1.348 | 38.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 1.258 | 4.888 | 8.737 | 1.612 | 71.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.612m exceeded limit=1.500m |
| 70 | 10 | 0.70 | success | feasible | 0 | 1.820 | 0.908 | 1.623 | 2.192 | 0.532 | 50.3 | none | - |
| 70 | 15 | 1.05 | success | feasible | 0.593 | 2.800 | 2.295 | 7.603 | 27.519 | 1.072 | 48.2 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.038 | 2.100 | 1.396 | 2.399 | 3.289 | 0.645 | 22.5 | none | - |
| 70 | 25 | 1.75 | success | feasible | 0.532 | 2.730 | 3.552 | 12.153 | 42.879 | 0.953 | 28.9 | none | - |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 3.621 | 11.075 | 18.524 | 1.343 | 41.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.87s exceeded cutoff=2.82s |
| 70 | 35 | 2.45 | aborted | failed:slow_convergence | - | - | 7.297 | 15.587 | 64.633 | 1.500 | 78.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.87s exceeded cutoff=2.82s |
| 70 | 40 | 2.80 | success | feasible | 0.965 | 6.370 | 7.048 | 27.375 | 52.128 | 1.500 | 80.0 | none | - |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 8.899 | 19.740 | 28.992 | 1.285 | 23.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.87s exceeded cutoff=2.82s |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 6.119 | 14.185 | 33.214 | 1.349 | 37.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.87s exceeded cutoff=2.82s |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 6.377 | 17.297 | 21.959 | 1.477 | 38.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.87s exceeded cutoff=2.82s |
| 70 | 60 | 4.20 | aborted | failed:slow_convergence | - | - | 6.294 | 13.353 | 22.172 | 1.500 | 35.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.87s exceeded cutoff=2.82s |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 6.333 | 12.696 | 59.934 | 1.400 | 35.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.87s exceeded cutoff=2.82s |
| 70 | 70 | 4.90 | success | feasible | 0.935 | 5.180 | 9.555 | 26.127 | 56.419 | 1.396 | 29.7 | none | - |
| 70 | 75 | 5.25 | aborted | failed:slow_convergence | - | - | 9.579 | 17.133 | 77.871 | 1.423 | 29.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.87s exceeded cutoff=2.82s |
| 80 | 5 | 0.40 | aborted | failed:slow_convergence | - | - | 1.214 | 4.271 | 11.867 | 1.440 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 10 | 0.80 | success | feasible | 0.296 | 2.640 | 1.823 | 7.980 | 49.787 | 0.734 | 38.3 | none | - |
| 80 | 15 | 1.20 | success | feasible | 0.457 | 2.720 | 2.410 | 9.204 | 20.398 | 0.860 | 39.8 | none | - |
| 80 | 20 | 1.60 | success | feasible | 0.475 | 2.720 | 3.310 | 10.518 | 22.406 | 0.982 | 43.6 | none | - |
| 80 | 25 | 2 | aborted | failed:slow_convergence | - | - | 5.038 | 17.636 | 28.758 | 1.235 | 41.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 30 | 2.40 | aborted | failed:slow_convergence | - | - | 4.356 | 14.712 | 22.080 | 1.487 | 51.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 5.447 | 12.544 | 27.328 | 1.493 | 27.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 5.132 | 12.773 | 17.015 | 0.925 | 31.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 3.940 | 7.767 | 15.753 | 1.434 | 37.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 50 | 4 | aborted | failed:slow_convergence | - | - | 5.409 | 13.890 | 19.023 | 1.477 | 37.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 55 | 4.40 | aborted | failed:track_limit_exceeded | - | - | 9.296 | 22.395 | 30.658 | 1.500 | 18.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 6.856 | 18.143 | 25.449 | 1.367 | 34.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 6.415 | 12.254 | 18.808 | 1.448 | 29.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 70 | 5.60 | aborted | failed:slow_convergence | - | - | 7.464 | 15.626 | 19.419 | 1.471 | 39.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 80 | 75 | 6 | aborted | failed:track_limit_exceeded | - | - | 10.368 | 20.501 | 24.445 | 1.500 | 41.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 5 | 0.45 | aborted | failed:slow_convergence | - | - | 1.155 | 5.260 | 9.299 | 0.886 | 13.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 10 | 0.90 | aborted | failed:slow_convergence | - | - | 1.809 | 4.208 | 11.801 | 1.476 | 56.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 15 | 1.35 | success | feasible | 0.435 | 2.700 | 2.920 | 11.698 | 34.668 | 0.432 | 27.3 | none | - |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 4.759 | 14.285 | 21.271 | 1.703 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.703m exceeded limit=1.500m |
| 90 | 25 | 2.25 | aborted | failed:slow_convergence | - | - | 3.451 | 12.977 | 18.037 | 1.500 | 42.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 6.978 | 16.842 | 29.171 | 1.433 | 57.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 7.824 | 15.098 | 21.660 | 1.003 | 38.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 40 | 3.60 | aborted | failed:slow_convergence | - | - | 6.863 | 21.146 | 27.024 | 1.356 | 37.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 45 | 4.05 | aborted | failed:track_limit_exceeded | - | - | 10.624 | 21.831 | 33.160 | 1.503 | 26.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.503m exceeded limit=1.500m |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 8.836 | 21.873 | 31.460 | 1.500 | 15.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 6.770 | 16.062 | 17.478 | 1.461 | 29.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 10.840 | 27.897 | 41.155 | 1.420 | 29.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 65 | 5.85 | aborted | failed:slow_convergence | - | - | 14.066 | 30.562 | 33.825 | 1.454 | 39.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.82s |
| 90 | 70 | 6.30 | aborted | failed:track_limit_exceeded | - | - | 21.067 | 45.336 | 46.204 | 1.500 | 37.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 90 | 75 | 6.75 | aborted | failed:track_limit_exceeded | - | - | 10.616 | 18.146 | 18.326 | 1.500 | 15.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 0.748 | 1.156 | 1.516 | 1.654 | 51.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.654m exceeded limit=1.500m |
| 100 | 10 | 1 | aborted | failed:slow_convergence | - | - | 1.660 | 3.834 | 15.756 | 1.277 | 36.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 15 | 1.50 | aborted | failed:slow_convergence | - | - | 2.970 | 9.949 | 13.568 | 0.802 | 26.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 6.777 | 18.375 | 27.524 | 1.328 | 69.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 25 | 2.50 | aborted | failed:slow_convergence | - | - | 4.459 | 15.029 | 21.126 | 1.181 | 35.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 4.769 | 19.731 | 24.370 | 0.923 | 24.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 8.163 | 29.985 | 35.989 | 1.318 | 33.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 7.306 | 14.147 | 15.039 | 1.500 | 33.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 8.144 | 17.986 | 19.925 | 1.454 | 33.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 10.576 | 21.872 | 23.296 | 1.335 | 28.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 55 | 5.50 | aborted | failed:slow_convergence | - | - | 9.262 | 20.119 | 21.139 | 1.500 | 33.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 60 | 6 | aborted | failed:slow_convergence | - | - | 9.299 | 19.083 | 23.752 | 1.461 | 36.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 65 | 6.50 | aborted | failed:track_limit_exceeded | - | - | 9.981 | 18.842 | 20.906 | 1.500 | 14.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 70 | 7 | aborted | failed:slow_convergence | - | - | 11.923 | 21.954 | 27.231 | 1.500 | 35.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 19.117 | 37.235 | 39.583 | 1.419 | 37.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.82s |
