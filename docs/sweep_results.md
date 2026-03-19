# Sweep Results

## Current Winners

These rows are the current recommended winners from the live sweep CSVs under `data/tests/*/control_interval_sweep_summary.csv`.

<!-- WINNERS_TABLE_START -->
| Links | Interval | Horizon | Horizon [s] | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Score |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 100 ms | 15 | 1.50 | 2.700 | 0.332 | 0.601 | 0.694 | 0.800 | 30.0 | 0.150 |
| 2 | 50 ms | 30 | 1.50 | 2.550 | 1.074 | 1.906 | 5.319 | 0.645 | 40.0 | 0.160 |
| 3 | 50 ms | 30 | 1.50 | 2.350 | 2.010 | 3.500 | 5.955 | 0.639 | 45.5 | 0.143 |
| 4 | 20 ms | 45 | 0.90 | 2.220 | 14.471 | 53.396 | 75.789 | 1.212 | 65.0 | 0.141 |
| 5 | 30 ms | 35 | 1.05 | 2.370 | 17.834 | 67.375 | 163.746 | 1.327 | 79.9 | 0.300 |
| 6 | 60 ms | 40 | 2.40 | 3.360 | 580.139 | 1142.913 | 1456.867 | 1.741 | 85.6 | 0.200 |
| 7 | 60 ms | 35 | 2.10 | 3.660 | 577.823 | 1276.732 | 3333.462 | 1.809 | 71.6 | 0.300 |
<!-- WINNERS_TABLE_END -->

## What The Modes Mean

- `strict`
  The winner is successful, converged, in-track, and `max_solve_ms < control_interval_ms`.
- `relaxed_max_solve`
  No strict-feasible row existed, so ranking fell back to successful converged in-track rows even though they miss the deadline.
- `relaxed_max_solve_and_track`
  Even the in-track fallback was empty, so ranking fell back to successful converged rows regardless of deadline or track excursion.

These labels matter. A 7-link fallback winner is still useful for comparison and visualization, but it is not a hardware-ready default.

## Coverage By Link Count

This is the current shape of the search space across the 150 combinations per link count.

<!-- COVERAGE_TABLE_START -->
| Links | Successful | Real-time safe | Converged | Strict-feasible |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 146 | 138 | 132 | 75 |
| 2 | 126 | 114 | 111 | 68 |
| 3 | 28 | 24 | 27 | 22 |
| 4 | 63 | 3 | 54 | 49 |
| 5 | 22 | 0 | 7 | 6 |
| 6 | 5 | 0 | 5 | 4 |
| 7 | 2 | 0 | 2 | 2 |
<!-- COVERAGE_TABLE_END -->

## Practical Takeaways

### 1 to 3 links

The low-link systems behave like a normal real-time MPC tuning problem:

- plenty of strict-feasible rows (75, 68, 22 respectively)
- SQP_RTI stays well under the control interval (P95 solve < 4 ms against 50-100 ms deadlines)
- ranking is mostly a tradeoff between convergence time and P95 solve time

### 4 links

The 4-link case is still `strict` with 49 strict-feasible rows. The winner at `20 ms, H=45` achieves fast convergence (2.22 s) but the P95 solve time (53 ms) is close to the deadline.

### 5 links

5 links has 6 strict-feasible rows. The winner at `30 ms, H=35` converges in 2.37 s, but with P95 solve times around 67 ms against a 30 ms deadline — not real-time safe by the P95 measure.

### 6 and 7 links

These are the hardest cases. 6 links has 4 strict-feasible rows and 7 links has 2. Both winners use `60 ms` intervals with P95 solve times exceeding 1 second — convergence works, but real-time deployment is not feasible on the current solver/hardware stack.

## Current Pattern

- Winning horizon sits around 30-45 steps across most link counts.
- Winning control interval is 50-100 ms for 1-3 links, drops to 20-30 ms for 4-5 links (more frequent updates help), then rises to 60 ms for 6-7 links (the solver needs the time).
- The main bottleneck after 4 links is not average solve time, but worst-case solve spikes and physical track usage.

## Rebuild The Results

Re-score everything from the existing CSVs:

```bash
make results-all
```

For one link count:

```bash
make results7
```

The generated markdown reports under `data/tests/*/control_interval_sweep_summary.md` are the detailed machine-generated companions to this summary.

## Related Docs

- [Sweep methodology](sweep_methodology.md)
- [Solver design](solver_design.md)
- [Hardware deployment](hardware_deployment.md)
