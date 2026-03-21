# Control-Interval Sweep Summary for 2 Pendulums

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 93 / 93 / 60
- Sweep mode: `single`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 60 ms / H=25
- Feasibility context: feasible
- Control interval: 60 ms, Horizon: 25 (1.50 s)
- Score: 0
- Convergence time: 2.160 s
- Avg / P95 / Max solve: 1.072 / 1.897 / 3.919 ms
- Cart max displacement: 0.777 m
- Max force: 39.8 N

## Why This Won

- Ranked from 60 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.

## Landscape Insights

- Best latency headroom row: 80 ms / H=10 with max solve time 2.842 ms.
- Smallest cart displacement among converged rows: 40 ms / H=15 with cart max 0.326 m.
- Feasible coverage is 0.400 of the explored grid; relaxed-feasible coverage is 0.400.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 60 ms / H=25 | feasible | 0 | 2.160 | 1.072 | 1.897 | 3.919 | 0.777 | 39.8 |
| 2 | 40 ms / H=35 | feasible | 0.017 | 2.240 | 1.780 | 4.159 | 16.556 | 0.862 | 39.4 |
| 3 | 50 ms / H=30 | feasible | 0.034 | 2.550 | 1.250 | 2.384 | 9.293 | 0.645 | 40.0 |
| 4 | 40 ms / H=40 | feasible | 0.051 | 2.560 | 1.837 | 4.064 | 12.631 | 0.958 | 40.0 |
| 5 | 30 ms / H=60 | feasible | 0.068 | 2.580 | 2.396 | 4.531 | 8.380 | 0.894 | 40 |
| 6 | 30 ms / H=65 | feasible | 0.085 | 2.610 | 2.542 | 4.695 | 8.835 | 0.944 | 40.0 |
| 7 | 20 ms / H=45 | feasible | 0.102 | 2.620 | 1.763 | 3.266 | 10.982 | 0.813 | 40 |
| 8 | 70 ms / H=20 | feasible | 0.127 | 2.660 | 0.865 | 1.493 | 4.057 | 0.710 | 38.0 |

## Failure / Exclusion Breakdown

- `failed_run`: 57
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 27
- `deadline_missed`: 6
- `feasible`: 60

## Best By Specialty

- Fastest convergence: 60 ms / H=25 (2.160 s)
- Lowest P95 solve time: 70 ms / H=20 (1.493 ms)
- Smallest cart displacement: 40 ms / H=15 (0.326 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=75 | deadline_missed | - | 2.860 | 5.417 | 0.890 |
| 20 | 20 ms / H=45 | feasible | 0.102 | 2.620 | 3.266 | 0.813 |
| 30 | 30 ms / H=60 | feasible | 0.068 | 2.580 | 4.531 | 0.894 |
| 40 | 40 ms / H=35 | feasible | 0.017 | 2.240 | 4.159 | 0.862 |
| 50 | 50 ms / H=30 | feasible | 0.034 | 2.550 | 2.384 | 0.645 |
| 60 | 60 ms / H=25 | feasible | 0 | 2.160 | 1.897 | 0.777 |
| 70 | 70 ms / H=20 | feasible | 0.127 | 2.660 | 1.493 | 0.710 |
| 80 | 80 ms / H=20 | feasible | 0.178 | 2.720 | 1.581 | 0.769 |
| 90 | 90 ms / H=20 | feasible | 0.153 | 2.700 | 1.695 | 0.985 |
| 100 | 100 ms / H=15 | feasible | 0.254 | 2.800 | 1.374 | 0.694 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 80 ms / H=10 | feasible | 0.390 | 2.880 | 0.849 | 0.759 |
| 15 | 40 ms / H=15 | feasible | 0.178 | 2.720 | 1.237 | 0.326 |
| 20 | 70 ms / H=20 | feasible | 0.127 | 2.660 | 1.493 | 0.710 |
| 25 | 60 ms / H=25 | feasible | 0 | 2.160 | 1.897 | 0.777 |
| 30 | 50 ms / H=30 | feasible | 0.034 | 2.550 | 2.384 | 0.645 |
| 35 | 40 ms / H=35 | feasible | 0.017 | 2.240 | 4.159 | 0.862 |
| 40 | 40 ms / H=40 | feasible | 0.051 | 2.560 | 4.064 | 0.958 |
| 45 | 20 ms / H=45 | feasible | 0.102 | 2.620 | 3.266 | 0.813 |
| 50 | 20 ms / H=50 | feasible | 0.297 | 2.820 | 3.329 | 0.981 |
| 55 | 40 ms / H=55 | feasible | 0.610 | 3.200 | 4.942 | 0.990 |
| 60 | 30 ms / H=60 | feasible | 0.068 | 2.580 | 4.531 | 0.894 |
| 65 | 30 ms / H=65 | feasible | 0.085 | 2.610 | 4.695 | 0.944 |
| 70 | 30 ms / H=70 | feasible | 0.525 | 3.090 | 4.771 | 0.973 |
| 75 | 30 ms / H=75 | feasible | 0.627 | 3.240 | 5.260 | 0.936 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:early_abort_slow_convergence | - | - | 0.781 | 2.149 | 18.264 | 1 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 10 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 0.949 | 2.349 | 13.208 | 0.871 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 15 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 1.007 | 2.370 | 13.158 | 0.886 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 20 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 1.231 | 2.633 | 58.370 | 1 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 25 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 1.461 | 3.351 | 47.613 | 1.000 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 30 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 1.556 | 3.267 | 43.293 | 289.327 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 35 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 1.565 | 3.315 | 30.309 | 1 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 40 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 1.672 | 3.891 | 32.142 | 1 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 45 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 1.733 | 3.208 | 70.037 | 1 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 50 | 0.50 | success | deadline_missed | - | 6.310 | 1.702 | 3.259 | 35.970 | 0.827 | 40 | none | - |
| 10 | 55 | 0.55 | success | deadline_missed | - | 3.790 | 1.918 | 3.713 | 20.525 | 0.999 | 40 | none | - |
| 10 | 60 | 0.60 | success | deadline_missed | - | 3.480 | 2.148 | 4.021 | 50.739 | 0.995 | 40 | none | - |
| 10 | 65 | 0.65 | success | deadline_missed | - | 3.280 | 2.376 | 4.278 | 12.823 | 0.973 | 40 | none | - |
| 10 | 70 | 0.70 | success | deadline_missed | - | 3.130 | 2.611 | 4.691 | 13.469 | 0.968 | 40.0 | none | - |
| 10 | 75 | 0.75 | success | deadline_missed | - | 2.860 | 2.952 | 5.417 | 58.711 | 0.890 | 40 | none | - |
| 20 | 5 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 0.289 | 0.584 | 9.445 | 0.910 | 39.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 10 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 0.453 | 0.997 | 5.152 | 628.979 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 15 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 0.718 | 1.370 | 8.723 | 479.344 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 20 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 0.812 | 1.520 | 4.048 | 1.000 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 25 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 1.075 | 1.879 | 10.864 | 0.926 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=6.80s exceeded cutoff=6.79s |
| 20 | 30 | 0.60 | success | feasible | 0.797 | 3.520 | 1.201 | 2.178 | 9.258 | 0.976 | 40 | none | - |
| 20 | 35 | 0.70 | success | feasible | 0.703 | 3.280 | 1.294 | 2.356 | 10.157 | 0.964 | 40 | none | - |
| 20 | 40 | 0.80 | success | feasible | 0.458 | 2.980 | 1.570 | 2.946 | 8.028 | 0.973 | 40 | none | - |
| 20 | 45 | 0.90 | success | feasible | 0.102 | 2.620 | 1.763 | 3.266 | 10.982 | 0.813 | 40 | none | - |
| 20 | 50 | 1 | success | feasible | 0.297 | 2.820 | 1.864 | 3.329 | 9.355 | 0.981 | 40 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.653 | 3.240 | 2.112 | 3.936 | 9.098 | 0.997 | 40 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.593 | 3.180 | 2.399 | 4.513 | 19.704 | 0.508 | 40 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.297 | 2.820 | 2.426 | 4.379 | 11.920 | 0.661 | 40.0 | none | - |
| 20 | 70 | 1.40 | aborted | failed:early_abort_slow_convergence | - | - | 3.266 | 5.571 | 20.704 | 0.992 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.64s exceeded cutoff=5.62s |
| 20 | 75 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 3.416 | 6.167 | 18.311 | 0.924 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.64s exceeded cutoff=5.62s |
| 30 | 5 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 0.276 | 0.535 | 0.805 | 0.990 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.64s exceeded cutoff=5.62s |
| 30 | 10 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 0.577 | 1.048 | 6.810 | 1.000 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.64s exceeded cutoff=5.62s |
| 30 | 15 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 0.679 | 1.401 | 1.870 | 0.924 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.64s exceeded cutoff=5.62s |
| 30 | 20 | 0.60 | success | feasible | 0.559 | 3.120 | 0.860 | 1.731 | 10.691 | 0.621 | 40 | none | - |
| 30 | 25 | 0.75 | success | feasible | 0.559 | 3.120 | 1.020 | 1.894 | 8.290 | 0.975 | 40 | none | - |
| 30 | 30 | 0.90 | success | feasible | 0.220 | 2.790 | 1.240 | 2.404 | 8.401 | 0.935 | 40 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.220 | 2.790 | 1.476 | 2.943 | 9.960 | 0.966 | 40.0 | none | - |
| 30 | 40 | 1.20 | success | feasible | 0.297 | 2.820 | 1.585 | 2.992 | 8.112 | 0.619 | 40.0 | none | - |
| 30 | 45 | 1.35 | success | feasible | 0.297 | 2.820 | 1.734 | 3.201 | 11.380 | 0.572 | 40 | none | - |
| 30 | 50 | 1.50 | success | track_limit_exceeded | - | 4.770 | 1.992 | 3.665 | 13.522 | 1 | 40 | none | - |
| 30 | 55 | 1.65 | success | track_limit_exceeded | - | 2.640 | 2.235 | 4.165 | 31.542 | 1 | 40.0 | none | - |
| 30 | 60 | 1.80 | success | feasible | 0.068 | 2.580 | 2.396 | 4.531 | 8.380 | 0.894 | 40 | none | - |
| 30 | 65 | 1.95 | success | feasible | 0.085 | 2.610 | 2.542 | 4.695 | 8.835 | 0.944 | 40.0 | none | - |
| 30 | 70 | 2.10 | success | feasible | 0.525 | 3.090 | 2.812 | 4.771 | 14.964 | 0.973 | 40 | none | - |
| 30 | 75 | 2.25 | success | feasible | 0.627 | 3.240 | 2.957 | 5.260 | 14.477 | 0.936 | 40 | none | - |
| 40 | 5 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 0.406 | 0.590 | 5.475 | 37.569 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.64s exceeded cutoff=5.62s |
| 40 | 10 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 0.497 | 0.830 | 5.867 | 0.880 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.64s exceeded cutoff=5.62s |
| 40 | 15 | 0.60 | success | feasible | 0.178 | 2.720 | 0.689 | 1.237 | 5.796 | 0.326 | 40 | none | - |
| 40 | 20 | 0.80 | success | feasible | 0.492 | 3.040 | 0.948 | 2.055 | 6.961 | 0.993 | 40 | none | - |
| 40 | 25 | 1 | success | feasible | 0.347 | 2.840 | 1.105 | 1.953 | 9.423 | 0.945 | 39.8 | none | - |
| 40 | 30 | 1.20 | success | feasible | 0.347 | 2.840 | 1.400 | 2.737 | 11.688 | 0.675 | 40.0 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.017 | 2.240 | 1.780 | 4.159 | 16.556 | 0.862 | 39.4 | none | - |
| 40 | 40 | 1.60 | success | feasible | 0.051 | 2.560 | 1.837 | 4.064 | 12.631 | 0.958 | 40.0 | none | - |
| 40 | 45 | 1.80 | success | track_limit_exceeded | - | 2.680 | 2.226 | 4.229 | 17.592 | 1.000 | 40.0 | none | - |
| 40 | 50 | 2 | success | feasible | 0.653 | 3.240 | 2.325 | 4.827 | 25.237 | 0.994 | 40.0 | none | - |
| 40 | 55 | 2.20 | success | feasible | 0.610 | 3.200 | 2.452 | 4.942 | 13.390 | 0.990 | 40.0 | none | - |
| 40 | 60 | 2.40 | success | track_limit_exceeded | - | 3.600 | 2.673 | 4.809 | 37.541 | 1.000 | 40 | none | - |
| 40 | 65 | 2.60 | success | feasible | 0.763 | 3.440 | 2.697 | 5.084 | 32.586 | 0.954 | 40.0 | none | - |
| 40 | 70 | 2.80 | success | feasible | 0.949 | 4.760 | 2.939 | 5.712 | 12.014 | 0.850 | 40 | none | - |
| 40 | 75 | 3 | success | feasible | 0.983 | 5 | 3.091 | 5.798 | 9.713 | 0.995 | 40.0 | none | - |
| 50 | 5 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 0.319 | 0.570 | 1.353 | 0.941 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.25s exceeded cutoff=5.24s |
| 50 | 10 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.625 | 1.243 | 8.280 | 32.221 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.25s exceeded cutoff=5.24s |
| 50 | 15 | 0.75 | success | feasible | 0.678 | 3.250 | 0.684 | 1.384 | 3.244 | 0.929 | 36.9 | none | - |
| 50 | 20 | 1 | success | track_limit_exceeded | - | 2.800 | 0.872 | 1.628 | 4.701 | 1.000 | 40.0 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.424 | 2.900 | 1.076 | 1.746 | 11.663 | 0.541 | 40 | none | - |
| 50 | 30 | 1.50 | success | feasible | 0.034 | 2.550 | 1.250 | 2.384 | 9.293 | 0.645 | 40.0 | none | - |
| 50 | 35 | 1.75 | success | track_limit_exceeded | - | 2.600 | 1.622 | 2.774 | 26.463 | 1.000 | 40.0 | none | - |
| 50 | 40 | 2 | success | feasible | 0.508 | 3.050 | 1.637 | 3.075 | 7.336 | 0.995 | 40 | none | - |
| 50 | 45 | 2.25 | success | track_limit_exceeded | - | 4.350 | 1.934 | 3.900 | 12.688 | 1 | 40.0 | none | - |
| 50 | 50 | 2.50 | success | feasible | 0.932 | 4.750 | 1.897 | 3.369 | 7.587 | 0.999 | 40.0 | none | - |
| 50 | 55 | 2.75 | success | feasible | 0.729 | 3.350 | 2.331 | 4.564 | 9.407 | 0.814 | 38.0 | none | - |
| 50 | 60 | 3 | success | feasible | 0.814 | 3.550 | 2.381 | 4.548 | 12.393 | 1 | 40 | none | - |
| 50 | 65 | 3.25 | success | track_limit_exceeded | - | 4.050 | 2.424 | 4.073 | 10.426 | 1 | 40 | none | - |
| 50 | 70 | 3.50 | success | track_limit_exceeded | - | 4.250 | 2.881 | 5.057 | 11.486 | 1.000 | 40.0 | none | - |
| 50 | 75 | 3.75 | success | track_limit_exceeded | - | 4.400 | 3.014 | 5.299 | 9.883 | 1 | 40 | none | - |
| 60 | 5 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 0.280 | 0.509 | 0.589 | 0.893 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.28s exceeded cutoff=5.24s |
| 60 | 10 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 0.570 | 1.284 | 3.435 | 140.988 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.28s exceeded cutoff=5.24s |
| 60 | 15 | 0.90 | success | feasible | 0.390 | 2.880 | 0.779 | 1.246 | 18.715 | 0.951 | 40 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.475 | 3 | 0.927 | 1.555 | 8.079 | 0.836 | 40.0 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0 | 2.160 | 1.072 | 1.897 | 3.919 | 0.777 | 39.8 | none | - |
| 60 | 30 | 1.80 | success | track_limit_exceeded | - | 2.700 | 1.232 | 2.207 | 6.967 | 1.000 | 40.0 | none | - |
| 60 | 35 | 2.10 | success | track_limit_exceeded | - | 3.060 | 1.347 | 2.374 | 3.092 | 1.000 | 39.0 | none | - |
| 60 | 40 | 2.40 | success | feasible | 0.559 | 3.120 | 1.657 | 2.853 | 5.428 | 0.997 | 40 | none | - |
| 60 | 45 | 2.70 | success | feasible | 0.847 | 3.660 | 1.761 | 2.962 | 5.770 | 0.996 | 40 | none | - |
| 60 | 50 | 3 | success | feasible | 0.831 | 3.600 | 2.061 | 3.685 | 6.522 | 0.987 | 40.0 | none | - |
| 60 | 55 | 3.30 | success | track_limit_exceeded | - | 4.200 | 2.168 | 4.256 | 7.327 | 1.000 | 40.0 | none | - |
| 60 | 60 | 3.60 | success | track_limit_exceeded | - | 4.380 | 2.418 | 4.393 | 7.386 | 1.000 | 40.0 | none | - |
| 60 | 65 | 3.90 | success | track_limit_exceeded | - | 4.800 | 2.669 | 4.729 | 10.061 | 1.000 | 39.1 | none | - |
| 60 | 70 | 4.20 | success | track_limit_exceeded | - | 4.920 | 2.943 | 4.948 | 10.369 | 1.000 | 40.0 | none | - |
| 60 | 75 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 2.945 | 4.817 | 5.934 | 1.000 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.16s |
| 70 | 5 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 0.295 | 0.516 | 0.834 | 1.000 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.18s exceeded cutoff=5.16s |
| 70 | 10 | 0.70 | success | feasible | 0.898 | 4.130 | 0.530 | 1.152 | 3.593 | 0.781 | 40 | none | - |
| 70 | 15 | 1.05 | success | track_limit_exceeded | - | 3.010 | 0.652 | 1.231 | 3.974 | 1.000 | 40.0 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.127 | 2.660 | 0.865 | 1.493 | 4.057 | 0.710 | 38.0 | none | - |
| 70 | 25 | 1.75 | success | feasible | 0.127 | 2.660 | 1.023 | 1.798 | 4.112 | 0.971 | 40.0 | none | - |
| 70 | 30 | 2.10 | success | feasible | 0.441 | 2.940 | 1.305 | 2.472 | 7.931 | 1.000 | 35.4 | none | - |
| 70 | 35 | 2.45 | success | feasible | 0.966 | 4.760 | 1.430 | 2.500 | 4.551 | 0.995 | 40 | none | - |
| 70 | 40 | 2.80 | success | feasible | 0.864 | 3.990 | 1.613 | 2.825 | 6.532 | 0.965 | 40.0 | none | - |
| 70 | 45 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 2.454 | 4.200 | 5.262 | 1.001 | 38.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.18s exceeded cutoff=5.16s |
| 70 | 50 | 3.50 | success | track_limit_exceeded | - | 4.480 | 2.113 | 3.895 | 9.809 | 1.000 | 36.6 | none | - |
| 70 | 55 | 3.85 | success | track_limit_exceeded | - | 4.690 | 2.212 | 3.986 | 9.334 | 1.000 | 40.0 | none | - |
| 70 | 60 | 4.20 | success | track_limit_exceeded | - | 5.040 | 2.361 | 3.846 | 5.451 | 1.000 | 40.0 | none | - |
| 70 | 65 | 4.55 | aborted | failed:early_abort_slow_convergence | - | - | 2.730 | 4.896 | 7.232 | 1.000 | 40.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.18s exceeded cutoff=5.16s |
| 70 | 70 | 4.90 | aborted | failed:early_abort_slow_convergence | - | - | 2.944 | 4.999 | 7.751 | 1.000 | 40.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.18s exceeded cutoff=5.16s |
| 70 | 75 | 5.25 | aborted | failed:early_abort_slow_convergence | - | - | 3.302 | 5.546 | 10.412 | 1.000 | 40.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.18s exceeded cutoff=5.16s |
| 80 | 5 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 0.357 | 0.717 | 4.090 | 0.861 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
| 80 | 10 | 0.80 | success | feasible | 0.390 | 2.880 | 0.503 | 0.849 | 2.842 | 0.759 | 40.0 | none | - |
| 80 | 15 | 1.20 | success | feasible | 0.746 | 3.360 | 0.680 | 1.116 | 3.995 | 0.946 | 37.5 | none | - |
| 80 | 20 | 1.60 | success | feasible | 0.178 | 2.720 | 0.894 | 1.581 | 4.208 | 0.769 | 39.2 | none | - |
| 80 | 25 | 2 | success | feasible | 0.390 | 2.880 | 1.148 | 2.367 | 4.598 | 1 | 39.4 | none | - |
| 80 | 30 | 2.40 | success | feasible | 0.703 | 3.280 | 1.326 | 2.747 | 5.539 | 0.996 | 40.0 | none | - |
| 80 | 35 | 2.80 | success | feasible | 0.881 | 4 | 1.490 | 2.774 | 7.564 | 1.000 | 40 | none | - |
| 80 | 40 | 3.20 | success | track_limit_exceeded | - | 4.320 | 1.579 | 2.862 | 7.834 | 1.000 | 40.0 | none | - |
| 80 | 45 | 3.60 | success | track_limit_exceeded | - | 4.560 | 1.837 | 3.424 | 6.416 | 1.000 | 40 | none | - |
| 80 | 50 | 4 | success | track_limit_exceeded | - | 4.960 | 2.089 | 3.476 | 10.116 | 1.000 | 40 | none | - |
| 80 | 55 | 4.40 | aborted | failed:early_abort_slow_convergence | - | - | 2.317 | 4.178 | 5.725 | 1.000 | 40.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
| 80 | 60 | 4.80 | aborted | failed:early_abort_slow_convergence | - | - | 2.520 | 4.395 | 5.061 | 1.000 | 40.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
| 80 | 65 | 5.20 | aborted | failed:early_abort_slow_convergence | - | - | 2.827 | 5.142 | 8.568 | 1.000 | 40.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
| 80 | 70 | 5.60 | aborted | failed:early_abort_slow_convergence | - | - | 2.996 | 5.387 | 6.764 | 1 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
| 80 | 75 | 6 | aborted | failed:early_abort_slow_convergence | - | - | 3.346 | 6.310 | 8.925 | 1.000 | 40.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
| 90 | 5 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 0.305 | 0.590 | 0.837 | 0.162 | 15.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.16s |
| 90 | 10 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 0.521 | 1.001 | 1.112 | 59.981 | 38.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.16s |
| 90 | 15 | 1.35 | success | feasible | 0.220 | 2.790 | 0.720 | 1.447 | 4.365 | 0.597 | 37.7 | none | - |
| 90 | 20 | 1.80 | success | feasible | 0.153 | 2.700 | 0.896 | 1.695 | 3.457 | 0.985 | 38.6 | none | - |
| 90 | 25 | 2.25 | success | track_limit_exceeded | - | 3.330 | 1.120 | 2.049 | 3.838 | 1 | 40.0 | none | - |
| 90 | 30 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 2.035 | 4.121 | 9.260 | 1.000 | 39.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.16s |
| 90 | 35 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 1.809 | 4.531 | 9.015 | 1.000 | 40.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.16s |
| 90 | 40 | 3.60 | success | track_limit_exceeded | - | 4.590 | 1.749 | 3.120 | 7.475 | 1 | 39.8 | none | - |
| 90 | 45 | 4.05 | success | track_limit_exceeded | - | 5.040 | 1.823 | 3.065 | 5.459 | 1.000 | 39.8 | none | - |
| 90 | 50 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 2.233 | 3.633 | 12.418 | 1.000 | 40.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.16s |
| 90 | 55 | 4.95 | aborted | failed:early_abort_slow_convergence | - | - | 2.438 | 4.861 | 8.003 | 1.000 | 39.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.16s |
| 90 | 60 | 5.40 | aborted | failed:early_abort_slow_convergence | - | - | 2.752 | 4.956 | 9.169 | 1.000 | 39.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.16s |
| 90 | 65 | 5.85 | aborted | failed:early_abort_slow_convergence | - | - | 4.572 | 8.172 | 9.091 | 1.002 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.16s |
| 90 | 70 | 6.30 | aborted | failed:early_abort_slow_convergence | - | - | 4.976 | 9.178 | 12.271 | 1.000 | 34.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.16s |
| 90 | 75 | 6.75 | aborted | failed:early_abort_slow_convergence | - | - | 3.187 | 5.183 | 5.981 | 1.000 | 36.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.22s exceeded cutoff=5.16s |
| 100 | 5 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.326 | 0.525 | 1.747 | 1.000 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
| 100 | 10 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 0.692 | 1.784 | 4.476 | 12.089 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
| 100 | 15 | 1.50 | success | feasible | 0.254 | 2.800 | 0.714 | 1.374 | 4.084 | 0.694 | 38.7 | none | - |
| 100 | 20 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 1.122 | 1.900 | 2.095 | 2.441 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
| 100 | 25 | 2.50 | success | feasible | 0.780 | 3.500 | 1.122 | 2.300 | 4.222 | 1.000 | 40 | none | - |
| 100 | 30 | 3 | success | feasible | 1 | 5.100 | 1.172 | 2.071 | 3.181 | 0.861 | 39.1 | none | - |
| 100 | 35 | 3.50 | success | feasible | 0.915 | 4.500 | 1.578 | 3.202 | 10.073 | 1.000 | 37.8 | none | - |
| 100 | 40 | 4 | success | track_limit_exceeded | - | 4.900 | 1.559 | 2.674 | 4.403 | 1.000 | 37.0 | none | - |
| 100 | 45 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 3.861 | 8.272 | 25.833 | 1.016 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
| 100 | 50 | 5 | aborted | failed:early_abort_slow_convergence | - | - | 3.438 | 6.579 | 10.520 | 1.001 | 40 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
| 100 | 55 | 5.50 | aborted | failed:early_abort_slow_convergence | - | - | 2.213 | 3.970 | 4.790 | 1.000 | 40.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
| 100 | 60 | 6 | aborted | failed:early_abort_slow_convergence | - | - | 2.948 | 7.178 | 10.508 | 1.000 | 37.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
| 100 | 65 | 6.50 | aborted | failed:early_abort_slow_convergence | - | - | 5.019 | 9.778 | 11.758 | 1.000 | 29.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
| 100 | 70 | 7 | aborted | failed:early_abort_slow_convergence | - | - | 3.147 | 5.911 | 6.517 | 1.000 | 35.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
| 100 | 75 | 7.50 | aborted | failed:early_abort_slow_convergence | - | - | 5.867 | 8.858 | 15.246 | 1.000 | 33.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.20s exceeded cutoff=5.16s |
