# Control-Interval Sweep Summary for 4 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 10 / 7 / 6
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 90 ms / H=10
- Feasibility context: feasible
- Control interval: 90 ms, Horizon: 10 (0.90 s)
- Score: 0.140
- Convergence time: 1.890 s
- Avg / P95 / Max solve: 3.474 / 9.009 / 29.841 ms
- Cart max displacement: 0.884 m
- Max force: 80.0 N

## Why This Won

- Ranked from 6 scoreable candidates after `strict` filtering.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 50 ms / H=20 with max solve time 27.641 ms.
- Smallest cart displacement among converged rows: 70 ms / H=15 with cart max 0.628 m.
- Feasible coverage is 0.040 of the explored grid; relaxed-feasible coverage is 0.040.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 90 ms / H=10 | feasible | 0.140 | 1.890 | 3.474 | 9.009 | 29.841 | 0.884 | 80.0 |
| 2 | 50 ms / H=20 | feasible | 0.240 | 1.800 | 5.999 | 19.548 | 27.641 | 0.776 | 59.9 |
| 3 | 80 ms / H=15 | feasible | 0.480 | 2.240 | 6.551 | 17.689 | 34.656 | 1.262 | 49.9 |
| 4 | 50 ms / H=25 | feasible | 0.580 | 2.200 | 6.945 | 23.846 | 49.746 | 1.152 | 50.1 |
| 5 | 90 ms / H=15 | feasible | 0.740 | 2.430 | 13.038 | 31.467 | 46.857 | 1.194 | 39.6 |
| 6 | 70 ms / H=15 | feasible | 0.820 | 3.360 | 7.591 | 21.596 | 28.289 | 0.628 | 60.8 |

## Failure / Exclusion Breakdown

- `failed_run`: 140
- `nonfinite_convergence`: 3
- `incomplete_hold`: 1
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 6

## Best By Specialty

- Fastest convergence: 50 ms / H=20 (1.800 s)
- Lowest P95 solve time: 90 ms / H=10 (9.009 ms)
- Smallest cart displacement: 70 ms / H=15 (0.628 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 40 | 40 ms / H=5 | nonfinite_convergence | - | - | 7.748 | 1.400 |
| 50 | 50 ms / H=20 | feasible | 0.240 | 1.800 | 19.548 | 0.776 |
| 70 | 70 ms / H=15 | feasible | 0.820 | 3.360 | 21.596 | 0.628 |
| 80 | 80 ms / H=15 | feasible | 0.480 | 2.240 | 17.689 | 1.262 |
| 90 | 90 ms / H=10 | feasible | 0.140 | 1.890 | 9.009 | 0.884 |
| 100 | 100 ms / H=15 | incomplete_hold | - | 2.900 | 26.895 | 1.461 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 40 ms / H=5 | nonfinite_convergence | - | - | 7.748 | 1.400 |
| 10 | 90 ms / H=10 | feasible | 0.140 | 1.890 | 9.009 | 0.884 |
| 15 | 80 ms / H=15 | feasible | 0.480 | 2.240 | 17.689 | 1.262 |
| 20 | 50 ms / H=20 | feasible | 0.240 | 1.800 | 19.548 | 0.776 |
| 25 | 50 ms / H=25 | feasible | 0.580 | 2.200 | 23.846 | 1.152 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 6.172 | 14.815 | 19.935 | 1.420 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.420m exceeded limit=1.400m |
| 10 | 10 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 9.100 | 13.234 | 25.404 | 1.407 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.407m exceeded limit=1.400m |
| 10 | 15 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 10.611 | 14.691 | 38.543 | 1.410 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.410m exceeded limit=1.400m |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 12.018 | 18.655 | 28.482 | 1.419 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.419m exceeded limit=1.400m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 14.019 | 23.524 | 45.484 | 1.439 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.439m exceeded limit=1.400m |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 15.795 | 24.501 | 45.943 | 1.447 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.447m exceeded limit=1.400m |
| 10 | 35 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 16.743 | 29.872 | 37.470 | 1.468 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.468m exceeded limit=1.400m |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 14.453 | 24.337 | 26.781 | 1.410 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.410m exceeded limit=1.400m |
| 10 | 45 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 19.037 | 33.879 | 34.811 | 1.462 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.462m exceeded limit=1.400m |
| 10 | 50 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 17.050 | 31.209 | 39.878 | 1.452 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.452m exceeded limit=1.400m |
| 10 | 55 | 0.55 | aborted | failed:track_limit_exceeded | - | - | 15.747 | 24.866 | 52.199 | 1.413 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.413m exceeded limit=1.400m |
| 10 | 60 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 21.842 | 45.866 | 60.347 | 1.426 | 41.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.426m exceeded limit=1.400m |
| 10 | 65 | 0.65 | aborted | failed:track_limit_exceeded | - | - | 19.932 | 37.864 | 63.435 | 1.469 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.469m exceeded limit=1.400m |
| 10 | 70 | 0.70 | aborted | failed:slow_convergence | - | - | 21.599 | 42.921 | 77.909 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 75 | 0.75 | aborted | failed:slow_convergence | - | - | 24.072 | 42.660 | 112.303 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=3.91s exceeded cutoff=3.90s |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 5.794 | 13.424 | 33.286 | 1.400 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=3.92s exceeded cutoff=3.90s |
| 20 | 10 | 0.20 | aborted | failed:slow_convergence | - | - | 11.037 | 20.488 | 32.633 | 1.400 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.89s |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 19.031 | 27.922 | 32.390 | 1.527 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.527m exceeded limit=1.400m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 21.870 | 32.263 | 33.408 | 1.407 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.407m exceeded limit=1.400m |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 20.368 | 29.856 | 30.117 | 1.419 | 78.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.419m exceeded limit=1.400m |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 21.858 | 38.739 | 42.403 | 1.412 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.412m exceeded limit=1.400m |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 22.202 | 29.479 | 49.301 | 1.630 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.630m exceeded limit=1.400m |
| 20 | 40 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 20.552 | 29.073 | 42.930 | 1.509 | 71.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.509m exceeded limit=1.400m |
| 20 | 45 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 29.457 | 48.818 | 52.399 | 1.564 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.564m exceeded limit=1.400m |
| 20 | 50 | 1 | aborted | failed:track_limit_exceeded | - | - | 33.991 | 66.991 | 87.276 | 1.456 | 62.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.456m exceeded limit=1.400m |
| 20 | 55 | 1.10 | aborted | failed:track_limit_exceeded | - | - | 30.870 | 45.303 | 87.789 | 1.416 | 60.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.416m exceeded limit=1.400m |
| 20 | 60 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 29.861 | 47.123 | 85.799 | 1.433 | 53.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.433m exceeded limit=1.400m |
| 20 | 65 | 1.30 | aborted | failed:track_limit_exceeded | - | - | 33.317 | 60.345 | 124.077 | 1.465 | 58.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.465m exceeded limit=1.400m |
| 20 | 70 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 30.156 | 44.890 | 53.684 | 1.407 | 77.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.407m exceeded limit=1.400m |
| 20 | 75 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 32.942 | 49.717 | 96.944 | 1.465 | 46.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.465m exceeded limit=1.400m |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 4.837 | 7.059 | 11.849 | 1.400 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.400m exceeded limit=1.400m |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 11.078 | 24.477 | 34.158 | 1.486 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.486m exceeded limit=1.400m |
| 30 | 15 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 19.094 | 30.990 | 31.684 | 1.436 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.436m exceeded limit=1.400m |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 24.794 | 36.682 | 41.854 | 1.408 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.408m exceeded limit=1.400m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 19.550 | 37.136 | 51.451 | 1.504 | 75.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.504m exceeded limit=1.400m |
| 30 | 30 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 27.226 | 40.937 | 45.966 | 1.470 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.470m exceeded limit=1.400m |
| 30 | 35 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 31.322 | 55.033 | 61.590 | 1.574 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.574m exceeded limit=1.400m |
| 30 | 40 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 26.604 | 38.117 | 50.505 | 1.544 | 77.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.544m exceeded limit=1.400m |
| 30 | 45 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 35.857 | 55.234 | 89.790 | 1.469 | 59.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.469m exceeded limit=1.400m |
| 30 | 50 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 29.219 | 48.274 | 71.537 | 1.424 | 31.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.424m exceeded limit=1.400m |
| 30 | 55 | 1.65 | aborted | failed:track_limit_exceeded | - | - | 48.274 | 77.548 | 81.268 | 1.590 | 40.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.590m exceeded limit=1.400m |
| 30 | 60 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 43.491 | 70.292 | 83.678 | 1.672 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.672m exceeded limit=1.400m |
| 30 | 65 | 1.95 | aborted | failed:track_limit_exceeded | - | - | 42.525 | 58.519 | 79.813 | 1.510 | 75.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.510m exceeded limit=1.400m |
| 30 | 70 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 40.065 | 57.244 | 85.603 | 1.414 | 46.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.414m exceeded limit=1.400m |
| 30 | 75 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 43.984 | 57.730 | 60.896 | 1.480 | 46.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.480m exceeded limit=1.400m |
| 40 | 5 | 0.20 | success | nonfinite_convergence | - | - | 4.989 | 7.748 | 10.727 | 1.400 | 80 | none | - |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 25.225 | 48.882 | 51.915 | 1.455 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.455m exceeded limit=1.400m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 31.180 | 45.076 | 46.195 | 1.493 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.493m exceeded limit=1.400m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 35.018 | 52.903 | 63.611 | 1.638 | 76.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.638m exceeded limit=1.400m |
| 40 | 25 | 1 | aborted | failed:track_limit_exceeded | - | - | 47.774 | 65.363 | 75.188 | 1.660 | 78.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.660m exceeded limit=1.400m |
| 40 | 30 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 46.251 | 69.977 | 98.631 | 1.664 | 59.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.664m exceeded limit=1.400m |
| 40 | 35 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 51.789 | 81.512 | 109.418 | 1.498 | 66.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.498m exceeded limit=1.400m |
| 40 | 40 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 55.907 | 91.518 | 108.008 | 1.562 | 41.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.562m exceeded limit=1.400m |
| 40 | 45 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 55.916 | 89.987 | 100.112 | 1.451 | 9.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.451m exceeded limit=1.400m |
| 40 | 50 | 2 | aborted | failed:track_limit_exceeded | - | - | 54.016 | 78.136 | 84.690 | 1.631 | 56.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.631m exceeded limit=1.400m |
| 40 | 55 | 2.20 | aborted | failed:track_limit_exceeded | - | - | 54.234 | 72.314 | 76.422 | 1.448 | 21.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.448m exceeded limit=1.400m |
| 40 | 60 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 63.843 | 102.075 | 120.801 | 1.619 | 29.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.619m exceeded limit=1.400m |
| 40 | 65 | 2.60 | aborted | failed:track_limit_exceeded | - | - | 58.435 | 92.191 | 126.176 | 1.650 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.650m exceeded limit=1.400m |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 64.752 | 109.998 | 173.899 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=2.92s exceeded cutoff=2.89s |
| 40 | 75 | 3 | aborted | failed:track_limit_exceeded | - | - | 61.981 | 101.247 | 117.989 | 1.500 | 26.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.400m |
| 50 | 5 | 0.25 | success | nonfinite_convergence | - | - | 5.302 | 8.863 | 16.595 | 1.400 | 80 | none | - |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 23.057 | 41.786 | 46.886 | 1.446 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.446m exceeded limit=1.400m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 24.094 | 51.594 | 70.186 | 1.499 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.499m exceeded limit=1.400m |
| 50 | 20 | 1 | success | feasible | 0.240 | 1.800 | 5.999 | 19.548 | 27.641 | 0.776 | 59.9 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.580 | 2.200 | 6.945 | 23.846 | 49.746 | 1.152 | 50.1 | none | - |
| 50 | 30 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 42.432 | 69.186 | 77.308 | 1.870 | 61.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.870m exceeded limit=1.400m |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 44.908 | 63.436 | 71.157 | 1.671 | 77.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.671m exceeded limit=1.400m |
| 50 | 40 | 2 | aborted | failed:track_limit_exceeded | - | - | 59.658 | 77.778 | 121.741 | 1.555 | 12.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.555m exceeded limit=1.400m |
| 50 | 45 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 55.589 | 69.581 | 79.290 | 1.580 | 37.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.580m exceeded limit=1.400m |
| 50 | 50 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 67.266 | 115.422 | 137.803 | 1.484 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.484m exceeded limit=1.400m |
| 50 | 55 | 2.75 | aborted | failed:track_limit_exceeded | - | - | 67.418 | 101.130 | 154.738 | 1.407 | 29.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.407m exceeded limit=1.400m |
| 50 | 60 | 3 | aborted | failed:track_limit_exceeded | - | - | 71.601 | 94.359 | 110.870 | 1.498 | 31.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.498m exceeded limit=1.400m |
| 50 | 65 | 3.25 | aborted | failed:track_limit_exceeded | - | - | 73.044 | 104.289 | 120.427 | 1.516 | 41.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.516m exceeded limit=1.400m |
| 50 | 70 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 72.133 | 100.210 | 109.866 | 1.665 | 46.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.665m exceeded limit=1.400m |
| 50 | 75 | 3.75 | aborted | failed:track_limit_exceeded | - | - | 64.443 | 101.456 | 140.079 | 1.498 | 14.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.498m exceeded limit=1.400m |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 10.947 | 18.350 | 19.799 | 1.556 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.556m exceeded limit=1.400m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 25.581 | 44.078 | 59.780 | 1.419 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.419m exceeded limit=1.400m |
| 60 | 15 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 38.119 | 62.301 | 62.947 | 1.721 | 75.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.721m exceeded limit=1.400m |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 41.371 | 70.206 | 153.027 | 1.507 | 55.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.507m exceeded limit=1.400m |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 46.142 | 71.247 | 74.314 | 1.578 | 31.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.578m exceeded limit=1.400m |
| 60 | 30 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 58.523 | 79.151 | 90.003 | 1.714 | 56.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.714m exceeded limit=1.400m |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 69.018 | 92.025 | 126.598 | 1.255 | 52.7 | slow_convergence | early_abort_slow_convergence: sim_time=3.96s exceeded cutoff=3.90s |
| 60 | 40 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 68.584 | 83.173 | 122.375 | 1.476 | 65.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.476m exceeded limit=1.400m |
| 60 | 45 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 45.427 | 68.442 | 69.174 | 1.451 | 14.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.451m exceeded limit=1.400m |
| 60 | 50 | 3 | aborted | failed:track_limit_exceeded | - | - | 66.886 | 78.690 | 88.338 | 1.473 | 54.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.473m exceeded limit=1.400m |
| 60 | 55 | 3.30 | aborted | failed:track_limit_exceeded | - | - | 64.011 | 75.682 | 78.638 | 1.493 | 29.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.493m exceeded limit=1.400m |
| 60 | 60 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 84.309 | 147.730 | 175.474 | 1.493 | 29.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.493m exceeded limit=1.400m |
| 60 | 65 | 3.90 | aborted | failed:track_limit_exceeded | - | - | 85.681 | 106.252 | 107.291 | 1.508 | 28.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.508m exceeded limit=1.400m |
| 60 | 70 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 80.281 | 95.788 | 134.147 | 1.501 | 9.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.501m exceeded limit=1.400m |
| 60 | 75 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 82.089 | 123.066 | 152.804 | 1.612 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.612m exceeded limit=1.400m |
| 70 | 5 | 0.35 | success | nonfinite_convergence | - | - | 8.177 | 12.465 | 14.743 | 1.400 | 80 | none | - |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 39.767 | 67.481 | 76.902 | 2.064 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.064m exceeded limit=1.400m |
| 70 | 15 | 1.05 | success | feasible | 0.820 | 3.360 | 7.591 | 21.596 | 28.289 | 0.628 | 60.8 | none | - |
| 70 | 20 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 55.802 | 82.378 | 88.786 | 1.495 | 44.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.495m exceeded limit=1.400m |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 73.614 | 99.397 | 109.950 | 1.503 | 24.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.503m exceeded limit=1.400m |
| 70 | 30 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 76.770 | 88.296 | 90.674 | 1.547 | 43.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.547m exceeded limit=1.400m |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 93.438 | 160.303 | 164.973 | 1.418 | 3.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.418m exceeded limit=1.400m |
| 70 | 40 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 82.062 | 95.120 | 96.988 | 1.508 | 74.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.508m exceeded limit=1.400m |
| 70 | 45 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 79.189 | 96.557 | 141.884 | 1.472 | 16.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.472m exceeded limit=1.400m |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 94.549 | 126.049 | 151.670 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.89s |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 101.737 | 139.885 | 182.725 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.89s |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 100.392 | 132.587 | 136.368 | 1.433 | 16.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.433m exceeded limit=1.400m |
| 70 | 65 | 4.55 | aborted | failed:track_limit_exceeded | - | - | 102.397 | 135.641 | 223.266 | 1.572 | 19.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.572m exceeded limit=1.400m |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 109.174 | 164.694 | 187.485 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.89s |
| 70 | 75 | 5.25 | aborted | failed:track_limit_exceeded | - | - | 101.294 | 128.302 | 135.328 | 1.535 | 29.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.535m exceeded limit=1.400m |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 21.087 | 26.970 | 48.130 | 1.608 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.608m exceeded limit=1.400m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 48.860 | 74.635 | 79.800 | 1.438 | 79.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.438m exceeded limit=1.400m |
| 80 | 15 | 1.20 | success | feasible | 0.480 | 2.240 | 6.551 | 17.689 | 34.656 | 1.262 | 49.9 | none | - |
| 80 | 20 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 51.143 | 94.695 | 125.715 | 1.489 | 32.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.489m exceeded limit=1.400m |
| 80 | 25 | 2 | aborted | failed:track_limit_exceeded | - | - | 79.007 | 137.725 | 182.850 | 1.620 | 36.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.620m exceeded limit=1.400m |
| 80 | 30 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 88.530 | 113.920 | 143.284 | 1.556 | 23.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.556m exceeded limit=1.400m |
| 80 | 35 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 73.422 | 106.345 | 176.353 | 1.428 | 62.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.428m exceeded limit=1.400m |
| 80 | 40 | 3.20 | aborted | failed:track_limit_exceeded | - | - | 88.768 | 134.877 | 141.086 | 1.587 | 13.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.587m exceeded limit=1.400m |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 97.838 | 150.637 | 212.451 | 0.079 | 0.2 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.36s |
| 80 | 50 | 4 | aborted | failed:slow_convergence | - | - | 107.760 | 147.419 | 163.352 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=4.40s exceeded cutoff=4.36s |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 148.581 | 270.724 | 289.881 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.89s |
| 80 | 60 | 4.80 | aborted | failed:track_limit_exceeded | - | - | 103.577 | 158.190 | 179.514 | 1.717 | 37.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.717m exceeded limit=1.400m |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 96.045 | 133.138 | 190.663 | 0.886 | 7.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.89s |
| 80 | 70 | 5.60 | aborted | failed:track_limit_exceeded | - | - | 105.484 | 136.982 | 246.384 | 1.891 | 29.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.891m exceeded limit=1.400m |
| 80 | 75 | 6 | aborted | failed:slow_convergence | - | - | 112.528 | 148.063 | 178.514 | 0.182 | 5.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.96s exceeded cutoff=2.89s |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 36.921 | 65.564 | 68.953 | 1.435 | 68.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.435m exceeded limit=1.400m |
| 90 | 10 | 0.90 | success | feasible | 0.140 | 1.890 | 3.474 | 9.009 | 29.841 | 0.884 | 80.0 | none | - |
| 90 | 15 | 1.35 | success | feasible | 0.740 | 2.430 | 13.038 | 31.467 | 46.857 | 1.194 | 39.6 | none | - |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 80.884 | 134.623 | 150.446 | 1.603 | 27.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.603m exceeded limit=1.400m |
| 90 | 25 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 98.300 | 119.994 | 123.443 | 1.415 | 36.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.415m exceeded limit=1.400m |
| 90 | 30 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 123.013 | 177.169 | 179.864 | 1.581 | 11.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.581m exceeded limit=1.400m |
| 90 | 35 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 106.161 | 121.488 | 123.312 | 1.446 | 24.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.446m exceeded limit=1.400m |
| 90 | 40 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 105.063 | 125.002 | 126.822 | 1.461 | 8.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.461m exceeded limit=1.400m |
| 90 | 45 | 4.05 | aborted | failed:slow_convergence | - | - | 141.286 | 231.183 | 263.693 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.89s |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 118.539 | 161.939 | 196.512 | 1.463 | 5.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.463m exceeded limit=1.400m |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 110.126 | 159.218 | 167.317 | 0.232 | 0.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 199.444 | 333.246 | 381.092 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.89s |
| 90 | 65 | 5.85 | aborted | failed:slow_convergence | - | - | 132.628 | 167.035 | 189.544 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.89s |
| 90 | 70 | 6.30 | aborted | failed:track_limit_exceeded | - | - | 109.935 | 133.394 | 137.763 | 1.455 | 24.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.455m exceeded limit=1.400m |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 150.961 | 217.089 | 347.098 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=2.97s exceeded cutoff=2.89s |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 18.265 | 33.050 | 35.041 | 1.471 | 45.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.471m exceeded limit=1.400m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 48.795 | 88.996 | 90.436 | 1.400 | 70.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.400m exceeded limit=1.400m |
| 100 | 15 | 1.50 | success | incomplete_hold | - | 2.900 | 15.538 | 26.895 | 66.265 | 1.461 | 40.8 | none | - |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 74.589 | 95.954 | 99.809 | 0.907 | 35.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.89s |
| 100 | 25 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 100.979 | 134.008 | 136.299 | 1.630 | 9.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.630m exceeded limit=1.400m |
| 100 | 30 | 3 | aborted | failed:track_limit_exceeded | - | - | 97.643 | 149.515 | 189.363 | 1.721 | 21.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.721m exceeded limit=1.400m |
| 100 | 35 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 125.262 | 156.199 | 159.014 | 1.616 | 9.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.616m exceeded limit=1.400m |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 112.960 | 168.531 | 174.919 | 1.524 | 5.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.524m exceeded limit=1.400m |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 153.380 | 222.346 | 299.633 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.89s |
| 100 | 50 | 5 | aborted | failed:track_limit_exceeded | - | - | 136.421 | 198.795 | 222.318 | 1.695 | 12.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.695m exceeded limit=1.400m |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 166.954 | 279.986 | 417.438 | 1.740 | 26.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.740m exceeded limit=1.400m |
| 100 | 60 | 6 | aborted | failed:slow_convergence | - | - | 130.024 | 178.398 | 213.009 | 0.086 | 0.1 | slow_convergence | early_abort_slow_convergence: sim_time=3.90s exceeded cutoff=3.90s |
| 100 | 65 | 6.50 | aborted | failed:slow_convergence | - | - | 169.684 | 318.980 | 369.603 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.89s |
| 100 | 70 | 7 | aborted | failed:slow_convergence | - | - | 158.664 | 263.826 | 524.810 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.89s |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 207.908 | 401.550 | 585.799 | 0.014 | 0 | slow_convergence | early_abort_slow_convergence: sim_time=2.90s exceeded cutoff=2.89s |
