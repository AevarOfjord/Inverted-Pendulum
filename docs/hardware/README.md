# The First Rig

A design for a physical pendulum with **one or two links**, the software that runs it, and a simulation of the whole machine. **Nothing here has been built or tested on hardware.** Every hardware result below is from simulation.

1. This page: the design and what it is expected to do.
2. [Build](build.md): parts, prices, drawings, assembly, wiring and motor settings.
3. [Bring-up](bring_up.md): safety tests, measurements and the first swing-up, in order.
4. [Printed rig](printed_rig.md): a version without machined parts, made from bought and 3D printed parts only.

## Design

| | Rig | Default simulation |
| --- | --- | --- |
| Links | 1 or 2, each 0.25 m | 1 to 8, each 0.25 m |
| Force on the cart | 60 N | 80 N |
| Travel from the center | 0.65 m used, 0.75 m to the bumpers | 1.5 m |
| Cart speed | 2 m/s, emergency braking above 2.6 m/s | 3 m/s |
| Joint 1 sensor | 20,000 steps per turn (0.31 mrad) | exact, or random noise |
| Joint 2 sensor | 16,384 steps per turn (0.38 mrad) | exact, or random noise |
| Control interval | 20 ms | 20 ms |

A belt pulls the cart along one rail. The motor stands still at the end of the beam. A Teensy 4.1 on the cart reads the sensors 1000 times per second, commands the motor and enforces the limits. The computer runs the controller and only sends forces.

```mermaid
flowchart LR
  E1[Joint encoders] --> T[Teensy on the cart]
  L[Limit switches] --> T
  S[Emergency stop] --> T
  S -->|cuts 24 V| O[ODrive and motor]
  T <-->|CAN, 1 ms| O
  T <-->|USB, 20 ms| P[Computer: estimator and MPC]
```

### Assumptions

We had to choose these without knowing the budget, country or tools available:

- one or two links first, because they need only 14-bit sensors and a 2 m beam
- access to a mill and lathe, or a machining service
- about €1,100 for parts, with a compatible rail

Three links would need a second slip ring and new parts. The firmware and rig software stop at two links.

### Why These Sizes

Simulated swing-ups with 2 kg of moving mass, eight starts each:

| Links | Travel needed | Speed | Force |
| ---: | ---: | ---: | --- |
| 1 | 0.28 m each way | 1 m/s | 45 N is enough |
| 2 | 0.65 m each way | 1.7 m/s | 50 N is enough, 30 N fails |

So the simulated 3 m track and 80 N are more than the first rig needs.

## Expected Results

`python -m rig benchmark --links 2` runs the real firmware code and the real computer program against a simulated machine. That machine has things the controller is not told about:

- cart friction of 3 to 8 N, where the rig file says 5 N
- moving mass off by up to 10%, link masses off by up to 1%
- joint friction off by up to 50%, encoder steps, and joint zeros wrong by up to 3 and 1 mrad
- 1 to 2 ms of delay and 0.5 to 2 ms of lag in the motor

A success means no safety stop and all links within 0.1 rad of upright for the last 5 of 15 seconds. The starts were not used for tuning.

| | 1 link | 2 links |
| --- | ---: | ---: |
| Successes | 50 of 50 | 50 of 50 |
| Upright after (median) | 1.1 s | 1.2 s |
| Worst tilt in the last 5 s | 0.0006 rad | 0.055 rad |
| Worst distance from the center in the last 5 s | 0.018 m | 0.055 m |
| Largest travel | 0.42 m | 0.48 m |
| Highest speed | 1.2 m/s | 1.7 m/s |
| Highest mechanical power | 49 W | 66 W |
| Late solves | 1 | 0 |

With two links the pendulum sways slightly the whole time, because joint friction grips and lets go. The files are in [`data/rig/`](../../data/rig).

**Not simulated:** belt stretch, bending links, play in the joints, encoder disc errors, a beam that moves, electrical noise, lost sensor pulses, and pushes from outside. These are the likeliest reasons for the real rig to behave worse.

## Strength

Seven load cases were calculated with finite elements, one part at a time and with ideal supports. A factor of 2 against yielding was the goal, set before the calculation. These are estimates, not proof that a part holds.

| Part | Load | Lowest factor |
| --- | --- | ---: |
| `shaft_1` | 15 N sideways at the tip of link 2 | 3.8 |
| `shaft_2` | 15 N sideways at the tip of link 2 | 2.3 |
| `link_1` | 50 N sideways at its end, bends 4.6 mm | 3.4 |
| `link_1` | 25 N along the track at its end, repeated (a third of the strength counted) | 5.4 |
| `cart_plate` | 60 N motor force against the links, repeated | 22 |
| `idler_plate` | 320 N belt pull | 3.8 |
| `bumper_bracket` | 1000 N from the cart | 10 |

The first drawings failed three of these. Shaft 1 would have bent for good, because the hole for its wires was where a side knock strains it most. The hole is now on the side of the shaft, link 1 is 8 mm thick instead of 6, and the shafts need a stronger steel. Screws, press fits, bearings, impacts and the motor's own bearings were not calculated.

## What We Learned For The Controller

- **Cart friction needs a fast inner loop.** With 1 N of unknown friction, one link wandered 0.39 m. With 3 N, two links hit the safety limits. The firmware now makes the cart follow the speed the model expects, which gives the same result from 3 to 8 N.
- **The link masses are fixed.** That inner loop hides the force the links exert, so the mass estimate has nothing to learn from and drifts. Weigh the links instead.
- **Friction, encoder offsets and motor delay are not learned either**, for the same reason. The controller can learn them, but only when it is the one that sees and cancels the friction (see [solver_design.md](../solver_design.md)). On the rig, letting it learn joint offsets made the cart wander, and letting it learn joint friction with two links made some runs fail.
- **The swing-up plan is computed for the rig**, in about 0.2 s at start. The stored plans are for the default masses.

## Safety Layers

| Layer | Acts when | What it does |
| --- | --- | --- |
| Controller | always | plans within 0.65 m and 2 m/s |
| Firmware | the cart is too fast, too far, or too fast to stop in time; a limit switch, joint 2 sensor, motor or computer fails | brakes with up to 60 N, then releases the motor |
| ODrive | no message for 50 ms, too much speed or current | releases the motor |
| Emergency stop | someone presses it, or its wire breaks | cuts motor power; the cart coasts |
| Bumpers | everything else failed | absorb the impact |

Tests in [`tests/test_rig.py`](../../tests/test_rig.py) push the simulated cart with every kind of command. Runaway commands stop before the bumpers. With a cart 30% heavier than described, a steady push with two links can still touch them, at up to 0.2 m/s.

**Joint 1 has no failure detection.** If its cable comes loose, the reading freezes and only the travel and speed limits stop the cart.

## Files

| Path | Content |
| --- | --- |
| [`configs/rigs/first_rig.toml`](../../configs/rigs/first_rig.toml) | every physical value and limit; replace the estimates here |
| [`rig/`](../../rig) | the computer's side: communication, controller, measurements, simulated rig |
| [`hardware/firmware/pendulum_rig/`](../../hardware/firmware/pendulum_rig) | Teensy program; `rig_core.hpp` holds all decisions |
| [`hardware/cad/`](../../hardware/cad) | custom parts, STEP files and mass properties |

Try the whole program without hardware:

```bash
.venv/bin/python -m rig run --links 2 --simulate --log run.csv
```

It needs a C++ compiler. A real rig also needs `pip install pyserial`.
