# The Rig, For 1 To 5 Links

A design for a real pendulum on a cart, with the software that runs it and a simulation of the whole machine. **Nothing here has been built or tested on hardware.** Every result below is from simulation.

1. This page: how far a real rig can go, the design, and what to expect of it.
2. [Build](build.md): parts, prices, printing, assembly, wiring and motor settings.
3. [Bring-up](bring_up.md): safety tests, measurements and the first swing-up, in order.

There is a 3D model of each build, with its parts and screws, the strength estimates, and a simulated swing-up to play:

- [printed, one to three links](https://claude.ai/artifact/1qeLeFypwh9x5dsw4ZH4xb)
- [metal, four and five links](https://claude.ai/artifact/JGeDnUnb5A3eausoBoTus9)

Both are private until their owner shares them.

## How Many Links

| Links | In simulation | Link ends and cart body |
| ---: | --- | --- |
| 1 to 3 | nearly every try works | 3D printed |
| 4 | most tries work | aluminium |
| 5 | **the limit**, about one in three tries stays up, one in five balances well | aluminium |
| 6 and more | **never stays up**, so these stay simulation only | |

**There are two builds.** One to three links use printed link ends and one rail. Four and five fall much harder and need the [metal build](build.md#the-metal-build-for-four-and-five-links): aluminium link ends and cart body, a second rail, and larger shafts and bearings near the cart. All of it is estimated and simulated, and none of it is tested.

**Why the line is at five.** A balanced chain falls faster than its controller can react if the measured angles are too uncertain. We calculated how much noise each chain tolerates when the controller answers every 20 ms:

| Links | Largest noise in the angles |
| ---: | ---: |
| 4 | 0.26 mrad |
| 5 | 0.053 mrad |
| 6 | 0.010 mrad |

The best small sensor we found to buy has about 0.012 mrad after averaging 20 readings, on top of friction, belt stretch and sensor errors. That leaves a small margin for five links and none for six. In simulated tries, six links never stayed up, even before belt stretch and radio delay were added.

A different sensor or a much faster controller could move this line. We did not find a way that uses ordinary parts.

## Design

```mermaid
flowchart LR
  J[Sensor, battery and radio on every joint] -.->|radio, 5 ms| R[Receiver]
  R --> T[Teensy on the wall]
  L[Limit switches] --> T
  S[Emergency stop] --> T
  S -->|cuts 24 V| O[ODrive and motor]
  T <-->|CAN, 1 ms| O
  T <-->|USB, 20 ms| P[Computer: estimator and MPC]
```

| | |
| --- | --- |
| Links | 0.30 m from joint to joint, aluminium tube |
| Track | 2.4 m used, 2.6 m between the buffers, on a wall |
| Force on the cart | 80 N, or 120 N for four and five links |
| Cart speed | up to 5 m/s, stop above 5.5 m/s |
| Joint sensors | 21 bit magnetic, read 20 times per millisecond and averaged |
| Control interval | 20 ms |

The choices that follow from the link count:

- **No cables on the links.** Links that fall spin up to 27 turns, and slip rings have far too much friction for five links. So each joint has its own battery and radio board. The first joint works the same way, so nothing moves in a cable chain.
- **A 25 mm wide belt with steel cords.** The motor's sensor measures the cart through the belt, so a belt that stretches gives wrong cart positions. With a 15 mm glass fiber belt, five links nearly always failed. The estimator also corrects for the stretch it expects.
- **Bearings without grease.** Friction in the joints is the largest single cause of failure with five links.
- **A light tip.** Weight at the end of the last link makes the chain harder to balance.
- **Every link swings in front of the one before**, so that they cannot hit each other.
- **Nobody has to reach in while the motor has power.** The cart finds both limit switches by itself, at 0.1 m/s and with at most 15 N, while the computer keeps asking for it.
- **A wall mount**, because five links need 3.2 m of free height.

### Assumptions

We chose these without asking:

- a Bambu Lab A1 printer, PETG, and shops in the USA
- a wall with wooden studs 16 in apart
- link weights within 1%, joint friction of 0.00025 N m, cart friction of 2 N

## Expected Results

`python -m rig benchmark --links 5` runs the real firmware code and the real computer program against a simulated machine. That machine has things the controller is not told about:

- cart friction off by up to 1 N, moving mass by up to 10%, link masses by up to 1%, joint friction by up to 50%
- a belt that stretches 30% more or less than expected, cogging of the motor, and errors of its sensor
- noise, zero errors and slow drift of the joint sensors, clock errors, and lost radio messages
- 1 to 2 ms of delay and 0.5 to 2 ms of lag in the motor

50 tries of 15 seconds for each count, from hanging down:

| Links | 1 | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Balanced**: every link within 0.1 rad for the last 5 s | 50 of 50 | 50 of 50 | 50 of 50 | 48 of 50 | **11 of 50** |
| Stayed up: every link within 0.5 rad for the last 5 s | 50 of 50 | 50 of 50 | 50 of 50 | 49 of 50 | **16 of 50** |
| Time until upright, median | 1.1 s | 1.1 s | 1.7 s | 3.3 s | 5.6 s |
| Farthest from the middle | 0.36 m | 0.71 m | 0.91 m | 1.15 m | 1.21 m |
| Highest cart speed | 1.4 m/s | 2.2 m/s | 2.4 m/s | 3.4 m/s | 3.3 m/s |
| Highest motor power at the cart | 44 W | 128 W | 158 W | 357 W | 210 W |

Distance, speed and power are the largest values in the tries that balanced.

With five links, the cart ran out of track in 17 of the failed tries and got too fast in 7, and the software then stopped it. In 5 the computer that ran the simulation answered too late. **Results with five links vary from run to run**, because small differences in timing change them. An earlier run of the same 50 tries gave 9 balanced and 15 that stayed up.

The starts were not used for tuning. The files are in [`data/rig/`](../../data/rig).

**Not simulated:** bending of the links and the beam, play in the joints, knocks at the rail joint, radio interference, and pushes from outside. These are the likeliest reasons for the real rig to do worse, and five links have the least room for them.

## Strength

Estimates from one stress simulation per part, for the worst falls we saw in the simulated tries. The number is how many times the load the part could carry. We aimed for at least 2.

| Part | Printed, up to three links | Aluminium, five links |
| --- | ---: | ---: |
| Load at the first joint | 200 N and 14 N m | 1000 N and 120 N m |
| Cart body | 2.5 | 2.2 |
| Upper link ends 1, 2, 3, 4 | 2.5 | 5.0, 5.0, 12, 44 |
| Lower link ends 1, 2, 3 | 2.6 | 2.8, 2.8, 5.8 |
| Upper end of the last link | 2.2, rough | 44, the same part as end 4 |
| Motor bracket (printed), belt tension and motor force | 2.2 | 2.2 |
| Idler plate (printed) | 3.3 | 3.3 |

With four links the falls are less than half as hard. Their cart body has a smaller barrel. It could carry 4.8 times the load of 450 N and 50 N m.

The shafts, bearings and rail screws are [calculated by hand](build.md#the-metal-build-for-four-and-five-links). **Not calculated:** hubs, repeated impacts, the cart hitting a buffer, and the screen.

## Safety Layers

| Layer | Acts when | What it does |
| --- | --- | --- |
| Controller | always | plans within 1.2 m and 5 m/s |
| Firmware | the cart is too fast, too far, or too fast to stop in time; a limit switch, joint sensor, motor or computer fails | brakes, then releases the motor |
| ODrive | no message for 50 ms, too much speed or current | releases the motor |
| Emergency stop | someone presses it or opens the screen, or its wire breaks | the firmware brakes, and a relay cuts motor power after 0.5 s |
| Buffers | everything else failed | soften the impact, but at full speed they do not save the cart body. After about 24 mm the lower carriages of the metal build begin to leave their rail |

Tests in [`tests/test_rig.py`](../../tests/test_rig.py) push the simulated cart with every kind of command. Runaway commands stop before the buffers. With a cart 30% heavier than described and five swinging links, a steady push can still touch them, at up to 0.8 m/s.

## Files

| Path | Content |
| --- | --- |
| [`configs/rigs/rig.toml`](../../configs/rigs/rig.toml) | every physical value and limit; replace the estimates here |
| [`configs/rigs/plans/`](../../configs/rigs/plans) | the stored swing-ups for three to five links. One and two are computed at the start |
| [`rig/`](../../rig) | the computer's side: communication, controller, measurements, simulated rig |
| [`hardware/firmware/`](../../hardware/firmware) | programs for the Teensy and the radio boards |
| [`hardware/printed/`](../../hardware/printed), [`hardware/metal/`](../../hardware/metal) | print files, and STEP files of the aluminium parts |

Try the whole program without hardware:

```bash
.venv/bin/python -m rig run --links 3 --simulate --log run.csv
```

It needs a C++ compiler. A real rig also needs `pip install pyserial`.
