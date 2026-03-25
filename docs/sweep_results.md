# Sweep Results

This page is the maintained current-state summary of the live sweep outputs. It is a status page, not a methodology document.

The tables below are refreshed from the current sweep CSVs by `scripts/update_readme.py`.

## Current Winners: Real Time Feasible

These rows are the current recommended winners from the deadline-enforced mode.

<!-- WINNERS_TABLE_FEASIBLE_START -->
| Links | Interval | Horizon | Horizon [s] | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Score |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms | 5 | 0.35 | 0.980 | 0.451 | 0.857 | 3.507 | 0.587 | 74.7 | 0.023 |
| 2 | 90 ms | 10 | 0.90 | 1.530 | 0.738 | 0.910 | 1.196 | 0.676 | 30.8 | 0.087 |
| 3 | 60 ms | 15 | 0.90 | 2.100 | 1.077 | 1.406 | 15.234 | 0.642 | 40.4 | 0.078 |
<!-- WINNERS_TABLE_FEASIBLE_END -->

## Current Winners: Non Real Time Feasible

These rows show the current best quality result from the unconstrained mode.

<!-- WINNERS_TABLE_QUALITY_START -->
| Links | Interval | Horizon | Horizon [s] | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Score |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms | 5 | 0.35 | 0.980 | 0.483 | 0.840 | 2.148 | 0.587 | 74.7 | 0.000 |
| 2 | 60 ms | 15 | 0.90 | 1.440 | 0.696 | 1.013 | 10.415 | 0.609 | 29.2 | 0.064 |
| 3 | 30 ms | 30 | 0.90 | 1.740 | 1.342 | 1.560 | 48.050 | 0.762 | 80.0 | 0.031 |
| 4 | 50 ms | 20 | 1.00 | 1.800 | 7.414 | 23.092 | 84.412 | 0.779 | 60.1 | 0.056 |
| 5 | 60 ms | 25 | 1.50 | 2.400 | 33.683 | 82.153 | 134.459 | 1.225 | 49.3 | 0.081 |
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
| 1 | Real Time Feasible | 54 | 14 | 54 | 14 |
| 1 | Non Real Time Feasible | 53 | 18 | 53 | 53 |
| 2 | Real Time Feasible | 54 | 17 | 54 | 17 |
| 2 | Non Real Time Feasible | 51 | 20 | 51 | 49 |
| 3 | Real Time Feasible | 33 | 10 | 33 | 10 |
| 3 | Non Real Time Feasible | 33 | 10 | 33 | 33 |
| 4 | Real Time Feasible | 4 | 0 | 2 | 0 |
| 4 | Non Real Time Feasible | 20 | 2 | 20 | 18 |
| 5 | Real Time Feasible | 63 | 0 | 0 | 0 |
| 5 | Non Real Time Feasible | 24 | 0 | 19 | 17 |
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
