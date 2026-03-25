# Control-Interval Sweep Summary for 5 Pendulums (unbounded mode)

## Executive Summary

- Search space: 6 intervals × 6 horizons = 10 rows
- Successful / converged / feasible rows: 10 / 4 / 3
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 70 ms / H=30
- Feasibility context: feasible
- Control interval: 70 ms, Horizon: 30 (2.10 s)
- Score: 0
- Convergence time: 3.150 s
- Avg / P95 / Max solve: 66.840 / 175.596 / 397.159 ms
- Cart max displacement: 1.593 m
- Max force: 57.6 N

## Why This Won

- Ranked from 3 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 70 ms / H=30 with max solve time 397.159 ms.
- Smallest cart displacement among converged rows: 60 ms / H=30 with cart max 1.351 m.
- Feasible coverage is 0.300 of the explored grid; relaxed-feasible coverage is 0.300.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms / H=30 | feasible | 0 | 3.150 | 66.840 | 175.596 | 397.159 | 1.593 | 57.6 |
| 2 | 90 ms / H=25 | feasible | 0.500 | 3.960 | 89.202 | 318.864 | 406.935 | 1.570 | 39.3 |
| 3 | 70 ms / H=35 | feasible | 1 | 4.060 | 103.793 | 315.557 | 761.234 | 1.456 | 61.2 |

## Failure / Exclusion Breakdown

- `failed_run`: 0
- `nonfinite_convergence`: 6
- `incomplete_hold`: 1
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 3

## Best By Specialty

- Fastest convergence: 70 ms / H=30 (3.150 s)
- Lowest P95 solve time: 70 ms / H=30 (175.596 ms)
- Smallest cart displacement: 60 ms / H=30 (1.351 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=60 | nonfinite_convergence | - | - | 19.349 | 0.017 |
| 30 | 30 ms / H=65 | nonfinite_convergence | - | - | 24.117 | 0.017 |
| 50 | 50 ms / H=40 | nonfinite_convergence | - | - | 253.589 | 22.252 |
| 60 | 60 ms / H=30 | incomplete_hold | - | 3.240 | 125.386 | 1.351 |
| 70 | 70 ms / H=30 | feasible | 0 | 3.150 | 175.596 | 1.593 |
| 90 | 90 ms / H=25 | feasible | 0.500 | 3.960 | 318.864 | 1.570 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 25 | 90 ms / H=25 | feasible | 0.500 | 3.960 | 318.864 | 1.570 |
| 30 | 70 ms / H=30 | feasible | 0 | 3.150 | 175.596 | 1.593 |
| 35 | 70 ms / H=35 | feasible | 1 | 4.060 | 315.557 | 1.456 |
| 40 | 50 ms / H=40 | nonfinite_convergence | - | - | 253.589 | 22.252 |
| 60 | 20 ms / H=60 | nonfinite_convergence | - | - | 19.349 | 0.017 |
| 65 | 20 ms / H=65 | nonfinite_convergence | - | - | 21.338 | 0.017 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 20 | 60 | 1.20 | success | nonfinite_convergence | - | - | 13.003 | 19.349 | 148.223 | 0.017 | 0 | none | - |
| 20 | 65 | 1.30 | success | nonfinite_convergence | - | - | 13.478 | 21.338 | 147.583 | 0.017 | 0 | none | - |
| 30 | 65 | 1.95 | success | nonfinite_convergence | - | - | 16.138 | 24.117 | 88.466 | 0.017 | 0 | none | - |
| 50 | 40 | 2 | success | nonfinite_convergence | - | - | 72.103 | 253.589 | 343.159 | 22.252 | 74.1 | none | - |
| 60 | 30 | 1.80 | success | incomplete_hold | - | 3.240 | 40.121 | 125.386 | 192.653 | 1.351 | 79.0 | none | - |
| 60 | 40 | 2.40 | success | nonfinite_convergence | - | - | 81.858 | 255.101 | 335.314 | 27.552 | 77.9 | none | - |
| 70 | 25 | 1.75 | success | nonfinite_convergence | - | - | 54.686 | 185.638 | 316.006 | 6.206 | 74.9 | none | - |
| 70 | 30 | 2.10 | success | feasible | 0 | 3.150 | 66.840 | 175.596 | 397.159 | 1.593 | 57.6 | none | - |
| 70 | 35 | 2.45 | success | feasible | 1 | 4.060 | 103.793 | 315.557 | 761.234 | 1.456 | 61.2 | none | - |
| 90 | 25 | 2.25 | success | feasible | 0.500 | 3.960 | 89.202 | 318.864 | 406.935 | 1.570 | 39.3 | none | - |
