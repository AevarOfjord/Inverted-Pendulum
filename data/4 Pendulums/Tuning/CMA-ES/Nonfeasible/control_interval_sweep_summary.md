# Control-Interval Sweep Summary for 4 Pendulums (unbounded mode)

## Executive Summary

- Search space: 5 intervals × 8 horizons = 10 rows
- Successful / converged / feasible rows: 10 / 9 / 8
- Sweep mode: `unbounded`
- Recommendation mode: `strict`
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart| <= 0.100 m

## Recommendation Card

- Winner: 50 ms / H=20
- Feasibility context: feasible
- Control interval: 50 ms, Horizon: 20 (1 s)
- Score: 0.043
- Convergence time: 1.750 s
- Avg / P95 / Max solve: 11.507 / 42.408 / 50.276 ms
- Cart max displacement: 0.645 m
- Max force: 66.0 N

## Why This Won

- Ranked from 8 scoreable candidates after `strict` filtering.
- It is the fastest-converging row among the scored shortlist.
- It also has the lowest P95 solve time among scored rows.

## Landscape Insights

- Best latency headroom row: 50 ms / H=20 with max solve time 50.276 ms.
- Smallest cart displacement among converged rows: 50 ms / H=20 with cart max 0.645 m.
- Feasible coverage is 0.800 of the explored grid; relaxed-feasible coverage is 0.800.

## Top Alternatives

| Rank | Candidate | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 ms / H=20 | feasible | 0.043 | 1.750 | 11.507 | 42.408 | 50.276 | 0.645 | 66.0 |
| 2 | 20 ms / H=50 | feasible | 0.314 | 1.800 | 13.156 | 58.326 | 172.999 | 0.854 | 80.0 |
| 3 | 40 ms / H=25 | feasible | 0.329 | 1.840 | 16.921 | 59.143 | 142.890 | 0.947 | 57.5 |
| 4 | 40 ms / H=30 | feasible | 0.386 | 2.280 | 16.201 | 54.887 | 145.881 | 1.296 | 48.3 |
| 5 | 60 ms / H=20 | feasible | 0.400 | 2.400 | 13.679 | 45.377 | 85.152 | 1.368 | 51.3 |
| 6 | 20 ms / H=60 | feasible | 0.800 | 2.900 | 23.588 | 78.905 | 367.706 | 1.194 | 80.0 |
| 7 | 20 ms / H=55 | feasible | 0.857 | 3.060 | 17.354 | 65.345 | 183.184 | 0.708 | 80.0 |
| 8 | 30 ms / H=35 | feasible | 0.871 | 3.540 | 13.765 | 51.009 | 126.896 | 1.350 | 80.0 |

## Failure / Exclusion Breakdown

- `failed_run`: 0
- `nonfinite_convergence`: 1
- `incomplete_hold`: 1
- `track_limit_exceeded`: 0
- `deadline_missed`: 0
- `feasible`: 8

## Best By Specialty

- Fastest convergence: 50 ms / H=20 (1.750 s)
- Lowest P95 solve time: 50 ms / H=20 (42.408 ms)
- Smallest cart displacement: 50 ms / H=20 (0.645 m)

## Best Row By Control Interval

| Interval [ms] | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 20 ms / H=50 | feasible | 0.314 | 1.800 | 58.326 | 0.854 |
| 30 | 30 ms / H=35 | feasible | 0.871 | 3.540 | 51.009 | 1.350 |
| 40 | 40 ms / H=25 | feasible | 0.329 | 1.840 | 59.143 | 0.947 |
| 50 | 50 ms / H=20 | feasible | 0.043 | 1.750 | 42.408 | 0.645 |
| 60 | 60 ms / H=20 | feasible | 0.400 | 2.400 | 45.377 | 1.368 |

## Best Row By Horizon

| Horizon | Best Available | Feasibility | Score | Conv. [s] | P95 Solve [ms] | Cart Max [m] |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 20 | 50 ms / H=20 | feasible | 0.043 | 1.750 | 42.408 | 0.645 |
| 25 | 40 ms / H=25 | feasible | 0.329 | 1.840 | 59.143 | 0.947 |
| 30 | 40 ms / H=30 | feasible | 0.386 | 2.280 | 54.887 | 1.296 |
| 35 | 30 ms / H=35 | feasible | 0.871 | 3.540 | 51.009 | 1.350 |
| 45 | 20 ms / H=45 | nonfinite_convergence | - | - | 95.646 | 187.167 |
| 50 | 20 ms / H=50 | feasible | 0.314 | 1.800 | 58.326 | 0.854 |
| 55 | 20 ms / H=55 | feasible | 0.857 | 3.060 | 65.345 | 0.708 |
| 60 | 20 ms / H=60 | feasible | 0.800 | 2.900 | 78.905 | 1.194 |

## Full Results

| Interval [ms] | Horizon | Horizon [s] | Status | Feasibility | Score | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Failure Category | Error |
| ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 20 | 45 | 0.90 | success | nonfinite_convergence | - | - | 29.840 | 95.646 | 184.153 | 187.167 | 80.0 | none | - |
| 20 | 50 | 1 | success | feasible | 0.314 | 1.800 | 13.156 | 58.326 | 172.999 | 0.854 | 80.0 | none | - |
| 20 | 55 | 1.10 | success | feasible | 0.857 | 3.060 | 17.354 | 65.345 | 183.184 | 0.708 | 80.0 | none | - |
| 20 | 60 | 1.20 | success | feasible | 0.800 | 2.900 | 23.588 | 78.905 | 367.706 | 1.194 | 80.0 | none | - |
| 30 | 35 | 1.05 | success | feasible | 0.871 | 3.540 | 13.765 | 51.009 | 126.896 | 1.350 | 80.0 | none | - |
| 40 | 25 | 1 | success | feasible | 0.329 | 1.840 | 16.921 | 59.143 | 142.890 | 0.947 | 57.5 | none | - |
| 40 | 30 | 1.20 | success | feasible | 0.386 | 2.280 | 16.201 | 54.887 | 145.881 | 1.296 | 48.3 | none | - |
| 50 | 20 | 1 | success | feasible | 0.043 | 1.750 | 11.507 | 42.408 | 50.276 | 0.645 | 66.0 | none | - |
| 50 | 25 | 1.25 | success | incomplete_hold | - | 2.350 | 17.197 | 53.451 | 116.857 | 178.533 | 32.5 | none | - |
| 60 | 20 | 1.20 | success | feasible | 0.400 | 2.400 | 13.679 | 45.377 | 85.152 | 1.368 | 51.3 | none | - |
