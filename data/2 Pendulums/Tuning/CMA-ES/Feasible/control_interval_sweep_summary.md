# Control-Interval Sweep Summary for 2 Pendulums (deadline_enforced mode)

## Executive Summary

- Search space: 6 intervals × 5 horizons = 10 rows
- Successful / converged / feasible rows: 10 / 8 / 8
- Sweep mode: `deadline_enforced`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 80 ms / H=10
- Feasibility context: feasible
- Control interval: 80 ms, Horizon: 10 (0.80 s)
- Score: 0.200
- Convergence time: 2.400 s
- Avg / P95 / Max solve: 0.691 / 0.775 / 21.792 ms
- Cart max displacement: 0.822 m
- Max force: 36.4 N

## Why This Won

- Ranked from 8 scoreable candidates after `strict` filtering.
- It offers the best conservative tradeoff between convergence speed and P95 solve time.

## Landscape Insights

- Best latency headroom row: 90 ms / H=15 with max solve time 2.228 ms.
- Smallest cart displacement among converged rows: 90 ms / H=15 with cart max 0.517 m.
- Feasible coverage is 0.800 of the explored grid; relaxed-feasible coverage is 0.800.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 80 ms / H=10 | feasible | 0.200 | 2.400 | 0.691 | 0.775 | 21.792 | 0.822 | 36.4 |
| 2 | 60 ms / H=25 | feasible | 0.264 | 2.100 | 1.065 | 1.508 | 7.453 | 0.745 | 32.1 |
| 3 | 50 ms / H=30 | feasible | 0.307 | 2.100 | 1.103 | 1.730 | 11.865 | 0.747 | 32.3 |
| 4 | 90 ms / H=15 | feasible | 0.436 | 2.700 | 0.830 | 1.182 | 2.228 | 0.517 | 27.7 |
| 5 | 60 ms / H=15 | feasible | 0.521 | 2.700 | 0.681 | 1.202 | 5.755 | 0.890 | 33.0 |
| 6 | 80 ms / H=15 | feasible | 0.729 | 3.040 | 0.748 | 1.319 | 3.152 | 0.815 | 29.8 |
| 7 | 70 ms / H=10 | feasible | 0.743 | 3.850 | 0.571 | 0.756 | 6.082 | 0.655 | 46.4 |
| 8 | 40 ms / H=30 | feasible | 0.800 | 2.880 | 1.065 | 1.654 | 9.742 | 0.783 | 41.1 |

## Failure / Exclusion Breakdown

- `failed_run`: 0
- `nonfinite_convergence`: 2
- `incomplete_hold`: 0
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 8

## Best By Specialty

- Fastest convergence: 60 ms / H=25 (2.100 s)
- Lowest P95 solve time: 70 ms / H=10 (0.756 ms)
- Smallest cart displacement: 90 ms / H=15 (0.517 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 40 | 40 ms / H=30 | feasible | 0.800 | 2.880 | 1.654 | 0.783 |
| 50 | 50 ms / H=30 | feasible | 0.307 | 2.100 | 1.730 | 0.747 |
| 60 | 60 ms / H=25 | feasible | 0.264 | 2.100 | 1.508 | 0.745 |
| 70 | 70 ms / H=10 | feasible | 0.743 | 3.850 | 0.756 | 0.655 |
| 80 | 80 ms / H=10 | feasible | 0.200 | 2.400 | 0.775 | 0.822 |
| 90 | 90 ms / H=15 | feasible | 0.436 | 2.700 | 1.182 | 0.517 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 10 | 80 ms / H=10 | feasible | 0.200 | 2.400 | 0.775 | 0.822 |
| 15 | 90 ms / H=15 | feasible | 0.436 | 2.700 | 1.182 | 0.517 |
| 20 | 50 ms / H=20 | nonfinite_convergence | - | - | 1.810 | 445.060 |
| 25 | 60 ms / H=25 | feasible | 0.264 | 2.100 | 1.508 | 0.745 |
| 30 | 50 ms / H=30 | feasible | 0.307 | 2.100 | 1.730 | 0.747 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 40 | 30 | 1.20 | success | feasible | 0.800 | 2.880 | 1.065 | 1.654 | 9.742 | 0.783 | 41.1 | none | - |
| 50 | 20 | 1 | success | nonfinite_convergence | - | - | 1.048 | 1.810 | 17.312 | 445.060 | 80 | none | - |
| 50 | 30 | 1.50 | success | feasible | 0.307 | 2.100 | 1.103 | 1.730 | 11.865 | 0.747 | 32.3 | none | - |
| 60 | 15 | 0.90 | success | feasible | 0.521 | 2.700 | 0.681 | 1.202 | 5.755 | 0.890 | 33.0 | none | - |
| 60 | 25 | 1.50 | success | feasible | 0.264 | 2.100 | 1.065 | 1.508 | 7.453 | 0.745 | 32.1 | none | - |
| 70 | 10 | 0.70 | success | feasible | 0.743 | 3.850 | 0.571 | 0.756 | 6.082 | 0.655 | 46.4 | none | - |
| 70 | 20 | 1.40 | success | nonfinite_convergence | - | - | 1.669 | 2.293 | 21.471 | 118.190 | 80 | none | - |
| 80 | 10 | 0.80 | success | feasible | 0.200 | 2.400 | 0.691 | 0.775 | 21.792 | 0.822 | 36.4 | none | - |
| 80 | 15 | 1.20 | success | feasible | 0.729 | 3.040 | 0.748 | 1.319 | 3.152 | 0.815 | 29.8 | none | - |
| 90 | 15 | 1.35 | success | feasible | 0.436 | 2.700 | 0.830 | 1.182 | 2.228 | 0.517 | 27.7 | none | - |
