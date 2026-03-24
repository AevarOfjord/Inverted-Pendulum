# Sweep Results

## Current Winners: Real-Time Feasible

These rows are the current recommended winners from the live sweep CSVs. For 1-3 links, the same single-mode CSV is used. For 4-7 links, this table uses the deadline-enforced pass from `control_interval_sweep_summary_feasible.csv`.

<!-- WINNERS_TABLE_FEASIBLE_START -->
| Links | Interval | Horizon | Horizon [s] | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Accel Max [m/s^2] | Score |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 100 ms | 15 | 1.50 | 2.700 | 0.494 | 0.853 | 7.311 | 0.800 | 30.0 | 0.150 |
| 2 | 50 ms | 30 | 1.50 | 2.550 | 1.158 | 2.020 | 7.647 | 0.645 | 40.0 | 0.160 |
| 3 | 50 ms | 30 | 1.50 | 2.350 | 1.885 | 3.325 | 7.105 | 0.639 | 45.5 | 0.143 |
| 4 | 50 ms | 20 | 1.00 | 2.250 | 6.505 | 23.108 | 33.506 | 1.070 | 60.5 | 0.137 |
| 5 | 60 ms | 30 | 1.80 | 3.480 | 54.488 | 81.652 | 90.557 | 1.600 | 68.7 | 0.300 |
| 6 | 60 ms | 40 | 2.40 | 3.360 | 580.139 | 1142.913 | 1456.867 | 1.741 | 85.6 | 0.200 |
| 7 | 60 ms | 35 | 2.10 | 3.660 | 577.823 | 1276.732 | 3333.462 | 1.809 | 71.6 | 0.300 |
<!-- WINNERS_TABLE_FEASIBLE_END -->

## Current Winners: Best Quality

This table uses `control_interval_sweep_summary_nonfeasible.csv` for 4-7 links, so it shows the best control-quality result when deadline enforcement is disabled.

<!-- WINNERS_TABLE_QUALITY_START -->
| Links | Interval | Horizon | Horizon [s] | Conv. [s] | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] | Cart Max [m] | Accel Max [m/s^2] | Score |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 100 ms | 15 | 1.50 | 2.700 | 0.494 | 0.853 | 7.311 | 0.800 | 30.0 | 0.150 |
| 2 | 50 ms | 30 | 1.50 | 2.550 | 1.158 | 2.020 | 7.647 | 0.645 | 40.0 | 0.160 |
| 3 | 50 ms | 30 | 1.50 | 2.350 | 1.885 | 3.325 | 7.105 | 0.639 | 45.5 | 0.143 |
| 4 | 50 ms | 20 | 1.00 | 2.250 | 6.505 | 23.108 | 33.506 | 1.070 | 60.5 | 0.137 |
| 5 | 60 ms | 30 | 1.80 | 3.480 | 54.488 | 81.652 | 90.557 | 1.600 | 68.7 | 0.300 |
| 6 | 60 ms | 40 | 2.40 | 3.360 | 580.139 | 1142.913 | 1456.867 | 1.741 | 85.6 | 0.200 |
| 7 | 60 ms | 35 | 2.10 | 3.660 | 577.823 | 1276.732 | 3333.462 | 1.809 | 71.6 | 0.300 |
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
| 1 | — | 103 | 96 | 103 | 70 |
| 2 | — | 94 | 87 | 94 | 67 |
| 3 | — | 26 | 21 | 26 | 22 |
| 4 | legacy | 64 | 9 | 64 | 37 |
| 5 | legacy | 6 | 0 | 6 | 2 |
| 6 | legacy | 5 | 0 | 5 | 4 |
| 7 | legacy | 2 | 0 | 2 | 2 |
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
