# Full Pipeline Guide

`make full-N` is the maintained end-to-end tuning workflow for one link count.

Examples:

```bash
make full-1
make full-4
```

It answers three questions in sequence:

1. what timing pair looks best with the current profile?
2. what weights look best at that timing?
3. after retuning the weights, is the original timing still the best choice?

## Canonical Timeline

The current Makefile flow is:

```text
purge
  -> pre-sweep
  -> cmaes
  -> post-sweep
  -> showdown
  -> results
  -> update
```

## Stage By Stage

| Step | What happens | Main output |
| --- | --- | --- |
| 1 | Delete prior generated data for that link count | clean working area |
| 2 | Snapshot the current profile into `PreSweep` | `Tuning/Sweep/PreSweep/profile_snapshot.json` |
| 3 | Run the first timing sweep from the current profile | `Tuning/Sweep/PreSweep/...` |
| 4 | Analyze the first sweep and pick its best timing winner with feasible-first logic | pass-1 timing candidate |
| 5 | Apply that timing to `configs/profiles.json` | updated timing in profile |
| 6 | Run CMA-ES at that timing to tune weights | `Tuning/CMA-ES/...` |
| 7 | Snapshot the tuned profile into `PostSweep` | `Tuning/Sweep/PostSweep/profile_snapshot.json` |
| 8 | Run the second timing sweep using the tuned weights | `Tuning/Sweep/PostSweep/...` |
| 9 | Analyze the second sweep | pass-2 timing candidates |
| 10 | Rerun the top feasible candidates from both passes | feasible showdown winner |
| 11 | Rerun the top nonfeasible candidates from both passes | nonfeasible showdown winner |
| 12 | Choose the final winner with feasible-first policy | final selected setup |
| 13 | Restore the winning snapshot, apply the winning timing, and publish canonical results | `Results/...` |
| 14 | Refresh docs tables and cross-system plots | updated launch docs |

## PreSweep And PostSweep

The pipeline preserves both timing-search passes instead of letting the second one overwrite the first.

### PreSweep

`PreSweep` is the timing search before CMA-ES. It answers:

- what timing pair looks best using the current profile?
- which timing pair should CMA-ES tune against?

Outputs are written under:

- `data/<N> Pendulum(s)/Tuning/Sweep/PreSweep/Feasible`
- `data/<N> Pendulum(s)/Tuning/Sweep/PreSweep/Nonfeasible`

### PostSweep

`PostSweep` is the timing search after CMA-ES. It answers:

- did the tuned weights change the best timing pair?
- did feasible and nonfeasible rankings change after weight tuning?

Outputs are written under:

- `data/<N> Pendulum(s)/Tuning/Sweep/PostSweep/Feasible`
- `data/<N> Pendulum(s)/Tuning/Sweep/PostSweep/Nonfeasible`

## Showdown

The pipeline does not blindly trust `PostSweep`. It runs a final showdown stage:

1. take the highest-ranked candidates from `PreSweep`
2. take the highest-ranked candidates from `PostSweep`
3. rerun them using the snapshot that originally produced them
4. score them with the normal sweep ranking logic
5. keep the single best feasible candidate and the single best nonfeasible candidate

This avoids losing a strong first-pass setup just because a second pass happened later in the pipeline.

## Final Winner Policy

The public winner policy is intentionally simple:

1. if a `Real Time Feasible` showdown winner exists, it becomes the final published winner
2. only if no feasible showdown winner exists does the `Non Real Time Feasible` showdown winner become the fallback

That means a lower-scoring unconstrained result does **not** replace an available feasible winner unless it is also deadline-safe and wins under the feasible ranking path.

## What Gets Restored

When the final winner is chosen, the pipeline restores the full `profile_snapshot.json` from the pass that produced the winner, then overwrites `n_horizon` and `t_step` with the winning row's timing pair.

This matters because the final published controller is meant to be one coherent settings bundle, not a hybrid assembled from two different sweep passes.

## Canonical Outputs

The final published outputs are:

- `data/<N> Pendulum(s)/Results/Feasible`
- `data/<N> Pendulum(s)/Results/Nonfeasible`

The public sweep directories are also republished from the winning pass:

- `data/<N> Pendulum(s)/Tuning/Sweep/Feasible`
- `data/<N> Pendulum(s)/Tuning/Sweep/Nonfeasible`

Showdown reruns live under:

- `data/<N> Pendulum(s)/Tuning/Sweep/Showdown`

## Related Commands

| Command | Purpose |
| --- | --- |
| `make sweep-N` | run only the timing sweep, analysis, and serial revalidation |
| `make cmaes-N` | run only CMA-ES and apply the saved winner to `profiles.json` |
| `make results-N` | regenerate plots, GIFs, and sweep reports from existing artifacts |
| `make compare-N` | compare the current tuned profile against restored defaults |
| `make full-N` | run the canonical end-to-end tuning pipeline |

## Recommended Reading Order

1. [docs/launch_overview.md](launch_overview.md)
2. this file
3. [docs/sweep_methodology.md](sweep_methodology.md)
4. [docs/hardware_deployment.md](hardware_deployment.md)
