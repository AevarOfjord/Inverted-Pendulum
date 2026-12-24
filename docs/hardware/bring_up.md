# Bringing Up The Rig

Go in this order and do not skip a step. Each one makes the next one safe. Stop when a result differs from what is written here.

Commands start with `.venv/bin/python -m rig`. Add `--port /dev/ttyACM0` (`COM3` or similar on Windows). Add `--simulate` instead to see what a step should look like.

## 1. Without Motor Power

Leave the 24 V supply unplugged and power the Teensy by USB. Remove the links.

1. Measure every Teensy input with a multimeter before connecting it: never above 3.3 V.
2. Check that the emergency stop opens the contactor and the Teensy loop, and that pulling out any wire of either loop does the same.
3. Check that each limit switch opens at ±0.70 m and stays open until the bumper.
4. Push the cart into each bumper by hand. Nothing else may touch.

## 2. Sensors

The motor encoder needs the 24 V supply, so plug it in now. The motor stays off in this step.

```bash
.venv/bin/python -m rig monitor --links 1 --port /dev/ttyACM0
```

1. **Cart:** move it by hand towards +x, which is to the right seen from the front. The position must rise. If it falls, set `MOTOR_SIGN = -1` in `pendulum_rig.ino`. This also turns the force around, so the two always agree.
2. **Track center:** push the cart to both ends until each switch clicks. `homed` changes to `yes`. It stays at `no` when a switch is missing, the two are swapped, or the distance is wrong by more than 3 cm.
3. **Scale:** move the cart by 500 mm along a ruler. The position must change by 0.500 ± 0.002 m.
4. **Joint 1:** fit link 1 and let it hang. Move its tip towards +x. The raw reading must **fall**. If it rises, set `joint_1_sign = -1` in the rig file. A full turn must read 6.283 rad, and the reading must return to the same value.
5. **Joint 2:** do the same with `--links 2`, holding link 1 still. The sign is `joint_2_sign`.
6. Shake every cable and move the cart along the whole track. No reading may jump.

## 3. Safety Stops

Take the links off again. Have a second person hold the emergency stop.

`cart` drives the cart gently back and forth for 12 seconds, with at most 25 N and about 0.3 m of travel. Start it once for each test:

```bash
.venv/bin/python -m rig cart --port /dev/ttyACM0
```

| While it moves | Expected |
| --- | --- |
| Press the emergency stop | the motor loses power at once |
| Press a limit switch by hand, with a stick | brakes and stops |
| Pull the USB cable | brakes and stops within 0.1 s |
| Pull the CAN connector | the motor lets go within 0.1 s |

Every stop must end the run and need a new start. **Do not fit the links until all four work.**

## 4. Measure

Replace the values marked `ESTIMATE` in [`configs/rigs/first_rig.toml`](../../configs/rigs/first_rig.toml).

1. **Links:** weigh each complete link with everything that turns with it, to 1 g. Find its balance point on a knife edge, to 1 mm, and measure from its joint. These are `mass` and `com`.
2. **Cart:** run `cart` without links. It prints the moving mass and friction. Change `cart_mass` by the difference, so that the total fits. More than 10 N of friction means a tight carriage, belt or cable chain, so fix that first.
3. **Joint 1:** fit link 1 with `end_weight_1` and clamp the cart. Start the command below, let the link go from about 20 degrees and wait. It prints inertia, friction and damping.

   ```bash
   .venv/bin/python -m rig swing --links 1 --port /dev/ttyACM0
   ```

4. **Joint 2:** clamp link 1 as well and use `--links 2 --joint 2`.

If friction in joint 1 is above 0.005 N m, or in joint 2 above 0.001 N m, improve the bearings or the slip ring. The simulation covers up to 0.0045 and 0.00075 N m.

The measured inertia should be within 10% of the value in the file. If it is not, check mass and balance point again.

Then ask the simulation what your rig should do:

```bash
.venv/bin/python -m rig run --links 1 --simulate --rig my_rig.toml
```

Every command takes `--rig`. If this fails, do not go on.

## 5. First Swing-Up, One Link

Clear the plane of the link, stand to the side, and keep a hand on the emergency stop.

```bash
.venv/bin/python -m rig run --links 1 --seconds 5 --log runs/first.csv --port /dev/ttyACM0
```

It asks you to move the cart to both ends and back to the middle, waits until the link hangs still, and starts only after you press Enter. The simulated rig is upright after 1.1 s and uses 0.43 m to one side.

The program takes "hanging still" as straight down. Friction makes that wrong by up to about 3 mrad, which the simulation covers. `swing` finds a better value, and you can pass it with `--zero`. The joint 1 reading starts at zero at every power-up, so its value is only good until the next one.

| What you see | Likely cause |
| --- | --- |
| It refuses to start: `not ready` | emergency stop open, a limit switch pressed, or the motor reports an error |
| It refuses to start: `not centered` | move the cart to within 5 cm of the middle |
| Stops at once with `motor` | look at the ODrive's error with its own tool |
| Swings the wrong way and stops on `position` | a sign from step 2 |
| Nearly upright, then falls | wrong `mass`, `com` or `inertia`, or play in the joint |
| Upright but moves slowly to and fro | cart friction; measure it again |
| Buzzes | lower `tracking_bandwidth` from 100 to 60 |
| Late solves | close other programs, and use mains power on a laptop |

## 6. Two Links

Go on only when one link succeeds ten times in a row for 20 seconds. Then fit joint 2 and link 2, and repeat step 2 for joint 2, step 4 and step 5 with `--links 2`. The simulated rig uses 0.61 m to one side, only 9 cm from the limit switch, so expect more safety stops.

Keep the logs. The columns hold every reading, force and estimate, which shows where the machine and the model differ.
