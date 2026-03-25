# Sweep Results

## Current Winners: Real-Time Feasible

These rows are the current recommended winners from the live sweep CSVs. For 1-3 links, the same single-mode CSV is used. For 4-7 links, this table uses the deadline-enforced pass from `control_interval_sweep_summary_feasible.csv`.

<!-- WINNERS_TABLE_FEASIBLE_START -->
| Links | Interval | Horizon | Horizon [s] | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Score |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 60 ms | 5 | 0.30 | 1.200 | 0.307 | 0.672 | 1.221 | 0.579 | 80.0 | 0.112 |
| 2 | 90 ms | 10 | 0.90 | 1.530 | 0.738 | 0.910 | 1.196 | 0.676 | 30.8 | 0.087 |
| 3 | 60 ms | 15 | 0.90 | 2.100 | 1.077 | 1.406 | 15.234 | 0.642 | 40.4 | 0.078 |
<!-- WINNERS_TABLE_FEASIBLE_END -->

## Current Winners: Best Quality

This table uses `control_interval_sweep_summary_nonfeasible.csv` for 4-7 links, so it shows the best control-quality result when deadline enforcement is disabled.

<!-- WINNERS_TABLE_QUALITY_START -->
| Links | Interval | Horizon | Horizon [s] | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Score |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 70 ms | 5 | 0.35 | 0.980 | 0.395 | 0.553 | 6.939 | 0.587 | 74.7 | 0.000 |
| 2 | 60 ms | 15 | 0.90 | 1.440 | 0.696 | 1.013 | 10.415 | 0.609 | 29.2 | 0.064 |
| 3 | 30 ms | 30 | 0.90 | 1.740 | 1.342 | 1.560 | 48.050 | 0.762 | 80.0 | 0.031 |
| 4 | 60 ms | 15 | 0.90 | 1.680 | 8.813 | 26.394 | 70.603 | 0.590 | 53.9 | 0.068 |
| 5 | 60 ms | 25 | 1.50 | 2.400 | 33.683 | 82.153 | 134.459 | 1.225 | 49.3 | 0.081 |
| 6 | 50 ms | 35 | 1.75 | 2.400 | 84.207 | 184.635 | 301.908 | 1.253 | 51.2 | 0.162 |
| 7 | 30 ms | 40 | 1.20 | 2.340 | 26.516 | 57.367 | 151.809 | 1.245 | 80.0 | 0.000 |
<!-- WINNERS_TABLE_QUALITY_END -->

## What The Modes Mean

- `deadline_enforced`
  Deadline enforcement is enabled during the sweep run. This is the hardware-oriented sweep pass.
- `unbounded`
  Deadline enforcement is disabled during the sweep run. This shows the best control result when the solver is allowed to spend as long as it needs.
- `strict`
  The scorer found at least one row that passed all hard gates: successful run, finite convergence time, at least 2 seconds of continuous hold, in-track motion, and zero missed deadlines.
- `no_viable_config`
  No row passed those gates, so the report is diagnostic only and should not be used as a deployment default.

The deadline-enforced/unbounded distinction is about how the simulation was run. The scoring mode is about whether any row survived the hard hardware-feasibility gates afterward.

## Coverage By Link Count

This is the current shape of the search space. Links 1-3 contribute one 150-row sweep each; links 4-7 contribute separate deadline-enforced and unbounded sweeps.

<!-- COVERAGE_TABLE_START -->
| Links | Mode | Successful | Real-time safe | Converged | Feasible |
| ---: | --- | ---: | ---: | ---: | ---: |
| 1 | Real Time Feasible | 53 | 18 | 53 | 18 |
| 1 | Non Real Time Feasible | 55 | 27 | 55 | 55 |
| 2 | Real Time Feasible | 54 | 17 | 54 | 17 |
| 2 | Non Real Time Feasible | 51 | 20 | 51 | 49 |
| 3 | Real Time Feasible | 33 | 10 | 33 | 10 |
| 3 | Non Real Time Feasible | 33 | 10 | 33 | 33 |
| 4 | Real Time Feasible | 7 | 0 | 0 | 0 |
| 4 | Non Real Time Feasible | 30 | 1 | 29 | 26 |
| 5 | Real Time Feasible | 63 | 0 | 0 | 0 |
| 5 | Non Real Time Feasible | 24 | 0 | 19 | 17 |
| 6 | Real Time Feasible | 67 | 0 | 0 | 0 |
| 6 | Non Real Time Feasible | 17 | 0 | 16 | 14 |
| 7 | Non Real Time Feasible | 27 | 0 | 15 | 15 |
| 8 | Non Real Time Feasible | 64 | 1 | 0 | 0 |
<!-- COVERAGE_TABLE_END -->

## Practical Takeaways

### 1 to 3 links

The low-link systems remain a conventional real-time MPC tuning problem:

- single-mode sweep only
- broad hardware-feasible region
- solver latency is small relative to the tested control intervals

### 4 and 5 links

These are the first systems where dual-mode sweeps are useful:

- deadline-enforced mode highlights what still fits inside a realistic wall-clock budget
- unbounded mode exposes whether better convergence is available if you relax that budget
- the gap between the two tables is the clearest measure of solver pressure

### 6 and 7 links

These are dominated by solver cost:

- deadline-enforced sweeps may produce few or no deployable winners depending on the current solver profile and hardware
- unbounded sweeps remain useful for understanding whether the controller design is fundamentally capable when time budget is removed
- if the deadline-enforced table stays empty, the next lever is solver/runtime work, not just retuning horizon and interval

## Current Pattern

- Winning horizons still cluster in the same broad range, but the dual-mode split makes the latency-versus-quality tradeoff explicit for 4-7 links.
- For higher link counts, the main bottleneck is solver wall-clock cost rather than lack of controller authority.
- Coverage rows marked `legacy` mean only the old single CSV exists for that link count; rerun `make testN` to generate the new dual-mode pair.

## Rebuild The Results

Re-score everything from the existing CSVs:

```bash
make results-all
```

For one link count:

```bash
make results7
```

The generated markdown reports under `data/tests/*/feasible/control_interval_sweep_summary.md` and `data/tests/*/nonfeasible/control_interval_sweep_summary.md` are the detailed machine-generated companions to this summary for the deadline-enforced and unbounded sweep passes.

## Related Docs

- [Sweep methodology](sweep_methodology.md)
- [Solver design](solver_design.md)
- [Hardware deployment](hardware_deployment.md)
