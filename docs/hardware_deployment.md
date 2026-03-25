# Hardware Deployment Notes

## What Real-Time Safe Means

A run is real-time safe when every solve step completes within the control interval:

```text
max_solve_ms < control_interval_ms
```

The key metric is the **solve/CI ratio** — solver time as a fraction of the control interval. Ratios below 1.0 on every step mean zero missed deadlines. The sweep ranking uses worst-case (max) solve time as the hard gate because a single late solve is enough to miss a deadline.

## Real Time Feasible vs Non Real Time Feasible

The pipeline distinguishes two result modes:

- **Real Time Feasible**: solver budget is capped by the control interval. Zero missed deadlines required.
- **Non Real Time Feasible**: solver runs unconstrained. Shows best achievable control quality regardless of deadline.

If the unconstrained run already satisfies the real-time deadline (zero missed deadlines, max solve time < CI), its artifacts are promoted to the Real Time Feasible result automatically.

## Deployment Status By Link Count

| Links | Solver | Status |
| ---: | --- | --- |
| 1–3 | SQP_RTI | Real-time safe. SQP_RTI P95 stays well under 4 ms against 50–100 ms deadlines. |
| 4–5 | Full SQP | Real-time feasible when stable. Max solve can still spike during transients; zero missed deadlines is the gate. |
| 6–7 | Full SQP | Not real-time safe. Solve times routinely exceed the deadline by orders of magnitude. Useful for comparing control quality only. |
| 8 | Full SQP | Beyond current solver capacity. Included as an upper bound; does not produce useful swing-up trajectories. |

## Practical Reading

### 1 to 3 links

These are the easy deployment cases:

- SQP_RTI P95 solve stays well under 4 ms against 50–100 ms deadlines
- the sweep finds many feasible rows and the native runtime is a realistic hardware path
- solve/CI ratios below 5% are typical

### 4 to 5 links

4 and 5 links are hardware-feasible when they stabilize, hold balance continuously for at least 2 seconds, and incur zero missed deadlines. Max solve time can spike during transients; the hard feasibility gate is zero deadline misses across the full run, not the P95.

### 6 to 7 links

The current winners converge reliably but are not hardware-ready:

- solve times routinely exceed 1 second against a 60–80 ms deadline
- useful for comparing controller quality and generating visualizations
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
