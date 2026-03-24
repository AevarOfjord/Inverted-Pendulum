# Solver-Time Tuning Campaign

## Checkpoint

- Date: 2026-03-24
- Rollback commit: `92e9773`
- Scope: `4+` pendulums, starting with `4-link`

## 4-Link Baseline

- Current selected timing pair:
  - source: analyzed sweep winner from `Nonfeasible`
  - control interval: `30 ms`
  - horizon: `40`
- Current feasible analyzed sweep:
  - strict feasible rows in `Feasible/control_interval_sweep_summary.csv`: `0`

### Native benchmark

- `avg_ms`: `15.458`
- `p95_ms`: `22.573`
- `max_ms`: `31.183`
- `missed_deadlines`: `1`
- `real_time_safe`: `false`

### Closed-loop sanity run

- convergence time: `2.190 s`
- final hold duration: `10.020 s`
- max cart excursion: `1.1865 m`
- avg solve: `3.168 ms`
- p95 solve: `10.862 ms`
- max solve: `16.172 ms`
- missed deadlines: `0`

## Experiment Family 1: `sim_method_num_steps`

Decision rule:
- keep only if timing improves materially and behavior does not regress

### Candidate: `sim_method_num_steps = 2`

Result: rejected

#### Native benchmark

- `avg_ms`: `23.981`
- `p95_ms`: `36.705`
- `max_ms`: `47.967`
- `missed_deadlines`: `4`

#### Closed-loop sanity run

- convergence time: `2.190 s`
- final hold duration: `10.020 s`
- max cart excursion: `1.1865 m`
- avg solve: `9.397 ms`
- p95 solve: `37.203 ms`
- max solve: `198.558 ms`
- missed deadlines: `29`

Reason:
- substantially slower than baseline in both native and closed-loop measurements
- deadline behavior regressed sharply

### Candidate: `sim_method_num_steps = 1`

Result: rejected on cheap timing screen

#### Native benchmark

- `avg_ms`: `37.672`
- `p95_ms`: `78.016`
- `max_ms`: `89.670`
- `missed_deadlines`: `10`

Reason:
- decisively worse than baseline
- no full sweep justified

## Outcome

- No promoted change from the `sim_method_num_steps` family
- Baseline 4-link profile remains in place

## Next Lever

Proceed to:

1. `qp_solver_cond_N`
2. `qp_solver_iter_max`
3. phase-scheduled SQP settings
