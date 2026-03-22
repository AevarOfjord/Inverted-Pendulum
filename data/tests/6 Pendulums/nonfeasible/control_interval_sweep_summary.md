# Control-Interval Sweep Summary for 6 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 9 / 4 / 2
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 50 ms / H=35
- Feasibility context: feasible
- Control interval: 50 ms, Horizon: 35 (1.75 s)
- Score: 0
- Convergence time: 3.150 s
- Avg / P95 / Max solve: 214.813 / 436.824 / 742.209 ms
- Cart max displacement: 1.763 m
- Max force: 58.0 N

## Why This Won

- Ranked from 2 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 70 ms / H=30 with max solve time 701.742 ms.
- Smallest cart displacement among converged rows: 70 ms / H=30 with cart max 1.046 m.
- Feasible coverage is 0.013 of the explored grid; relaxed-feasible coverage is 0.013.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 ms / H=35 | feasible | 0 | 3.150 | 214.813 | 436.824 | 742.209 | 1.763 | 58.0 |
| 2 | 70 ms / H=30 | feasible | 1 | 3.570 | 264.407 | 667.276 | 701.742 | 1.046 | 78.6 |

## Failure / Exclusion Breakdown

- `failed_run`: 141
- `nonfinite_convergence`: 5
- `incomplete_hold`: 2
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 2

## Best By Specialty

- Fastest convergence: 50 ms / H=35 (3.150 s)
- Lowest P95 solve time: 50 ms / H=35 (436.824 ms)
- Smallest cart displacement: 70 ms / H=30 (1.046 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=5 | nonfinite_convergence | - | - | 21.066 | 0.482 |
| 20 | 20 ms / H=75 | incomplete_hold | - | 2.560 | 183.442 | 1.498 |
| 30 | 30 ms / H=50 | nonfinite_convergence | - | - | 58.721 | 0.021 |
| 50 | 50 ms / H=35 | feasible | 0 | 3.150 | 436.824 | 1.763 |
| 70 | 70 ms / H=30 | feasible | 1 | 3.570 | 667.276 | 1.046 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 10 ms / H=5 | nonfinite_convergence | - | - | 21.066 | 0.482 |
| 30 | 70 ms / H=30 | feasible | 1 | 3.570 | 667.276 | 1.046 |
| 35 | 50 ms / H=35 | feasible | 0 | 3.150 | 436.824 | 1.763 |
| 50 | 20 ms / H=50 | incomplete_hold | - | 2.640 | 180.455 | 1.621 |
| 55 | 10 ms / H=55 | nonfinite_convergence | - | - | 53.836 | 0.021 |
| 65 | 30 ms / H=65 | nonfinite_convergence | - | - | 60.337 | 0.021 |
| 75 | 20 ms / H=75 | incomplete_hold | - | 2.560 | 183.442 | 1.498 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | success | nonfinite_convergence | - | - | 9.833 | 21.066 | 46.954 | 0.482 | 80.0 | none | - |
| 10 | 10 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 25.886 | 38.763 | 80.108 | 1.800 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 10 | 15 | 0.15 | aborted | failed:unexpected_error | - | - | 43.263 | 71.045 | 94.264 | 1.800 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.800m exceeded limit=1.800m |
| 10 | 20 | 0.20 | aborted | failed:early_abort_slow_convergence | - | - | 83.248 | 146.938 | 208.804 | 1.730 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 10 | 25 | 0.25 | aborted | failed:unexpected_error | - | - | 94.010 | 156.129 | 207.570 | 1.800 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.800m exceeded limit=1.800m |
| 10 | 30 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 156.587 | 224.998 | 251.844 | 1.762 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 10 | 35 | 0.35 | aborted | failed:unexpected_error | - | - | 183.790 | 258.109 | 285.229 | 1.800 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.800m exceeded limit=1.800m |
| 10 | 40 | 0.40 | aborted | failed:early_abort_slow_convergence | - | - | 128.481 | 212.280 | 269.913 | 1.800 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 10 | 45 | 0.45 | aborted | failed:early_abort_slow_convergence | - | - | 229.803 | 340.839 | 378.718 | 1.800 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 10 | 50 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 267.703 | 389.925 | 413.601 | 1.666 | 80 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 10 | 55 | 0.55 | success | nonfinite_convergence | - | - | 31.369 | 53.836 | 161.016 | 0.021 | 0 | none | - |
| 10 | 60 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 23.214 | 29.141 | 93.444 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 10 | 65 | 0.65 | aborted | failed:early_abort_slow_convergence | - | - | 26.884 | 33.312 | 125.931 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 10 | 70 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 29.145 | 35.301 | 142.057 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 10 | 75 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 29.481 | 35.942 | 124.126 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 20 | 5 | 0.10 | aborted | failed:early_abort_slow_convergence | - | - | 11.212 | 18.467 | 28.210 | 1.133 | 67.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.58s exceeded cutoff=3.56s |
| 20 | 10 | 0.20 | aborted | failed:unexpected_error | - | - | 29.959 | 46.664 | 60.003 | 1.805 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.805m exceeded limit=1.800m |
| 20 | 15 | 0.30 | aborted | failed:early_abort_slow_convergence | - | - | 78.216 | 110.540 | 135.166 | 1.791 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.58s exceeded cutoff=3.56s |
| 20 | 20 | 0.40 | aborted | failed:unexpected_error | - | - | 99.938 | 152.041 | 158.827 | 1.800 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.800m exceeded limit=1.800m |
| 20 | 25 | 0.50 | aborted | failed:early_abort_slow_convergence | - | - | 10.130 | 15.121 | 41.215 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.58s exceeded cutoff=3.56s |
| 20 | 30 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 12.699 | 17.404 | 42.516 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.58s exceeded cutoff=3.56s |
| 20 | 35 | 0.70 | aborted | failed:early_abort_slow_convergence | - | - | 14.724 | 20.192 | 53.250 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.58s exceeded cutoff=3.56s |
| 20 | 40 | 0.80 | aborted | failed:early_abort_slow_convergence | - | - | 17.339 | 25.132 | 64.347 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.58s exceeded cutoff=3.56s |
| 20 | 45 | 0.90 | aborted | failed:unexpected_error | - | - | 163.467 | 271.093 | 320.676 | 1.806 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.806m exceeded limit=1.800m |
| 20 | 50 | 1 | success | incomplete_hold | - | 2.640 | 136.545 | 180.455 | 385.816 | 1.621 | 80.0 | none | - |
| 20 | 55 | 1.10 | aborted | failed:unexpected_error | - | - | 125.501 | 361.292 | 393.983 | 1.820 | 77.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.820m exceeded limit=1.800m |
| 20 | 60 | 1.20 | aborted | failed:unexpected_error | - | - | 235.728 | 391.347 | 410.541 | 1.804 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.804m exceeded limit=1.800m |
| 20 | 65 | 1.30 | aborted | failed:unexpected_error | - | - | 87.156 | 348.137 | 370.636 | 1.909 | 79.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.909m exceeded limit=1.800m |
| 20 | 70 | 1.40 | aborted | failed:unexpected_error | - | - | 188.688 | 531.538 | 723.606 | 1.842 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.842m exceeded limit=1.800m |
| 20 | 75 | 1.50 | success | incomplete_hold | - | 2.560 | 68.232 | 183.442 | 490.248 | 1.498 | 80.0 | none | - |
| 30 | 5 | 0.15 | aborted | failed:unexpected_error | - | - | 14.452 | 20.394 | 23.893 | 1.800 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.800m exceeded limit=1.800m |
| 30 | 10 | 0.30 | aborted | failed:unexpected_error | - | - | 41.088 | 64.511 | 65.102 | 1.832 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.832m exceeded limit=1.800m |
| 30 | 15 | 0.45 | aborted | failed:unexpected_error | - | - | 46.887 | 104.154 | 111.918 | 1.874 | 79.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.874m exceeded limit=1.800m |
| 30 | 20 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 9.214 | 14.081 | 53.783 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 30 | 25 | 0.75 | aborted | failed:early_abort_slow_convergence | - | - | 10.931 | 15.864 | 45.393 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 30 | 30 | 0.90 | aborted | failed:early_abort_slow_convergence | - | - | 12.327 | 17.689 | 36.868 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 30 | 35 | 1.05 | aborted | failed:early_abort_slow_convergence | - | - | 16.014 | 20.621 | 123.134 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 30 | 40 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 17.457 | 23.535 | 73.622 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 30 | 45 | 1.35 | aborted | failed:early_abort_slow_convergence | - | - | 18.954 | 25.097 | 79.749 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 30 | 50 | 1.50 | success | nonfinite_convergence | - | - | 32.657 | 58.721 | 114.105 | 0.021 | 0 | none | - |
| 30 | 55 | 1.65 | aborted | failed:early_abort_slow_convergence | - | - | 23.153 | 28.594 | 79.073 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 30 | 60 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 24.754 | 31.333 | 96.246 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 30 | 65 | 1.95 | success | nonfinite_convergence | - | - | 27.498 | 60.337 | 113.951 | 0.021 | 0 | none | - |
| 30 | 70 | 2.10 | aborted | failed:early_abort_slow_convergence | - | - | 29.223 | 36.399 | 125.981 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 30 | 75 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 31.275 | 38.077 | 145.122 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 40 | 5 | 0.20 | aborted | failed:unexpected_error | - | - | 11.936 | 37.754 | 41.736 | 1.883 | 70.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.883m exceeded limit=1.800m |
| 40 | 10 | 0.40 | aborted | failed:unexpected_error | - | - | 148.280 | 224.461 | 252.931 | 1.800 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=-1.800m exceeded limit=1.800m |
| 40 | 15 | 0.60 | aborted | failed:early_abort_slow_convergence | - | - | 12.169 | 17.528 | 41.519 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 40 | 20 | 0.80 | aborted | failed:unexpected_error | - | - | 197.386 | 349.961 | 353.785 | 1.846 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.846m exceeded limit=1.800m |
| 40 | 25 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 21.001 | 27.218 | 179.396 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 40 | 30 | 1.20 | aborted | failed:early_abort_slow_convergence | - | - | 22.931 | 28.716 | 98.076 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 40 | 35 | 1.40 | aborted | failed:early_abort_slow_convergence | - | - | 27.556 | 33.575 | 114.539 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 40 | 40 | 1.60 | aborted | failed:early_abort_slow_convergence | - | - | 30.368 | 35.616 | 132.040 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 40 | 45 | 1.80 | aborted | failed:early_abort_slow_convergence | - | - | 36.025 | 42.157 | 160.776 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 40 | 50 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 39.813 | 44.862 | 178.823 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 40 | 55 | 2.20 | aborted | failed:early_abort_slow_convergence | - | - | 44.191 | 50.096 | 196.955 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 40 | 60 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 47.592 | 54.639 | 187.774 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 40 | 65 | 2.60 | aborted | failed:early_abort_slow_convergence | - | - | 51.567 | 60.205 | 216.843 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 40 | 70 | 2.80 | aborted | failed:early_abort_slow_convergence | - | - | 55.939 | 65.043 | 240.993 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 40 | 75 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 60.379 | 69.593 | 243.394 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 50 | 5 | 0.25 | aborted | failed:early_abort_slow_convergence | - | - | 28.864 | 41.259 | 63.174 | 1.800 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 50 | 10 | 0.50 | aborted | failed:unexpected_error | - | - | 14.636 | 62.199 | 73.226 | 1.873 | 15.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.873m exceeded limit=1.800m |
| 50 | 15 | 0.75 | aborted | failed:unexpected_error | - | - | 67.527 | 165.754 | 205.323 | 1.973 | 73.1 | unexpected_error | early_abort_cart_limit: cart_pos=1.973m exceeded limit=1.800m |
| 50 | 20 | 1 | aborted | failed:early_abort_slow_convergence | - | - | 17.404 | 22.542 | 90.867 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 50 | 25 | 1.25 | aborted | failed:early_abort_slow_convergence | - | - | 21.424 | 25.387 | 148.383 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 50 | 30 | 1.50 | aborted | failed:unexpected_error | - | 2.800 | 109.358 | 254.633 | 302.115 | 1.808 | 65.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.808m exceeded limit=1.800m |
| 50 | 35 | 1.75 | success | feasible | 0 | 3.150 | 214.813 | 436.824 | 742.209 | 1.763 | 58.0 | none | - |
| 50 | 40 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 339.625 | 604.574 | 631.242 | 1.800 | 68.4 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 50 | 45 | 2.25 | aborted | failed:early_abort_slow_convergence | - | - | 404.107 | 684.957 | 688.054 | 1.796 | 67.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 50 | 50 | 2.50 | success | nonfinite_convergence | - | - | 36.394 | 73.743 | 211.499 | 0.021 | 0 | none | - |
| 50 | 55 | 2.75 | aborted | failed:early_abort_slow_convergence | - | - | 44.030 | 48.596 | 227.144 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 50 | 60 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 360.145 | 388.662 | 461.077 | 0.708 | 10.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 50 | 65 | 3.25 | aborted | failed:early_abort_slow_convergence | - | - | 391.311 | 415.896 | 475.998 | 1.800 | 24.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 50 | 70 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 545.578 | 696.609 | 844.915 | 1.800 | 21.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 50 | 75 | 3.75 | aborted | failed:early_abort_slow_convergence | - | - | 62.760 | 70.105 | 334.971 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 60 | 5 | 0.30 | aborted | failed:unexpected_error | - | - | 30.048 | 59.861 | 70.937 | 1.814 | 60.6 | unexpected_error | early_abort_cart_limit: cart_pos=1.814m exceeded limit=1.800m |
| 60 | 10 | 0.60 | aborted | failed:unexpected_error | - | - | 45.833 | 109.607 | 110.183 | 1.871 | 42.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.871m exceeded limit=1.800m |
| 60 | 15 | 0.90 | aborted | failed:unexpected_error | - | - | 111.542 | 185.110 | 189.487 | 2.242 | 79.9 | unexpected_error | early_abort_cart_limit: cart_pos=2.242m exceeded limit=1.800m |
| 60 | 20 | 1.20 | aborted | failed:unexpected_error | - | - | 166.144 | 222.305 | 228.566 | 1.944 | 80.0 | unexpected_error | early_abort_cart_limit: cart_pos=1.944m exceeded limit=1.800m |
| 60 | 25 | 1.50 | aborted | failed:unexpected_error | - | - | 39.756 | 137.612 | 200.784 | 1.961 | 33.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.961m exceeded limit=1.800m |
| 60 | 30 | 1.80 | aborted | failed:unexpected_error | - | - | 195.417 | 338.178 | 377.485 | 1.855 | 39.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.855m exceeded limit=1.800m |
| 60 | 35 | 2.10 | aborted | failed:unexpected_error | - | - | 311.904 | 696.059 | 1383.209 | 1.821 | 57.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.821m exceeded limit=1.800m |
| 60 | 40 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 361.333 | 618.481 | 632.802 | 1.800 | 58.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 60 | 45 | 2.70 | aborted | failed:early_abort_slow_convergence | - | - | 676.443 | 1512.301 | 2022.235 | 1.800 | 38.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 60 | 50 | 3 | aborted | failed:early_abort_slow_convergence | - | - | 310.256 | 329.869 | 341.817 | 0.560 | 12.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 60 | 55 | 3.30 | aborted | failed:unexpected_error | - | - | 316.643 | 354.857 | 401.334 | 1.800 | 33.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.800m exceeded limit=1.800m |
| 60 | 60 | 3.60 | aborted | failed:unexpected_error | - | - | 371.941 | 1720.682 | 1982.150 | 1.826 | 39.2 | unexpected_error | early_abort_cart_limit: cart_pos=-1.826m exceeded limit=1.800m |
| 60 | 65 | 3.90 | aborted | failed:early_abort_slow_convergence | - | - | 412.208 | 441.558 | 447.859 | 1.800 | 36.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 60 | 70 | 4.20 | aborted | failed:early_abort_slow_convergence | - | - | 447.931 | 538.326 | 583.242 | 0.773 | 8.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 60 | 75 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 457.616 | 533.873 | 559.401 | 1.800 | 39.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 70 | 5 | 0.35 | aborted | failed:unexpected_error | - | - | 45.114 | 94.256 | 130.287 | 2.106 | 79.9 | unexpected_error | early_abort_cart_limit: cart_pos=2.106m exceeded limit=1.800m |
| 70 | 10 | 0.70 | aborted | failed:unexpected_error | - | - | 160.121 | 311.645 | 321.369 | 2.222 | 79.9 | unexpected_error | early_abort_cart_limit: cart_pos=2.222m exceeded limit=1.800m |
| 70 | 15 | 1.05 | aborted | failed:unexpected_error | - | - | 67.759 | 234.646 | 258.931 | 2.092 | 67.9 | unexpected_error | early_abort_cart_limit: cart_pos=2.092m exceeded limit=1.800m |
| 70 | 20 | 1.40 | aborted | failed:early_abort_slow_convergence | - | - | 213.736 | 293.849 | 324.956 | 1.493 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 70 | 25 | 1.75 | aborted | failed:early_abort_slow_convergence | - | - | 255.099 | 589.533 | 653.080 | 1.763 | 80.0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 70 | 30 | 2.10 | success | feasible | 1 | 3.570 | 264.407 | 667.276 | 701.742 | 1.046 | 78.6 | none | - |
| 70 | 35 | 2.45 | aborted | failed:unexpected_error | - | - | 299.946 | 418.070 | 421.052 | 1.800 | 48.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.800m exceeded limit=1.800m |
| 70 | 40 | 2.80 | aborted | failed:unexpected_error | - | - | 366.295 | 556.547 | 685.479 | 1.834 | 12.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.834m exceeded limit=1.800m |
| 70 | 45 | 3.15 | aborted | failed:early_abort_slow_convergence | - | - | 496.687 | 605.384 | 621.503 | 1.800 | 21.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 70 | 50 | 3.50 | aborted | failed:early_abort_slow_convergence | - | - | 537.294 | 631.106 | 703.912 | 1.800 | 36.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 70 | 55 | 3.85 | aborted | failed:early_abort_slow_convergence | - | - | 802.424 | 2543.790 | 2915.538 | 1.800 | 37.9 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 70 | 60 | 4.20 | aborted | failed:early_abort_slow_convergence | - | - | 649.801 | 884.615 | 917.495 | 1.800 | 16.7 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 70 | 65 | 4.55 | aborted | failed:unexpected_error | - | - | 469.234 | 1109.671 | 2089.102 | 1.977 | 28.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.977m exceeded limit=1.800m |
| 70 | 70 | 4.90 | aborted | failed:early_abort_slow_convergence | - | - | 714.992 | 874.579 | 930.740 | 1.800 | 32.3 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 70 | 75 | 5.25 | aborted | failed:early_abort_slow_convergence | - | - | 538.496 | 651.169 | 757.262 | 1.800 | 49.1 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.57s exceeded cutoff=3.56s |
| 80 | 5 | 0.40 | aborted | failed:unexpected_error | - | - | 36.465 | 77.428 | 100.459 | 1.866 | 68.9 | unexpected_error | early_abort_cart_limit: cart_pos=1.866m exceeded limit=1.800m |
| 80 | 10 | 0.80 | aborted | failed:unexpected_error | - | - | 89.646 | 177.362 | 195.910 | 1.898 | 79.9 | unexpected_error | early_abort_cart_limit: cart_pos=1.898m exceeded limit=1.800m |
| 80 | 15 | 1.20 | aborted | failed:unexpected_error | - | - | 115.318 | 293.499 | 307.147 | 2.044 | 47.0 | unexpected_error | early_abort_cart_limit: cart_pos=2.044m exceeded limit=1.800m |
| 80 | 20 | 1.60 | aborted | failed:unexpected_error | - | - | 179.229 | 315.621 | 328.427 | 1.844 | 20.2 | unexpected_error | early_abort_cart_limit: cart_pos=1.844m exceeded limit=1.800m |
| 80 | 25 | 2 | aborted | failed:early_abort_slow_convergence | - | - | 351.686 | 592.247 | 599.732 | 0.995 | 51.6 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 80 | 30 | 2.40 | aborted | failed:early_abort_slow_convergence | - | - | 409.159 | 701.490 | 718.673 | 1.628 | 39.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 80 | 35 | 2.80 | aborted | failed:unexpected_error | - | - | 347.217 | 554.179 | 569.253 | 1.930 | 20.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.930m exceeded limit=1.800m |
| 80 | 40 | 3.20 | aborted | failed:unexpected_error | - | - | 169.083 | 468.668 | 485.288 | 2.014 | 7.4 | unexpected_error | early_abort_cart_limit: cart_pos=-2.014m exceeded limit=1.800m |
| 80 | 45 | 3.60 | aborted | failed:unexpected_error | - | - | 325.937 | 754.638 | 1350.753 | 1.937 | 33.5 | unexpected_error | early_abort_cart_limit: cart_pos=-1.937m exceeded limit=1.800m |
| 80 | 50 | 4 | aborted | failed:unexpected_error | - | - | 455.961 | 1062.952 | 1230.214 | 1.937 | 27.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.937m exceeded limit=1.800m |
| 80 | 55 | 4.40 | aborted | failed:unexpected_error | - | - | 731.684 | 2263.356 | 2485.944 | 1.888 | 12.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.888m exceeded limit=1.800m |
| 80 | 60 | 4.80 | aborted | failed:unexpected_error | - | - | 407.769 | 926.523 | 2172.007 | 1.852 | 31.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.852m exceeded limit=1.800m |
| 80 | 65 | 5.20 | aborted | failed:unexpected_error | - | - | 382.335 | 736.774 | 3040.568 | 2.159 | 42.6 | unexpected_error | early_abort_cart_limit: cart_pos=-2.159m exceeded limit=1.800m |
| 80 | 70 | 5.60 | aborted | failed:unexpected_error | - | - | 1143.106 | 3714.130 | 4079.135 | 1.819 | 19.8 | unexpected_error | early_abort_cart_limit: cart_pos=-1.819m exceeded limit=1.800m |
| 80 | 75 | 6 | aborted | failed:unexpected_error | - | - | 938.552 | 1369.416 | 1625.346 | 1.872 | 13.3 | unexpected_error | early_abort_cart_limit: cart_pos=-1.872m exceeded limit=1.800m |
| 90 | 5 | 0.45 | aborted | failed:unexpected_error | - | - | 56.724 | 105.725 | 115.738 | 2.674 | 71.6 | unexpected_error | early_abort_cart_limit: cart_pos=2.674m exceeded limit=1.800m |
| 90 | 10 | 0.90 | aborted | failed:unexpected_error | - | - | 132.706 | 264.698 | 265.714 | 2.200 | 73.4 | unexpected_error | early_abort_cart_limit: cart_pos=-2.200m exceeded limit=1.800m |
| 90 | 15 | 1.35 | aborted | failed:unexpected_error | - | - | 102.610 | 344.294 | 398.975 | 1.894 | 67.1 | unexpected_error | early_abort_cart_limit: cart_pos=-1.894m exceeded limit=1.800m |
| 90 | 20 | 1.80 | aborted | failed:unexpected_error | - | - | 301.332 | 723.045 | 826.959 | 2.415 | 32.1 | unexpected_error | early_abort_cart_limit: cart_pos=-2.415m exceeded limit=1.800m |
| 90 | 25 | 2.25 | aborted | failed:unexpected_error | - | - | 480.265 | 925.397 | 1159.915 | 2.251 | 30.0 | unexpected_error | early_abort_cart_limit: cart_pos=2.251m exceeded limit=1.800m |
| 90 | 30 | 2.70 | aborted | failed:unexpected_error | - | - | 479.249 | 800.746 | 1170.020 | 2.024 | 41.1 | unexpected_error | early_abort_cart_limit: cart_pos=2.024m exceeded limit=1.800m |
| 90 | 35 | 3.15 | aborted | failed:unexpected_error | - | - | 139.223 | 434.112 | 515.532 | 1.934 | 16.7 | unexpected_error | early_abort_cart_limit: cart_pos=1.934m exceeded limit=1.800m |
| 90 | 40 | 3.60 | aborted | failed:unexpected_error | - | - | 362.187 | 1040.428 | 1775.730 | 2.063 | 28.9 | unexpected_error | early_abort_cart_limit: cart_pos=-2.063m exceeded limit=1.800m |
| 90 | 45 | 4.05 | aborted | failed:early_abort_slow_convergence | - | - | 541.940 | 1296.808 | 2378.782 | 1.702 | 47.5 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 90 | 50 | 4.50 | aborted | failed:early_abort_slow_convergence | - | - | 595.534 | 1249.280 | 2679.921 | 1.700 | 28.2 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 90 | 55 | 4.95 | aborted | failed:unexpected_error | - | - | 793.094 | 1722.863 | 1952.106 | 1.995 | 33.1 | unexpected_error | early_abort_cart_limit: cart_pos=1.995m exceeded limit=1.800m |
| 90 | 60 | 5.40 | aborted | failed:unexpected_error | - | - | 508.052 | 1258.021 | 1499.341 | 2.000 | 25.7 | unexpected_error | early_abort_cart_limit: cart_pos=2.000m exceeded limit=1.800m |
| 90 | 65 | 5.85 | aborted | failed:unexpected_error | - | - | 637.884 | 1081.961 | 1126.622 | 1.907 | 14.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.907m exceeded limit=1.800m |
| 90 | 70 | 6.30 | aborted | failed:unexpected_error | - | - | 2241.850 | 3561.707 | 3571.478 | 1.822 | 13.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.822m exceeded limit=1.800m |
| 90 | 75 | 6.75 | aborted | failed:unexpected_error | - | - | 724.351 | 1904.846 | 2714.857 | 1.984 | 15.9 | unexpected_error | early_abort_cart_limit: cart_pos=-1.984m exceeded limit=1.800m |
| 100 | 5 | 0.50 | aborted | failed:unexpected_error | - | - | 60.543 | 98.976 | 116.670 | 1.902 | 78.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.902m exceeded limit=1.800m |
| 100 | 10 | 1 | aborted | failed:unexpected_error | - | - | 37.911 | 110.308 | 131.357 | 1.845 | 15.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.845m exceeded limit=1.800m |
| 100 | 15 | 1.50 | aborted | failed:early_abort_slow_convergence | - | - | 27.994 | 28.977 | 219.607 | 0.021 | 0 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 100 | 20 | 2 | aborted | failed:unexpected_error | - | - | 143.967 | 400.165 | 447.510 | 1.831 | 16.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.831m exceeded limit=1.800m |
| 100 | 25 | 2.50 | aborted | failed:early_abort_slow_convergence | - | - | 262.866 | 673.755 | 731.852 | 1.800 | 40.8 | early_abort_slow_convergence | early_abort_slow_convergence: sim_time=3.60s exceeded cutoff=3.56s |
| 100 | 30 | 3 | aborted | failed:unexpected_error | - | - | 503.988 | 869.839 | 879.844 | 1.901 | 14.7 | unexpected_error | early_abort_cart_limit: cart_pos=-1.901m exceeded limit=1.800m |
| 100 | 35 | 3.50 | aborted | failed:unexpected_error | - | - | 341.621 | 803.654 | 900.833 | 2.224 | 22.4 | unexpected_error | early_abort_cart_limit: cart_pos=-2.224m exceeded limit=1.800m |
| 100 | 40 | 4 | aborted | failed:unexpected_error | - | - | 692.437 | 1023.733 | 1162.888 | 1.800 | 16.4 | unexpected_error | early_abort_cart_limit: cart_pos=1.800m exceeded limit=1.800m |
| 100 | 45 | 4.50 | aborted | failed:unexpected_error | - | - | 872.514 | 1440.026 | 2191.189 | 2.098 | 24.7 | unexpected_error | early_abort_cart_limit: cart_pos=2.098m exceeded limit=1.800m |
| 100 | 50 | 5 | aborted | failed:unexpected_error | - | - | 618.111 | 1598.051 | 1876.317 | 1.975 | 34.3 | unexpected_error | early_abort_cart_limit: cart_pos=1.975m exceeded limit=1.800m |
| 100 | 55 | 5.50 | aborted | failed:unexpected_error | - | - | 654.208 | 1138.709 | 1184.199 | 1.916 | 17.4 | unexpected_error | early_abort_cart_limit: cart_pos=-1.916m exceeded limit=1.800m |
| 100 | 60 | 6 | aborted | failed:unexpected_error | - | - | 811.119 | 2217.160 | 2322.700 | 2.180 | 27.9 | unexpected_error | early_abort_cart_limit: cart_pos=2.180m exceeded limit=1.800m |
| 100 | 65 | 6.50 | aborted | failed:unexpected_error | - | - | 656.169 | 1264.889 | 1415.554 | 1.999 | 28.5 | unexpected_error | early_abort_cart_limit: cart_pos=1.999m exceeded limit=1.800m |
| 100 | 70 | 7 | aborted | failed:unexpected_error | - | - | 725.658 | 1301.483 | 1661.951 | 2.132 | 31.4 | unexpected_error | early_abort_cart_limit: cart_pos=2.132m exceeded limit=1.800m |
| 100 | 75 | 7.50 | aborted | failed:unexpected_error | - | - | 1191.915 | 1441.952 | 1472.848 | 1.814 | 34.6 | unexpected_error | early_abort_cart_limit: cart_pos=-1.814m exceeded limit=1.800m |
