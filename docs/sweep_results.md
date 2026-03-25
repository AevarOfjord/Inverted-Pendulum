# Sweep Results

## Current Winners: Real-Time Feasible

These rows are the current recommended winners from the live sweep CSVs. For 1-3 links, the same single-mode CSV is used. For 4-7 links, this table uses the deadline-enforced pass from `control_interval_sweep_summary_feasible.csv`.

<!-- WINNERS_TABLE_FEASIBLE_START -->
| Links | Interval | Horizon | Horizon [s] | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Score |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 40 ms | 10 | 0.40 | 1.280 | 0.225 | 0.349 | 0.962 | 0.563 | 80.0 | 0.030 |
| 2 | 70 ms | 10 | 0.70 | 1.820 | 0.284 | 0.349 | 0.582 | 0.532 | 50.3 | 0.000 |
| 3 | 40 ms | 25 | 1.00 | 1.800 | 0.640 | 0.901 | 1.144 | 1.169 | 60.6 | 0.000 |
| 4 | 90 ms | 10 | 0.90 | 1.890 | 3.474 | 9.009 | 29.841 | 0.884 | 80.0 | 0.140 |
<!-- WINNERS_TABLE_FEASIBLE_END -->

## Current Winners: Best Quality

This table uses `control_interval_sweep_summary_nonfeasible.csv` for 4-7 links, so it shows the best control-quality result when deadline enforcement is disabled.

<!-- WINNERS_TABLE_QUALITY_START -->
| Links | Interval | Horizon | Horizon [s] | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Force Max [N] | Score |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 40 ms | 10 | 0.40 | 1.280 | 0.238 | 0.357 | 0.499 | 0.563 | 80.0 | 0.068 |
| 2 | 70 ms | 10 | 0.70 | 1.820 | 0.391 | 0.478 | 0.593 | 0.532 | 50.3 | 0.000 |
| 3 | 40 ms | 25 | 1.00 | 1.800 | 1.152 | 1.448 | 6.758 | 1.169 | 60.6 | 0.060 |
| 4 | 50 ms | 20 | 1.00 | 1.800 | 5.827 | 18.440 | 35.825 | 0.779 | 60.1 | 0.027 |
| 5 | 70 ms | 25 | 1.75 | 2.870 | 45.757 | 96.962 | 161.423 | 0.976 | 61.6 | 0.131 |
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
| 1 | Real Time Feasible | 64 | 45 | 64 | 45 |
| 1 | Non Real Time Feasible | 66 | 55 | 66 | 66 |
| 2 | Real Time Feasible | 36 | 27 | 36 | 27 |
| 2 | Non Real Time Feasible | 39 | 29 | 39 | 39 |
| 3 | Real Time Feasible | 11 | 10 | 11 | 10 |
| 3 | Non Real Time Feasible | 11 | 8 | 11 | 11 |
| 4 | Real Time Feasible | 10 | 10 | 7 | 6 |
| 4 | Non Real Time Feasible | 29 | 5 | 27 | 25 |
| 5 | Real Time Feasible | 52 | 1 | 0 | 0 |
| 5 | Non Real Time Feasible | 18 | 0 | 17 | 14 |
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
