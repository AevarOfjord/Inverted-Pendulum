# The C++ Controller

The whole controller is one C++ class, `chain::Controller` in [`cpp_solver/controller.hpp`](../cpp_solver/controller.hpp). It holds the estimators, the prediction over the computing time, the [solver](chain_solver.md), recovery from failed solves and the deadline. It needs a C++17 compiler (GCC or Clang) and nothing else. All results in this project come from it.

**It has only run against simulated pendulums.** Finishing each step in time on a server CPU does not show that it will do so on the computer of a real machine. Measure that first.

## A Complete Program

[`cpp_runtime/src/pendulum_runtime.cpp`](../cpp_runtime/src/pendulum_runtime.cpp) swings up a simulated pendulum without Python:

```bash
make run-native LINKS=4
./cpp_runtime/build/pendulum_runtime --links 4 --mass-scale 1.05,0.95,1.02,0.97   # masses the controller does not know
./cpp_runtime/build/pendulum_runtime --links 4 --sensor-noise 3e-5                # from noisy encoder readings
```

The [rig software](../rig/controller.py) is a second example. It calls the controller from Python.

## Calling It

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
- Everything physical comes from `runtime_config.json`: masses, lengths, centers of mass, inertias, damping, force and track limits. `python main.py runtime-config LINKS` writes it to `build/runtime/` from the current profile.
- Python can call the same code through `NativeController` in [`pendulum/native_controller.py`](../pendulum/native_controller.py).
