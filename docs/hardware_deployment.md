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

The measured rates are in the [README](../README.md). They are for the Python controller. The C++ controller below is tested on the same starts, see [Native Runtime](#native-runtime).

## Runtime Paths

### `make run-N`

Use this for the standard workflow:

- regenerate runtime assets from the current profile
- run both `Real Time Feasible` and `Non Real Time Feasible`
- publish canonical artifacts under `Results/`

### `make run-native-N`

Use this when you want the compiled runtime path:

- write the settings file from the current profile
- execute the C++ binary
- then run the Python postprocessor on the native outputs

This is the closer path to eventual hardware integration because it removes Python from the control loop.

## Native Runtime

The whole controller is one C++ class, `chain::Controller` in [`cpp_solver/controller.hpp`](../cpp_solver/controller.hpp). It holds the link mass estimate, the [state estimator](solver_design.md) for encoder readings, the prediction over the computing time, the [solver](chain_solver.md), recovery from failed solves and the deadline. It needs a C++17 compiler (GCC or Clang) and nothing else, no Python and no acados.

The program in [`cpp_runtime/src/pendulum_runtime.cpp`](../cpp_runtime/src/pendulum_runtime.cpp) runs it against a simulated pendulum.

Results of the [robustness benchmark](robustness.md) with this controller, 20 ms deadline enforced, three trials at a time on a server CPU. The times cover the whole control step, and the median is the one of the slowest mass-error column:

| Links | Exact masses | ±2% | ±5% | Median step | Worst step | Late |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50/50 | 50/50 | 50/50 | 0.06 ms | 2.4 ms | 0 of 50063 |
| 2 | 50/50 | 50/50 | 50/50 | 0.13 ms | 2.4 ms | 0 of 47366 |
| 3 | 50/50 | 50/50 | 50/50 | 0.19 ms | 2.2 ms | 0 of 38880 |
| 4 | 50/50 | 50/50 | 50/50 | 0.39 ms | 3.4 ms | 0 of 40560 |
| 5 | 50/50 | 50/50 | 50/50 | 0.69 ms | 5.1 ms | 0 of 41334 |
| 6 | 50/50 | 50/50 | 50/50 | 1.64 ms | 9.5 ms | 0 of 40996 |
| 7 | 50/50 | 50/50 | 50/50 | 3.09 ms | 12.7 ms | 0 of 40494 |
| 8 | 50/50 | 48/50 | 49/50 | 7.43 ms | 23.6 ms | 29 of 42623 |

These are simulations with an exactly known state. The files are in `data/robustness/native/`.

The same controller from encoder readings, with noise of 3e-5 rad, masses off by up to 5% and the flaws of a real chain (see [robustness.md](robustness.md)):

| Links | Friction | Encoder offsets | Late motor | Push | All but push | All | Median step | Worst step | Late |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50/50 | 50/50 | 50/50 | 50/50 | 50/50 | 50/50 | 0.07 ms | 2.0 ms | 0 of 89630 |
| 2 | 50/50 | 50/50 | 50/50 | 50/50 | 50/50 | 50/50 | 0.16 ms | 2.6 ms | 0 of 93473 |
| 3 | 50/50 | 50/50 | 50/50 | 44/50 | 50/50 | 44/50 | 0.41 ms | 81.8 ms | 1 of 92457 |
| 4 | 50/50 | 50/50 | 50/50 | 46/50 | 48/50 | 37/50 | 0.71 ms | 6.5 ms | 0 of 103349 |
| 5 | 49/50 | 48/50 | 44/50 | 35/50 | 45/50 | 24/50 | 1.10 ms | 70.6 ms | 1 of 106654 |

These files are in `data/robustness/native/realism/`. The Python controller has the same starts and flaws in `data/robustness/realism/`. Both estimators give the same numbers for the same readings. The runs still differ, because the C++ controller finishes its estimate sooner and so corrects the force earlier in each interval.

### Using The Controller On Hardware

The [rig software](../rig/controller.py) runs this controller through `NativeController`, and is an example of the calls below.

With encoders that read only positions:

```cpp
const RuntimeConfig config = load_runtime_config("runtime_config.json");
auto controller = make_controller(config, true);
const int ticks = config.estimator.ticks;           // 20 readings per interval, one per ms
double force = controller->begin(first_reading).force;   // the chain hangs still, no force yet
// after every control interval, with the readings of all its ticks:
if (!controller->react(readings, applied, force, forces)) stop();
apply(forces);                                      // for the interval that starts now, one per tick
force = controller->plan().force;                   // the solve, for the interval after that
```

- A reading is the cart position (m) and the angle of each joint relative to the link below (rad), the first one from upright. `readings` has one row per tick, `applied` the force commanded in each tick.
- `react()` takes a fraction of a millisecond, `plan()` holds the solve. Send the forces before calling `plan()`.
- A reading that is not a number is ignored, so a short dropout of an encoder is survived. `react()` returns false when the estimate broke down.
- `controller.answer_delay_s` in the settings file is the time from `react()` returning to the motor acting on its forces. Subtract it from `deadline_s` too.
- The forces include the cart's estimated friction. Set `controller.compensate_friction` to 0 if the motor controller already removes it.
- `estimator` in the settings file holds the sensor noise (`reading_std`) and what is expected of masses and friction.
- From Python: `NativeController(params, sensors=Sensors(reading_std=3e-5))`.

With a sensor system that measures the whole state:

```cpp
const RuntimeConfig config = load_runtime_config("runtime_config.json");
auto controller = make_controller(config);
double force = 0.0;
// once per control interval (20 ms):
apply(force);                                       // hold for the whole interval
read(state);                                        // measured at the start of the interval
const chain::Command next = controller->compute(state, force);
force = next.force;                                 // for the next interval
```

- `state` is the cart position (m), the absolute link angles (rad, 0 is upright), the cart velocity and the link rates.
- The second argument must be the force the cart really gets during this interval.
- `compute()` does not allocate memory or throw. If the solve is late, it returns the force that was already planned for the next interval and sets `late`. If the state is not a number, or no solve works, it does the same and sets `failed`.
- The controller does not stop the motor. Travel limits, repeated `failed` flags and emergency stops belong to the program around it.
- Everything physical comes from `runtime_config.json`: masses, lengths, centers of mass, inertias, damping, force and track limits. `python main.py --prepare-runtime --links N` writes it from the current profile.
- Python can call the same C++ code through `NativeController` in [`native_controller.py`](../native_controller.py).

Build commands:

```bash
make build-native          # compile
make prepare-runtime-all   # write the settings files
make build-native-fresh    # both
```

Example run:

```bash
make run-native-4
./cpp_runtime/build/pendulum_runtime --links 4 --mass-scale 1.05,0.95,1.02,0.97   # masses the controller does not know
./cpp_runtime/build/pendulum_runtime --links 4 --sensor-noise 3e-5                 # from noisy encoder readings
```

## What Would Need To Improve Next

For higher-link deployment claims, the current bottlenecks are:

- worst-case SQP latency spikes during transients
- tighter solver/runtime margins as link count increases
- sensor precision: 5 links need joint angle readings with noise of about 3e-5 rad or less
- firmware compensation of cart friction, if any, has to stay below the real friction (see [solver_design.md](solver_design.md#limits))
- the lack of physical hardware validation

Likely future levers include:

- more conservative deployment timing profiles
- stronger compute hardware
- more solver/runtime work for large-link cases
- eventual closed-loop testing on real hardware

## Related Docs

- [Building a rig](hardware/README.md)
- [Launch overview](launch_overview.md)
- [Current sweep results](sweep_results.md)
- [Solver design](solver_design.md)
