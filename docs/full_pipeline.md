# Full Pipeline Guide

## Purpose

`make full-N` is the end-to-end tuning pipeline for one pendulum size.

Examples:

```bash
make full-1
make full-4
```

It answers three questions in sequence:

1. Which timing pair looks best with the current weights?
2. Which weights look best at that timing?
3. After tuning the weights, is the best timing still the same?

The pipeline now keeps both sweep passes and resolves them with a final showdown instead of blindly trusting the second sweep.

## High-Level Timeline

| Step | What happens | Main output |
| --- | --- | --- |
| 1 | Purge old generated data for that link count | clean slate |
| 2 | Save the current profile as the `PreSweep` snapshot | `Tuning/Sweep/PreSweep/profile_snapshot.json` |
| 3 | Run the first sweep using the current profile | `Tuning/Sweep/PreSweep/...` |
| 4 | Analyze the first sweep and pick its best winner with feasible-first priority | pass-1 timing winner |
| 5 | Write that pass-1 winner's `t_step` and `n_horizon` into `profiles.json` | updated profile timing |
| 6 | Run CMA-ES at that timing to tune weights | `Tuning/CMA-ES/...` |
| 7 | Save the post-CMA-ES profile as the `PostSweep` snapshot | `Tuning/Sweep/PostSweep/profile_snapshot.json` |
| 8 | Run the second sweep using the tuned weights | `Tuning/Sweep/PostSweep/...` |
| 9 | Analyze the second sweep | pass-2 timing candidates |
| 10 | Rerun the top feasible candidates from both passes and rank them | best feasible showdown winner |
| 11 | Rerun the top nonfeasible candidates from both passes and rank them | best nonfeasible showdown winner |
| 12 | Pick the final winner with feasible-first priority | final selected setup |
| 13 | Restore the winning pass snapshot, apply the winning timing, and publish final results | `Results/...` |

## The Two Sweep Passes

### PreSweep

`PreSweep` is the timing search before CMA-ES.

It uses the profile values that existed before weight tuning. This pass is used to find a good starting `t_step` and `n_horizon` for CMA-ES.

Outputs go under:

- `data/<N> Pendulum(s)/Tuning/Sweep/PreSweep/Feasible`
- `data/<N> Pendulum(s)/Tuning/Sweep/PreSweep/Nonfeasible`
- `data/<N> Pendulum(s)/Tuning/Sweep/PreSweep/profile_snapshot.json`

### PostSweep

`PostSweep` is the timing search after CMA-ES.

It uses the tuned weights written by CMA-ES and checks whether the best timing changed once the controller got better.

Outputs go under:

- `data/<N> Pendulum(s)/Tuning/Sweep/PostSweep/Feasible`
- `data/<N> Pendulum(s)/Tuning/Sweep/PostSweep/Nonfeasible`
- `data/<N> Pendulum(s)/Tuning/Sweep/PostSweep/profile_snapshot.json`

## What Gets Saved in Each Snapshot

Each pass writes a `profile_snapshot.json` file.

That snapshot contains the full link-specific profile entry from `configs/profiles.json`, not just the winning timing pair. In practice this means the snapshot preserves:

- tuned or baseline weights
- solver settings
- integrator settings
- timing settings

This matters because showdown reruns must reproduce the full settings bundle that created each sweep pass.

## Showdown Logic

After `PostSweep` is analyzed, the pipeline does not immediately trust pass 2. Instead it runs a final comparison stage.

### Feasible Showdown

The pipeline:

1. loads the top 5 ranked feasible rows from `PreSweep`
2. loads the top 5 ranked feasible rows from `PostSweep`
3. reruns those candidates using the pass snapshot they came from
4. scores them with the normal sweep scoring function
5. keeps the single best feasible winner

### Nonfeasible Showdown

The pipeline then does the same for nonfeasible rows:

1. top 5 from `PreSweep/Nonfeasible`
2. top 5 from `PostSweep/Nonfeasible`
3. rerun with pass-specific snapshots
4. score with the normal sweep scoring function
5. keep the single best nonfeasible winner

These reruns are lightweight. They are meant to compare candidates cleanly, not to generate all final plots and animations.

## Final Winner Policy

The final selection rule is intentionally simple:

1. If a feasible showdown winner exists, it becomes the final winner.
2. Only if no feasible showdown winner exists is the nonfeasible showdown winner used.

This means a better-scoring nonfeasible result does not override an available feasible result.

### Example

If:

- the best feasible candidate comes from `PreSweep`
- the best nonfeasible candidate comes from `PostSweep`
- the nonfeasible score is numerically lower

the pipeline still keeps the feasible `PreSweep` winner as the final applied setup.

## What Gets Restored at the End

Once the final winner is chosen, the pipeline:

1. restores the full profile snapshot from the pass that produced the winner
2. overwrites `n_horizon` and `t_step` with the winning row's timing
3. regenerates runtime assets
4. runs the final canonical result generation

This ensures the final profile is not a mix of settings from two different passes.

## Canonical Outputs

During `full-*`, several intermediate directories are created, but the final canonical outputs remain:

- `data/<N> Pendulum(s)/Results/Feasible`
- `data/<N> Pendulum(s)/Results/Nonfeasible`

The canonical sweep directories are also republished from the showdown-winning pass so that existing docs and downstream tooling still read the expected locations:

- `data/<N> Pendulum(s)/Tuning/Sweep/Feasible`
- `data/<N> Pendulum(s)/Tuning/Sweep/Nonfeasible`

There is also a showdown area used for the best rerun candidates:

- `data/<N> Pendulum(s)/Tuning/Sweep/Showdown/...`

## Why This Pipeline Exists

The old mental model was:

1. sweep
2. CMA-ES
3. sweep again
4. trust the second sweep

The current pipeline is more careful:

1. preserve both sweep passes
2. compare the best candidates from both passes directly
3. keep feasible-first behavior
4. restore the exact settings bundle that produced the final winner

This avoids losing a stronger first-pass setup just because the second sweep happened later in the pipeline.

## Related Commands

| Command | Purpose |
| --- | --- |
| `make sweep-N` | run only the timing sweep and analysis |
| `make cmaes-N` | run only CMA-ES and apply the saved CMA-ES winner |
| `make full-N` | run the full pass-aware tuning pipeline |
| `make refine-N` | run `make full-N` twice back-to-back |

## Recommended Reading Order

For a new user, the easiest order is:

1. this file
2. `tuning.md`
3. `docs/sweep_methodology.md`
4. `docs/cost_function.md`

That order explains the pipeline first, then the sweep scoring details, then the objective design.
