# MPC Solver Design

## Overview

The controller uses acados to solve a nonlinear MPC problem at every control step. The solver profile depends on link count because the higher-link swing-up problems are much harder numerically than the 1 to 3 link cases.

## Two Active Profiles

### SQP_RTI for 1 to 3 links

This is the fast profile.

| Parameter | Value |
| --- | --- |
| `nlp_solver_type` | `SQP_RTI` |
| `nlp_solver_max_iter` | `1` |
| `globalization` | `FIXED_STEP` |
| `levenberg_marquardt` | `1e-3` |
| `qp_solver_iter_max` | `200` |
| `qp_solver_cond_N` | `10` |
| `tol_stat = tol_eq = tol_ineq = tol_comp` | `1e-4` |

This profile is what makes the 1 to 3 link cases comfortably real-time-safe in the current sweep.

### Full SQP for 4 to 7 links

This is the robustness-first profile.

Shared settings:

| Parameter | Value |
| --- | --- |
| `nlp_solver_type` | `SQP` |
| `globalization` | `MERIT_BACKTRACKING` |
| `globalization_line_search_use_sufficient_descent` | `1` |
| `regularize_method` | `CONVEXIFY` |
| `levenberg_marquardt` | `1e-2` |
| `qp_solver_cond_N` | `8` |
| `reset_full_guess_on_failure` | `True` |

Scaled settings:

| Links | `nlp_solver_max_iter` | `tol_*` | `qp_solver_iter_max` |
| ---: | ---: | ---: | ---: |
| 4 | 4 | `1e-4` | 400 |
| 5 | 6 | `5e-4` | 500 |
| 6 | 8 | `1e-3` | 600 |
| 7 | 8 | `1e-3` | 600 |

The tolerance values above are shared across:

- `tol_stat`
- `tol_eq`
- `tol_ineq`
- `tol_comp`

## Shared OCP Settings

Both profiles use:

| Parameter | Value |
| --- | --- |
| `qp_solver` | `PARTIAL_CONDENSING_HPIPM` |
| `cost_type` | `NONLINEAR_LS` |
| `hessian_approx` | `GAUSS_NEWTON` |
| `regularize_method` | `CONVEXIFY` |
| `integrator_type` | `IRK` |

## Why The Split Starts At 4 Links

The main reason is not just state dimension. It is the combination of:

- denser nonlinear coupling across links
- harder swing-up transients
- more fragile warm-start behavior
- more frequent HPIPM `MINSTEP` style failures under the RTI profile

For 1 to 3 links, one RTI step is usually enough to produce a good control action. For 4 to 7 links, the solver needs line search, more iterations, and stronger regularization to remain usable during swing-up.

## Effect On Current Winners

| Links | Solver | Winner | Avg Solve [ms] | P95 Solve [ms] | Max Solve [ms] |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | SQP_RTI | `100 ms`, `H=15` | 0.332 | 0.601 | 0.694 |
| 2 | SQP_RTI | `50 ms`, `H=30` | 1.074 | 1.906 | 5.319 |
| 3 | SQP_RTI | `50 ms`, `H=30` | 2.010 | 3.500 | 5.955 |
| 4 | SQP | `20 ms`, `H=45` | 14.471 | 53.396 | 75.789 |
| 5 | SQP | `30 ms`, `H=35` | 17.834 | 67.375 | 163.746 |
| 6 | SQP | `60 ms`, `H=40` | 580.139 | 1142.913 | 1456.867 |
| 7 | SQP | `60 ms`, `H=35` | 577.823 | 1276.732 | 3333.462 |

The jump from 5 to 6 links is dramatic — solve times go from tens of milliseconds to over a second. All 7 link counts converge, but 6-7 links massively exceed their control interval deadlines.

## Cache Behavior

The compiled solver cache signature is defined in `template_mpc.py` by `_solver_signature()`.

If you change solver options that affect the generated acados export, bump the cache version there so stale compiled artifacts are invalidated cleanly.

## Related Docs

- [Sweep methodology](sweep_methodology.md)
- [Current sweep results](sweep_results.md)
- [Hardware deployment](hardware_deployment.md)
