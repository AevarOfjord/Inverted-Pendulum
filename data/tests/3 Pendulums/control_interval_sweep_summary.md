# Control-Interval Sweep Summary for 3 Pendulums

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 26 / 26 / 20
- Sweep mode: `single`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 50 ms / H=30
- Feasibility context: feasible
- Control interval: 50 ms, Horizon: 30 (1.50 s)
- Score: 0
- Convergence time: 2.350 s
- Avg / P95 / Max solve: 2.192 / 3.557 / 9.059 ms
- Cart max displacement: 0.639 m
- Max force: 45.5 N

## Why This Won

- Ranked from 20 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 90 ms / H=25 with max solve time 4.972 ms.
- Smallest cart displacement among converged rows: 10 ms / H=70 with cart max 0.502 m.
- Feasible coverage is 0.133 of the explored grid; relaxed-feasible coverage is 0.133.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 ms / H=30 | feasible | 0 | 2.350 | 2.192 | 3.557 | 9.059 | 0.639 | 45.5 |
| 2 | 20 ms / H=55 | feasible | 0.053 | 2.440 | 3.646 | 6.154 | 10.450 | 1.133 | 50 |
| 3 | 50 ms / H=35 | feasible | 0.105 | 2.450 | 2.476 | 4.159 | 6.595 | 0.926 | 48.4 |
| 4 | 30 ms / H=35 | feasible | 0.158 | 2.520 | 2.407 | 4.048 | 26.631 | 1.197 | 50 |
| 5 | 20 ms / H=65 | feasible | 0.211 | 2.540 | 4.250 | 7.183 | 13.638 | 0.542 | 50 |
| 6 | 80 ms / H=25 | feasible | 0.263 | 2.560 | 2.022 | 3.803 | 10.235 | 1.164 | 39.4 |
| 7 | 20 ms / H=75 | feasible | 0.316 | 2.620 | 4.876 | 8.219 | 13.318 | 0.746 | 50.0 |
| 8 | 40 ms / H=35 | feasible | 0.368 | 2.680 | 2.453 | 4.001 | 9.926 | 0.619 | 48.9 |

## Failure / Exclusion Breakdown

- `failed_run`: 124
- `nonfinite_convergence`: 0
- `incomplete_hold`: 1
- `track_limit_exceeded`: 3
- `deadline_missed`: 2
- `feasible`: 20

## Best By Specialty

- Fastest convergence: 50 ms / H=30 (2.350 s)
- Lowest P95 solve time: 50 ms / H=30 (3.557 ms)
- Smallest cart displacement: 10 ms / H=70 (0.502 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=70 | deadline_missed | - | 3.050 | 7.731 | 0.502 |
| 20 | 20 ms / H=55 | feasible | 0.053 | 2.440 | 6.154 | 1.133 |
| 30 | 30 ms / H=35 | feasible | 0.158 | 2.520 | 4.048 | 1.197 |
| 40 | 40 ms / H=35 | feasible | 0.368 | 2.680 | 4.001 | 0.619 |
| 50 | 50 ms / H=30 | feasible | 0 | 2.350 | 3.557 | 0.639 |
| 60 | 60 ms / H=50 | feasible | 1 | 4.980 | 5.854 | 1.200 |
| 80 | 80 ms / H=25 | feasible | 0.263 | 2.560 | 3.803 | 1.164 |
| 90 | 90 ms / H=25 | feasible | 0.895 | 3.690 | 2.911 | 1.200 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 60 ms / H=20 | incomplete_hold | - | 2.100 | 2.745 | 1.136 |
| 25 | 80 ms / H=25 | feasible | 0.263 | 2.560 | 3.803 | 1.164 |
| 30 | 50 ms / H=30 | feasible | 0 | 2.350 | 3.557 | 0.639 |
| 35 | 50 ms / H=35 | feasible | 0.105 | 2.450 | 4.159 | 0.926 |
| 40 | 20 ms / H=40 | feasible | 0.526 | 2.860 | 4.842 | 0.890 |
| 45 | 60 ms / H=45 | track_limit_exceeded | - | 3.780 | 5.222 | 1.200 |
| 50 | 40 ms / H=50 | feasible | 0.684 | 3.040 | 5.734 | 1.091 |
| 55 | 20 ms / H=55 | feasible | 0.053 | 2.440 | 6.154 | 1.133 |
| 60 | 30 ms / H=60 | feasible | 0.421 | 2.700 | 6.438 | 1.074 |
| 65 | 20 ms / H=65 | feasible | 0.211 | 2.540 | 7.183 | 0.542 |
| 70 | 30 ms / H=70 | feasible | 0.632 | 2.940 | 7.898 | 1.199 |
| 75 | 20 ms / H=75 | feasible | 0.316 | 2.620 | 8.219 | 0.746 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:early_abort_slow_convergence | - | - | 1.132 | 2.721 | 33.620 | 670.270 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 10 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 1.231 | 3.030 | 33.556 | 1.200 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 15 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 1.413 | 3.164 | 18.410 | 1.200 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 20 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 1.661 | 3.374 | 45.505 | 217.090 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 25 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 1.770 | 3.809 | 17.295 | 813.856 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 30 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 2.368 | 4.468 | 69.090 | 33.869 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 35 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 2.175 | 4.182 | 15.356 | 323.350 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 40 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 2.282 | 4.538 | 43.017 | 983.637 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 45 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 3.345 | 7.297 | 22.591 | 993.270 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 50 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 3.574 | 6.772 | 28.959 | 952.818 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 55 | 0.55 | aborted | failed:early_abort_slow_convergence | - | - | 3.780 | 7.314 | 15.226 | 885.013 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 60 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 4.293 | 7.909 | 43.915 | 943.663 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 65 | 0.65 | aborted | failed:early_abort_slow_convergence | - | - | 4.339 | 7.774 | 19.379 | 893.313 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 10 | 70 | 0.70 | success | deadline_missed | - | 3.050 | 4.511 | 7.731 | 28.771 | 0.502 | 50 | none | - |
| 10 | 75 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 5.506 | 9.556 | 17.949 | 194.590 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.01s exceeded cutoff=10.00s |
| 20 | 5 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 0.434 | 0.820 | 7.357 | 1.200 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 10 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 0.741 | 1.433 | 3.477 | 1.200 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 15 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 1.139 | 2.047 | 7.768 | 11.596 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 20 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 1.445 | 2.689 | 7.095 | 843.844 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 25 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 1.588 | 2.962 | 5.915 | 0.938 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 30 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 2.404 | 4.330 | 14.431 | 515.198 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 35 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 2.396 | 4.503 | 10.331 | 842.150 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 40 | 0.80 | success | feasible | 0.526 | 2.860 | 2.667 | 4.842 | 10.701 | 0.890 | 50 | none | - |
| 20 | 45 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 3.159 | 5.921 | 13.421 | 810.914 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=10.02s exceeded cutoff=10.00s |
| 20 | 50 | 1 | success | deadline_missed | - | 2.460 | 3.343 | 5.823 | 23.647 | 1.171 | 50 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.053 | 2.440 | 3.646 | 6.154 | 10.450 | 1.133 | 50 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.474 | 2.740 | 4.051 | 6.750 | 19.030 | 0.969 | 49.0 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.211 | 2.540 | 4.250 | 7.183 | 13.638 | 0.542 | 50 | none | - |
| 20 | 70 | 1.40 | aborted | failed:early_abort_slow_convergence | - | - | 5.217 | 9.148 | 16.972 | 103.745 | 50.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.44s |
| 20 | 75 | 1.50 | success | feasible | 0.316 | 2.620 | 4.876 | 8.219 | 13.318 | 0.746 | 50.0 | none | - |
| 30 | 5 | 0.15 | aborted | failed:early_abort_slow_convergence | - | - | 0.413 | 0.782 | 1.056 | 1.200 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.88s exceeded cutoff=5.86s |
| 30 | 10 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 0.834 | 1.410 | 7.315 | 127.004 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.88s exceeded cutoff=5.86s |
| 30 | 15 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 1.018 | 1.954 | 2.901 | 271.329 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.44s |
| 30 | 20 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 1.603 | 3.091 | 6.119 | 100.698 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.44s |
| 30 | 25 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 1.853 | 3.277 | 6.859 | 167.699 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.44s |
| 30 | 30 | 0.90 | success | feasible | 0.737 | 3.150 | 1.965 | 3.500 | 8.201 | 1.200 | 50 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.158 | 2.520 | 2.407 | 4.048 | 26.631 | 1.197 | 50 | none | - |
| 30 | 40 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 2.962 | 5.785 | 7.699 | 19.321 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.44s |
| 30 | 45 | 1.35 | aborted | failed:early_abort_slow_convergence | - | - | 3.916 | 7.832 | 9.948 | 129.162 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.44s |
| 30 | 50 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 4.393 | 8.050 | 16.891 | 13.897 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.44s |
| 30 | 55 | 1.65 | success | feasible | 0.579 | 2.910 | 3.774 | 6.941 | 10.437 | 1.186 | 50.0 | none | - |
| 30 | 60 | 1.80 | success | feasible | 0.421 | 2.700 | 3.937 | 6.438 | 13.772 | 1.074 | 50 | none | - |
| 30 | 65 | 1.95 | aborted | failed:early_abort_slow_convergence | - | - | 4.831 | 8.345 | 11.672 | 24.169 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.46s exceeded cutoff=5.44s |
| 30 | 70 | 2.10 | success | feasible | 0.632 | 2.940 | 4.663 | 7.898 | 12.276 | 1.199 | 47.5 | none | - |
| 30 | 75 | 2.25 | success | feasible | 0.842 | 3.540 | 5.019 | 8.461 | 13.240 | 1.200 | 50.0 | none | - |
| 40 | 5 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 0.433 | 1.163 | 1.758 | 1.201 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.44s |
| 40 | 10 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 0.895 | 1.674 | 7.841 | 20.378 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.44s |
| 40 | 15 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 1.193 | 2.338 | 3.509 | 54.241 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.44s |
| 40 | 20 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 1.448 | 2.434 | 7.353 | 180.445 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.44s |
| 40 | 25 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 1.948 | 3.529 | 8.257 | 170.856 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.44s |
| 40 | 30 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 2.410 | 4.368 | 6.013 | 10.696 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.44s |
| 40 | 35 | 1.40 | success | feasible | 0.368 | 2.680 | 2.453 | 4.001 | 9.926 | 0.619 | 48.9 | none | - |
| 40 | 40 | 1.60 | aborted | failed:early_abort_slow_convergence | - | - | 3.290 | 5.798 | 7.625 | 5.793 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.44s |
| 40 | 45 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 3.981 | 7.105 | 9.482 | 50.561 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.44s |
| 40 | 50 | 2 | success | feasible | 0.684 | 3.040 | 3.259 | 5.734 | 12.020 | 1.091 | 50.0 | none | - |
| 40 | 55 | 2.20 | aborted | failed:early_abort_slow_convergence | - | - | 5.362 | 11.020 | 16.063 | 56.131 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.44s |
| 40 | 60 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 6.124 | 10.495 | 48.317 | 11.984 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.44s |
| 40 | 65 | 2.60 | success | feasible | 0.789 | 3.240 | 4.424 | 7.313 | 17.300 | 0.755 | 43.1 | none | - |
| 40 | 70 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 6.721 | 12.420 | 40.806 | 17.619 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.44s |
| 40 | 75 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 8.459 | 17.362 | 20.257 | 30.479 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.44s exceeded cutoff=5.44s |
| 50 | 5 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 0.494 | 0.871 | 2.197 | 99.184 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.45s exceeded cutoff=5.44s |
| 50 | 10 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.853 | 1.474 | 3.480 | 61.618 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.45s exceeded cutoff=5.44s |
| 50 | 15 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 1.456 | 2.960 | 4.855 | 39.345 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.45s exceeded cutoff=5.44s |
| 50 | 20 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 1.631 | 2.891 | 4.659 | 111.166 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.45s exceeded cutoff=5.44s |
| 50 | 25 | 1.25 | aborted | failed:early_abort_slow_convergence | - | - | 1.976 | 3.285 | 6.451 | 22.213 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.45s exceeded cutoff=5.44s |
| 50 | 30 | 1.50 | success | feasible | 0 | 2.350 | 2.192 | 3.557 | 9.059 | 0.639 | 45.5 | none | - |
| 50 | 35 | 1.75 | success | feasible | 0.105 | 2.450 | 2.476 | 4.159 | 6.595 | 0.926 | 48.4 | none | - |
| 50 | 40 | 2 | success | track_limit_exceeded | - | 2.850 | 2.770 | 4.686 | 8.209 | 1.200 | 47.4 | none | - |
| 50 | 45 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 4.898 | 8.713 | 10.716 | 29.175 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.45s exceeded cutoff=5.44s |
| 50 | 50 | 2.50 | aborted | failed:early_abort_slow_convergence | - | - | 5.082 | 12.016 | 15.918 | 55.607 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.45s exceeded cutoff=5.44s |
| 50 | 55 | 2.75 | aborted | failed:early_abort_slow_convergence | - | - | 4.556 | 7.864 | 9.651 | 39.331 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.45s exceeded cutoff=5.44s |
| 50 | 60 | 3 | success | feasible | 0.947 | 4.050 | 3.985 | 6.689 | 14.426 | 1.144 | 42.0 | none | - |
| 50 | 65 | 3.25 | aborted | failed:early_abort_slow_convergence | - | - | 8.306 | 15.341 | 21.525 | 1.804 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.35s exceeded cutoff=5.35s |
| 50 | 70 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 8.122 | 14.470 | 16.611 | 1.447 | 50.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.35s exceeded cutoff=5.35s |
| 50 | 75 | 3.75 | aborted | failed:early_abort_slow_convergence | - | - | 7.886 | 13.462 | 17.126 | 1.200 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.35s exceeded cutoff=5.35s |
| 60 | 5 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 0.474 | 0.861 | 2.046 | 46.054 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.40s exceeded cutoff=5.35s |
| 60 | 10 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 0.845 | 1.554 | 2.637 | 219.348 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.40s exceeded cutoff=5.35s |
| 60 | 15 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 1.577 | 3.062 | 4.973 | 9.975 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.40s exceeded cutoff=5.35s |
| 60 | 20 | 1.20 | success | incomplete_hold | - | 2.100 | 1.550 | 2.745 | 5.775 | 1.136 | 48.1 | none | - |
| 60 | 25 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 2.027 | 4.253 | 5.914 | 47.273 | 50.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.40s exceeded cutoff=5.35s |
| 60 | 30 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 2.679 | 5.002 | 10.430 | 26.794 | 43.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.40s exceeded cutoff=5.35s |
| 60 | 35 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 3.249 | 5.666 | 6.883 | 20.404 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.40s exceeded cutoff=5.35s |
| 60 | 40 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 3.703 | 6.986 | 8.759 | 23.598 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.10s |
| 60 | 45 | 2.70 | success | track_limit_exceeded | - | 3.780 | 3.150 | 5.222 | 7.256 | 1.200 | 35.6 | none | - |
| 60 | 50 | 3 | success | feasible | 1 | 4.980 | 3.463 | 5.854 | 9.750 | 1.200 | 46.8 | none | - |
| 60 | 55 | 3.30 | aborted | failed:early_abort_slow_convergence | - | - | 7.075 | 12.093 | 17.940 | 4.377 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.10s |
| 60 | 60 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 6.616 | 10.948 | 13.130 | 4.299 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.10s |
| 60 | 65 | 3.90 | aborted | failed:early_abort_slow_convergence | - | - | 7.395 | 12.537 | 15.291 | 5.939 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.10s |
| 60 | 70 | 4.20 | aborted | failed:early_abort_slow_convergence | - | - | 7.489 | 11.923 | 18.079 | 1.200 | 50.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.10s |
| 60 | 75 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 8.990 | 17.014 | 20.537 | 1.294 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.16s exceeded cutoff=5.10s |
| 70 | 5 | 0.35 | aborted | failed:early_abort_slow_convergence | - | - | 0.466 | 0.830 | 1.003 | 225.075 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.11s exceeded cutoff=5.10s |
| 70 | 10 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 0.951 | 1.654 | 2.323 | 130.061 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.11s exceeded cutoff=5.10s |
| 70 | 15 | 1.05 | aborted | failed:early_abort_slow_convergence | - | - | 1.349 | 2.689 | 4.013 | 28.050 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.11s exceeded cutoff=5.10s |
| 70 | 20 | 1.40 | aborted | failed:early_abort_slow_convergence | - | - | 1.672 | 3.114 | 3.950 | 67.213 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.11s exceeded cutoff=5.10s |
| 70 | 25 | 1.75 | aborted | failed:early_abort_slow_convergence | - | - | 2.298 | 4.735 | 6.963 | 54.581 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.11s exceeded cutoff=5.10s |
| 70 | 30 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 2.524 | 4.921 | 6.162 | 70.849 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.11s exceeded cutoff=5.10s |
| 70 | 35 | 2.45 | aborted | failed:early_abort_slow_convergence | - | - | 3.486 | 5.953 | 6.560 | 38.481 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.11s exceeded cutoff=5.10s |
| 70 | 40 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 4.286 | 7.556 | 15.389 | 1.573 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.11s exceeded cutoff=5.10s |
| 70 | 45 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 4.650 | 8.891 | 15.174 | 1.202 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.11s exceeded cutoff=5.10s |
| 70 | 50 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 6.016 | 10.538 | 12.928 | 1.201 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.11s exceeded cutoff=5.10s |
| 70 | 55 | 3.85 | aborted | failed:early_abort_slow_convergence | - | - | 6.164 | 10.246 | 11.818 | 2.020 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.11s exceeded cutoff=5.10s |
| 70 | 60 | 4.20 | aborted | failed:early_abort_slow_convergence | - | - | 6.805 | 11.012 | 15.303 | 1.201 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.11s exceeded cutoff=5.10s |
| 70 | 65 | 4.55 | aborted | failed:early_abort_slow_convergence | - | - | 9.375 | 17.562 | 20.190 | 1.200 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.11s exceeded cutoff=5.10s |
| 70 | 70 | 4.90 | aborted | failed:early_abort_slow_convergence | - | - | 12.234 | 20.964 | 28.009 | 1.200 | 36.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.11s exceeded cutoff=5.10s |
| 70 | 75 | 5.25 | aborted | failed:early_abort_slow_convergence | - | - | 10.758 | 18.758 | 25.782 | 1.200 | 25.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.11s exceeded cutoff=5.10s |
| 80 | 5 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 0.430 | 0.787 | 0.903 | 106.573 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.12s exceeded cutoff=5.10s |
| 80 | 10 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 0.891 | 1.583 | 1.876 | 175.143 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.12s exceeded cutoff=5.10s |
| 80 | 15 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 1.226 | 2.353 | 3.645 | 118.036 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.12s exceeded cutoff=5.10s |
| 80 | 20 | 1.60 | aborted | failed:early_abort_slow_convergence | - | - | 2.308 | 6.261 | 8.542 | 75.405 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.12s exceeded cutoff=5.10s |
| 80 | 25 | 2 | success | feasible | 0.263 | 2.560 | 2.022 | 3.803 | 10.235 | 1.164 | 39.4 | none | - |
| 80 | 30 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 2.847 | 5.363 | 5.602 | 18.838 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.12s exceeded cutoff=5.10s |
| 80 | 35 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 3.662 | 6.912 | 9.109 | 1.221 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.12s exceeded cutoff=5.10s |
| 80 | 40 | 3.20 | aborted | failed:early_abort_slow_convergence | - | - | 4.395 | 8.196 | 10.288 | 6.335 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.12s exceeded cutoff=5.10s |
| 80 | 45 | 3.60 | aborted | failed:early_abort_slow_convergence | - | - | 4.705 | 8.726 | 9.208 | 1.496 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.12s exceeded cutoff=5.10s |
| 80 | 50 | 4 | aborted | failed:early_abort_slow_convergence | - | - | 7.300 | 13.258 | 40.209 | 1.449 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.12s exceeded cutoff=5.10s |
| 80 | 55 | 4.40 | aborted | failed:early_abort_slow_convergence | - | - | 8.789 | 16.677 | 53.225 | 1.211 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.12s exceeded cutoff=5.10s |
| 80 | 60 | 4.80 | aborted | failed:early_abort_slow_convergence | - | - | 7.727 | 12.553 | 17.786 | 1.202 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.12s exceeded cutoff=5.10s |
| 80 | 65 | 5.20 | aborted | failed:early_abort_slow_convergence | - | - | 8.388 | 13.950 | 41.122 | 1.200 | 26.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.12s exceeded cutoff=5.10s |
| 80 | 70 | 5.60 | aborted | failed:early_abort_slow_convergence | - | - | 9.203 | 15.633 | 20.214 | 1.208 | 28.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.12s exceeded cutoff=5.10s |
| 80 | 75 | 6 | aborted | failed:early_abort_slow_convergence | - | - | 9.653 | 16.600 | 24.764 | 1.204 | 50.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.12s exceeded cutoff=5.10s |
| 90 | 5 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 0.522 | 1.000 | 1.824 | 30.463 | 46.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.13s exceeded cutoff=5.10s |
| 90 | 10 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 0.863 | 1.877 | 2.789 | 90.192 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.13s exceeded cutoff=5.10s |
| 90 | 15 | 1.35 | aborted | failed:early_abort_slow_convergence | - | - | 1.377 | 2.535 | 3.706 | 7.881 | 50.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.13s exceeded cutoff=5.10s |
| 90 | 20 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 1.832 | 3.077 | 5.001 | 17.156 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.13s exceeded cutoff=5.10s |
| 90 | 25 | 2.25 | success | feasible | 0.895 | 3.690 | 1.737 | 2.911 | 4.972 | 1.200 | 43.7 | none | - |
| 90 | 30 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 3.379 | 5.770 | 11.590 | 16.839 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.13s exceeded cutoff=5.10s |
| 90 | 35 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 3.910 | 8.264 | 10.130 | 26.206 | 50.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.13s exceeded cutoff=5.10s |
| 90 | 40 | 3.60 | success | track_limit_exceeded | - | 4.320 | 3.117 | 5.277 | 10.455 | 1.200 | 34.7 | none | - |
| 90 | 45 | 4.05 | aborted | failed:early_abort_slow_convergence | - | - | 5.135 | 9.564 | 13.031 | 2.338 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.13s exceeded cutoff=5.10s |
| 90 | 50 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 7.645 | 12.984 | 15.227 | 1.266 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.13s exceeded cutoff=5.10s |
| 90 | 55 | 4.95 | aborted | failed:early_abort_slow_convergence | - | - | 7.071 | 11.568 | 13.399 | 1.324 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.13s exceeded cutoff=5.10s |
| 90 | 60 | 5.40 | aborted | failed:early_abort_slow_convergence | - | - | 8.339 | 13.582 | 30.591 | 1.203 | 38.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.13s exceeded cutoff=5.10s |
| 90 | 65 | 5.85 | aborted | failed:early_abort_slow_convergence | - | - | 9.421 | 15.927 | 19.273 | 1.200 | 32.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.13s exceeded cutoff=5.10s |
| 90 | 70 | 6.30 | aborted | failed:early_abort_slow_convergence | - | - | 12.825 | 19.921 | 23.663 | 1.217 | 32.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.13s exceeded cutoff=5.10s |
| 90 | 75 | 6.75 | aborted | failed:early_abort_slow_convergence | - | - | 10.064 | 17.224 | 19.644 | 1.200 | 37.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.13s exceeded cutoff=5.10s |
| 100 | 5 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 0.562 | 1.043 | 3.277 | 0.812 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.10s exceeded cutoff=5.10s |
| 100 | 10 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 0.884 | 1.780 | 2.190 | 103.458 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.10s exceeded cutoff=5.10s |
| 100 | 15 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 1.953 | 4.329 | 12.626 | 6.247 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.10s exceeded cutoff=5.10s |
| 100 | 20 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 1.894 | 3.701 | 9.649 | 82.748 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.10s exceeded cutoff=5.10s |
| 100 | 25 | 2.50 | aborted | failed:early_abort_slow_convergence | - | - | 2.504 | 5.299 | 5.839 | 16.229 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.10s exceeded cutoff=5.10s |
| 100 | 30 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 3.251 | 5.701 | 7.742 | 24.169 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.10s exceeded cutoff=5.10s |
| 100 | 35 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 3.608 | 6.650 | 7.704 | 1.206 | 50.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.10s exceeded cutoff=5.10s |
| 100 | 40 | 4 | aborted | failed:early_abort_slow_convergence | - | - | 4.652 | 8.443 | 10.113 | 1.247 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.10s exceeded cutoff=5.10s |
| 100 | 45 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 4.531 | 7.956 | 10.216 | 1.200 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.10s exceeded cutoff=5.10s |
| 100 | 50 | 5 | aborted | failed:early_abort_slow_convergence | - | - | 5.168 | 9.983 | 12.073 | 1.358 | 50 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.10s exceeded cutoff=5.10s |
| 100 | 55 | 5.50 | aborted | failed:early_abort_slow_convergence | - | - | 6.186 | 10.366 | 14.322 | 1.200 | 30.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.10s exceeded cutoff=5.10s |
| 100 | 60 | 6 | aborted | failed:early_abort_slow_convergence | - | - | 4.278 | 6.919 | 7.377 | 1.200 | 31.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.10s exceeded cutoff=5.10s |
| 100 | 65 | 6.50 | aborted | failed:early_abort_slow_convergence | - | - | 7.038 | 12.353 | 15.781 | 1.200 | 28.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.10s exceeded cutoff=5.10s |
| 100 | 70 | 7 | aborted | failed:early_abort_slow_convergence | - | - | 7.839 | 10.887 | 13.043 | 1.200 | 33.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.10s exceeded cutoff=5.10s |
| 100 | 75 | 7.50 | aborted | failed:early_abort_slow_convergence | - | - | 8.095 | 10.760 | 11.738 | 1.200 | 40.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=5.10s exceeded cutoff=5.10s |
