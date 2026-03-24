# Control-Interval Sweep Summary for 1 Pendulum (unbounded mode)

## Executive Summary

- Search space: 5 intervals × 6 horizons = 10 rows
- Successful / converged / feasible rows: 10 / 10 / 10
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 70 ms / H=10
- Feasibility context: feasible
- Control interval: 70 ms, Horizon: 10 (0.70 s)
- Score: 0
- Convergence time: 3.010 s
- Avg / P95 / Max solve: 0.415 / 0.717 / 1.218 ms
- Cart max displacement: 0.827 m
- Max force: 50.0 N

## Why This Won

- Ranked from 10 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 70 ms / H=10 with max solve time 1.218 ms.
- Smallest cart displacement among converged rows: 50 ms / H=25 with cart max 0.501 m.
- Feasible coverage is 1 of the explored grid; relaxed-feasible coverage is 1.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms / H=10 | feasible | 0 | 3.010 | 0.415 | 0.717 | 1.218 | 0.827 | 50.0 |
| 2 | 60 ms / H=15 | feasible | 0.261 | 3.120 | 0.561 | 0.821 | 9.158 | 0.870 | 50 |
| 3 | 20 ms / H=45 | feasible | 0.378 | 3.060 | 0.748 | 1.097 | 11.173 | 0.884 | 50 |
| 4 | 70 ms / H=15 | feasible | 0.383 | 3.150 | 0.577 | 0.898 | 6.995 | 0.618 | 50.0 |
| 5 | 30 ms / H=30 | feasible | 0.461 | 3.120 | 0.590 | 0.810 | 35.768 | 0.901 | 50 |
| 6 | 50 ms / H=20 | feasible | 0.483 | 3.150 | 0.741 | 0.794 | 39.352 | 0.775 | 50.0 |
| 7 | 60 ms / H=20 | feasible | 0.567 | 3.360 | 0.542 | 0.877 | 2.942 | 0.560 | 50 |
| 8 | 50 ms / H=25 | feasible | 0.778 | 3.400 | 0.795 | 0.890 | 43.465 | 0.501 | 50.0 |

## Failure / Exclusion Breakdown

- `failed_run`: 0
- `nonfinite_convergence`: 0
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 10

## Best By Specialty

- Fastest convergence: 70 ms / H=10 (3.010 s)
- Lowest P95 solve time: 70 ms / H=10 (0.717 ms)
- Smallest cart displacement: 50 ms / H=25 (0.501 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=45 | feasible | 0.378 | 3.060 | 1.097 | 0.884 |
| 30 | 30 ms / H=30 | feasible | 0.461 | 3.120 | 0.810 | 0.901 |
| 50 | 50 ms / H=20 | feasible | 0.483 | 3.150 | 0.794 | 0.775 |
| 60 | 60 ms / H=15 | feasible | 0.261 | 3.120 | 0.821 | 0.870 |
| 70 | 70 ms / H=10 | feasible | 0 | 3.010 | 0.717 | 0.827 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 70 ms / H=10 | feasible | 0 | 3.010 | 0.717 | 0.827 |
| 15 | 60 ms / H=15 | feasible | 0.261 | 3.120 | 0.821 | 0.870 |
| 20 | 50 ms / H=20 | feasible | 0.483 | 3.150 | 0.794 | 0.775 |
| 25 | 50 ms / H=25 | feasible | 0.778 | 3.400 | 0.890 | 0.501 |
| 30 | 30 ms / H=30 | feasible | 0.461 | 3.120 | 0.810 | 0.901 |
| 45 | 20 ms / H=45 | feasible | 0.378 | 3.060 | 1.097 | 0.884 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 20 | 45 | 0.90 | success | feasible | 0.378 | 3.060 | 0.748 | 1.097 | 11.173 | 0.884 | 50 | none | - |
| 30 | 30 | 0.90 | success | feasible | 0.461 | 3.120 | 0.590 | 0.810 | 35.768 | 0.901 | 50 | none | - |
| 50 | 20 | 1 | success | feasible | 0.483 | 3.150 | 0.741 | 0.794 | 39.352 | 0.775 | 50.0 | none | - |
| 50 | 25 | 1.25 | success | feasible | 0.778 | 3.400 | 0.795 | 0.890 | 43.465 | 0.501 | 50.0 | none | - |
| 60 | 15 | 0.90 | success | feasible | 0.261 | 3.120 | 0.561 | 0.821 | 9.158 | 0.870 | 50 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.567 | 3.360 | 0.542 | 0.877 | 2.942 | 0.560 | 50 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0.900 | 3.840 | 0.641 | 0.995 | 3.242 | 0.663 | 50 | none | - |
| 70 | 10 | 0.70 | success | feasible | 0 | 3.010 | 0.415 | 0.717 | 1.218 | 0.827 | 50.0 | none | - |
| 70 | 15 | 1.05 | success | feasible | 0.383 | 3.150 | 0.577 | 0.898 | 6.995 | 0.618 | 50.0 | none | - |
| 70 | 20 | 1.40 | success | feasible | 0.789 | 3.570 | 0.724 | 1.127 | 6.703 | 0.616 | 50.0 | none | - |
