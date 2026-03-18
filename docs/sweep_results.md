# Sweep Results

## Current Winners

These rows are the current recommended winners from the live sweep CSVs under `data/tests/*/control_interval_sweep_summary.csv`.

<!-- WINNERS_TABLE_START -->
| Links | Winner | Mode | Score | Conv. [s] | Avg [ms] | P95 Ratio | Cart Util. | Retry Rate |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `100 ms`, `H=15` | `strict` | 0.150 | 2.700 | 0.332 | 0.006 | 1.000 | 0.000 |
| 2 | `50 ms`, `H=30` | `strict` | 0.160 | 2.550 | 1.074 | 0.038 | 0.645 | 0.000 |
| 3 | `50 ms`, `H=30` | `strict` | 0.143 | 2.350 | 2.010 | 0.070 | 0.533 | 0.000 |
| 4 | `20 ms`, `H=45` | `strict` | 0.141 | 2.220 | 14.471 | 2.670 | 0.865 | 0.000 |
| 5 | `30 ms`, `H=35` | `strict` | 0.300 | 2.370 | 17.834 | 2.246 | 0.830 | 0.000 |
| 6 | `60 ms`, `H=40` | `strict` | 0.200 | 3.360 | 580.139 | 19.049 | 0.967 | 0.000 |
| 7 | `60 ms`, `H=35` | `strict` | 0.300 | 3.660 | 577.823 | 21.279 | 0.904 | 0.000 |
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

The low-link systems still behave like a normal real-time MPC tuning problem:

- plenty of strict-feasible rows
- SQP_RTI stays well under the control interval
- ranking is mostly a tradeoff between convergence time and p95 latency

### 4 links

The 4-link case is still `strict`, but only barely. There is only one strict-feasible row in the current sweep, which is why the winner ends up at `100 ms`, `H=10` even though its solver latency is much higher than the 1 to 3 link cases.

### 5 and 6 links

These are the first cases where the scoreable set disappears under the strict deadline filter. The current winners are still useful for simulation and comparison, but they are not real-time-safe on the current solver/hardware stack.

### 7 links

The current 7-link winner is the best available converged run, but it exceeds both the deadline and the `±1.0 m` track assumption. Treat it as a comparison baseline, not a deployable control profile.

## Current Pattern

- Winning horizon generally increases from 1 to 3 links, then settles near `H=25` for the harder cases.
- Winning control interval shifts longer as the full SQP profile takes over.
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
