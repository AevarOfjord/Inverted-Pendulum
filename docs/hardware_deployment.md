# Hardware Deployment Notes

## What Real-Time Safe Means

A run is real-time safe when:

```text
max_solve_ms < control_interval_ms
```

The hardware-feasible sweep ranking uses worst-case solve time, not average solve time, because a single late solve is enough to miss a control deadline.

## Current Recommended Profiles

These are the current recommended sweep winners and whether they are deployable under the hardware-feasible deadline rule.

| Links | Winner | Mode | Interval [ms] | P95 Solve [ms] | Max Solve [ms] | Real-time safe? |
| ---: | --- | --- | ---: | ---: | ---: | --- |
| 1 | `100 ms`, `H=15` | `strict` | 100 | 0.853 | 7.311 | yes |
| 2 | `50 ms`, `H=30` | `strict` | 50 | 2.020 | 7.647 | yes |
| 3 | `50 ms`, `H=30` | `strict` | 50 | 3.325 | 7.105 | yes |
| 4 | `50 ms`, `H=20` | `strict` | 50 | 23.108 | 33.506 | yes |
| 5 | `60 ms`, `H=30` | `relaxed_max_solve` | 60 | 81.652 | 90.557 | yes |
| 6 | `60 ms`, `H=40` | `relaxed_max_solve` | 60 | 1142.913 | 1456.867 | no |
| 7 | `60 ms`, `H=35` | `relaxed_max_solve` | 60 | 1276.732 | 3333.462 | no |

## Practical Reading

### 1 to 3 links

These are the easy deployment cases:

- SQP_RTI P95 solve stays under 4 ms against 50-100 ms deadlines
- the sweep has many feasible rows (75, 68, 22)
- the native runtime is a realistic hardware path

### 4 to 5 links

4 and 5 links are only hardware-feasible when they stabilize, hold balance continuously for at least 2 seconds, and incur zero missed deadlines. P95 solve time can still be above the interval; it is diagnostic only, while the hard gate is zero deadline misses.

### 6 to 7 links

The current winners converge reliably but are not hardware-ready:

- P95 solve times exceed 1 second against a 60 ms deadline
- useful for comparing controller quality and generating plots
- not suitable for claiming real-time deployment readiness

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
