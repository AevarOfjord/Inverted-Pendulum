# Control-Interval Sweep Summary for 1 Pendulum

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 102 / 102 / 64
- Sweep mode: `single`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 100 ms / H=15
- Feasibility context: feasible
- Control interval: 100 ms, Horizon: 15 (1.50 s)
- Score: 0
- Convergence time: 2.700 s
- Avg / P95 / Max solve: 0.551 / 0.939 / 6.111 ms
- Cart max displacement: 0.800 m
- Max force: 30.0 N

## Why This Won

- Ranked from 64 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 100 ms / H=5 with max solve time 0.894 ms.
- Smallest cart displacement among converged rows: 100 ms / H=10 with cart max 0.370 m.
- Feasible coverage is 0.427 of the explored grid; relaxed-feasible coverage is 0.427.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 100 ms / H=15 | feasible | 0 | 2.700 | 0.551 | 0.939 | 6.111 | 0.800 | 30.0 |
| 2 | 100 ms / H=10 | feasible | 0.016 | 3 | 0.374 | 0.767 | 2.193 | 0.370 | 30 |
| 3 | 90 ms / H=15 | feasible | 0.032 | 3.150 | 0.488 | 0.884 | 2.880 | 0.689 | 30 |
| 4 | 50 ms / H=30 | feasible | 0.056 | 3.300 | 0.796 | 1.366 | 8.187 | 0.800 | 30 |
| 5 | 100 ms / H=5 | feasible | 0.056 | 3.300 | 0.226 | 0.440 | 0.894 | 0.490 | 29.7 |
| 6 | 70 ms / H=20 | feasible | 0.079 | 3.360 | 0.616 | 1.226 | 4.898 | 0.695 | 30 |
| 7 | 20 ms / H=75 | feasible | 0.103 | 3.420 | 1.711 | 3.111 | 7.817 | 0.785 | 30 |
| 8 | 60 ms / H=20 | feasible | 0.103 | 3.420 | 0.519 | 0.971 | 4.331 | 0.502 | 30 |

## Failure / Exclusion Breakdown

- `failed_run`: 48
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 33
- `deadline_missed`: 5
- `feasible`: 64

## Best By Specialty

- Fastest convergence: 100 ms / H=15 (2.700 s)
- Lowest P95 solve time: 100 ms / H=5 (0.440 ms)
- Smallest cart displacement: 100 ms / H=10 (0.370 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=70 | feasible | 0.333 | 3.650 | 2.808 | 0.800 |
| 20 | 20 ms / H=75 | feasible | 0.103 | 3.420 | 3.111 | 0.785 |
| 30 | 30 ms / H=40 | feasible | 0.238 | 3.570 | 1.575 | 0.467 |
| 40 | 40 ms / H=35 | feasible | 0.135 | 3.440 | 1.803 | 0.690 |
| 50 | 50 ms / H=30 | feasible | 0.056 | 3.300 | 1.366 | 0.800 |
| 60 | 60 ms / H=20 | feasible | 0.103 | 3.420 | 0.971 | 0.502 |
| 70 | 70 ms / H=20 | feasible | 0.079 | 3.360 | 1.226 | 0.695 |
| 80 | 80 ms / H=15 | feasible | 0.135 | 3.440 | 0.964 | 0.462 |
| 90 | 90 ms / H=15 | feasible | 0.032 | 3.150 | 0.884 | 0.689 |
| 100 | 100 ms / H=15 | feasible | 0 | 2.700 | 0.939 | 0.800 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 100 ms / H=5 | feasible | 0.056 | 3.300 | 0.440 | 0.490 |
| 10 | 100 ms / H=10 | feasible | 0.016 | 3 | 0.767 | 0.370 |
| 15 | 100 ms / H=15 | feasible | 0 | 2.700 | 0.939 | 0.800 |
| 20 | 70 ms / H=20 | feasible | 0.079 | 3.360 | 1.226 | 0.695 |
| 25 | 50 ms / H=25 | feasible | 0.159 | 3.450 | 1.120 | 0.531 |
| 30 | 50 ms / H=30 | feasible | 0.056 | 3.300 | 1.366 | 0.800 |
| 35 | 40 ms / H=35 | feasible | 0.135 | 3.440 | 1.803 | 0.690 |
| 40 | 30 ms / H=40 | feasible | 0.238 | 3.570 | 1.575 | 0.467 |
| 45 | 20 ms / H=45 | feasible | 0.476 | 3.740 | 2.622 | 0.779 |
| 50 | 20 ms / H=50 | feasible | 0.444 | 3.700 | 2.239 | 0.677 |
| 55 | 20 ms / H=55 | feasible | 0.302 | 3.620 | 2.413 | 0.557 |
| 60 | 20 ms / H=60 | feasible | 0.206 | 3.540 | 2.763 | 0.462 |
| 65 | 20 ms / H=65 | feasible | 0.190 | 3.500 | 2.656 | 0.564 |
| 70 | 20 ms / H=70 | feasible | 0.175 | 3.460 | 3.094 | 0.681 |
| 75 | 20 ms / H=75 | feasible | 0.103 | 3.420 | 3.111 | 0.785 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:early_abort_slow_convergence | - | - | 0.629 | 1.488 | 28.322 | 0.787 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 10 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 0.684 | 1.664 | 18.685 | 0.784 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 15 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 0.781 | 1.796 | 16.923 | 0.780 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 20 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 0.794 | 1.781 | 18.317 | 0.745 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 25 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 1.003 | 2.140 | 27.681 | 0.800 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 30 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 1.147 | 2.372 | 48.955 | 0.800 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 35 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 1.167 | 2.248 | 31.979 | 0.800 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 40 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 1.481 | 3.065 | 42.906 | 0.800 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 45 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 1.305 | 2.757 | 50.521 | 0.800 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 50 | 0.50 | success | deadline_missed | - | 4.450 | 1.122 | 2.299 | 16.877 | 0.800 | 30 | none | - |
| 10 | 55 | 0.55 | success | deadline_missed | - | 4.030 | 1.202 | 2.331 | 10.648 | 0.800 | 30 | none | - |
| 10 | 60 | 0.60 | success | feasible | 0.603 | 3.820 | 1.278 | 2.391 | 9.015 | 0.800 | 30 | none | - |
| 10 | 65 | 0.65 | success | feasible | 0.421 | 3.690 | 1.447 | 2.956 | 7.316 | 0.800 | 30 | none | - |
| 10 | 70 | 0.70 | success | feasible | 0.333 | 3.650 | 1.508 | 2.808 | 7.850 | 0.800 | 30 | none | - |
| 10 | 75 | 0.75 | success | deadline_missed | - | 3.630 | 1.642 | 3.080 | 13.009 | 0.800 | 30 | none | - |
| 20 | 5 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 0.174 | 0.352 | 2.430 | 0.781 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 10 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 0.298 | 0.592 | 2.224 | 0.772 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 15 | 0.30 | success | feasible | 1 | 7.300 | 0.425 | 0.854 | 3.447 | 0.571 | 30 | none | - |
| 20 | 20 | 0.40 | success | feasible | 0.825 | 4.900 | 0.500 | 0.990 | 2.979 | 0.799 | 30 | none | - |
| 20 | 25 | 0.50 | success | feasible | 0.690 | 4 | 0.576 | 1.048 | 2.373 | 0.779 | 30 | none | - |
| 20 | 30 | 0.60 | success | feasible | 0.548 | 3.780 | 0.813 | 1.490 | 12.608 | 0.800 | 30 | none | - |
| 20 | 35 | 0.70 | success | feasible | 0.317 | 3.640 | 0.834 | 1.517 | 8.781 | 0.800 | 30 | none | - |
| 20 | 40 | 0.80 | success | feasible | 0.397 | 3.680 | 0.956 | 1.842 | 4.463 | 0.800 | 30 | none | - |
| 20 | 45 | 0.90 | success | feasible | 0.476 | 3.740 | 1.196 | 2.622 | 15.660 | 0.779 | 30 | none | - |
| 20 | 50 | 1 | success | feasible | 0.444 | 3.700 | 1.160 | 2.239 | 5.052 | 0.677 | 30 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.302 | 3.620 | 1.273 | 2.413 | 9.321 | 0.557 | 30 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.206 | 3.540 | 1.431 | 2.763 | 8.370 | 0.462 | 30 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.190 | 3.500 | 1.482 | 2.656 | 7.867 | 0.564 | 30 | none | - |
| 20 | 70 | 1.40 | success | feasible | 0.175 | 3.460 | 1.590 | 3.094 | 7.333 | 0.681 | 30 | none | - |
| 20 | 75 | 1.50 | success | feasible | 0.103 | 3.420 | 1.711 | 3.111 | 7.817 | 0.785 | 30 | none | - |
| 30 | 5 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 0.210 | 0.451 | 1.880 | 0.789 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.66s exceeded cutoff=6.63s |
| 30 | 10 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 0.329 | 0.726 | 1.600 | 196.459 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.66s exceeded cutoff=6.63s |
| 30 | 15 | 0.45 | success | feasible | 0.714 | 4.140 | 0.420 | 0.781 | 3.169 | 0.692 | 30 | none | - |
| 30 | 20 | 0.60 | success | feasible | 0.373 | 3.660 | 0.470 | 0.898 | 3.390 | 0.772 | 30 | none | - |
| 30 | 25 | 0.75 | success | deadline_missed | - | 3.690 | 0.680 | 1.137 | 32.842 | 0.800 | 30 | none | - |
| 30 | 30 | 0.90 | success | feasible | 0.524 | 3.780 | 0.721 | 1.280 | 6.456 | 0.789 | 30 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.421 | 3.690 | 0.938 | 1.784 | 19.150 | 0.614 | 30 | none | - |
| 30 | 40 | 1.20 | success | feasible | 0.238 | 3.570 | 0.898 | 1.575 | 11.111 | 0.467 | 30 | none | - |
| 30 | 45 | 1.35 | success | deadline_missed | - | 3.210 | 1.123 | 1.953 | 31.016 | 0.649 | 30 | none | - |
| 30 | 50 | 1.50 | success | track_limit_exceeded | - | 3.480 | 1.212 | 2.096 | 7.476 | 0.800 | 30 | none | - |
| 30 | 55 | 1.65 | success | feasible | 0.492 | 3.750 | 1.370 | 2.459 | 9.914 | 0.800 | 30 | none | - |
| 30 | 60 | 1.80 | success | feasible | 0.667 | 3.990 | 1.373 | 2.482 | 8.417 | 0.800 | 30 | none | - |
| 30 | 65 | 1.95 | success | track_limit_exceeded | - | 4.260 | 1.463 | 2.629 | 7.641 | 0.800 | 30 | none | - |
| 30 | 70 | 2.10 | success | feasible | 0.746 | 4.470 | 1.706 | 3.121 | 19.343 | 0.800 | 30 | none | - |
| 30 | 75 | 2.25 | success | feasible | 0.778 | 4.680 | 1.782 | 3.252 | 10.804 | 0.800 | 30 | none | - |
| 40 | 5 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 0.164 | 0.350 | 0.902 | 0.800 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.44s exceeded cutoff=6.42s |
| 40 | 10 | 0.40 | success | feasible | 0.984 | 5.640 | 0.352 | 0.709 | 4.803 | 0.800 | 30 | none | - |
| 40 | 15 | 0.60 | success | feasible | 0.619 | 3.840 | 0.487 | 0.987 | 3.965 | 0.800 | 30 | none | - |
| 40 | 20 | 0.80 | success | track_limit_exceeded | - | 3.720 | 0.572 | 1.103 | 4.549 | 0.800 | 30 | none | - |
| 40 | 25 | 1 | success | feasible | 0.460 | 3.720 | 0.628 | 1.126 | 4.570 | 0.684 | 30 | none | - |
| 40 | 30 | 1.20 | success | feasible | 0.222 | 3.560 | 0.838 | 1.473 | 11.479 | 0.449 | 30 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.135 | 3.440 | 0.859 | 1.803 | 9.537 | 0.690 | 30 | none | - |
| 40 | 40 | 1.60 | success | track_limit_exceeded | - | 3.640 | 0.979 | 1.734 | 5.112 | 0.800 | 30 | none | - |
| 40 | 45 | 1.80 | success | feasible | 0.643 | 3.960 | 1.075 | 2.094 | 4.404 | 0.800 | 30 | none | - |
| 40 | 50 | 2 | success | track_limit_exceeded | - | 4.320 | 1.165 | 2.062 | 8.022 | 0.800 | 30 | none | - |
| 40 | 55 | 2.20 | success | track_limit_exceeded | - | 4.600 | 1.375 | 2.456 | 9.359 | 0.800 | 30 | none | - |
| 40 | 60 | 2.40 | success | feasible | 0.802 | 4.880 | 1.449 | 2.622 | 11.932 | 0.800 | 30 | none | - |
| 40 | 65 | 2.60 | success | feasible | 0.897 | 5.120 | 1.592 | 2.954 | 14.988 | 0.800 | 30 | none | - |
| 40 | 70 | 2.80 | success | feasible | 0.937 | 5.320 | 1.618 | 2.951 | 6.650 | 0.800 | 30 | none | - |
| 40 | 75 | 3 | success | feasible | 0.968 | 5.520 | 1.743 | 2.928 | 10.068 | 0.800 | 30 | none | - |
| 50 | 5 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 0.223 | 0.456 | 0.733 | 0.800 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.25s exceeded cutoff=6.21s |
| 50 | 10 | 0.50 | success | feasible | 0.579 | 3.800 | 0.310 | 0.616 | 2.260 | 0.642 | 30 | none | - |
| 50 | 15 | 0.75 | success | feasible | 0.349 | 3.650 | 0.387 | 0.783 | 1.440 | 0.800 | 30 | none | - |
| 50 | 20 | 1 | success | feasible | 0.286 | 3.600 | 0.503 | 0.900 | 2.713 | 0.637 | 30 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.159 | 3.450 | 0.642 | 1.120 | 3.194 | 0.531 | 30 | none | - |
| 50 | 30 | 1.50 | success | feasible | 0.056 | 3.300 | 0.796 | 1.366 | 8.187 | 0.800 | 30 | none | - |
| 50 | 35 | 1.75 | success | feasible | 0.579 | 3.800 | 0.874 | 1.475 | 2.860 | 0.800 | 30 | none | - |
| 50 | 40 | 2 | success | track_limit_exceeded | - | 4.200 | 0.968 | 1.640 | 8.620 | 0.800 | 30 | none | - |
| 50 | 45 | 2.25 | success | track_limit_exceeded | - | 4.650 | 1.111 | 2.036 | 5.132 | 0.800 | 30 | none | - |
| 50 | 50 | 2.50 | success | track_limit_exceeded | - | 4.900 | 1.187 | 2.186 | 3.373 | 0.800 | 30.0 | none | - |
| 50 | 55 | 2.75 | success | track_limit_exceeded | - | 5.100 | 1.283 | 2.069 | 6.321 | 0.800 | 30 | none | - |
| 50 | 60 | 3 | success | track_limit_exceeded | - | 5.400 | 1.366 | 2.329 | 3.758 | 0.800 | 30 | none | - |
| 50 | 65 | 3.25 | success | track_limit_exceeded | - | 5.700 | 1.529 | 2.616 | 5.570 | 0.800 | 30 | none | - |
| 50 | 70 | 3.50 | success | track_limit_exceeded | - | 5.950 | 1.693 | 3.022 | 12.281 | 0.800 | 30.0 | none | - |
| 50 | 75 | 3.75 | aborted | failed:early_abort_slow_convergence | - | - | 1.815 | 3.008 | 4.335 | 0.800 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.25s exceeded cutoff=6.21s |
| 60 | 5 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 0.203 | 0.367 | 0.574 | 0.800 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.24s exceeded cutoff=6.21s |
| 60 | 10 | 0.60 | success | feasible | 0.270 | 3.600 | 0.312 | 0.613 | 2.654 | 0.690 | 30 | none | - |
| 60 | 15 | 0.90 | success | feasible | 0.373 | 3.660 | 0.426 | 0.736 | 2.375 | 0.710 | 30.0 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.103 | 3.420 | 0.519 | 0.971 | 4.331 | 0.502 | 30 | none | - |
| 60 | 25 | 1.50 | success | track_limit_exceeded | - | 3.300 | 0.670 | 1.329 | 4.024 | 0.800 | 30 | none | - |
| 60 | 30 | 1.80 | success | track_limit_exceeded | - | 3.840 | 0.732 | 1.298 | 4.923 | 0.800 | 30 | none | - |
| 60 | 35 | 2.10 | success | track_limit_exceeded | - | 4.500 | 1.038 | 1.810 | 9.330 | 0.800 | 30 | none | - |
| 60 | 40 | 2.40 | success | feasible | 0.841 | 4.920 | 1.089 | 2.212 | 14.859 | 0.800 | 30 | none | - |
| 60 | 45 | 2.70 | success | feasible | 0.873 | 5.100 | 1.236 | 2.449 | 12.176 | 0.800 | 30 | none | - |
| 60 | 50 | 3 | success | track_limit_exceeded | - | 5.340 | 1.302 | 2.356 | 11.223 | 0.800 | 30 | none | - |
| 60 | 55 | 3.30 | success | track_limit_exceeded | - | 5.760 | 1.499 | 2.894 | 13.471 | 0.800 | 30 | none | - |
| 60 | 60 | 3.60 | success | track_limit_exceeded | - | 6.120 | 1.641 | 3.726 | 13.152 | 0.800 | 30 | none | - |
| 60 | 65 | 3.90 | aborted | failed:early_abort_slow_convergence | - | - | 1.654 | 2.687 | 7.931 | 0.800 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.24s exceeded cutoff=6.21s |
| 60 | 70 | 4.20 | aborted | failed:early_abort_slow_convergence | - | - | 1.716 | 2.946 | 5.695 | 0.800 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.24s exceeded cutoff=6.21s |
| 60 | 75 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 2.100 | 3.840 | 6.892 | 0.800 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.24s exceeded cutoff=6.21s |
| 70 | 5 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 0.271 | 0.473 | 2.730 | 0.704 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.23s exceeded cutoff=6.21s |
| 70 | 10 | 0.70 | success | feasible | 0.548 | 3.780 | 0.421 | 1.002 | 8.080 | 0.800 | 30 | none | - |
| 70 | 15 | 1.05 | success | feasible | 0.254 | 3.570 | 0.551 | 1.142 | 8.137 | 0.548 | 30 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.079 | 3.360 | 0.616 | 1.226 | 4.898 | 0.695 | 30 | none | - |
| 70 | 25 | 1.75 | success | track_limit_exceeded | - | 3.780 | 0.756 | 1.538 | 7.867 | 0.800 | 30.0 | none | - |
| 70 | 30 | 2.10 | success | feasible | 0.762 | 4.480 | 0.870 | 1.930 | 4.874 | 0.800 | 30 | none | - |
| 70 | 35 | 2.45 | success | feasible | 0.857 | 5.040 | 1.179 | 2.171 | 39.335 | 0.800 | 30 | none | - |
| 70 | 40 | 2.80 | success | feasible | 0.921 | 5.180 | 1.655 | 3.997 | 44.356 | 0.800 | 30 | none | - |
| 70 | 45 | 3.15 | success | track_limit_exceeded | - | 5.530 | 1.755 | 3.221 | 33.004 | 0.800 | 30 | none | - |
| 70 | 50 | 3.50 | success | track_limit_exceeded | - | 5.950 | 2.183 | 4.647 | 53.002 | 0.800 | 30 | none | - |
| 70 | 55 | 3.85 | success | track_limit_exceeded | - | 6.230 | 1.813 | 4.125 | 16.362 | 0.800 | 30 | none | - |
| 70 | 60 | 4.20 | success | track_limit_exceeded | - | 5.460 | 2.475 | 4.728 | 71.846 | 0.829 | 30.0 | none | - |
| 70 | 65 | 4.55 | aborted | failed:early_abort_slow_convergence | - | - | 3.164 | 9.959 | 20.254 | 0.800 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.23s exceeded cutoff=6.21s |
| 70 | 70 | 4.90 | aborted | failed:early_abort_slow_convergence | - | - | 2.939 | 6.734 | 18.362 | 0.800 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.23s exceeded cutoff=6.21s |
| 70 | 75 | 5.25 | aborted | failed:early_abort_slow_convergence | - | - | 3.078 | 8.460 | 20.568 | 0.800 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.23s exceeded cutoff=6.21s |
| 80 | 5 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 0.291 | 0.561 | 1.668 | 0.804 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.24s exceeded cutoff=6.21s |
| 80 | 10 | 0.80 | success | feasible | 0.508 | 3.760 | 0.364 | 0.627 | 4.137 | 0.800 | 30 | none | - |
| 80 | 15 | 1.20 | success | feasible | 0.135 | 3.440 | 0.507 | 0.964 | 5.457 | 0.462 | 30 | none | - |
| 80 | 20 | 1.60 | success | track_limit_exceeded | - | 3.520 | 0.548 | 0.974 | 3.043 | 0.800 | 30.0 | none | - |
| 80 | 25 | 2 | success | track_limit_exceeded | - | 4.080 | 0.781 | 1.280 | 6.654 | 0.800 | 30 | none | - |
| 80 | 30 | 2.40 | success | feasible | 0.802 | 4.880 | 0.811 | 1.353 | 6.386 | 0.800 | 30 | none | - |
| 80 | 35 | 2.80 | success | feasible | 0.897 | 5.120 | 0.954 | 1.990 | 7.142 | 0.800 | 30 | none | - |
| 80 | 40 | 3.20 | success | track_limit_exceeded | - | 5.600 | 1.109 | 2.213 | 7.814 | 0.800 | 30 | none | - |
| 80 | 45 | 3.60 | success | track_limit_exceeded | - | 6 | 1.212 | 2.030 | 4.589 | 0.800 | 30.0 | none | - |
| 80 | 50 | 4 | aborted | failed:early_abort_slow_convergence | - | - | 1.458 | 2.684 | 5.895 | 0.800 | 30.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.24s exceeded cutoff=6.21s |
| 80 | 55 | 4.40 | aborted | failed:early_abort_slow_convergence | - | - | 1.463 | 2.257 | 4.655 | 0.800 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.24s exceeded cutoff=6.21s |
| 80 | 60 | 4.80 | aborted | failed:early_abort_slow_convergence | - | - | 1.544 | 2.365 | 3.270 | 0.800 | 30.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.24s exceeded cutoff=6.21s |
| 80 | 65 | 5.20 | aborted | failed:early_abort_slow_convergence | - | - | 2.051 | 3.947 | 7.396 | 0.800 | 30.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.24s exceeded cutoff=6.21s |
| 80 | 70 | 5.60 | aborted | failed:early_abort_slow_convergence | - | - | 2.092 | 3.646 | 8.893 | 0.800 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.24s exceeded cutoff=6.21s |
| 80 | 75 | 6 | aborted | failed:early_abort_slow_convergence | - | - | 2.102 | 4.492 | 7.764 | 0.800 | 30.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.24s exceeded cutoff=6.21s |
| 90 | 5 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 0.262 | 0.689 | 1.566 | 0.800 | 30 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.30s exceeded cutoff=6.21s |
| 90 | 10 | 0.90 | success | feasible | 0.643 | 3.960 | 0.357 | 0.744 | 1.867 | 0.800 | 30 | none | - |
| 90 | 15 | 1.35 | success | feasible | 0.032 | 3.150 | 0.488 | 0.884 | 2.880 | 0.689 | 30 | none | - |
| 90 | 20 | 1.80 | success | track_limit_exceeded | - | 3.690 | 0.560 | 1.024 | 4.233 | 0.800 | 30 | none | - |
| 90 | 25 | 2.25 | success | track_limit_exceeded | - | 4.500 | 0.675 | 1.210 | 2.639 | 0.800 | 30 | none | - |
| 90 | 30 | 2.70 | success | track_limit_exceeded | - | 4.950 | 0.823 | 1.433 | 3.422 | 0.800 | 30 | none | - |
| 90 | 35 | 3.15 | success | feasible | 0.952 | 5.490 | 0.939 | 1.704 | 4.878 | 0.800 | 30.0 | none | - |
| 90 | 40 | 3.60 | success | track_limit_exceeded | - | 5.940 | 0.985 | 1.815 | 3.181 | 0.800 | 30.0 | none | - |
| 90 | 45 | 4.05 | aborted | failed:early_abort_slow_convergence | - | - | 1.168 | 1.868 | 3.580 | 0.800 | 30.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.21s exceeded cutoff=6.15s |
| 90 | 50 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 1.491 | 3.386 | 8.055 | 0.800 | 30.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.21s exceeded cutoff=6.15s |
| 90 | 55 | 4.95 | aborted | failed:early_abort_slow_convergence | - | - | 1.598 | 2.901 | 5.119 | 0.800 | 30.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.21s exceeded cutoff=6.15s |
| 90 | 60 | 5.40 | aborted | failed:early_abort_slow_convergence | - | - | 1.390 | 2.268 | 2.901 | 0.800 | 30.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.21s exceeded cutoff=6.15s |
| 90 | 65 | 5.85 | aborted | failed:early_abort_slow_convergence | - | - | 2.018 | 4.188 | 10.743 | 0.800 | 30.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.21s exceeded cutoff=6.15s |
| 90 | 70 | 6.30 | aborted | failed:early_abort_slow_convergence | - | - | 1.924 | 3.852 | 5.287 | 0.800 | 27.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.21s exceeded cutoff=6.15s |
| 90 | 75 | 6.75 | aborted | failed:early_abort_slow_convergence | - | - | 1.938 | 3.134 | 6.473 | 0.800 | 27.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.21s exceeded cutoff=6.15s |
| 100 | 5 | 0.50 | success | feasible | 0.056 | 3.300 | 0.226 | 0.440 | 0.894 | 0.490 | 29.7 | none | - |
| 100 | 10 | 1 | success | feasible | 0.016 | 3 | 0.374 | 0.767 | 2.193 | 0.370 | 30 | none | - |
| 100 | 15 | 1.50 | success | feasible | 0 | 2.700 | 0.551 | 0.939 | 6.111 | 0.800 | 30.0 | none | - |
| 100 | 20 | 2 | success | feasible | 0.690 | 4 | 0.700 | 1.386 | 5.651 | 0.800 | 30.0 | none | - |
| 100 | 25 | 2.50 | success | track_limit_exceeded | - | 3.800 | 1.406 | 1.897 | 83.896 | 0.800 | 30.0 | none | - |
| 100 | 30 | 3 | success | feasible | 0.730 | 4.300 | 1.166 | 2.236 | 29.704 | 0.800 | 30.0 | none | - |
| 100 | 35 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 1.103 | 1.992 | 8.835 | 0.797 | 30.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.20s exceeded cutoff=6.15s |
| 100 | 40 | 4 | aborted | failed:early_abort_slow_convergence | - | - | 1.797 | 5.771 | 9.335 | 0.800 | 30.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.80s exceeded cutoff=5.70s |
| 100 | 45 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 1.940 | 6.592 | 8.189 | 0.800 | 30.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.80s exceeded cutoff=5.70s |
| 100 | 50 | 5 | aborted | failed:early_abort_slow_convergence | - | - | 2.059 | 5.031 | 10.413 | 0.800 | 24.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.80s exceeded cutoff=5.70s |
| 100 | 55 | 5.50 | aborted | failed:early_abort_slow_convergence | - | - | 1.979 | 4.347 | 10.874 | 0.800 | 24.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.80s exceeded cutoff=5.70s |
| 100 | 60 | 6 | aborted | failed:early_abort_slow_convergence | - | - | 1.879 | 4.315 | 4.764 | 0.800 | 23.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.80s exceeded cutoff=5.70s |
| 100 | 65 | 6.50 | aborted | failed:early_abort_slow_convergence | - | - | 2.165 | 4.595 | 8.952 | 0.800 | 23.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.80s exceeded cutoff=5.70s |
| 100 | 70 | 7 | aborted | failed:early_abort_slow_convergence | - | - | 1.819 | 3.426 | 4.603 | 0.800 | 24.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.80s exceeded cutoff=5.70s |
| 100 | 75 | 7.50 | aborted | failed:early_abort_slow_convergence | - | - | 1.842 | 3.006 | 6.721 | 0.800 | 24.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.80s exceeded cutoff=5.70s |
