# Control-Interval Sweep Summary for 2 Pendulums (unbounded mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 44 / 44 / 44
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 50 ms / H=15
- Feasibility context: feasible
- Control interval: 50 ms, Horizon: 15 (0.75 s)
- Score: 0.065
- Convergence time: 1.700 s
- Avg / P95 / Max solve: 0.347 / 0.449 / 5.984 ms
- Cart max displacement: 0.432 m
- Max force: 43.3 N

## Why This Won

- Ranked from 44 scoreable candidates after `strict` filtering.
- It offers the best conservative tradeoff between convergence speed and P95 solve time.

## Landscape Insights

- Best latency headroom row: 30 ms / H=20 with max solve time 0.667 ms.
- Smallest cart displacement among converged rows: 50 ms / H=15 with cart max 0.432 m.
- Feasible coverage is 0.293 of the explored grid; relaxed-feasible coverage is 0.293.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 ms / H=15 | feasible | 0.065 | 1.700 | 0.347 | 0.449 | 5.984 | 0.432 | 43.3 |
| 2 | 30 ms / H=20 | feasible | 0.088 | 1.800 | 0.250 | 0.310 | 0.667 | 0.630 | 56.8 |
| 3 | 20 ms / H=30 | feasible | 0.098 | 1.680 | 0.376 | 0.498 | 0.795 | 0.586 | 80.0 |
| 4 | 10 ms / H=55 | feasible | 0.128 | 1.610 | 0.577 | 0.675 | 1.119 | 0.820 | 80 |
| 5 | 10 ms / H=60 | feasible | 0.151 | 1.660 | 0.598 | 0.680 | 1.121 | 0.564 | 80.0 |
| 6 | 10 ms / H=50 | feasible | 0.153 | 1.580 | 0.598 | 0.802 | 17.307 | 0.974 | 80 |
| 7 | 40 ms / H=35 | feasible | 0.158 | 1.960 | 0.589 | 0.766 | 2.209 | 0.533 | 30.3 |
| 8 | 30 ms / H=45 | feasible | 0.162 | 1.920 | 0.609 | 0.885 | 2.861 | 0.456 | 31.4 |

## Failure / Exclusion Breakdown

- `failed_run`: 106
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 44

## Best By Specialty

- Fastest convergence: 10 ms / H=50 (1.580 s)
- Lowest P95 solve time: 30 ms / H=20 (0.310 ms)
- Smallest cart displacement: 50 ms / H=15 (0.432 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=55 | feasible | 0.128 | 1.610 | 0.675 | 0.820 |
| 20 | 20 ms / H=30 | feasible | 0.098 | 1.680 | 0.498 | 0.586 |
| 30 | 30 ms / H=20 | feasible | 0.088 | 1.800 | 0.310 | 0.630 |
| 40 | 40 ms / H=35 | feasible | 0.158 | 1.960 | 0.766 | 0.533 |
| 50 | 50 ms / H=15 | feasible | 0.065 | 1.700 | 0.449 | 0.432 |
| 60 | 60 ms / H=25 | feasible | 0.414 | 2.100 | 6.383 | 0.707 |
| 70 | 70 ms / H=20 | feasible | 0.226 | 2.030 | 2.403 | 0.435 |
| 80 | 80 ms / H=10 | feasible | 0.501 | 2.160 | 7.135 | 0.685 |
| 90 | 90 ms / H=35 | feasible | 0.879 | 5.490 | 9.388 | 1.405 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 90 ms / H=5 | failed:track_limit_exceeded | - | 2.430 | 0.827 | 1.500 |
| 10 | 80 ms / H=10 | feasible | 0.501 | 2.160 | 7.135 | 0.685 |
| 15 | 50 ms / H=15 | feasible | 0.065 | 1.700 | 0.449 | 0.432 |
| 20 | 30 ms / H=20 | feasible | 0.088 | 1.800 | 0.310 | 0.630 |
| 25 | 60 ms / H=25 | feasible | 0.414 | 2.100 | 6.383 | 0.707 |
| 30 | 20 ms / H=30 | feasible | 0.098 | 1.680 | 0.498 | 0.586 |
| 35 | 40 ms / H=35 | feasible | 0.158 | 1.960 | 0.766 | 0.533 |
| 40 | 40 ms / H=40 | feasible | 0.388 | 2.120 | 3.402 | 0.778 |
| 45 | 30 ms / H=45 | feasible | 0.162 | 1.920 | 0.885 | 0.456 |
| 50 | 10 ms / H=50 | feasible | 0.153 | 1.580 | 0.802 | 0.974 |
| 55 | 10 ms / H=55 | feasible | 0.128 | 1.610 | 0.675 | 0.820 |
| 60 | 10 ms / H=60 | feasible | 0.151 | 1.660 | 0.680 | 0.564 |
| 65 | 20 ms / H=65 | feasible | 0.190 | 1.920 | 0.854 | 0.437 |
| 70 | 10 ms / H=70 | feasible | 0.719 | 2.270 | 4.100 | 0.812 |
| 75 | 10 ms / H=75 | feasible | 0.627 | 2.160 | 5.275 | 0.793 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 0.273 | 0.480 | 3.658 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 10 | 0.10 | aborted | failed:slow_convergence | - | - | 0.456 | 0.783 | 4.596 | 1.313 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.67s exceeded cutoff=2.66s |
| 10 | 15 | 0.15 | aborted | failed:slow_convergence | - | - | 1.463 | 1.761 | 44.356 | 1.369 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 1.597 | 5.811 | 40.107 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 0.982 | 2.058 | 7.091 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.905 | 2.846 | 11.469 | 1.500 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 10 | 35 | 0.35 | aborted | failed:slow_convergence | - | - | 1.074 | 2.209 | 19.794 | 1.418 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.67s exceeded cutoff=2.66s |
| 10 | 40 | 0.40 | aborted | failed:slow_convergence | - | - | 1.429 | 2.568 | 60.779 | 1.238 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.67s exceeded cutoff=2.66s |
| 10 | 45 | 0.45 | aborted | failed:slow_convergence | - | - | 1.042 | 1.607 | 6.483 | 1.019 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.67s exceeded cutoff=2.66s |
| 10 | 50 | 0.50 | success | feasible | 0.153 | 1.580 | 0.598 | 0.802 | 17.307 | 0.974 | 80 | none | - |
| 10 | 55 | 0.55 | success | feasible | 0.128 | 1.610 | 0.577 | 0.675 | 1.119 | 0.820 | 80 | none | - |
| 10 | 60 | 0.60 | success | feasible | 0.151 | 1.660 | 0.598 | 0.680 | 1.121 | 0.564 | 80.0 | none | - |
| 10 | 65 | 0.65 | success | feasible | 0.837 | 2.350 | 2.960 | 10.588 | 75.154 | 0.791 | 65.3 | none | - |
| 10 | 70 | 0.70 | success | feasible | 0.719 | 2.270 | 1.835 | 4.100 | 22.686 | 0.812 | 65.0 | none | - |
| 10 | 75 | 0.75 | success | feasible | 0.627 | 2.160 | 2.088 | 5.275 | 83.891 | 0.793 | 72.6 | none | - |
| 20 | 5 | 0.10 | aborted | failed:slow_convergence | - | - | 0.205 | 0.383 | 1.240 | 1.416 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.68s exceeded cutoff=2.66s |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 1.262 | 2.848 | 11.194 | 1.504 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.504m exceeded limit=1.500m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 1.597 | 7.037 | 16.663 | 1.513 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.513m exceeded limit=1.500m |
| 20 | 20 | 0.40 | aborted | failed:slow_convergence | - | - | 0.602 | 1.002 | 6.595 | 1.350 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.68s exceeded cutoff=2.66s |
| 20 | 25 | 0.50 | aborted | failed:slow_convergence | - | - | 1.031 | 2.699 | 13.650 | 0.718 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.68s exceeded cutoff=2.66s |
| 20 | 30 | 0.60 | success | feasible | 0.098 | 1.680 | 0.376 | 0.498 | 0.795 | 0.586 | 80.0 | none | - |
| 20 | 35 | 0.70 | success | feasible | 0.763 | 2.380 | 1.034 | 2.210 | 23.123 | 0.830 | 54.8 | none | - |
| 20 | 40 | 0.80 | success | feasible | 0.571 | 2.160 | 1.386 | 2.773 | 36.797 | 0.804 | 60.2 | none | - |
| 20 | 45 | 0.90 | success | feasible | 0.452 | 2.040 | 2.088 | 7.257 | 85.527 | 0.773 | 37.3 | none | - |
| 20 | 50 | 1 | success | feasible | 0.410 | 2.040 | 1.201 | 2.471 | 9.032 | 0.757 | 32.5 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.563 | 2.140 | 2.814 | 10.515 | 55.089 | 0.769 | 32.6 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.665 | 2.220 | 2.028 | 4.776 | 27.444 | 0.687 | 33.7 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.190 | 1.920 | 0.706 | 0.854 | 7.287 | 0.437 | 31.9 | none | - |
| 20 | 70 | 1.40 | aborted | failed:slow_convergence | - | - | 2.994 | 8.326 | 20.971 | 0.887 | 41.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.68s exceeded cutoff=2.66s |
| 20 | 75 | 1.50 | aborted | failed:slow_convergence | - | - | 2.258 | 4.319 | 10.466 | 0.748 | 33.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 0.281 | 0.566 | 1.537 | 1.502 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.502m exceeded limit=1.500m |
| 30 | 10 | 0.30 | aborted | failed:slow_convergence | - | - | 1.147 | 4.423 | 17.555 | 1.438 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 15 | 0.45 | aborted | failed:slow_convergence | - | - | 1.014 | 3.387 | 12.124 | 1.295 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 20 | 0.60 | success | feasible | 0.088 | 1.800 | 0.250 | 0.310 | 0.667 | 0.630 | 56.8 | none | - |
| 30 | 25 | 0.75 | success | feasible | 0.488 | 2.220 | 0.727 | 1.455 | 14.268 | 0.813 | 53.7 | none | - |
| 30 | 30 | 0.90 | success | feasible | 0.385 | 2.130 | 1.104 | 2.190 | 36.716 | 0.866 | 34.9 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.392 | 2.130 | 1.009 | 2.233 | 11.738 | 0.798 | 33.4 | none | - |
| 30 | 40 | 1.20 | success | feasible | 0.612 | 2.250 | 1.368 | 2.994 | 16.949 | 0.715 | 32.3 | none | - |
| 30 | 45 | 1.35 | success | feasible | 0.162 | 1.920 | 0.609 | 0.885 | 2.861 | 0.456 | 31.4 | none | - |
| 30 | 50 | 1.50 | success | feasible | 0.638 | 2.340 | 1.203 | 2.068 | 8.870 | 0.748 | 33.3 | none | - |
| 30 | 55 | 1.65 | aborted | failed:slow_convergence | - | - | 1.687 | 2.715 | 8.183 | 0.771 | 33.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.67s exceeded cutoff=2.66s |
| 30 | 60 | 1.80 | success | feasible | 0.907 | 2.610 | 2.860 | 11.587 | 38.246 | 0.839 | 34.0 | none | - |
| 30 | 65 | 1.95 | aborted | failed:slow_convergence | - | - | 3.400 | 12.603 | 30.721 | 0.903 | 27.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 30 | 70 | 2.10 | aborted | failed:slow_convergence | - | - | 3.537 | 11.546 | 43.524 | 0.791 | 28.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.67s exceeded cutoff=2.66s |
| 30 | 75 | 2.25 | success | feasible | 0.902 | 3.030 | 2.039 | 5.754 | 25.174 | 0.858 | 29.1 | none | - |
| 40 | 5 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 0.916 | 3.844 | 4.418 | 1.501 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.501m exceeded limit=1.500m |
| 40 | 10 | 0.40 | aborted | failed:slow_convergence | - | - | 0.437 | 0.774 | 1.061 | 1.456 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 15 | 0.60 | aborted | failed:slow_convergence | - | - | 0.538 | 0.767 | 0.850 | 0.703 | 52.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.68s exceeded cutoff=2.66s |
| 40 | 20 | 0.80 | success | feasible | 0.167 | 2 | 0.430 | 0.592 | 1.048 | 0.620 | 45.2 | none | - |
| 40 | 25 | 1 | success | feasible | 0.451 | 2.200 | 1.003 | 1.590 | 16.782 | 0.831 | 34.3 | none | - |
| 40 | 30 | 1.20 | success | feasible | 0.602 | 2.280 | 2.046 | 3.047 | 137.100 | 0.743 | 33.6 | none | - |
| 40 | 35 | 1.40 | success | feasible | 0.158 | 1.960 | 0.589 | 0.766 | 2.209 | 0.533 | 30.3 | none | - |
| 40 | 40 | 1.60 | success | feasible | 0.388 | 2.120 | 1.510 | 3.402 | 10.710 | 0.778 | 29.2 | none | - |
| 40 | 45 | 1.80 | success | feasible | 0.802 | 2.560 | 1.915 | 4.447 | 36.709 | 0.922 | 29.9 | none | - |
| 40 | 50 | 2 | aborted | failed:slow_convergence | - | - | 3.239 | 8.454 | 30.547 | 1.039 | 80.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.64s exceeded cutoff=2.61s |
| 40 | 55 | 2.20 | aborted | failed:slow_convergence | - | - | 3.427 | 8.027 | 36.742 | 0.984 | 28.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 40 | 60 | 2.40 | aborted | failed:slow_convergence | - | - | 3.459 | 8.657 | 18.176 | 1.026 | 29.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.68s exceeded cutoff=2.66s |
| 40 | 65 | 2.60 | aborted | failed:slow_convergence | - | - | 3.839 | 11.829 | 20.686 | 0.986 | 28.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.68s exceeded cutoff=2.66s |
| 40 | 70 | 2.80 | aborted | failed:slow_convergence | - | - | 2.364 | 3.200 | 8.236 | 0.497 | 26.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.68s exceeded cutoff=2.66s |
| 40 | 75 | 3 | aborted | failed:slow_convergence | - | - | 2.661 | 3.794 | 16.446 | 0.798 | 28.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 0.347 | 0.563 | 0.628 | 1.504 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.504m exceeded limit=1.500m |
| 50 | 10 | 0.50 | aborted | failed:slow_convergence | - | - | 0.656 | 1.700 | 4.338 | 1.076 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.66s |
| 50 | 15 | 0.75 | success | feasible | 0.065 | 1.700 | 0.347 | 0.449 | 5.984 | 0.432 | 43.3 | none | - |
| 50 | 20 | 1 | success | feasible | 0.384 | 2.150 | 0.837 | 2.221 | 4.871 | 0.855 | 34.4 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.542 | 2.300 | 1.016 | 1.895 | 9.055 | 0.665 | 32.7 | none | - |
| 50 | 30 | 1.50 | aborted | failed:slow_convergence | - | - | 1.207 | 2.032 | 3.168 | 1.446 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 35 | 1.75 | success | feasible | 0.723 | 2.600 | 1.515 | 3.331 | 22.038 | 0.918 | 27.6 | none | - |
| 50 | 40 | 2 | aborted | failed:slow_convergence | - | - | 1.592 | 2.947 | 5.709 | 1.167 | 30.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.66s |
| 50 | 45 | 2.25 | aborted | failed:slow_convergence | - | - | 1.407 | 2.028 | 2.870 | 1.158 | 31.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.66s |
| 50 | 50 | 2.50 | aborted | failed:slow_convergence | - | - | 3.309 | 8.516 | 15.946 | 1.185 | 28.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 55 | 2.75 | aborted | failed:slow_convergence | - | - | 1.998 | 3.346 | 5.620 | 1.074 | 29.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.66s |
| 50 | 60 | 3 | aborted | failed:slow_convergence | - | - | 5.526 | 17.229 | 28.944 | 0.753 | 26.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 65 | 3.25 | aborted | failed:slow_convergence | - | - | 5.502 | 18.775 | 37.100 | 1.199 | 38.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 50 | 70 | 3.50 | aborted | failed:slow_convergence | - | - | 2.864 | 5.855 | 11.716 | 1.230 | 41.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.66s |
| 50 | 75 | 3.75 | aborted | failed:slow_convergence | - | - | 11.309 | 29.631 | 54.821 | 1.185 | 31.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 0.664 | 0.674 | 11.632 | 1.722 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.722m exceeded limit=1.500m |
| 60 | 10 | 0.60 | aborted | failed:slow_convergence | - | - | 0.550 | 1.281 | 2.491 | 0.864 | 55.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 15 | 0.90 | success | feasible | 0.644 | 2.580 | 0.683 | 1.389 | 8.480 | 0.945 | 31.8 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.743 | 2.340 | 1.643 | 7.454 | 13.930 | 0.733 | 32.9 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0.414 | 2.100 | 1.651 | 6.383 | 16.536 | 0.707 | 26.6 | none | - |
| 60 | 30 | 1.80 | aborted | failed:slow_convergence | - | - | 1.309 | 2.999 | 6.652 | 1.082 | 29.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.66s |
| 60 | 35 | 2.10 | aborted | failed:slow_convergence | - | - | 1.388 | 2.011 | 8.109 | 1.341 | 30.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.66s |
| 60 | 40 | 2.40 | aborted | failed:slow_convergence | - | - | 1.476 | 2.534 | 5.658 | 1.306 | 28.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 45 | 2.70 | aborted | failed:slow_convergence | - | - | 2.861 | 11.550 | 12.726 | 1.467 | 31.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 50 | 3 | aborted | failed:slow_convergence | - | - | 2.004 | 5.262 | 9.001 | 0.828 | 33.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 55 | 3.30 | aborted | failed:slow_convergence | - | - | 2.832 | 8.454 | 15.322 | 1.117 | 31.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.66s |
| 60 | 60 | 3.60 | aborted | failed:slow_convergence | - | - | 3.876 | 7.641 | 10.609 | 1.102 | 31.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.66s |
| 60 | 65 | 3.90 | aborted | failed:slow_convergence | - | - | 2.796 | 6.838 | 16.983 | 1.210 | 33.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 70 | 4.20 | aborted | failed:slow_convergence | - | - | 3.483 | 10.586 | 20.509 | 1.127 | 29.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.82s exceeded cutoff=2.80s |
| 60 | 75 | 4.50 | aborted | failed:slow_convergence | - | - | 2.117 | 3.105 | 3.412 | 0.936 | 28.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.66s |
| 70 | 5 | 0.35 | aborted | failed:slow_convergence | - | - | 0.762 | 2.378 | 5.800 | 1.351 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 10 | 0.70 | aborted | failed:slow_convergence | - | - | 1.030 | 1.779 | 14.507 | 0.586 | 41.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 15 | 1.05 | success | feasible | 0.605 | 2.380 | 0.882 | 1.574 | 8.732 | 0.941 | 31.0 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.226 | 2.030 | 1.107 | 2.403 | 7.420 | 0.435 | 31.3 | none | - |
| 70 | 25 | 1.75 | aborted | failed:slow_convergence | - | - | 1.647 | 6.944 | 10.152 | 1.058 | 31.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 30 | 2.10 | aborted | failed:slow_convergence | - | - | 2.232 | 4.181 | 13.503 | 1.300 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.73s exceeded cutoff=2.66s |
| 70 | 35 | 2.45 | success | feasible | 0.842 | 4.340 | 2.161 | 6.701 | 33.061 | 1.353 | 30.5 | none | - |
| 70 | 40 | 2.80 | aborted | failed:slow_convergence | - | - | 3.377 | 4.647 | 61.056 | 1.496 | 31.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 45 | 3.15 | aborted | failed:slow_convergence | - | - | 4.791 | 15.322 | 46.470 | 0.850 | 28.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 50 | 3.50 | aborted | failed:slow_convergence | - | - | 3.198 | 8.038 | 8.813 | 1.169 | 29.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 55 | 3.85 | aborted | failed:slow_convergence | - | - | 3.858 | 6.638 | 31.466 | 1.250 | 33.8 | slow_convergence | early_abort_slow_convergence: sim_time=2.73s exceeded cutoff=2.66s |
| 70 | 60 | 4.20 | aborted | failed:slow_convergence | - | - | 2.706 | 4.866 | 9.013 | 1.292 | 26.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 70 | 65 | 4.55 | success | feasible | 0.881 | 6.650 | 2.925 | 6.958 | 63.462 | 1.112 | 33.2 | none | - |
| 70 | 70 | 4.90 | aborted | failed:slow_convergence | - | - | 3.387 | 5.959 | 7.406 | 0.986 | 34.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.73s exceeded cutoff=2.66s |
| 70 | 75 | 5.25 | aborted | failed:slow_convergence | - | - | 7.783 | 21.932 | 26.384 | 1.098 | 33.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.73s exceeded cutoff=2.66s |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 0.480 | 0.668 | 8.296 | 2.698 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.698m exceeded limit=1.500m |
| 80 | 10 | 0.80 | success | feasible | 0.501 | 2.160 | 1.941 | 7.135 | 29.352 | 0.685 | 34.2 | none | - |
| 80 | 15 | 1.20 | success | feasible | 0.502 | 2.320 | 0.791 | 1.043 | 8.973 | 0.604 | 30.1 | none | - |
| 80 | 20 | 1.60 | success | feasible | 0.578 | 2.160 | 2.521 | 11.247 | 42.816 | 0.862 | 33.9 | none | - |
| 80 | 25 | 2 | aborted | failed:slow_convergence | - | - | 3.031 | 12.168 | 15.518 | 1.485 | 37.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.66s |
| 80 | 30 | 2.40 | aborted | failed:slow_convergence | - | - | 3.672 | 14.574 | 23.252 | 1.485 | 28.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.66s |
| 80 | 35 | 2.80 | aborted | failed:slow_convergence | - | - | 6.591 | 25.578 | 50.524 | 1.126 | 25.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 40 | 3.20 | aborted | failed:slow_convergence | - | - | 2.635 | 6.264 | 10.734 | 0.758 | 30.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.66s |
| 80 | 45 | 3.60 | aborted | failed:slow_convergence | - | - | 2.545 | 5.188 | 7.456 | 1.201 | 30.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.66s |
| 80 | 50 | 4 | aborted | failed:slow_convergence | - | - | 8.458 | 23.601 | 39.925 | 1.431 | 28.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 55 | 4.40 | aborted | failed:slow_convergence | - | - | 8.516 | 22.932 | 28.351 | 1.278 | 31.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.66s |
| 80 | 60 | 4.80 | aborted | failed:slow_convergence | - | - | 2.976 | 4.487 | 8.349 | 1.144 | 32.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.66s |
| 80 | 65 | 5.20 | aborted | failed:slow_convergence | - | - | 3.526 | 5.857 | 14.685 | 1.080 | 27.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.66s |
| 80 | 70 | 5.60 | aborted | failed:slow_convergence | - | - | 10.292 | 26.542 | 32.529 | 1.279 | 28.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 80 | 75 | 6 | aborted | failed:slow_convergence | - | - | 6.438 | 16.714 | 25.471 | 1.148 | 32.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.72s exceeded cutoff=2.66s |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | 2.430 | 0.463 | 0.827 | 9.533 | 1.500 | 53.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 0.840 | 1.280 | 2.504 | 1.523 | 75.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.523m exceeded limit=1.500m |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 2.140 | 6.491 | 15.934 | 1.629 | 43.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.629m exceeded limit=1.500m |
| 90 | 20 | 1.80 | aborted | failed:slow_convergence | - | - | 2.378 | 6.701 | 13.012 | 1.224 | 48.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.66s |
| 90 | 25 | 2.25 | aborted | failed:slow_convergence | - | - | 4.128 | 16.698 | 20.156 | 1.496 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.66s |
| 90 | 30 | 2.70 | aborted | failed:slow_convergence | - | - | 3.810 | 11.039 | 23.466 | 1.224 | 36.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 35 | 3.15 | success | feasible | 0.879 | 5.490 | 3.152 | 9.388 | 44.194 | 1.405 | 29.6 | none | - |
| 90 | 40 | 3.60 | aborted | failed:slow_convergence | - | - | 2.596 | 4.570 | 11.121 | 1.173 | 23.1 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.66s |
| 90 | 45 | 4.05 | aborted | failed:slow_convergence | - | - | 3.201 | 6.842 | 8.888 | 1.420 | 35.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.66s |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 4.428 | 12.297 | 18.127 | 1.500 | 18.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 55 | 4.95 | aborted | failed:track_limit_exceeded | - | - | 10.750 | 25.293 | 39.224 | 1.500 | 18.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.500m exceeded limit=1.500m |
| 90 | 60 | 5.40 | aborted | failed:slow_convergence | - | - | 4.115 | 10.192 | 13.704 | 1.197 | 25.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 65 | 5.85 | aborted | failed:slow_convergence | - | - | 4.478 | 9.014 | 10.650 | 1.076 | 25.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.66s |
| 90 | 70 | 6.30 | aborted | failed:slow_convergence | - | - | 10.781 | 25.291 | 35.254 | 1.457 | 39.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.88s exceeded cutoff=2.80s |
| 90 | 75 | 6.75 | aborted | failed:track_limit_exceeded | - | - | 4.425 | 6.171 | 7.962 | 1.500 | 13.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.500m exceeded limit=1.500m |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 0.442 | 0.568 | 0.585 | 2.074 | 64.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.074m exceeded limit=1.500m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 2.866 | 16.361 | 28.006 | 1.949 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.949m exceeded limit=1.500m |
| 100 | 15 | 1.50 | aborted | failed:slow_convergence | - | - | 1.901 | 7.053 | 8.857 | 1.346 | 80 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.66s |
| 100 | 20 | 2 | aborted | failed:slow_convergence | - | - | 1.754 | 5.679 | 6.251 | 1.450 | 71.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.66s |
| 100 | 25 | 2.50 | aborted | failed:slow_convergence | - | - | 3.926 | 13.238 | 24.676 | 1.500 | 53.7 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.66s |
| 100 | 30 | 3 | aborted | failed:slow_convergence | - | - | 2.423 | 7.666 | 10.428 | 1.188 | 24.9 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 35 | 3.50 | aborted | failed:slow_convergence | - | - | 2.411 | 3.680 | 6.157 | 1.219 | 23.5 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.66s |
| 100 | 40 | 4 | aborted | failed:slow_convergence | - | - | 2.286 | 3.787 | 4.687 | 1.412 | 24.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 45 | 4.50 | aborted | failed:slow_convergence | - | - | 3.140 | 7.306 | 11.970 | 1.357 | 25.4 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.66s |
| 100 | 50 | 5 | aborted | failed:slow_convergence | - | - | 3.474 | 6.439 | 9.913 | 1.294 | 33.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.66s |
| 100 | 55 | 5.50 | aborted | failed:slow_convergence | - | - | 4.961 | 8.987 | 11.396 | 1.385 | 23.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.66s |
| 100 | 60 | 6 | aborted | failed:slow_convergence | - | - | 7.440 | 24.711 | 30.424 | 1.141 | 28.3 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 65 | 6.50 | aborted | failed:slow_convergence | - | - | 10.618 | 23.126 | 28.829 | 1.483 | 30.0 | slow_convergence | early_abort_slow_convergence: sim_time=2.80s exceeded cutoff=2.80s |
| 100 | 70 | 7 | aborted | failed:slow_convergence | - | - | 5.231 | 9.108 | 17.168 | 1.500 | 27.2 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.66s |
| 100 | 75 | 7.50 | aborted | failed:slow_convergence | - | - | 7.000 | 11.971 | 15.232 | 1.405 | 23.6 | slow_convergence | early_abort_slow_convergence: sim_time=2.70s exceeded cutoff=2.66s |
