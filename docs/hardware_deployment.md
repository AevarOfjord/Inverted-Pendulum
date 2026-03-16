# Hardware Deployment Notes

## What Real-Time Safe Means

A run is real-time safe when:

```text
max_solve_ms < control_interval_ms
```

The strict sweep ranking uses worst-case solve time, not average solve time, because a single late solve is enough to miss a control deadline.

## Current Recommended Profiles

These are the current recommended sweep winners and whether they are deployable under the strict deadline rule.

| Links | Winner | Mode | Max solve [ms] | Deadline [ms] | Real-time safe? |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | `100 ms`, `H=5` | `strict` | 3.703 | 100 | yes |
| 2 | `70 ms`, `H=20` | `strict` | 4.401 | 70 | yes |
| 3 | `50 ms`, `H=30` | `strict` | 11.204 | 50 | yes |
| 4 | `100 ms`, `H=10` | `strict` | 53.474 | 100 | yes |
| 5 | `70 ms`, `H=25` | `relaxed_max_solve` | 389.223 | 70 | no |
| 6 | `70 ms`, `H=25` | `relaxed_max_solve` | 1341.482 | 70 | no |
| 7 | `80 ms`, `H=25` | `relaxed_max_solve_and_track` | 1909.040 | 80 | no |

## Practical Reading

### 1 to 3 links

These are the easy deployment cases:

- SQP_RTI stays comfortably inside the deadline
- the sweep still has many strict-feasible rows
- the native runtime is a realistic hardware path

### 4 links

4 links is still deployable in the current sweep, but with much less margin. The winner is strict-feasible only because the control interval is long enough at `100 ms`.

### 5 to 7 links

The current winners are not hardware-ready:

- 5 and 6 links need `relaxed_max_solve`
- 7 links needs `relaxed_max_solve_and_track`

Those results are still useful for:

- comparing controller quality
- generating plots and GIFs
- selecting a “best available” simulation profile

but not for claiming real-time deployment readiness.

## Runtime Paths

This repo has two run paths:

### `make runN`

Runs the scored sweep winner when a sweep summary exists.

Use this for:

- normal simulation workflows
- reproducing the current recommended result
- postprocessing the best-ranked configuration

### `make run-nativeN`

Runs the native C++ runtime with the prepared default runtime configuration, then postprocesses that output.

Use this when you want to evaluate the current compiled default profile directly.

## Native Runtime

The native C++ runtime in [cpp_runtime/src/pendulum_runtime.cpp](../cpp_runtime/src/pendulum_runtime.cpp):

- loads the generated acados solver shared library directly
- avoids Python loop overhead
- is the correct path for timing-sensitive execution

Build it with:

```bash
make build-native
```

Then run:

```bash
make run-native4
```

## What Would Need To Improve For 5 To 7 Links

The current bottlenecks are:

- worst-case SQP solve spikes
- aggressive swing-up track usage
- the difficulty of keeping the solver both fast and robust as link count increases

Likely improvement paths are:

- longer control intervals
- reduced horizon for a latency-first deployment profile
- stronger hardware
- asynchronous MPC rather than strict one-solve-per-step timing

## Related Docs

- [Current sweep results](sweep_results.md)
- [Sweep methodology](sweep_methodology.md)
- [Solver design](solver_design.md)
