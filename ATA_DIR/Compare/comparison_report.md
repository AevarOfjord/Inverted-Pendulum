# Comparison Report — 4 Pendulums

Generated: 2026-03-25 11:59

Top 5 rows from each variant (Updated, Restore) are merged into a single 10-entry pool and re-scored using cross-variant percentile ranks.

## Real Time Feasible Mode

| Rank | Type | Variant | CI (ms) | Horizon | Score | Conv. Time (s) | p95 Ratio | Avg Overrun (ms) |
|------|------|---------|---------|---------|-------|----------------|-----------|------------------|
| 1 | Feasible | Updated | 50 | 20 | 0.0778 | 1.800 | 0.175 | — |
| 2 | Feasible | Restore | 50 | 20 | 0.1111 | 1.800 | 0.194 | — |
| 3 | Candidate† | Restore | 50 | 20 | 0.2778 | 1.800 | 0.445 | 2.217 |
| 4 | Feasible | Restore | 90 | 10 | 0.3333 | 1.890 | 0.293 | — |
| 5 | Candidate† | Updated | 20 | 60 | 0.6111 | 2.080 | 1.032 | 3.867 |
| 6 | Feasible | Updated | 50 | 25 | 0.6333 | 2.150 | 0.411 | — |
| 7 | Candidate† | Updated | 20 | 50 | 0.6556 | 2.100 | 1.031 | 6.677 |
| 8 | Feasible | Updated | 60 | 20 | 0.7278 | 2.220 | 0.272 | — |
| 9 | Candidate† | Restore | 40 | 30 | 0.7778 | 2.200 | 0.709 | 6.184 |
| 10 | Feasible | Restore | 60 | 20 | 0.7944 | 2.220 | 0.360 | — |

† Candidate: missed deadline in parallel sweep by small avg margin. Rerun serially to confirm.

## Non Real Time Feasible Mode

| Rank | Type | Variant | CI (ms) | Horizon | Score | Conv. Time (s) | p95 Ratio | Avg Overrun (ms) |
|------|------|---------|---------|---------|-------|----------------|-----------|------------------|
| 1 | Feasible | Updated | 50 | 20 | 0.1167 | 1.800 | 0.295 | — |
| 2 | Feasible | Restore | 50 | 20 | 0.2500 | 1.800 | 0.445 | — |
| 3 | Feasible | Updated | 40 | 25 | 0.2833 | 1.800 | 0.502 | — |
| 4 | Feasible | Restore | 40 | 25 | 0.3167 | 1.800 | 0.693 | — |
| 5 | Feasible | Updated | 30 | 35 | 0.5278 | 2.040 | 0.441 | — |
| 6 | Feasible | Updated | 20 | 45 | 0.5778 | 1.900 | 0.887 | — |
| 7 | Feasible | Restore | 30 | 35 | 0.6611 | 2.040 | 0.790 | — |
| 8 | Feasible | Updated | 50 | 25 | 0.6944 | 2.150 | 0.326 | — |
| 9 | Feasible | Restore | 50 | 25 | 0.7278 | 2.150 | 0.351 | — |
| 10 | Feasible | Restore | 20 | 60 | 0.8444 | 2.080 | 1.367 | — |

## Winner Declaration

**Winning variant: Updated**

Winner determined by the rank-1 Real Time Feasible entry.

**Best Real Time Feasible config (Updated):** CI=50ms, Horizon=20
**Best Non Real Time Feasible config (Updated):** CI=50ms, Horizon=20

