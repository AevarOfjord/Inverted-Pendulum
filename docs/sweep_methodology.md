# Sweep Methodology

This document describes the maintained timing-sweep workflow used by `make sweep-N`.

## Purpose

Each link count is evaluated over a 2D timing grid:

- control interval
- prediction horizon

The goal is to find the best tradeoff between control quality and solver latency while making the difference between deadline-safe and unconstrained performance explicit.

## Default Grid

The maintained sweep range is:

| Dimension | Range | Step | Count |
| --- | --- | --- | ---: |
| Control interval | `10 ms` to `100 ms` | `10 ms` | 10 |
| Horizon | `5` to `75` | `5` | 15 |

That yields `150` timing cells per mode.

## Modes

Every sweep is analyzed in two result modes:

- **Real Time Feasible**
  - deadline enforcement is active
  - zero missed deadlines is required for a row to remain strictly feasible
- **Non Real Time Feasible**
  - the deadline is removed
  - the result shows best achievable control quality rather than deployability

The dual-mode split is central to the repo's launch story: it separates "can this run inside the budget?" from "how good can the controller be if the budget is removed?"

## `make sweep-N` Timeline

Example:

```bash
make sweep-3
```

The maintained flow is:

1. run the raw timing grid in parallel
2. write per-mode summary CSVs under `data/<N> Pendulum(s)/Tuning/Sweep/`
3. analyze the results
4. rerun the top candidates serially for cleaner timing data
5. rescore the updated rows
6. regenerate the markdown and plot artifacts

So `make sweep-N` already includes analysis and serial revalidation. You do **not** need a second command just to score the sweep you just ran.

## Re-rendering Existing Outputs

If the raw sweep data already exists and you only want fresh reports, use:

```bash
make results-3
```

That path re-renders plots, GIFs, and markdown from existing outputs without rerunning the full timing grid.

## Scoring Pipeline

The ranking logic lives in [`scoring.py`](../scoring.py).

### Hard Feasibility Gates

The strict feasible subset requires:

- `status == success`
- finite `convergence_time_s`
- sufficient hold duration
- in-track behavior
- zero missed deadlines where applicable

If strict feasibility is empty, the scorer can fall back to more relaxed subsets so the sweep still provides diagnostic signal on harder link counts.

### Ranking Formula

For the scoreable subset:

```text
score = 0.7 * percentile_rank(convergence_time_s)
      + 0.3 * percentile_rank(p95_deadline_ratio)
```

Where:

```text
p95_deadline_ratio = p95_solve_ms / control_interval_ms
```

Lower score is better.

This formulation matters because it compares solver speed relative to the available control budget rather than using raw solve time alone.

## Serial Revalidation

The first sweep pass is parallel for throughput. The top candidates are then rerun serially so the final ranking is based on cleaner wall-clock timing.

That revalidation stage is part of the maintained workflow, not an optional post-hoc step.

## Output Layout

The maintained output structure is:

```text
data/<N> Pendulum(s)/Tuning/Sweep/
  Feasible/
    control_interval_sweep_summary.csv
    control_interval_sweep_summary.md
    control_interval_sweep_landscape.png
    ...
  Nonfeasible/
    control_interval_sweep_summary.csv
    control_interval_sweep_summary.md
    control_interval_sweep_landscape.png
    ...
```

Additional pass-specific subdirectories appear during `full-N`:

- `PreSweep/`
- `PostSweep/`
- `Showdown/`

## Practical Interpretation

- `Real Time Feasible` answers whether the controller survives the enforced solver budget.
- `Non Real Time Feasible` answers what the same controller can do when the solver is not deadline-constrained.
- the gap between the two modes is the best quick measure of solver pressure.

## Related Docs

- [Current sweep results](sweep_results.md)
- [Full pipeline guide](full_pipeline.md)
- [Hardware deployment notes](hardware_deployment.md)
