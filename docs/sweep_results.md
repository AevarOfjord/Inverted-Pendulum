# Sweep Results

## Current Winners

These rows are the current recommended winners from the live sweep CSVs under `data/tests/*/control_interval_sweep_summary.csv`.

<!-- WINNERS_TABLE_START -->
| Links | Winner | Mode | Score | Conv. [s] | Avg [ms] | P95 Ratio | Cart Util. | Retry Rate |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `100 ms`, `H=5` | `strict` | 0.059 | 3.300 | 0.327 | 0.006 | 0.613 | 0.000 |
| 2 | `80 ms`, `H=10` | `strict` | 0.078 | 2.880 | 0.876 | 0.017 | 0.759 | 0.000 |
| 4 | `100 ms`, `H=10` | `strict` | 0.000 | 5.300 | 25.399 | 0.446 | 0.649 | 0.000 |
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
| 1 | 146 | 141 | 124 | 67 |
| 2 | 128 | 105 | 104 | 77 |
| 3 | 0 | 0 | 0 | 0 |
| 4 | 119 | 1 | 95 | 1 |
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
