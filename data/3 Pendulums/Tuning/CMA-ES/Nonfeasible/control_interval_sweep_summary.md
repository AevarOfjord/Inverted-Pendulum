# Control-Interval Sweep Summary for 3 Pendulums (unbounded mode)

## Executive Summary

- Search space: 4 intervals × 8 horizons = 10 rows
- Successful / converged / feasible rows: 10 / 4 / 4
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 20 ms / H=45
- Feasibility context: feasible
- Control interval: 20 ms, Horizon: 45 (0.90 s)
- Score: 0.100
- Convergence time: 2.060 s
- Avg / P95 / Max solve: 2.171 / 3.112 / 69.885 ms
- Cart max displacement: 0.883 m
- Max force: 80 N

## Why This Won

- Ranked from 4 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 20 ms / H=55 with max solve time 41.091 ms.
- Smallest cart displacement among converged rows: 20 ms / H=45 with cart max 0.883 m.
- Feasible coverage is 0.400 of the explored grid; relaxed-feasible coverage is 0.400.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 20 ms / H=45 | feasible | 0.100 | 2.060 | 2.171 | 3.112 | 69.885 | 0.883 | 80 |
| 2 | 30 ms / H=60 | feasible | 0.233 | 2.310 | 3.297 | 4.614 | 66.932 | 1.019 | 78.4 |
| 3 | 20 ms / H=55 | feasible | 0.767 | 2.360 | 2.850 | 4.418 | 41.091 | 1.193 | 80 |
| 4 | 20 ms / H=65 | feasible | 0.900 | 2.500 | 2.943 | 4.352 | 50.759 | 1.056 | 80 |

## Failure / Exclusion Breakdown

- `failed_run`: 0
- `nonfinite_convergence`: 6
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 4

## Best By Specialty

- Fastest convergence: 20 ms / H=45 (2.060 s)
- Lowest P95 solve time: 20 ms / H=45 (3.112 ms)
- Smallest cart displacement: 20 ms / H=45 (0.883 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=45 | feasible | 0.100 | 2.060 | 3.112 | 0.883 |
| 30 | 30 ms / H=60 | feasible | 0.233 | 2.310 | 4.614 | 1.019 |
| 40 | 40 ms / H=25 | nonfinite_convergence | - | - | 3.999 | 418.239 |
| 50 | 50 ms / H=25 | nonfinite_convergence | - | - | 3.088 | 140.320 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 25 | 50 ms / H=25 | nonfinite_convergence | - | - | 3.088 | 140.320 |
| 30 | 50 ms / H=30 | nonfinite_convergence | - | - | 4.141 | 30.288 |
| 40 | 30 ms / H=40 | nonfinite_convergence | - | - | 5.144 | 480.960 |
| 45 | 20 ms / H=45 | feasible | 0.100 | 2.060 | 3.112 | 0.883 |
| 55 | 20 ms / H=55 | feasible | 0.767 | 2.360 | 4.418 | 1.193 |
| 60 | 30 ms / H=60 | feasible | 0.233 | 2.310 | 4.614 | 1.019 |
| 65 | 20 ms / H=65 | feasible | 0.900 | 2.500 | 4.352 | 1.056 |
| 75 | 20 ms / H=75 | nonfinite_convergence | - | - | 11.822 | 430.264 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 20 | 45 | 0.90 | success | feasible | 0.100 | 2.060 | 2.171 | 3.112 | 69.885 | 0.883 | 80 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.767 | 2.360 | 2.850 | 4.418 | 41.091 | 1.193 | 80 | none | - |
| 20 | 65 | 1.30 | success | feasible | 0.900 | 2.500 | 2.943 | 4.352 | 50.759 | 1.056 | 80 | none | - |
| 20 | 75 | 1.50 | success | nonfinite_convergence | - | - | 5.706 | 11.822 | 75.393 | 430.264 | 80 | none | - |
| 30 | 30 | 0.90 | success | nonfinite_convergence | - | - | 2.628 | 4.764 | 25.702 | 75.437 | 80 | none | - |
| 30 | 40 | 1.20 | success | nonfinite_convergence | - | - | 2.784 | 5.144 | 61.291 | 480.960 | 80 | none | - |
| 30 | 60 | 1.80 | success | feasible | 0.233 | 2.310 | 3.297 | 4.614 | 66.932 | 1.019 | 78.4 | none | - |
| 40 | 25 | 1 | success | nonfinite_convergence | - | - | 2.468 | 3.999 | 26.479 | 418.239 | 80 | none | - |
| 50 | 25 | 1.25 | success | nonfinite_convergence | - | - | 2.074 | 3.088 | 29.029 | 140.320 | 80 | none | - |
| 50 | 30 | 1.50 | success | nonfinite_convergence | - | - | 3.056 | 4.141 | 63.771 | 30.288 | 80 | none | - |
