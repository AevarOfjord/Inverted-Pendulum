# Sweep Results: How the Best Parameters Were Selected

## Overview

For each link count, 450 simulations were run across a 3D matrix of control intervals (10–100 ms, step 10 ms), prediction horizons (N = 5–75, step 5), and KKT tolerance multipliers (0.1×, 1.0×, 10.0×). After running, the results were hard-filtered and scored. This document explains what the sweep found, why certain combinations won, and what the data reveals about the relationship between horizon length, control interval, and solver tolerance.

See [sweep_methodology.md](sweep_methodology.md) for a detailed explanation of the scoring formula and hard filters.

---

## Results Summary

> **Note:** These values are from the previous 150-point (2D) sweep. They will be updated after re-running all sweeps with the new 450-point (3D) matrix.

| Links | Best interval | Best horizon | Best Tol× | Score | Conv. time | P95 solve | Max solve |
|:-----:|:------------:|:------------:|:---------:|:-----:|:----------:|:---------:|:---------:|
| 1 | TBD | TBD | TBD | TBD | TBD | TBD | TBD |
| 2 | TBD | TBD | TBD | TBD | TBD | TBD | TBD |
| 3 | TBD | TBD | TBD | TBD | TBD | TBD | TBD |
| 4 | TBD | TBD | TBD | TBD | TBD | TBD | TBD |
| 5 | TBD | TBD | TBD | TBD | TBD | TBD | TBD |
| 6 | TBD | TBD | TBD | TBD | TBD | TBD | TBD |
| 7 | TBD | TBD | TBD | TBD | TBD | TBD | TBD |

---

> **Note:** The per-link analysis below was written for the previous 150-point (2D) sweep. The tolerance dimension may shift winning configurations. This section will be revised after re-running all sweeps.

## 1 Link — 124/150 configs feasible (2D sweep)

With SQP_RTI, the single-link solver is fast enough that virtually all control intervals pass the hardware filter. The score is dominated by the solver time term — longer intervals have slower P95 solve times simply because fewer solves are required per second and each solve is more expensive at larger horizons. The 100 ms / N=5 winner has the shortest horizon (fastest solve) combined with the longest interval (most headroom). Convergence time of 3.30 s is acceptable.

### Why N=5 wins here but not for other link counts

A horizon of N=5 covers only 500 ms of future trajectory (5 steps × 100 ms). For a single link, the dynamics are simple enough that 500 ms of look-ahead is sufficient for the energy pump to work correctly. For multi-link systems, a short horizon causes the planner to take myopic actions that do not account for the chain's complex future behaviour.

### Trade-off in the top-5

The top-5 for 1 link are all at the 100 ms interval or close to it. Going to 60 ms / N=10 (rank 4) gives faster convergence in absolute terms (3.60 s vs 3.30 s is actually worse here — the longer interval takes fewer steps) but the solve time fraction of the interval is less favourable. The scoring correctly identifies this.

---

## 2 Links — 85/150 configs feasible

65 configurations are eliminated by the hard filters. The hardware filter removes short-interval / long-horizon combinations (high solve time at 10 ms intervals with N=40+ can exceed the deadline). The cart excursion filter removes some aggressive short-horizon configurations that swing the cart further than 1.0 m.

### Winner: 80 ms / N=10

The 80 ms / N=10 combination wins because it balances:
- **Convergence time** (2.88 s) — competitive but not the fastest in isolation
- **P95 solve time** (0.52 ms) — very comfortable relative to the 80 ms interval

The score (0.084) is the lowest across feasible configs because neither metric is the worst possible normalised value — it sits in the best position on both axes simultaneously.

### Runner-up: 40 ms / N=15

The 40 ms / N=15 combination (score 0.102) achieves slightly faster convergence (2.72 s vs 2.88 s) but the shorter control interval makes the solve time fraction less comfortable. For hardware use, 40 ms / N=15 would be a strong choice if faster swing-up matters more than margin.

---

## 3 Links — Only 8/150 configs feasible

This is the most constrained result in the sweep. Only 8 of 150 configurations pass both hard filters. This is not because the solver is too slow — SQP_RTI solve times are comfortably below all control intervals. The bottleneck is the **cart excursion filter**.

### Why the cart filter eliminates so many 3-link configs

The triple pendulum is heavier and longer than the single or double. To swing up all three links, the cart must travel significantly along the track. Many horizon/interval combinations generate trajectories where the cart reaches the 1.0 m limit. The MPC controller has a soft constraint on cart position, but the constraint can be violated during aggressive swing-up if the horizon is too short or the cart position weight is not high enough.

The 8 feasible configurations are all in a narrow band: 20–50 ms control intervals, horizons 30–65. Shorter horizons produce more aggressive trajectories (larger excursions), and longer control intervals also tend to produce larger single-step displacements.

### Winner: 50 ms / N=30 (score = 0.000)

A score of 0.000 means this configuration is simultaneously best on both normalised metrics within the feasible set of 8. It achieves:
- The fastest convergence (2.35 s) of any feasible config
- The lowest P95 solve time (2.40 ms) of any feasible config

When a single config is best on both dimensions, min-max normalisation assigns it a score of 0.0 + 0.0 = 0.0.

### What N=30 means physically

At 50 ms per step, N=30 covers a 1.5 s prediction window. This is long enough for the MPC to "see" the energy requirements of the full swing-up arc and plan a smooth trajectory that brings the cart back toward centre before the balance phase. Shorter horizons (N=5–20) cannot plan far enough ahead, leading to cart overshoot.

---

## General Patterns Across Link Counts

### Horizon length scales with complexity

| Links | Winning horizon | Horizon time |
|:-----:|:--------------:|:------------:|
| 1 | 5 | 500 ms |
| 2 | 10 | 800 ms |
| 3 | 30 | 1500 ms |
| 4 | 20 | — |
| 5 | 25 | — |
| 6 | 30 | — |
| 7 | 40 | — |

The horizon needs to cover enough future time for the planner to account for the full swing-up dynamics. More links = more complex dynamics = longer look-ahead needed.

The 1-link outlier (N=5) is explained by the score formula: at 100 ms interval, N=5 is fast enough and the convergence time is acceptable. If convergence time were weighted more heavily, a longer horizon would win.

### Control interval: shorter is not always better

A shorter control interval gives the controller more opportunities to correct errors — but it also shrinks the safety margin between solve time and deadline, and increases the number of solver calls per second. The sweep correctly identifies that medium-length intervals (40–100 ms) offer the best trade-off for 1–3 links with SQP_RTI.

For 4–7 links with full SQP, longer intervals are required because the solver itself is slower. The winning intervals for those configurations are in the 50–100 ms range.

### The feasibility cliff at 3 links

The drop from 85 feasible configs (2 links) to 8 feasible configs (3 links) is the most striking feature of the sweep data. It reflects the combination of:
1. Heavier, longer chain → more cart travel during swing-up
2. The track half-length hard filter at 1.0 m

This cliff is why careful tuning of the cart position weight matters more for 3+ links than for 1–2 links.

---

## How to Re-Run the Sweep

```bash
# Run all 450 simulations (takes time)
make test3

# Re-score and regenerate reports without re-running simulations
make test-results3
```

Output files are written to `data/tests/3 Pendulums/`. The top-10 summary plot (`control_interval_sweep_top10_summary.png`) provides the best visual overview — showing how the best configurations compare on convergence time and solve time, with a ranking table.

---

## Source

Sweep execution and scoring: [`main.py`](../main.py) — `sweep_control_intervals()`, `compute_control_interval_score()`, `analyze_control_interval_sweep()`

Raw results: `data/tests/<N> Pendulum(s)/control_interval_sweep_summary.csv`

Methodology: [sweep_methodology.md](sweep_methodology.md)
