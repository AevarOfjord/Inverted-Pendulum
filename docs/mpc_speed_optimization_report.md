# MPC Solver Speed Optimization Report

## Scope

This document records the repository-specific MPC speed optimization work completed on the nonlinear cart-pendulum stack.

The original goal was:

- reduce average, p95, and max MPC solve latency
- reduce avoidable runtime overhead around acados
- preserve acceptable convergence, numerical stability, and control quality
- improve parity between Python benchmarking and the native C++ runtime

This report covers:

- what changed
- why each change was made
- what was measured
- which experiments were rejected
- what remains true after the final dynamics rewrite

## Original Optimization Plan

This is the full plan that guided the optimization pass.

### Summary

The repo has two different problems, and they should not be mixed.

- For 1 to 3 links, the solver itself is already fast. The main avoidable losses are Python-side hot-loop overhead and sweep-time wasted work.
- For 4 to 7 links, especially 5 to 7, the dominant problem is the OCP size and solver configuration. Native C++ timing confirms this is not mainly a Python issue.
- The baseline at the start of the work was internally inconsistent: the documentation described 5 to 7 link winners around `70-80 ms / H=25`, while the live defaults in [configs/profiles.json](../configs/profiles.json) had moved 5 to 7 links toward `35-30 ms / H=40-50`. That mismatch was a major contributor to poor latency.

### Solver Speed Summary

- Cached solver construction in [template_mpc.py](../template_mpc.py) was cheap, while fresh code generation and build were expensive.
- Python-benchmarked 3-link steady-state solves were already fast, and native C++ timing showed the same basic conclusion.
- Python-benchmarked 5-link early transient solves were slow enough that the bottleneck was clearly the solver and OCP, not the Python wrapper.
- Python plant simulation cost was modest relative to large-link solver time.
- Per-solve native output suppression in [simulation.py](../simulation.py) roughly doubled 3-link loop cost when enabled, making it an obvious low-risk fix.

### Top Bottlenecks

- `B1`: redundant per-step stdout/stderr redirection in [simulation.py](../simulation.py) during sweeps, even though [sweep.py](../sweep.py) already redirects the whole job.
- `B2`: sweep cells compiled distinct solvers under per-cell export directories in [sweep.py](../sweep.py), so first-time sweep cost was dominated by repeated acados codegen/build.
- `B3`: 5 to 7 link defaults used aggressive control intervals and large horizons from [configs/profiles.json](../configs/profiles.json), inflating NLP size and transient solve time.
- `B4`: integrator settings were fixed at `IRK` with `sim_method_num_stages=4` and `sim_method_num_steps=4` for every link count in [template_model.py](../template_model.py) and [template_mpc.py](../template_mpc.py), which looked over-discretized for the small `t_step` used on larger systems.
- `B5`: the 4 to 7 link solver profile in [template_mpc.py](../template_mpc.py) was robustness-first `SQP` with high iteration caps and conservative globalization, protecting convergence but hurting p95 and max latency.
- `B6`: sweep jobs still did full per-step auxiliary computation, row dict construction, and CSV writing in [simulation.py](../simulation.py) and [io_csv.py](../io_csv.py) even when only summary scoring was needed.
- `B7`: Python and native runtimes tuned against different plants, because Python used CVODES while C++ used exported acados sim.

### Optimization Recommendations

#### Safe Tuning Changes

- `R1`: remove per-step `_suppress_native_solver_output()` from sweep and quiet runs, keeping only the outer redirection in [sweep.py](../sweep.py).
- `R2`: add a sweep-only lightweight execution path that skips `evaluate_auxiliaries()`, step-row dict building, and `time_series.csv` writes unless explicitly requested.
- `R3`: make benchmark modes report solver construction time, raw `solve()` time, total `timed_make_step`, plant simulation time, and total closed-loop wall time separately.
- `R4`: reuse generated solver caches globally by signature rather than nesting them under each sweep cell directory, and write only runtime metadata into the job directory.
- `R5`: keep `NONLINEAR_LS + GAUSS_NEWTON` and the native acados simulation runtime as the baseline.

#### Moderate-Risk Changes

- `R6`: roll back 5 to 7 link default horizon and timestep toward the documented sweep winners before deeper solver surgery.
- `R7`: sweep `sim_method_num_steps` down from `4` to `2` and `1` for 4 to 7 links while initially keeping `sim_method_num_stages=4`.
- `R8`: add runtime phase scheduling for `max_iter`, `tol_*`, and `levenberg_marquardt` using the existing runtime override pathway in [template_mpc.py](../template_mpc.py).
- `R9`: sweep `qp_solver_cond_N` for 4 to 7 links and reduce `qp_solver_iter_max` from the very high starting values.
- `R10`: replace the Python CVODES plant with exported acados sim for sweeps and timing studies.

#### Aggressive Experiments

- `R11`: test `SQP_RTI` for 4 links only, and only where the current full-SQP profile was already comfortably inside the deadline.
- `R12`: try `FULL_CONDENSING_HPIPM` and `FULL_CONDENSING_QPOASES` for 1 to 4 links only.
- `R13`: simplify the stage cost for 5 to 7 links by weakening or removing the full energy residual during the online stage cost and keeping richer shaping only at the terminal node.
- `R14`: replace the symbolic Lagrangian-plus-Jacobian dynamics in [template_model.py](../template_model.py) with a recursive multibody formulation.

### Benchmark Plan

- Use the current OpenMP-enabled acados build as the fixed baseline.
- Benchmark four phases separately for each link count: construction, first solve, transient solves from the hanging initial condition, and settled solves after entering the balance region.
- For Python, record `template_mpc` construction time, raw `solve()` time, full `_timed_make_step()` time, `simulator.make_step()` time, and total loop time.
- For native C++, add a `--quiet --no-csv --json-timing` mode so solver timing is measured without console or file I/O.
- Run the benchmark grid in the order `3 links`, `4 links`, `5 links`, then `6/7 links` only after the 5-link tuning direction is validated.
- Use acceptance thresholds per candidate: no worse than current convergence success, no increase in retry count, and at least one of `avg`, `p95`, or `max` solve time improved by `>=15%` for 4 to 7 links or `>=20%` total loop time for 1 to 3 links.
- Keep two scoreboards: `solver-only` and `closed-loop total`.

### Important API And Interface Changes Planned

- add `summary_only: bool`, `save_csv: bool`, and `collect_aux: bool` to [simulation.py](../simulation.py)
- add `cache_root` support to [template_mpc.py](../template_mpc.py)
- add native benchmark flags `--quiet`, `--no-csv`, and `--json-timing` to [cpp_runtime/src/pendulum_runtime.cpp](../cpp_runtime/src/pendulum_runtime.cpp)
- extend `SimulationConfig` only if compile-time tuning sweeps are automated

### Original Test Cases And Scenarios

- verify sweep mode with `summary_only=True` produces identical ranking metrics to the current path for 1 and 3 links
- verify `print_steps=False` no longer triggers per-step fd redirection in Python and that sweep wall time drops for 1 to 3 links
- verify cached solver reuse prevents rebuilds when rerunning the same sweep cell and preserves correct signature invalidation when solver settings change
- verify Python and native benchmarks agree within a small tolerance on solver-only timing for 3 and 5 links
- verify 5-link retuning candidates maintain convergence and do not increase retry count while reducing `p95_solve_ms` and `max_solve_ms`
- verify 6-link and 7-link experiments are gated on 5-link success

### Original Assumptions And Defaults

- treat the native C++ runtime as the truth source for solver-speed conclusions
- preserve the current `NONLINEAR_LS + GAUSS_NEWTON` formulation unless a targeted experiment is explicitly running
- assume the primary goal is lower average, p95, and max latency without materially worsening convergence rate, cart-limit behavior, or retry count
- start implementation in this order: `R1`, `R2`, `R3`, `R6`, `R7`, then `R8/R9`

## Repo Areas Changed

The optimization pass modified these files:

- [template_mpc.py](../template_mpc.py)
- [template_model.py](../template_model.py)
- [template_simulator.py](../template_simulator.py)
- [simulation.py](../simulation.py)
- [sweep.py](../sweep.py)
- [params_schema.py](../params_schema.py)
- [cpp_runtime/src/pendulum_runtime.cpp](../cpp_runtime/src/pendulum_runtime.cpp)
- [configs/profiles.json](../configs/profiles.json)
- [visualization/sweep_plots.py](../visualization/sweep_plots.py)
- [Makefile](../Makefile)
- [tests/test_template_model_dynamics.py](../tests/test_template_model_dynamics.py)

## Executive Summary

The optimization work split into three categories:

1. runtime overhead removal
2. solver/profile retuning
3. model/dynamics restructuring

The first two categories were successful and produced clear wins:

- sweep execution is cheaper
- generated solver reuse is much better
- Python and native runtime timing are now much closer in structure
- the native runtime now applies the same phase-based solver scheduling logic as Python
- 5-link and 6-link defaults were materially improved relative to the original live defaults

The final category, the dynamics rewrite, is correct but mixed in impact:

- it materially improved 7-link robustness
- it did not fully solve 7-link real-time safety
- it made 6-link slower than the best pre-rewrite tuned baseline

So the repository is in a much better state than it was at the start of the pass, but the final model rewrite should be treated as a new baseline to retune around, not as a universal win by itself.

## Initial Problems Identified

The major bottlenecks at the start were:

- redundant per-step native stdout/stderr suppression in Python
- sweep jobs doing full per-step auxiliary work and CSV writes even when only summary scoring was needed
- repeated acados code generation and rebuilds across sweep cells
- mismatch between the Python plant integrator and the native runtime plant integrator
- aggressive 5-link to 7-link defaults that inflated NLP size
- conservative large-link solver settings that were not separated into transient and tracking phases
- 7-link instability that could not be explained by Python overhead alone

## Accepted Changes

### 1. Sweep Fast Path

Affected files:

- [simulation.py](../simulation.py)
- [sweep.py](../sweep.py)
- [io_csv.py](../io_csv.py)

What changed:

- `execute_closed_loop()` now supports:
  - `summary_only`
  - `save_csv`
  - `collect_aux`
- sweep runs can skip:
  - `evaluate_auxiliaries()`
  - per-step row construction
  - `time_series.csv` output
  - visual generation

Why it helps:

- sweeps do not need full trajectory artifacts to rank candidates
- this removes avoidable Python-side work from the hot path

Net effect:

- sweep execution for small systems is cheaper
- scoring-only runs no longer spend time generating post-hoc artifacts that are never consumed

### 2. Removal Of Redundant Native Output Suppression

Affected files:

- [simulation.py](../simulation.py)
- [sweep.py](../sweep.py)

What changed:

- per-step `_suppress_native_solver_output()` is no longer used when output is already suppressed at the job level

Why it helps:

- low-level fd redirection inside the solve loop was measurable overhead on fast cases

Net effect:

- 1-link to 3-link loop overhead is lower in quiet sweep mode

### 3. Shared Solver Cache By Signature

Affected files:

- [template_mpc.py](../template_mpc.py)
- [sweep.py](../sweep.py)

What changed:

- generated acados artifacts are reused from a shared cache keyed by a solver signature
- sweep cells no longer compile isolated duplicate solvers under per-cell folders
- the solver cache version is explicitly bumped when structural generated-code changes occur

Why it helps:

- clean sweeps were paying unnecessary codegen/build cost repeatedly

Net effect:

- much less rebuild work for repeated sweeps and tuning passes

### 4. Benchmark Instrumentation

Affected files:

- [simulation.py](../simulation.py)
- [cpp_runtime/src/pendulum_runtime.cpp](../cpp_runtime/src/pendulum_runtime.cpp)
- [Makefile](../Makefile)

What changed:

- Python benchmark mode now reports:
  - solver build time
  - simulator build time
  - raw solver solve time
  - full `timed_make_step()` time
  - plant integration time
  - closed-loop iteration time
- native runtime now supports:
  - `--quiet`
  - `--no-csv`
  - `--json-timing`

Why it helps:

- the original timing picture mixed solver time and surrounding overhead
- this made it hard to distinguish acados cost from Python cost

Net effect:

- timing conclusions are much more defensible
- native and Python measurements are easier to compare

### 5. Python Plant Parity With Native Runtime

Affected files:

- [template_simulator.py](../template_simulator.py)
- [template_mpc.py](../template_mpc.py)
- [simulation.py](../simulation.py)

What changed:

- Python now uses the generated acados simulator by default
- CVODES remains only as a fallback
- the simulator is pointed at the same resolved export directory used by the MPC solver

Why it helps:

- Python tuning was previously using a different plant backend than the native runtime
- that undermined ranking consistency

Net effect:

- Python sweeps and Python benchmarks now track the native runtime more faithfully

### 6. Runtime Phase Scheduler

Affected files:

- [simulation.py](../simulation.py)
- [template_mpc.py](../template_mpc.py)
- [cpp_runtime/src/pendulum_runtime.cpp](../cpp_runtime/src/pendulum_runtime.cpp)

What changed:

- a two-phase runtime solver schedule was added:
  - `transient`
  - `tracking`
- the scheduler changes runtime-settable acados options:
  - `max_iter`
  - `tol_stat`
  - `tol_eq`
  - `tol_ineq`
  - `tol_comp`
- the native runtime now consumes the same schedule from `runtime_config.json`
- the scheduler is automatically disabled for non-`SQP` solver types

Why it helps:

- early swing-up and late tracking need different solver effort
- 6-link especially benefited from cheaper tracking-phase settings

Net effect:

- native long-run 6-link behavior regained parity with Python
- the long native 6-link benchmark became real-time safe again

### 7. Profile Retuning

Affected files:

- [configs/profiles.json](../configs/profiles.json)
- [template_model.py](../template_model.py)
- [template_mpc.py](../template_mpc.py)

What changed:

- 5-link, 6-link, and 7-link defaults were retuned away from the earlier live defaults that were structurally expensive
- integrator step counts were reduced by link count instead of being fixed globally
- solver overrides from `configs/profiles.json` now cover more performance-critical knobs

Current live profile file:

```json
{
  "5": {
    "n_horizon": 25,
    "t_step": 0.06,
    "sim_method_num_steps": 1,
    "qp_solver_cond_N": 4,
    "qp_solver_iter_max": 100
  },
  "6": {
    "n_horizon": 20,
    "t_step": 0.1,
    "sim_method_num_steps": 3,
    "qp_solver_cond_N": 8,
    "qp_solver_iter_max": 300,
    "nlp_solver_max_iter": 4
  },
  "7": {
    "n_horizon": 20,
    "t_step": 0.08,
    "sim_method_num_steps": 3,
    "qp_solver_cond_N": 4,
    "qp_solver_iter_max": 300,
    "include_energy_stage_residual": false
  }
}
```

Why it helps:

- the earlier 5-link to 7-link defaults were inflating the problem size before the solver ever started

Net effect:

- 5-link and 6-link became substantially more usable

### 8. 7-Link Stage-Cost Simplification

Affected files:

- [params_schema.py](../params_schema.py)
- [template_model.py](../template_model.py)
- [template_mpc.py](../template_mpc.py)
- [configs/profiles.json](../configs/profiles.json)

What changed:

- the stage energy residual can now be structurally removed from the active `NONLINEAR_LS` residual through `include_energy_stage_residual`
- the OCP cost dimensions are now inferred from the actual symbolic residual size rather than assumed from link count

Why it helps:

- setting `w_energy_stage = 0` still leaves the dense residual in the symbolic graph
- removing the residual structurally actually reduces the stage cost dimension and Jacobian work

Net effect:

- 7-link improved, but not enough to become strictly real-time safe

### 9. Dynamics Rewrite (R14)

Affected files:

- [template_model.py](../template_model.py)
- [template_mpc.py](../template_mpc.py)
- [tests/test_template_model_dynamics.py](../tests/test_template_model_dynamics.py)

What changed:

- the old dynamics path computed:
  - `dL_ddq`
  - `dL_dq`
  - `M(q) = jacobian(dL_ddq, dq)`
  - nonlinear bias from `jacobian(dL_ddq, q) @ dq - dL_dq`
- the new path computes:
  - translational Jacobians for each link center of mass
  - `M(q)` from Jacobian products
  - velocity bias from `Jdot(q, dq) * dq`
  - gravity from `gradient(V, q)`

Why it helps:

- the old path required CasADi to expand dense second-order derivatives of large symbolic expressions
- the new path preserves the same equations while assembling them more directly

Correctness verification:

- [tests/test_template_model_dynamics.py](../tests/test_template_model_dynamics.py) numerically compares the new formulation to the previous Lagrangian/Jacobian formulation for `1`, `3`, `5`, and `7` links
- the test passes

Important note:

- because the generated model changed structurally, the solver cache version in [template_mpc.py](../template_mpc.py) was bumped so stale compiled artifacts would not be reused

## Rejected Or Non-Adopted Experiments

### SQP_RTI For 4-Link

Status:

- tested
- not adopted

Reason:

- it did not produce a reliable improvement worth switching away from the current full-SQP path

Useful side effect:

- it exposed that the runtime scheduler must not assume `SQP`; that guard is now fixed

### Full Condensing For Small Systems

Status:

- tested on 3-link
- not adopted

Reason:

- both `FULL_CONDENSING_HPIPM` and `FULL_CONDENSING_QPOASES` failed where the current partial-condensing baseline remained excellent

### Larger Mass-Matrix Regularization For 7-Link

Status:

- tested
- not adopted as a solution

Reason:

- increasing `mass_matrix_regularization` to `1e-6` and `1e-5` did not rescue the failing pre-rewrite 7-link cases

## Benchmark Highlights

These are the most relevant measured outcomes from the optimization pass.

### Before The Dynamics Rewrite

Representative accepted outcomes:

- 5-link native runtime at `60 ms`, `H=25` was real-time safe and much faster than the older live defaults
- 6-link native runtime at `100 ms`, `H=20` became real-time safe after profile tuning and native scheduler parity
- 7-link still failed long-run validation even after solver retuning and stage-cost simplification

### After The Dynamics Rewrite

Measured with the current working tree:

#### 6-Link Native Runtime

Command shape:

```bash
./cpp_runtime/build/pendulum_runtime --links 6 --steps 20 --warmup 3 --quiet --no-csv --json-timing
```

Observed result:

- average: about `28.09 ms`
- max: about `51.54 ms`
- missed deadlines: `0`
- deadline: `100 ms`

Interpretation:

- still real-time safe
- slower than the best tuned pre-rewrite 6-link baseline

#### 7-Link Native Runtime

Short spot check:

```bash
./cpp_runtime/build/pendulum_runtime --links 7 --steps 6 --warmup 1 --quiet --no-csv --json-timing
```

Observed result:

- average: about `62.03 ms`
- max: about `84.56 ms`
- missed deadlines: `1`
- deadline: `80 ms`

Longer check:

```bash
./cpp_runtime/build/pendulum_runtime --links 7 --steps 20 --warmup 3 --quiet --no-csv --json-timing
```

Observed result:

- average: about `55.40 ms`
- max: about `90.05 ms`
- missed deadlines: `1`
- deadline: `80 ms`

Interpretation:

- this is a material improvement over the pre-rewrite state, where 7-link long native runs failed outright
- 7-link is now near the deadline rather than catastrophically unstable
- it is still not strictly real-time safe

#### 6-Link Python Benchmark After The Rewrite

Command shape:

```bash
./.venv/bin/python main.py --links 6 --benchmark-timing --benchmark-steps 20 --benchmark-warmup 3
```

Observed result:

- raw solver average: about `48.15 ms`
- raw solver max: about `82.52 ms`
- missed deadlines: `0`
- deadline: `100 ms`

Interpretation:

- still functional
- worse than the earlier tuned Python 6-link baseline

## Validation Performed

The following checks were run during the optimization work:

- `py_compile` on modified Python modules
- native runtime rebuilds through CMake
- Python benchmark runs using acados simulation
- native benchmark runs using `--quiet --no-csv --json-timing`
- targeted sweep reruns for 5-link, 6-link, and 7-link
- regression test:
  - [tests/test_template_model_dynamics.py](../tests/test_template_model_dynamics.py)
- smoke and support tests:
  - [tests/test_metrics.py](../tests/test_metrics.py)
  - [tests/test_reporting_and_io.py](../tests/test_reporting_and_io.py)

Most recent passing test command:

```bash
./.venv/bin/python -m pytest tests/test_metrics.py tests/test_reporting_and_io.py tests/test_template_model_dynamics.py -q
```

## Current Conclusions

### What Clearly Improved

- sweep overhead
- generated solver reuse
- measurement quality
- Python/native plant parity
- native runtime parity with Python phase scheduling
- 5-link tuning
- 6-link deployability under the tuned profile
- 7-link robustness relative to the original failing state

### What Is Mixed

- the final dynamics rewrite is correct and useful for 7-link, but it is not an unambiguous global speed win
- 6-link became slower relative to the best pre-rewrite tuned baseline

### What Remains True

- 1-link to 3-link are already solver-fast systems; overhead removal matters more there
- 5-link and 6-link are solvable as practical MPC problems on the current stack
- 7-link is now much closer, but still not strictly safe at the current `80 ms`, `H=20` profile

## Practical Recommendation

Treat the current repo state like this:

- keep the accepted runtime and caching improvements
- keep the native scheduler parity work
- keep the acados simulator parity work
- keep the structural 7-link stage-cost option
- keep the dynamics rewrite because it is correct and materially improves 7-link robustness

But do not treat the current post-rewrite 6-link and 7-link defaults as final without another focused retuning pass around the new model.

The next rational step is not more repo cleanup. It is a fresh tuning pass on top of the new dynamics:

- re-sweep 6-link around the current `100 ms`, `H=20` baseline
- re-sweep 7-link around `80 ms`, `H=20` and nearby coarser intervals
- decide whether the new dynamics should become the long-term baseline for all large-link cases or be conditionally applied only where they help

## Related Docs

- [docs/solver_design.md](solver_design.md)
- [docs/sweep_results.md](sweep_results.md)
- [docs/sweep_methodology.md](sweep_methodology.md)
- [docs/pendulum_model.md](pendulum_model.md)
