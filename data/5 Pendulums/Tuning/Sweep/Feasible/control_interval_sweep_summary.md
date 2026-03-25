# Control-Interval Sweep Summary for 5 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 10 intervals × 15 horizons = 150 rows
- Successful / converged / feasible rows: 40 / 0 / 0
- Sweep mode: `deadline_enforced`
- Recommendation mode: `no_viable_config`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- No viable config found: 110 failed, 40 never converged.

## Why This Won

- No row remained scoreable after feasibility filtering.

## Landscape Insights

- Feasible coverage is 0 of the explored grid; relaxed-feasible coverage is 0.

## Failure / Exclusion Breakdown

- `failed_run`: 110
- `nonfinite_convergence`: 40
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 0

## Best By Specialty


## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 10 ms / H=60 | nonfinite_convergence | - | - | 37.798 | 0.017 |
| 20 | 20 ms / H=40 | nonfinite_convergence | - | - | 30.735 | 0.017 |
| 30 | 30 ms / H=15 | nonfinite_convergence | - | - | 4.532 | 0.017 |
| 40 | 40 ms / H=40 | nonfinite_convergence | - | - | 63.787 | 0.017 |
| 50 | 50 ms / H=75 | nonfinite_convergence | - | - | 109.429 | 0.017 |
| 60 | 60 ms / H=50 | nonfinite_convergence | - | - | 222.603 | 0.017 |
| 70 | 70 ms / H=65 | nonfinite_convergence | - | - | 121.008 | 0.017 |
| 80 | 80 ms / H=65 | nonfinite_convergence | - | - | 168.543 | 0.017 |
| 90 | 90 ms / H=40 | nonfinite_convergence | - | - | 114.621 | 40.368 |
| 100 | 100 ms / H=50 | nonfinite_convergence | - | - | 123.503 | 49.016 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 15 | 30 ms / H=15 | nonfinite_convergence | - | - | 4.532 | 0.017 |
| 40 | 20 ms / H=40 | nonfinite_convergence | - | - | 30.735 | 0.017 |
| 45 | 20 ms / H=45 | nonfinite_convergence | - | - | 40.818 | 0.017 |
| 50 | 10 ms / H=50 | nonfinite_convergence | - | - | 46.912 | 0.017 |
| 55 | 10 ms / H=55 | nonfinite_convergence | - | - | 51.323 | 0.017 |
| 60 | 10 ms / H=60 | nonfinite_convergence | - | - | 37.798 | 0.017 |
| 65 | 10 ms / H=65 | nonfinite_convergence | - | - | 62.910 | 0.017 |
| 70 | 30 ms / H=70 | nonfinite_convergence | - | - | 51.409 | 0.017 |
| 75 | 10 ms / H=75 | nonfinite_convergence | - | - | 39.603 | 0.017 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | aborted | failed:track_limit_exceeded | - | - | 8.615 | 14.904 | 41.390 | 1.601 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.601m exceeded limit=1.600m |
| 10 | 10 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 11.335 | 18.820 | 46.733 | 1.605 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.605m exceeded limit=1.600m |
| 10 | 15 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 11.339 | 16.958 | 34.295 | 1.690 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.690m exceeded limit=1.600m |
| 10 | 20 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 13.544 | 22.386 | 38.325 | 1.642 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.642m exceeded limit=1.600m |
| 10 | 25 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 16.004 | 29.014 | 37.495 | 1.691 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.691m exceeded limit=1.600m |
| 10 | 30 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 20.634 | 37.404 | 57.068 | 1.655 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.655m exceeded limit=1.600m |
| 10 | 35 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 22.130 | 40.113 | 52.997 | 1.625 | 10.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.625m exceeded limit=1.600m |
| 10 | 40 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 27.861 | 45.592 | 81.741 | 1.634 | 22.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.634m exceeded limit=1.600m |
| 10 | 45 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 19.601 | 36.045 | 38.648 | 1.651 | 29.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.651m exceeded limit=1.600m |
| 10 | 50 | 0.50 | success | nonfinite_convergence | - | - | 24.871 | 46.912 | 158.482 | 0.017 | 0 | none | - |
| 10 | 55 | 0.55 | success | nonfinite_convergence | - | - | 27.873 | 51.323 | 208.866 | 0.017 | 0 | none | - |
| 10 | 60 | 0.60 | success | nonfinite_convergence | - | - | 23.987 | 37.798 | 128.578 | 0.017 | 0 | none | - |
| 10 | 65 | 0.65 | success | nonfinite_convergence | - | - | 32.227 | 62.910 | 123.702 | 0.017 | 0 | none | - |
| 10 | 70 | 0.70 | success | nonfinite_convergence | - | - | 30.573 | 60.616 | 176.550 | 0.017 | 0 | none | - |
| 10 | 75 | 0.75 | success | nonfinite_convergence | - | - | 25.951 | 39.603 | 69.580 | 0.017 | 0 | none | - |
| 20 | 5 | 0.10 | aborted | failed:track_limit_exceeded | - | - | 8.308 | 13.784 | 22.595 | 1.625 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.625m exceeded limit=1.600m |
| 20 | 10 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 20.487 | 26.950 | 40.680 | 1.620 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.620m exceeded limit=1.600m |
| 20 | 15 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 22.433 | 28.768 | 34.616 | 1.600 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.600m exceeded limit=1.600m |
| 20 | 20 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 25.402 | 47.014 | 53.879 | 1.682 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.682m exceeded limit=1.600m |
| 20 | 25 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 27.512 | 31.833 | 169.704 | 1.651 | 22.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.651m exceeded limit=1.600m |
| 20 | 30 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 27.487 | 37.439 | 47.243 | 1.638 | 18.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.638m exceeded limit=1.600m |
| 20 | 35 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 28.293 | 38.954 | 64.229 | 1.714 | 43.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.714m exceeded limit=1.600m |
| 20 | 40 | 0.80 | success | nonfinite_convergence | - | - | 25.683 | 30.735 | 78.217 | 0.017 | 0 | none | - |
| 20 | 45 | 0.90 | success | nonfinite_convergence | - | - | 30.040 | 40.818 | 86.544 | 0.017 | 0 | none | - |
| 20 | 50 | 1 | aborted | failed:track_limit_exceeded | - | - | 36.852 | 75.806 | 88.113 | 1.746 | 55.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.746m exceeded limit=1.600m |
| 20 | 55 | 1.10 | success | nonfinite_convergence | - | - | 38.337 | 69.010 | 147.912 | 0.017 | 0 | none | - |
| 20 | 60 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 39.846 | 57.925 | 90.222 | 1.655 | 20.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.655m exceeded limit=1.600m |
| 20 | 65 | 1.30 | success | nonfinite_convergence | - | - | 39.722 | 69.321 | 167.383 | 0.017 | 0 | none | - |
| 20 | 70 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 41.544 | 60.415 | 134.896 | 1.669 | 21.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.669m exceeded limit=1.600m |
| 20 | 75 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 41.222 | 85.474 | 111.769 | 1.601 | 9.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.601m exceeded limit=1.600m |
| 30 | 5 | 0.15 | aborted | failed:track_limit_exceeded | - | - | 13.458 | 28.034 | 39.237 | 1.650 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.650m exceeded limit=1.600m |
| 30 | 10 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 18.391 | 31.874 | 45.661 | 1.918 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.918m exceeded limit=1.600m |
| 30 | 15 | 0.45 | success | nonfinite_convergence | - | - | 3.842 | 4.532 | 14.714 | 0.017 | 0 | none | - |
| 30 | 20 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 22.332 | 34.556 | 39.234 | 1.613 | 70.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.613m exceeded limit=1.600m |
| 30 | 25 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 32.091 | 38.783 | 40.123 | 1.691 | 40.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.691m exceeded limit=1.600m |
| 30 | 30 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 30.359 | 52.920 | 62.413 | 1.669 | 9.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.669m exceeded limit=1.600m |
| 30 | 35 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 37.533 | 50.016 | 58.422 | 1.693 | 68.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.693m exceeded limit=1.600m |
| 30 | 40 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 36.665 | 44.055 | 47.919 | 1.720 | 24.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.720m exceeded limit=1.600m |
| 30 | 45 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 37.576 | 51.854 | 51.970 | 1.650 | 29.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.650m exceeded limit=1.600m |
| 30 | 50 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 64.695 | 162.840 | 407.793 | 1.640 | 7.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.640m exceeded limit=1.600m |
| 30 | 55 | 1.65 | success | nonfinite_convergence | - | - | 42.506 | 55.093 | 80.789 | 0.017 | 0 | none | - |
| 30 | 60 | 1.80 | success | nonfinite_convergence | - | - | 43.656 | 56.937 | 80.763 | 0.017 | 0 | none | - |
| 30 | 65 | 1.95 | success | nonfinite_convergence | - | - | 52.687 | 88.180 | 214.009 | 0.017 | 0 | none | - |
| 30 | 70 | 2.10 | success | nonfinite_convergence | - | - | 41.967 | 51.409 | 86.081 | 0.017 | 0 | none | - |
| 30 | 75 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 61.460 | 137.575 | 216.949 | 1.605 | 11.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.605m exceeded limit=1.600m |
| 40 | 5 | 0.20 | aborted | failed:track_limit_exceeded | - | - | 19.438 | 33.938 | 34.286 | 1.600 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.600m |
| 40 | 10 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 26.824 | 43.159 | 45.681 | 1.615 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.615m exceeded limit=1.600m |
| 40 | 15 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 48.803 | 62.750 | 66.220 | 1.686 | 70.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.686m exceeded limit=1.600m |
| 40 | 20 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 57.637 | 132.926 | 150.546 | 1.726 | 79.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.726m exceeded limit=1.600m |
| 40 | 25 | 1 | aborted | failed:track_limit_exceeded | - | - | 53.118 | 60.184 | 60.292 | 1.614 | 73.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.614m exceeded limit=1.600m |
| 40 | 30 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 52.328 | 65.692 | 72.709 | 1.823 | 29.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.823m exceeded limit=1.600m |
| 40 | 35 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 49.785 | 65.064 | 72.852 | 1.862 | 67.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.862m exceeded limit=1.600m |
| 40 | 40 | 1.60 | success | nonfinite_convergence | - | - | 53.209 | 63.787 | 121.171 | 0.017 | 0 | none | - |
| 40 | 45 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 94.004 | 133.150 | 135.533 | 1.672 | 26.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.672m exceeded limit=1.600m |
| 40 | 50 | 2 | success | nonfinite_convergence | - | - | 62.734 | 86.072 | 101.441 | 0.017 | 0 | none | - |
| 40 | 55 | 2.20 | aborted | failed:track_limit_exceeded | - | - | 66.801 | 97.020 | 113.355 | 1.692 | 7.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.692m exceeded limit=1.600m |
| 40 | 60 | 2.40 | success | nonfinite_convergence | - | - | 65.983 | 87.545 | 102.982 | 0.017 | 0 | none | - |
| 40 | 65 | 2.60 | success | nonfinite_convergence | - | - | 69.242 | 91.704 | 189.905 | 0.017 | 0 | none | - |
| 40 | 70 | 2.80 | success | nonfinite_convergence | - | - | 70.541 | 98.527 | 154.371 | 0.017 | 0 | none | - |
| 40 | 75 | 3 | success | nonfinite_convergence | - | - | 74.997 | 97.596 | 143.924 | 0.017 | 0 | none | - |
| 50 | 5 | 0.25 | aborted | failed:track_limit_exceeded | - | - | 27.488 | 57.747 | 80.345 | 1.832 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.832m exceeded limit=1.600m |
| 50 | 10 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 43.206 | 62.272 | 64.310 | 1.610 | 71.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.610m exceeded limit=1.600m |
| 50 | 15 | 0.75 | aborted | failed:track_limit_exceeded | - | - | 32.696 | 50.946 | 55.266 | 1.606 | 33.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.606m exceeded limit=1.600m |
| 50 | 20 | 1 | aborted | failed:track_limit_exceeded | - | - | 48.551 | 73.832 | 75.156 | 2.001 | 79.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=2.001m exceeded limit=1.600m |
| 50 | 25 | 1.25 | aborted | failed:track_limit_exceeded | - | - | 57.968 | 82.820 | 84.354 | 1.826 | 54.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.826m exceeded limit=1.600m |
| 50 | 30 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 67.222 | 114.205 | 117.286 | 1.772 | 32.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.772m exceeded limit=1.600m |
| 50 | 35 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 60.350 | 79.153 | 103.469 | 1.761 | 42.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.761m exceeded limit=1.600m |
| 50 | 40 | 2 | success | nonfinite_convergence | - | - | 78.102 | 122.172 | 184.165 | 0.017 | 0 | none | - |
| 50 | 45 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 107.374 | 188.820 | 210.234 | 1.724 | 31.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.724m exceeded limit=1.600m |
| 50 | 50 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 79.132 | 123.782 | 288.057 | 1.659 | 7.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.659m exceeded limit=1.600m |
| 50 | 55 | 2.75 | aborted | failed:track_limit_exceeded | - | - | 73.815 | 106.386 | 106.698 | 1.734 | 13.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.734m exceeded limit=1.600m |
| 50 | 60 | 3 | aborted | failed:track_limit_exceeded | - | - | 183.717 | 585.857 | 1120.358 | 1.689 | 18.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.689m exceeded limit=1.600m |
| 50 | 65 | 3.25 | aborted | failed:track_limit_exceeded | - | - | 85.978 | 136.010 | 162.590 | 1.700 | 7.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.700m exceeded limit=1.600m |
| 50 | 70 | 3.50 | success | nonfinite_convergence | - | - | 86.024 | 112.943 | 157.463 | 0.017 | 0 | none | - |
| 50 | 75 | 3.75 | success | nonfinite_convergence | - | - | 83.129 | 109.429 | 178.423 | 0.017 | 0 | none | - |
| 60 | 5 | 0.30 | aborted | failed:track_limit_exceeded | - | - | 15.976 | 24.740 | 32.072 | 1.600 | 18.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.600m exceeded limit=1.600m |
| 60 | 10 | 0.60 | aborted | failed:track_limit_exceeded | - | - | 37.166 | 58.475 | 67.503 | 1.887 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.887m exceeded limit=1.600m |
| 60 | 15 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 40.308 | 77.140 | 83.066 | 1.729 | 31.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.729m exceeded limit=1.600m |
| 60 | 20 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 53.028 | 81.710 | 95.996 | 1.783 | 13.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.783m exceeded limit=1.600m |
| 60 | 25 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 77.942 | 104.148 | 107.320 | 1.822 | 19.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.822m exceeded limit=1.600m |
| 60 | 30 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 94.993 | 154.441 | 280.431 | 1.682 | 17.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.682m exceeded limit=1.600m |
| 60 | 35 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 74.268 | 103.384 | 123.446 | 1.815 | 18.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.815m exceeded limit=1.600m |
| 60 | 40 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 89.499 | 134.406 | 181.278 | 1.659 | 14.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.659m exceeded limit=1.600m |
| 60 | 45 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 91.702 | 216.600 | 263.807 | 1.714 | 6.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.714m exceeded limit=1.600m |
| 60 | 50 | 3 | success | nonfinite_convergence | - | - | 105.349 | 222.603 | 294.768 | 0.017 | 0 | none | - |
| 60 | 55 | 3.30 | aborted | failed:track_limit_exceeded | - | - | 120.503 | 313.841 | 328.537 | 1.837 | 19.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.837m exceeded limit=1.600m |
| 60 | 60 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 150.939 | 306.469 | 383.912 | 1.838 | 19.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.838m exceeded limit=1.600m |
| 60 | 65 | 3.90 | aborted | failed:track_limit_exceeded | - | - | 203.662 | 432.656 | 487.432 | 1.753 | 22.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.753m exceeded limit=1.600m |
| 60 | 70 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 103.622 | 161.674 | 170.538 | 1.755 | 36.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.755m exceeded limit=1.600m |
| 60 | 75 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 130.556 | 358.299 | 466.827 | 1.667 | 2.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.667m exceeded limit=1.600m |
| 70 | 5 | 0.35 | aborted | failed:track_limit_exceeded | - | - | 26.814 | 54.546 | 83.255 | 1.654 | 80 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.654m exceeded limit=1.600m |
| 70 | 10 | 0.70 | aborted | failed:track_limit_exceeded | - | - | 47.572 | 72.812 | 77.157 | 1.767 | 77.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.767m exceeded limit=1.600m |
| 70 | 15 | 1.05 | aborted | failed:track_limit_exceeded | - | - | 83.532 | 111.694 | 135.947 | 1.767 | 68.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.767m exceeded limit=1.600m |
| 70 | 20 | 1.40 | aborted | failed:track_limit_exceeded | - | - | 77.073 | 99.805 | 100.458 | 1.872 | 24.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.872m exceeded limit=1.600m |
| 70 | 25 | 1.75 | aborted | failed:track_limit_exceeded | - | - | 100.217 | 146.083 | 155.654 | 1.875 | 12.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.875m exceeded limit=1.600m |
| 70 | 30 | 2.10 | aborted | failed:track_limit_exceeded | - | - | 89.197 | 169.199 | 186.597 | 1.668 | 36.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.668m exceeded limit=1.600m |
| 70 | 35 | 2.45 | aborted | failed:track_limit_exceeded | - | - | 95.905 | 125.698 | 132.701 | 1.635 | 48.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.635m exceeded limit=1.600m |
| 70 | 40 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 130.375 | 256.255 | 361.657 | 1.909 | 18.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.909m exceeded limit=1.600m |
| 70 | 45 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 104.503 | 144.302 | 183.753 | 1.806 | 7.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.806m exceeded limit=1.600m |
| 70 | 50 | 3.50 | success | nonfinite_convergence | - | - | 102.964 | 125.784 | 157.678 | 0.017 | 0 | none | - |
| 70 | 55 | 3.85 | aborted | failed:track_limit_exceeded | - | - | 98.016 | 125.269 | 149.844 | 2.003 | 37.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.003m exceeded limit=1.600m |
| 70 | 60 | 4.20 | aborted | failed:track_limit_exceeded | - | - | 170.670 | 411.913 | 568.965 | 1.765 | 13.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.765m exceeded limit=1.600m |
| 70 | 65 | 4.55 | success | nonfinite_convergence | - | - | 103.062 | 121.008 | 197.292 | 0.017 | 0 | none | - |
| 70 | 70 | 4.90 | success | nonfinite_convergence | - | - | 117.889 | 168.786 | 222.328 | 0.017 | 0 | none | - |
| 70 | 75 | 5.25 | aborted | failed:track_limit_exceeded | - | - | 152.927 | 334.969 | 455.079 | 1.638 | 0.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.638m exceeded limit=1.600m |
| 80 | 5 | 0.40 | aborted | failed:track_limit_exceeded | - | - | 31.674 | 61.698 | 93.675 | 1.636 | 42.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.636m exceeded limit=1.600m |
| 80 | 10 | 0.80 | aborted | failed:track_limit_exceeded | - | - | 57.485 | 86.021 | 87.273 | 1.682 | 61.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.682m exceeded limit=1.600m |
| 80 | 15 | 1.20 | aborted | failed:track_limit_exceeded | - | - | 103.513 | 152.622 | 160.060 | 1.737 | 39.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.737m exceeded limit=1.600m |
| 80 | 20 | 1.60 | aborted | failed:track_limit_exceeded | - | - | 91.377 | 153.619 | 182.840 | 1.797 | 11.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.797m exceeded limit=1.600m |
| 80 | 25 | 2 | aborted | failed:track_limit_exceeded | - | - | 102.691 | 131.307 | 149.165 | 1.674 | 10.2 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.674m exceeded limit=1.600m |
| 80 | 30 | 2.40 | aborted | failed:track_limit_exceeded | - | - | 86.258 | 126.104 | 180.020 | 1.672 | 7.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.672m exceeded limit=1.600m |
| 80 | 35 | 2.80 | aborted | failed:track_limit_exceeded | - | - | 97.112 | 129.383 | 159.954 | 1.686 | 5.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.686m exceeded limit=1.600m |
| 80 | 40 | 3.20 | aborted | failed:track_limit_exceeded | - | - | 108.342 | 136.988 | 141.683 | 1.785 | 29.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.785m exceeded limit=1.600m |
| 80 | 45 | 3.60 | aborted | failed:track_limit_exceeded | - | - | 126.199 | 193.208 | 231.560 | 1.769 | 16.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.769m exceeded limit=1.600m |
| 80 | 50 | 4 | aborted | failed:track_limit_exceeded | - | - | 159.972 | 319.368 | 374.536 | 1.770 | 17.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.770m exceeded limit=1.600m |
| 80 | 55 | 4.40 | aborted | failed:track_limit_exceeded | - | - | 166.774 | 319.331 | 377.736 | 1.721 | 6.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.721m exceeded limit=1.600m |
| 80 | 60 | 4.80 | aborted | failed:track_limit_exceeded | - | - | 115.227 | 171.305 | 181.580 | 1.618 | 15.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.618m exceeded limit=1.600m |
| 80 | 65 | 5.20 | success | nonfinite_convergence | - | - | 124.096 | 168.543 | 188.377 | 0.017 | 0 | none | - |
| 80 | 70 | 5.60 | aborted | failed:track_limit_exceeded | - | - | 135.191 | 186.701 | 189.866 | 1.831 | 29.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.831m exceeded limit=1.600m |
| 80 | 75 | 6 | success | nonfinite_convergence | - | - | 141.918 | 210.026 | 435.111 | 0.017 | 0 | none | - |
| 90 | 5 | 0.45 | aborted | failed:track_limit_exceeded | - | - | 71.884 | 113.084 | 118.208 | 1.709 | 80.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.709m exceeded limit=1.600m |
| 90 | 10 | 0.90 | aborted | failed:track_limit_exceeded | - | - | 75.179 | 115.495 | 132.572 | 2.197 | 44.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.197m exceeded limit=1.600m |
| 90 | 15 | 1.35 | aborted | failed:track_limit_exceeded | - | - | 98.867 | 119.365 | 122.609 | 1.640 | 31.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.640m exceeded limit=1.600m |
| 90 | 20 | 1.80 | aborted | failed:track_limit_exceeded | - | - | 127.594 | 190.282 | 284.330 | 1.613 | 2.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.613m exceeded limit=1.600m |
| 90 | 25 | 2.25 | aborted | failed:track_limit_exceeded | - | - | 110.831 | 149.073 | 166.317 | 1.856 | 34.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.856m exceeded limit=1.600m |
| 90 | 30 | 2.70 | aborted | failed:track_limit_exceeded | - | - | 106.334 | 134.627 | 137.926 | 1.601 | 20.4 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.601m exceeded limit=1.600m |
| 90 | 35 | 3.15 | aborted | failed:track_limit_exceeded | - | - | 135.317 | 217.579 | 275.644 | 1.788 | 3.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.788m exceeded limit=1.600m |
| 90 | 40 | 3.60 | success | nonfinite_convergence | - | - | 82.689 | 114.621 | 162.847 | 40.368 | 6.2 | none | - |
| 90 | 45 | 4.05 | success | nonfinite_convergence | - | - | 85.065 | 118.252 | 139.034 | 250.480 | 36.3 | none | - |
| 90 | 50 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 125.486 | 149.528 | 205.882 | 1.704 | 1.6 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.704m exceeded limit=1.600m |
| 90 | 55 | 4.95 | success | nonfinite_convergence | - | - | 113.402 | 182.456 | 314.450 | 17.180 | 9.3 | none | - |
| 90 | 60 | 5.40 | aborted | failed:track_limit_exceeded | - | - | 143.745 | 200.429 | 214.253 | 1.693 | 30.9 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.693m exceeded limit=1.600m |
| 90 | 65 | 5.85 | aborted | failed:track_limit_exceeded | - | - | 149.530 | 341.149 | 393.404 | 1.639 | 15.7 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.639m exceeded limit=1.600m |
| 90 | 70 | 6.30 | success | nonfinite_convergence | - | - | 130.653 | 229.823 | 279.868 | 0.017 | 0 | none | - |
| 90 | 75 | 6.75 | success | nonfinite_convergence | - | - | 181.705 | 346.287 | 394.020 | 0.017 | 0 | none | - |
| 100 | 5 | 0.50 | aborted | failed:track_limit_exceeded | - | - | 53.061 | 100.333 | 112.024 | 1.676 | 58.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.676m exceeded limit=1.600m |
| 100 | 10 | 1 | aborted | failed:track_limit_exceeded | - | - | 92.209 | 140.012 | 142.900 | 2.431 | 36.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-2.431m exceeded limit=1.600m |
| 100 | 15 | 1.50 | aborted | failed:track_limit_exceeded | - | - | 73.882 | 122.242 | 128.375 | 1.825 | 16.3 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.825m exceeded limit=1.600m |
| 100 | 20 | 2 | aborted | failed:track_limit_exceeded | - | - | 121.960 | 141.774 | 146.244 | 1.972 | 21.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.972m exceeded limit=1.600m |
| 100 | 25 | 2.50 | aborted | failed:track_limit_exceeded | - | - | 113.243 | 135.017 | 136.214 | 1.825 | 27.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.825m exceeded limit=1.600m |
| 100 | 30 | 3 | aborted | failed:track_limit_exceeded | - | - | 131.509 | 174.827 | 257.000 | 1.880 | 28.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.880m exceeded limit=1.600m |
| 100 | 35 | 3.50 | aborted | failed:track_limit_exceeded | - | - | 161.982 | 273.949 | 316.290 | 1.638 | 10.0 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.638m exceeded limit=1.600m |
| 100 | 40 | 4 | aborted | failed:track_limit_exceeded | - | - | 122.931 | 145.178 | 145.841 | 1.620 | 12.8 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.620m exceeded limit=1.600m |
| 100 | 45 | 4.50 | aborted | failed:track_limit_exceeded | - | - | 147.733 | 201.235 | 217.215 | 1.802 | 6.5 | track_limit_exceeded | early_abort_cart_limit: cart_pos=1.802m exceeded limit=1.600m |
| 100 | 50 | 5 | success | nonfinite_convergence | - | - | 89.016 | 123.503 | 214.459 | 49.016 | 7.2 | none | - |
| 100 | 55 | 5.50 | aborted | failed:track_limit_exceeded | - | - | 160.389 | 257.350 | 359.135 | 1.638 | 17.1 | track_limit_exceeded | early_abort_cart_limit: cart_pos=-1.638m exceeded limit=1.600m |
| 100 | 60 | 6 | success | nonfinite_convergence | - | - | 120.029 | 204.722 | 270.574 | 8.956 | 4.5 | none | - |
| 100 | 65 | 6.50 | success | nonfinite_convergence | - | - | 121.635 | 199.316 | 242.238 | 47.618 | 9.5 | none | - |
| 100 | 70 | 7 | success | nonfinite_convergence | - | - | 124.885 | 176.400 | 218.937 | 9.691 | 4.8 | none | - |
| 100 | 75 | 7.50 | success | nonfinite_convergence | - | - | 127.489 | 150.931 | 195.476 | 0.017 | 0 | none | - |
