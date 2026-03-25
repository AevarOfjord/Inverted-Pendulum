# Control-Interval Sweep Summary for 3 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 4 intervals × 8 horizons = 10 rows
- Successful / converged / feasible rows: 10 / 6 / 0
- Sweep mode: `deadline_enforced`
- Recommendation mode: `no_viable_config`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- No viable config found: 4 never converged, 6 missed control deadlines.

## Why This Won

- No row remained scoreable after feasibility filtering.

## Landscape Insights

- Best latency headroom row: 40 ms / H=60 with max solve time 52.374 ms.
- Smallest cart displacement among converged rows: 20 ms / H=45 with cart max 0.883 m.
- Feasible coverage is 0 of the explored grid; relaxed-feasible coverage is 0.

## Failure / Exclusion Breakdown

- `failed_run`: 0
- `nonfinite_convergence`: 4
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 6
- `feasible`: 0

## Best By Specialty

- Smallest cart displacement: 20 ms / H=45 (0.883 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=45 | deadline_missed | - | 2.060 | 3.637 | 0.883 |
| 30 | 30 ms / H=60 | deadline_missed | - | 2.310 | 4.846 | 1.019 |
| 40 | 40 ms / H=35 | deadline_missed | - | 2.680 | 3.585 | 1.124 |
| 50 | 50 ms / H=25 | nonfinite_convergence | - | - | 2.938 | 140.320 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 5 | 40 ms / H=5 | nonfinite_convergence | - | - | 0.815 | 25.216 |
| 25 | 50 ms / H=25 | nonfinite_convergence | - | - | 2.938 | 140.320 |
| 35 | 40 ms / H=35 | deadline_missed | - | 2.680 | 3.585 | 1.124 |
| 45 | 20 ms / H=45 | deadline_missed | - | 2.060 | 3.637 | 0.883 |
| 55 | 20 ms / H=55 | deadline_missed | - | 2.360 | 4.095 | 1.193 |
| 60 | 30 ms / H=60 | deadline_missed | - | 2.310 | 4.846 | 1.019 |
| 65 | 30 ms / H=65 | deadline_missed | - | 2.880 | 4.900 | 1.200 |
| 75 | 20 ms / H=75 | nonfinite_convergence | - | - | 11.897 | 430.299 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 20 | 45 | 0.90 | success | deadline_missed | - | 2.060 | 2.414 | 3.637 | 56.567 | 0.883 | 80 | none | - |
| 20 | 55 | 1.10 | success | deadline_missed | - | 2.360 | 2.865 | 4.095 | 65.851 | 1.193 | 80 | none | - |
| 20 | 75 | 1.50 | success | nonfinite_convergence | - | - | 6.186 | 11.897 | 74.696 | 430.299 | 80 | none | - |
| 30 | 60 | 1.80 | success | deadline_missed | - | 2.310 | 3.498 | 4.846 | 72.214 | 1.019 | 78.4 | none | - |
| 30 | 65 | 1.95 | success | deadline_missed | - | 2.880 | 3.471 | 4.900 | 55.883 | 1.200 | 79.4 | none | - |
| 40 | 5 | 0.20 | success | nonfinite_convergence | - | - | 0.573 | 0.815 | 2.885 | 25.216 | 80 | none | - |
| 40 | 25 | 1 | success | nonfinite_convergence | - | - | 2.651 | 4.639 | 10.011 | 418.239 | 80 | none | - |
| 40 | 35 | 1.40 | success | deadline_missed | - | 2.680 | 2.853 | 3.585 | 78.318 | 1.124 | 80 | none | - |
| 40 | 60 | 2.40 | success | deadline_missed | - | 3.400 | 4.295 | 5.635 | 52.374 | 1.123 | 74.6 | none | - |
| 50 | 25 | 1.25 | success | nonfinite_convergence | - | - | 1.700 | 2.938 | 32.212 | 140.320 | 80 | none | - |
