# MPC Solver Design

The controller uses acados to solve a nonlinear MPC problem at every control step. The solver profile changes with link count because the numerical difficulty changes sharply once the chain becomes longer and more strongly coupled.

## Active Solver Profiles

### SQP_RTI for 1 to 3 links

This is the low-latency profile used for the easiest systems.

| Parameter | Value |
| --- | --- |
| `nlp_solver_type` | `SQP_RTI` |
| `nlp_solver_max_iter` | `1` |
| `globalization` | `FIXED_STEP` |
| `levenberg_marquardt` | `1e-3` |
| `qp_solver_iter_max` | `200` |
| `qp_solver_cond_N` | `10` |
| `tol_stat = tol_eq = tol_ineq = tol_comp` | `1e-4` |

This profile is what makes the 1 to 3 link cases comfortably real-time safe in simulation.

### Full SQP for 4 to 8 links

This is the robustness-first profile used once RTI is no longer reliable enough during swing-up.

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
| 8 | 8 | `1e-3` | 600 |

The tolerance value above is shared across:

- `tol_stat`
- `tol_eq`
- `tol_ineq`
- `tol_comp`

## Shared OCP Settings

Both solver families use:

| Parameter | Value |
| --- | --- |
| `qp_solver` | `PARTIAL_CONDENSING_HPIPM` |
| `cost_type` | `NONLINEAR_LS` |
| `hessian_approx` | `GAUSS_NEWTON` |
| `regularize_method` | `CONVEXIFY` |
| `integrator_type` | `IRK` |

## Why The Split Starts At 4 Links

The main issue is not just state dimension. It is the combination of:

- denser nonlinear coupling across the links
- harder swing-up transients
- more fragile warm-start behavior
- more frequent HPIPM failure modes under a single RTI step

For 1 to 3 links, one RTI step is often enough. For 4 and above, the solver needs line search, more iterations, and stronger regularization to remain usable.

## Launch Interpretation

- `1..3` links are the cleanest demonstration of low-latency real-time-safe simulation.
- `4..5` links are where the full-SQP profile can still produce feasible winners, but the solver budget becomes a meaningful constraint.
- `6..8` links should be described as research-grade or quality-only unless a specific enforced-deadline result proves otherwise.

For the live winner tables and timing numbers, see [docs/sweep_results.md](sweep_results.md) instead of freezing exact values here.

## Cache Behavior

The compiled solver cache signature is defined in `template_mpc.py` by `_solver_signature()`.

If you change solver options that affect the generated acados export, the cache signature must change as well so stale compiled artifacts are invalidated cleanly.

## Related Docs

- [Current sweep results](sweep_results.md)
- [Sweep methodology](sweep_methodology.md)
- [Hardware deployment notes](hardware_deployment.md)
