# Control-Interval Sweep Summary for 1 Pendulum (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 44 / 44 / 19
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 50 ms / H=5
- Feasibility context: feasible
- Control interval: 50 ms, Horizon: 5 (0.25 s)
- Score: 0.017
- Convergence time: 0.950 s
- Avg / P95 / Max solve: 0.279 / 0.412 / 0.631 ms
- Cart max displacement: 0.604 m
- Max force: 80 N

## Why This Won

- Ranked from 19 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 50 ms / H=5 with max solve time 0.631 ms.
- Smallest cart displacement among converged rows: 10 ms / H=75 with cart max 0.278 m.
- Feasible coverage is 0.127 of the explored grid; relaxed-feasible coverage is 0.127.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 ms / H=5 | feasible | 0.017 | 0.950 | 0.279 | 0.412 | 0.631 | 0.604 | 80 |
| 2 | 60 ms / H=5 | feasible | 0.039 | 0.960 | 0.203 | 0.366 | 0.740 | 0.567 | 80 |
| 3 | 50 ms / H=10 | feasible | 0.183 | 1.300 | 0.670 | 1.198 | 32.391 | 0.652 | 76.2 |
| 4 | 70 ms / H=5 | feasible | 0.189 | 1.330 | 0.919 | 0.981 | 48.595 | 0.725 | 80 |
| 5 | 30 ms / H=15 | feasible | 0.194 | 1.230 | 0.413 | 0.778 | 3.090 | 0.656 | 80 |
| 6 | 40 ms / H=15 | feasible | 0.328 | 1.440 | 0.694 | 1.217 | 9.767 | 0.484 | 80 |
| 7 | 40 ms / H=20 | feasible | 0.372 | 1.520 | 0.560 | 1.016 | 2.160 | 0.422 | 80 |
| 8 | 80 ms / H=10 | feasible | 0.394 | 1.600 | 0.790 | 1.950 | 4.527 | 0.344 | 46.9 |

## Failure / Exclusion Breakdown

- `failed_run`: 106
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 25
- `feasible`: 19

## Best By Specialty

- Fastest convergence: 50 ms / H=5 (0.950 s)
- Lowest P95 solve time: 60 ms / H=5 (0.366 ms)
- Smallest cart displacement: 10 ms / H=75 (0.278 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=20 | deadline_missed | - | 0.840 | 1.886 | 0.624 |
| 20 | 20 ms / H=45 | feasible | 0.767 | 1.700 | 6.278 | 0.325 |
| 30 | 30 ms / H=15 | feasible | 0.194 | 1.230 | 0.778 | 0.656 |
| 40 | 40 ms / H=15 | feasible | 0.328 | 1.440 | 1.217 | 0.484 |
| 50 | 50 ms / H=5 | feasible | 0.017 | 0.950 | 0.412 | 0.604 |
| 60 | 60 ms / H=5 | feasible | 0.039 | 0.960 | 0.366 | 0.567 |
| 70 | 70 ms / H=5 | feasible | 0.189 | 1.330 | 0.981 | 0.725 |
| 80 | 80 ms / H=10 | feasible | 0.394 | 1.600 | 1.950 | 0.344 |
| 90 | 90 ms / H=10 | feasible | 0.750 | 2.070 | 1.570 | 0.422 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 50 ms / H=5 | feasible | 0.017 | 0.950 | 0.412 | 0.604 |
| 10 | 50 ms / H=10 | feasible | 0.183 | 1.300 | 1.198 | 0.652 |
| 15 | 30 ms / H=15 | feasible | 0.194 | 1.230 | 0.778 | 0.656 |
| 20 | 40 ms / H=20 | feasible | 0.372 | 1.520 | 1.016 | 0.422 |
| 25 | 40 ms / H=25 | feasible | 0.847 | 1.800 | 7.831 | 0.330 |
| 30 | 10 ms / H=30 | deadline_missed | - | 0.950 | 3.361 | 0.612 |
| 35 | 10 ms / H=35 | deadline_missed | - | 0.940 | 3.668 | 0.606 |
| 40 | 10 ms / H=40 | deadline_missed | - | 0.970 | 5.558 | 0.615 |
| 45 | 20 ms / H=45 | feasible | 0.767 | 1.700 | 6.278 | 0.325 |
| 50 | 10 ms / H=50 | deadline_missed | - | 1.090 | 7.025 | 0.622 |
| 55 | 10 ms / H=55 | deadline_missed | - | 1.170 | 6.584 | 0.702 |
| 60 | 10 ms / H=60 | deadline_missed | - | 1.570 | 7.664 | 0.306 |
| 65 | 10 ms / H=65 | deadline_missed | - | 1.360 | 5.563 | 0.308 |
| 70 | 10 ms / H=70 | deadline_missed | - | 1.420 | 2.517 | 0.317 |
| 75 | 10 ms / H=75 | deadline_missed | - | 1.450 | 7.586 | 0.278 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 0.322 | 0.542 | 1.962 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 0.490 | 1.618 | 3.583 | 1.230 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 0.612 | 1.237 | 6.307 | 0.640 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 10 | 20 | 0.20 | success | deadline_missed | - | 0.840 | 0.839 | 1.886 | 30.895 | 0.624 | 80 | none | - |
| 10 | 25 | 0.25 | success | deadline_missed | - | 0.940 | 1.054 | 2.953 | 22.637 | 0.613 | 80 | none | - |
| 10 | 30 | 0.30 | success | deadline_missed | - | 0.950 | 1.107 | 3.361 | 23.185 | 0.612 | 80 | none | - |
| 10 | 35 | 0.35 | success | deadline_missed | - | 0.940 | 1.404 | 3.668 | 67.400 | 0.606 | 80 | none | - |
| 10 | 40 | 0.40 | success | deadline_missed | - | 0.970 | 1.763 | 5.558 | 38.944 | 0.615 | 80 | none | - |
| 10 | 45 | 0.45 | success | deadline_missed | - | 1.020 | 1.318 | 3.184 | 20.158 | 0.624 | 80 | none | - |
| 10 | 50 | 0.50 | success | deadline_missed | - | 1.090 | 1.986 | 7.025 | 37.076 | 0.622 | 80 | none | - |
| 10 | 55 | 0.55 | success | deadline_missed | - | 1.170 | 2.166 | 6.584 | 83.933 | 0.702 | 80 | none | - |
| 10 | 60 | 0.60 | success | deadline_missed | - | 1.570 | 2.452 | 7.664 | 81.891 | 0.306 | 80 | none | - |
| 10 | 65 | 0.65 | success | deadline_missed | - | 1.360 | 2.051 | 5.563 | 25.407 | 0.308 | 80 | none | - |
| 10 | 70 | 0.70 | success | deadline_missed | - | 1.420 | 1.248 | 2.517 | 22.099 | 0.317 | 80 | none | - |
| 10 | 75 | 0.75 | success | deadline_missed | - | 1.450 | 2.716 | 7.586 | 54.772 | 0.278 | 80 | none | - |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 1.020 | 4.750 | 16.734 | 1.116 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 20 | 10 | 0.20 | success | feasible | 0.772 | 1.720 | 0.906 | 2.646 | 12.762 | 0.624 | 80 | none | - |
| 20 | 15 | 0.30 | success | deadline_missed | - | 1 | 0.458 | 0.970 | 25.473 | 0.607 | 80 | none | - |
| 20 | 20 | 0.40 | success | deadline_missed | - | 1.060 | 0.484 | 0.930 | 21.277 | 0.594 | 80 | none | - |
| 20 | 25 | 0.50 | success | deadline_missed | - | 1.300 | 1.067 | 2.597 | 26.638 | 0.656 | 80 | none | - |
| 20 | 30 | 0.60 | success | deadline_missed | - | 1.440 | 1.451 | 4.375 | 24.633 | 0.604 | 80 | none | - |
| 20 | 35 | 0.70 | success | deadline_missed | - | 1.400 | 0.954 | 1.600 | 21.928 | 0.319 | 80 | none | - |
| 20 | 40 | 0.80 | success | deadline_missed | - | 1.560 | 1.513 | 4.096 | 27.444 | 0.286 | 80 | none | - |
| 20 | 45 | 0.90 | success | feasible | 0.767 | 1.700 | 1.834 | 6.278 | 19.241 | 0.325 | 80 | none | - |
| 20 | 50 | 1 | success | deadline_missed | - | 1.840 | 1.684 | 3.655 | 37.654 | 0.319 | 80 | none | - |
| 20 | 55 | 1.10 | aborted | failed:slow_convergence | - | - | 2.857 | 10.141 | 20.745 | 0.411 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 20 | 60 | 1.20 | aborted | failed:slow_convergence | - | - | 1.569 | 3.136 | 5.404 | 0.484 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 20 | 65 | 1.30 | aborted | failed:slow_convergence | - | - | 2.311 | 6.754 | 18.671 | 0.508 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=2.02s |
| 20 | 70 | 1.40 | aborted | failed:slow_convergence | - | - | 2.273 | 4.303 | 29.366 | 0.468 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 20 | 75 | 1.50 | aborted | failed:slow_convergence | - | - | 2.572 | 6.283 | 23.289 | 0.438 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 30 | 5 | 0.15 | aborted | failed:slow_convergence | - | - | 0.357 | 0.657 | 0.865 | 0.620 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 30 | 10 | 0.30 | success | deadline_missed | - | 1.020 | 2.206 | 8.045 | 83.359 | 0.586 | 80 | none | - |
| 30 | 15 | 0.45 | success | feasible | 0.194 | 1.230 | 0.413 | 0.778 | 3.090 | 0.656 | 80 | none | - |
| 30 | 20 | 0.60 | success | deadline_missed | - | 1.440 | 1.121 | 3.497 | 35.965 | 0.522 | 80 | none | - |
| 30 | 25 | 0.75 | success | deadline_missed | - | 1.470 | 1.254 | 3.193 | 50.317 | 0.394 | 80 | none | - |
| 30 | 30 | 0.90 | success | deadline_missed | - | 1.650 | 1.582 | 5.403 | 32.864 | 0.318 | 80 | none | - |
| 30 | 35 | 1.05 | aborted | failed:slow_convergence | - | - | 1.512 | 4.290 | 5.269 | 0.368 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 30 | 40 | 1.20 | aborted | failed:slow_convergence | - | - | 1.976 | 6.527 | 10.818 | 0.502 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 30 | 45 | 1.35 | aborted | failed:slow_convergence | - | - | 1.575 | 2.876 | 11.346 | 0.510 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 30 | 50 | 1.50 | aborted | failed:slow_convergence | - | - | 2.045 | 5.911 | 12.315 | 0.436 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 30 | 55 | 1.65 | aborted | failed:slow_convergence | - | - | 2.045 | 4.164 | 17.247 | 0.426 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 30 | 60 | 1.80 | aborted | failed:slow_convergence | - | - | 1.732 | 4.069 | 5.904 | 0.439 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 30 | 65 | 1.95 | aborted | failed:slow_convergence | - | - | 2.852 | 11.890 | 19.942 | 0.435 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 1.871 | 3.254 | 11.391 | 0.435 | 45.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 30 | 75 | 2.25 | aborted | failed:slow_convergence | - | - | 2.505 | 5.139 | 16.323 | 0.435 | 45.9 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 40 | 5 | 0.20 | aborted | failed:slow_convergence | - | - | 1.105 | 2.343 | 22.027 | 0.638 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=6.44s exceeded cutoff=3.00s |
| 40 | 10 | 0.40 | success | deadline_missed | - | 1.120 | 0.735 | 0.835 | 55.442 | 0.504 | 80 | none | - |
| 40 | 15 | 0.60 | success | feasible | 0.328 | 1.440 | 0.694 | 1.217 | 9.767 | 0.484 | 80 | none | - |
| 40 | 20 | 0.80 | success | feasible | 0.372 | 1.520 | 0.560 | 1.016 | 2.160 | 0.422 | 80 | none | - |
| 40 | 25 | 1 | success | feasible | 0.847 | 1.800 | 2.032 | 7.831 | 25.232 | 0.330 | 72.9 | none | - |
| 40 | 30 | 1.20 | aborted | failed:slow_convergence | - | - | 2.371 | 5.472 | 26.953 | 0.499 | 73.6 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 40 | 35 | 1.40 | aborted | failed:slow_convergence | - | - | 1.656 | 3.788 | 10.172 | 0.489 | 73.2 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 40 | 40 | 1.60 | aborted | failed:slow_convergence | - | - | 1.489 | 3.572 | 6.517 | 0.425 | 73.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=2.02s |
| 40 | 45 | 1.80 | aborted | failed:slow_convergence | - | - | 2.183 | 7.007 | 12.653 | 0.434 | 73.4 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 2.068 | 4.233 | 11.829 | 0.426 | 73.4 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 2.041 | 3.658 | 7.875 | 0.427 | 44.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 40 | 60 | 2.40 | success | deadline_missed | - | 3.360 | 3.856 | 14.338 | 65.708 | 0.430 | 73.4 | none | - |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 3.275 | 10.487 | 15.596 | 0.420 | 43.7 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 3.173 | 4.882 | 15.360 | 0.220 | 27.9 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 3.615 | 8.519 | 12.856 | 0.239 | 28.2 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 50 | 5 | 0.25 | success | feasible | 0.017 | 0.950 | 0.279 | 0.412 | 0.631 | 0.604 | 80 | none | - |
| 50 | 10 | 0.50 | success | feasible | 0.183 | 1.300 | 0.670 | 1.198 | 32.391 | 0.652 | 76.2 | none | - |
| 50 | 15 | 0.75 | success | feasible | 0.467 | 1.450 | 1.375 | 3.041 | 30.290 | 0.363 | 80 | none | - |
| 50 | 20 | 1 | success | feasible | 0.814 | 1.800 | 1.388 | 4.244 | 15.018 | 0.351 | 65.7 | none | - |
| 50 | 25 | 1.25 | aborted | failed:slow_convergence | - | - | 1.253 | 2.792 | 5.862 | 0.571 | 66.2 | slow_convergence | early_abort_slow_convergence: sim_time=1.85s exceeded cutoff=1.84s |
| 50 | 30 | 1.50 | aborted | failed:slow_convergence | - | - | 1.214 | 2.353 | 5.491 | 0.445 | 65.6 | slow_convergence | early_abort_slow_convergence: sim_time=1.85s exceeded cutoff=1.84s |
| 50 | 35 | 1.75 | aborted | failed:slow_convergence | - | - | 1.640 | 1.870 | 22.155 | 0.428 | 65.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.05s exceeded cutoff=2.02s |
| 50 | 40 | 2 | aborted | failed:slow_convergence | - | - | 2.457 | 8.314 | 25.343 | 0.425 | 65.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.05s exceeded cutoff=2.02s |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 3.305 | 6.709 | 43.276 | 0.425 | 41.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.85s exceeded cutoff=1.84s |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 1.358 | 1.923 | 3.463 | 0.423 | 41.6 | slow_convergence | early_abort_slow_convergence: sim_time=1.85s exceeded cutoff=1.84s |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 1.589 | 2.359 | 2.739 | 0.283 | 26.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.85s exceeded cutoff=1.84s |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 2.629 | 7.098 | 16.194 | 0.238 | 24.5 | slow_convergence | early_abort_slow_convergence: sim_time=1.85s exceeded cutoff=1.84s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 3.621 | 11.687 | 17.896 | 0.220 | 21.8 | slow_convergence | early_abort_slow_convergence: sim_time=1.85s exceeded cutoff=1.84s |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 2.823 | 6.111 | 10.235 | 0.246 | 22.6 | slow_convergence | early_abort_slow_convergence: sim_time=1.85s exceeded cutoff=1.84s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 3.291 | 8.097 | 12.027 | 0.238 | 21.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.85s exceeded cutoff=1.84s |
| 60 | 5 | 0.30 | success | feasible | 0.039 | 0.960 | 0.203 | 0.366 | 0.740 | 0.567 | 80 | none | - |
| 60 | 10 | 0.60 | success | feasible | 0.572 | 1.620 | 0.864 | 2.120 | 10.627 | 0.448 | 74.2 | none | - |
| 60 | 15 | 0.90 | success | feasible | 0.628 | 1.680 | 0.928 | 2.166 | 11.297 | 0.329 | 57.3 | none | - |
| 60 | 20 | 1.20 | aborted | failed:slow_convergence | - | - | 1.010 | 1.871 | 2.394 | 0.541 | 59.3 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 60 | 25 | 1.50 | aborted | failed:slow_convergence | - | - | 1.159 | 1.844 | 7.408 | 0.444 | 59.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=2.02s |
| 60 | 30 | 1.80 | aborted | failed:slow_convergence | - | - | 1.141 | 1.671 | 1.816 | 0.422 | 58.8 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 1.335 | 2.421 | 3.349 | 0.426 | 58.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=2.02s |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 2.091 | 3.419 | 38.223 | 0.425 | 58.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.94s exceeded cutoff=2.72s |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 2.917 | 7.079 | 12.461 | 0.316 | 19.4 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 1.556 | 2.742 | 3.330 | 0.237 | 23.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 2.012 | 3.966 | 4.348 | 0.214 | 20.7 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 2.831 | 5.897 | 8.040 | 0.246 | 21.4 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 60 | 65 | 3.90 | aborted | failed:slow_convergence | - | - | 3.716 | 6.185 | 28.060 | 0.198 | 20.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.86s exceeded cutoff=1.84s |
| 60 | 70 | 4.20 | aborted | failed:slow_convergence | - | - | 2.427 | 5.720 | 22.155 | 0.240 | 21.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.76s exceeded cutoff=2.72s |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 2.066 | 3.290 | 4.711 | 0.235 | 20.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.04s exceeded cutoff=2.02s |
| 70 | 5 | 0.35 | success | feasible | 0.189 | 1.330 | 0.919 | 0.981 | 48.595 | 0.725 | 80 | none | - |
| 70 | 10 | 0.70 | success | feasible | 0.567 | 1.610 | 1.149 | 2.964 | 44.269 | 0.447 | 49.0 | none | - |
| 70 | 15 | 1.05 | success | feasible | 0.789 | 1.820 | 0.982 | 2.442 | 7.350 | 0.429 | 53.2 | none | - |
| 70 | 20 | 1.40 | aborted | failed:slow_convergence | - | - | 1.198 | 2.161 | 2.629 | 0.548 | 53.8 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 70 | 25 | 1.75 | aborted | failed:slow_convergence | - | - | 2.034 | 2.265 | 25.532 | 0.411 | 53.8 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 2.163 | 8.413 | 12.615 | 0.419 | 35.4 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 70 | 35 | 2.45 | aborted | failed:slow_convergence | - | - | 2.131 | 3.284 | 9.389 | 0.422 | 35.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 1.875 | 2.619 | 4.160 | 0.250 | 23.7 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 1.982 | 3.269 | 3.371 | 0.228 | 23.6 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 3.052 | 4.916 | 20.295 | 0.220 | 20.5 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 2.874 | 6.764 | 8.262 | 0.222 | 18.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 70 | 60 | 4.20 | aborted | failed:slow_convergence | - | - | 3.579 | 11.801 | 15.224 | 0.229 | 20.3 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 70 | 65 | 4.55 | aborted | failed:slow_convergence | - | - | 3.686 | 7.747 | 8.809 | 0.241 | 18.3 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 2.511 | 3.179 | 7.635 | 0.224 | 20.5 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 70 | 75 | 5.25 | aborted | failed:slow_convergence | - | - | 4.043 | 7.817 | 8.647 | 0.211 | 19.8 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 80 | 5 | 0.40 | aborted | failed:slow_convergence | - | - | 0.577 | 1.497 | 2.901 | 1.183 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 80 | 10 | 0.80 | success | feasible | 0.394 | 1.600 | 0.790 | 1.950 | 4.527 | 0.344 | 46.9 | none | - |
| 80 | 15 | 1.20 | success | feasible | 0.811 | 2 | 1.092 | 2.668 | 7.803 | 0.558 | 49.9 | none | - |
| 80 | 20 | 1.60 | aborted | failed:slow_convergence | - | - | 2.241 | 5.246 | 7.925 | 0.379 | 49.6 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 80 | 25 | 2 | aborted | failed:slow_convergence | - | - | 1.712 | 3.773 | 9.636 | 0.408 | 49.6 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 80 | 30 | 2.40 | aborted | failed:slow_convergence | - | - | 1.644 | 4.295 | 5.985 | 0.413 | 34.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 3.071 | 14.168 | 17.396 | 0.225 | 20.7 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 4.104 | 12.498 | 14.689 | 0.222 | 18.8 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 1.470 | 1.975 | 2.899 | 0.212 | 19.6 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 80 | 50 | 4 | aborted | failed:slow_convergence | - | - | 4.059 | 10.242 | 48.350 | 0.201 | 21.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.72s |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 2.401 | 5.196 | 5.826 | 0.244 | 18.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.08s exceeded cutoff=2.02s |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 3.073 | 5.901 | 14.615 | 0.198 | 19.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.08s exceeded cutoff=2.02s |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 4.329 | 12.502 | 32.057 | 0.191 | 16.5 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 80 | 70 | 5.60 | aborted | failed:slow_convergence | - | - | 4.548 | 5.182 | 35.610 | 0.236 | 16.3 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 80 | 75 | 6 | aborted | failed:slow_convergence | - | - | 4.085 | 7.676 | 10.934 | 0.169 | 18.7 | slow_convergence | early_abort_slow_convergence: sim_time=1.84s exceeded cutoff=1.84s |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 1.025 | 3.037 | 6.041 | 1.501 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.501m exceeded limit=1.500m |
| 90 | 10 | 0.90 | success | feasible | 0.750 | 2.070 | 0.866 | 1.570 | 3.591 | 0.422 | 69.2 | none | - |
| 90 | 15 | 1.35 | aborted | failed:slow_convergence | - | - | 1.030 | 1.874 | 2.687 | 0.566 | 46.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 90 | 20 | 1.80 | aborted | failed:slow_convergence | - | - | 1.519 | 3.796 | 6.783 | 0.379 | 46.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 90 | 25 | 2.25 | aborted | failed:slow_convergence | - | - | 1.340 | 2.263 | 2.901 | 0.388 | 32.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.07s exceeded cutoff=2.02s |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 4.002 | 16.512 | 19.325 | 0.274 | 21.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 90 | 35 | 3.15 | aborted | failed:slow_convergence | - | - | 2.749 | 4.675 | 9.426 | 0.230 | 13.2 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 90 | 40 | 3.60 | aborted | failed:slow_convergence | - | - | 2.246 | 4.722 | 6.405 | 0.217 | 17.3 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 90 | 45 | 4.05 | aborted | failed:slow_convergence | - | - | 2.148 | 3.542 | 4.014 | 0.197 | 18.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 90 | 50 | 4.50 | aborted | failed:slow_convergence | - | - | 3.804 | 8.958 | 13.196 | 0.241 | 17.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 90 | 55 | 4.95 | aborted | failed:slow_convergence | - | - | 5.025 | 14.150 | 18.043 | 0.206 | 16.9 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 4.552 | 10.568 | 21.268 | 0.193 | 17.5 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 90 | 65 | 5.85 | aborted | failed:slow_convergence | - | - | 6.889 | 28.302 | 30.708 | 0.170 | 13.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 90 | 70 | 6.30 | aborted | failed:slow_convergence | - | - | 4.672 | 9.265 | 18.284 | 0.201 | 17.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 90 | 75 | 6.75 | aborted | failed:slow_convergence | - | - | 5.051 | 9.332 | 24.859 | 0.224 | 13.7 | slow_convergence | early_abort_slow_convergence: sim_time=1.89s exceeded cutoff=1.84s |
| 100 | 5 | 0.50 | aborted | failed:slow_convergence | - | - | 1.479 | 6.676 | 8.434 | 1.463 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.90s exceeded cutoff=1.84s |
| 100 | 10 | 1 | aborted | failed:slow_convergence | - | - | 1.137 | 1.763 | 1.850 | 0.853 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=1.90s exceeded cutoff=1.84s |
| 100 | 15 | 1.50 | aborted | failed:slow_convergence | - | - | 1.243 | 2.023 | 7.739 | 0.506 | 47.9 | slow_convergence | early_abort_slow_convergence: sim_time=1.90s exceeded cutoff=1.84s |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 1.329 | 2.092 | 4.764 | 0.388 | 46.7 | slow_convergence | early_abort_slow_convergence: sim_time=1.90s exceeded cutoff=1.84s |
| 100 | 25 | 2.50 | aborted | failed:slow_convergence | - | - | 1.728 | 5.815 | 6.290 | 0.414 | 31.8 | slow_convergence | early_abort_slow_convergence: sim_time=1.90s exceeded cutoff=1.84s |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 1.936 | 3.223 | 4.483 | 0.210 | 22.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.90s exceeded cutoff=1.84s |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 2.583 | 5.912 | 10.769 | 0.209 | 16.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.02s |
| 100 | 40 | 4 | aborted | failed:slow_convergence | - | - | 2.979 | 5.328 | 11.683 | 0.228 | 17.6 | slow_convergence | early_abort_slow_convergence: sim_time=1.90s exceeded cutoff=1.84s |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 2.381 | 4.060 | 7.335 | 0.224 | 15.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.90s exceeded cutoff=1.84s |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 2.782 | 4.642 | 4.805 | 0.196 | 12.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.90s exceeded cutoff=1.84s |
| 100 | 55 | 5.50 | aborted | failed:slow_convergence | - | - | 4.372 | 7.978 | 36.697 | 0.204 | 15.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.10s exceeded cutoff=2.02s |
| 100 | 60 | 6 | aborted | failed:slow_convergence | - | - | 3.761 | 7.438 | 12.424 | 0.163 | 15.5 | slow_convergence | early_abort_slow_convergence: sim_time=1.90s exceeded cutoff=1.84s |
| 100 | 65 | 6.50 | aborted | failed:slow_convergence | - | - | 4.102 | 6.775 | 8.506 | 0.216 | 15.0 | slow_convergence | early_abort_slow_convergence: sim_time=1.90s exceeded cutoff=1.84s |
| 100 | 70 | 7 | aborted | failed:slow_convergence | - | - | 3.163 | 3.850 | 4.647 | 0.156 | 13.9 | slow_convergence | early_abort_slow_convergence: sim_time=1.90s exceeded cutoff=1.84s |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 7.920 | 22.470 | 34.129 | 0.216 | 14.1 | slow_convergence | early_abort_slow_convergence: sim_time=1.90s exceeded cutoff=1.84s |
