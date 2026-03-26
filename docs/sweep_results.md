# Sweep Results

This page is the maintained current-state summary of the published winners and sweep outputs. It is a status page, not a methodology document.

The tables below are refreshed from the current sweep CSVs by `scripts/update_readme.py`.

## Current Winners: Real Time Feasible

These rows are the current published winners from the deadline-enforced mode.

<!-- WINNERS_TABLE_FEASIBLE_START -->
| Links | Interval | Horizon | Horizon [s] | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Score |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 ms | 10 | 0.50 | 3.650 | 0.317 | 0.456 | 0.683 | 1.473 | 80.0 | 0.050 |
| 2 | 70 ms | 10 | 0.70 | 1.820 | 0.748 | 0.988 | 2.295 | 0.532 | 50.3 | 0.017 |
| 3 | 30 ms | 30 | 0.90 | 1.920 | 2.222 | 3.580 | 12.901 | 1.034 | 80.0 | 0.000 |
| 4 | 60 ms | 15 | 0.90 | 4.380 | 3.852 | 9.461 | 13.458 | 1.242 | 79.9 | 0.000 |
| 5 | 30 ms | 35 | 1.05 | 2.370 | 4.613 | 14.237 | 24.832 | 1.027 | 76.2 | 0.088 |
<!-- WINNERS_TABLE_FEASIBLE_END -->

## Current Winners: Non Real Time Feasible

These rows show the current best quality result from the unconstrained mode.

<!-- WINNERS_TABLE_QUALITY_START -->
| Links | Interval | Horizon | Horizon [s] | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Score |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 ms | 10 | 0.50 | 3.650 | 0.325 | 0.483 | 0.716 | 1.473 | 80.0 | 0.054 |
| 2 | 70 ms | 10 | 0.70 | 1.820 | 0.908 | 1.623 | 2.192 | 0.532 | 50.3 | 0.000 |
| 3 | 30 ms | 30 | 0.90 | 1.920 | 2.314 | 3.773 | 6.546 | 1.034 | 80.0 | 0.000 |
| 4 | 50 ms | 20 | 1.00 | 1.800 | 12.130 | 37.560 | 55.551 | 0.779 | 60.1 | 0.053 |
| 5 | 30 ms | 35 | 1.05 | 2.370 | 15.562 | 49.152 | 106.158 | 1.027 | 76.2 | 0.087 |
| 6 | 50 ms | 35 | 1.75 | 2.400 | 84.207 | 184.635 | 301.908 | 1.253 | 51.2 | 0.162 |
| 7 | 30 ms | 40 | 1.20 | 2.340 | 26.516 | 57.367 | 151.809 | 1.245 | 80.0 | 0.000 |
<!-- WINNERS_TABLE_QUALITY_END -->

## What The Modes Mean

- **Real Time Feasible**
  - the solver deadline is enforced
  - this is the deployability-oriented comparison mode
- **Non Real Time Feasible**
  - the deadline is removed
  - this is the quality-oriented comparison mode

The deadline-enforced versus unconstrained split tells you whether the main bottleneck is controller quality or solver budget.

## Coverage By Link Count

This table summarizes the current shape of the search space and how many rows survived the main filters.

<!-- COVERAGE_TABLE_START -->
| Links | Mode | Successful | Real-time safe | Converged | Feasible |
| ---: | --- | ---: | ---: | ---: | ---: |
| 1 | Real Time Feasible | 26 | 15 | 26 | 15 |
| 1 | Non Real Time Feasible | 28 | 20 | 25 | 25 |
| 2 | Real Time Feasible | 41 | 19 | 41 | 19 |
| 2 | Non Real Time Feasible | 35 | 28 | 35 | 35 |
| 3 | Real Time Feasible | 12 | 6 | 11 | 6 |
| 3 | Non Real Time Feasible | 14 | 9 | 14 | 13 |
| 4 | Real Time Feasible | 4 | 2 | 1 | 1 |
| 4 | Non Real Time Feasible | 22 | 2 | 21 | 19 |
| 5 | Non Real Time Feasible | 15 | 0 | 13 | 9 |
| 6 | Real Time Feasible | 67 | 0 | 0 | 0 |
| 6 | Non Real Time Feasible | 17 | 0 | 16 | 14 |
| 7 | Non Real Time Feasible | 27 | 0 | 15 | 15 |
| 8 | Non Real Time Feasible | 64 | 1 | 0 | 0 |
<!-- COVERAGE_TABLE_END -->

## Practical Takeaways

- `1..3` links are the cleanest real-time-safe-in-simulation cases.
- `4..5` links show the clearest tradeoff between feasible timing and unconstrained quality.
- `6..7` links are currently most useful as quality-only studies.
- `8` links should be treated as an aspirational upper bound rather than a launch-ready result.

## Rebuild This Page

Re-score and regenerate from existing outputs:

```bash
make results-all
```

For one link count:

```bash
make results-7
```

The detailed machine-generated reports live under:

- `data/<N> Pendulum(s)/Tuning/Sweep/Feasible/`
- `data/<N> Pendulum(s)/Tuning/Sweep/Nonfeasible/`

## Related Docs

- [Launch overview](launch_overview.md)
- [Sweep methodology](sweep_methodology.md)
- [Hardware deployment notes](hardware_deployment.md)
