# Hardware Deployment Notes

This document explains what the current simulation results do and do not justify for launch messaging.

## Three Different Claims

These terms should not be mixed:

### Real-time safe in simulation

The closed-loop run finished with zero missed deadlines under the enforced control interval.

This is a simulation claim.

### Real-time deployable

The controller is not only real-time safe in simulation, but also validated on the target hardware and runtime stack.

This repo does **not** make that claim yet.

### Quality-only / non-real-time

The controller can swing up and stabilize in simulation when the solver budget is unconstrained, but it does not meet the enforced real-time deadline.

## Real Time Feasible vs Non Real Time Feasible

- **Real Time Feasible**
  - enforced solver deadline
  - zero missed deadlines required
  - best lens for deployability-oriented comparison

- **Non Real Time Feasible**
  - unconstrained solver budget
  - shows best achievable control quality
  - useful for understanding whether the bottleneck is solver budget or controller structure

If the unconstrained run is also deadline-safe and scores better, it can be promoted into the feasible winner. Otherwise it remains a quality-only comparison result.

## Status By Link Count

| Links | Accurate wording |
| ---: | --- |
| 1 to 7 | real-time in simulation, with high success rates from random starts and with masses off by up to 5% |
| 8 | real-time in simulation, balances in most trials (144 of 150) |

The measured rates are in the [README](../README.md). They are for the [chain solver](chain_solver.md) in the Python-side simulation. The native runtime uses acados, which is too slow for 6 or more links.

## Runtime Paths

### `make run-N`

Use this for the standard workflow:

- regenerate runtime assets from the current profile
- run both `Real Time Feasible` and `Non Real Time Feasible`
- publish canonical artifacts under `Results/`

### `make run-native-N`

Use this when you want the compiled runtime path:

- execute the C++ binary against already-generated runtime assets
- then run the Python postprocessor on the native outputs

This is the closer path to eventual hardware integration because it removes Python from the control loop.

## Native Runtime

The native runtime in [`cpp_runtime/src/pendulum_runtime.cpp`](../cpp_runtime/src/pendulum_runtime.cpp):

- loads the generated acados solver and simulator libraries directly
- uses the same generated artifacts as the Python path
- is the correct path for timing-sensitive execution

Build commands:

```bash
make build-native
make build-native-fresh
```

Example run:

```bash
make run-native-4
```

## What Would Need To Improve Next

For higher-link deployment claims, the current bottlenecks are:

- worst-case SQP latency spikes during transients
- tighter solver/runtime margins as link count increases
- sensor precision: 5 links need position readings with noise of about 3e-5 rad or less, and sensor bias has not been tested
- state estimation from sensor readings runs only in the Python benchmark, not yet in the C++ runtime
- mass estimation runs only in the Python controller, not yet in the C++ runtime
- the lack of physical hardware validation

Likely future levers include:

- more conservative deployment timing profiles
- stronger compute hardware
- more solver/runtime work for large-link cases
- eventual closed-loop testing on real hardware

## Related Docs

- [Launch overview](launch_overview.md)
- [Current sweep results](sweep_results.md)
- [Solver design](solver_design.md)
