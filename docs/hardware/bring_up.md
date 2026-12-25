# Bringing Up The Rig

Go in this order and do not skip a step. Each one makes the next one safe. Stop when a result differs from what is written here.

Commands start with `.venv/bin/python -m rig`. Add `--port /dev/ttyACM0` (`COM3` or similar on Windows). Add `--simulate` instead to see what a step should look like.

## 1. Without Motor Power

Leave the 24 V supply unplugged and power the Teensy by USB. Remove the links.

1. Measure every Teensy input with a multimeter before connecting it: never above 3.3 V.
2. Check that the emergency stop opens the Teensy loop at once and the contactor after 0.5 s, and that the door lock's escape release and any wire of either loop you pull out do the same.
3. Check that each limit switch opens at ±1.25 m and stays open until the bumper.
4. Push the cart into each bumper by hand. Nothing else may touch.

## 2. Sensors

Leave the 24 V supply unplugged, so that you can work beside the rig. The joint sensors have batteries of their own. Switch all of them on. Each joint sensor must have been [calibrated](build.md#programs-for-the-boards).

```bash
.venv/bin/python -m rig monitor --links 1 --port /dev/ttyACM0
```

1. **Joint 1:** fit the first link and let it hang. Move its tip towards +x, which is to the right seen from the front. The raw reading must **fall**. If it rises, set the first number of `joint_signs` in the rig file to -1. A full turn must read 6.283 rad, and the reading must return to the same value.
2. **Every further joint:** do the same with `--links 2` and so on, holding the links above it still.
3. Move the cart by hand along the whole track with the links on, and switch nearby Wi-Fi and phones on. No joint reading may stay missing. Single gaps are normal.

## 3. Safety Stops

Take the links off again. Close the screen, and only then plug in the 24 V supply. Have a second person hold the emergency stop. **Before you open the screen for any reason, wait until nothing moves and unplug the 24 V supply.**

Every command that drives the motor first lets the cart find the track's center. It moves slowly, at 0.1 m/s with at most 15 N, to the left switch, to the right switch and to the middle. That takes about a minute and checks both switches. If it stops with `limit switch`, it touched the wrong switch first or the distance was wrong by more than 3 cm. When it first moved to the right, change `MOTOR_SIGN` in `pendulum_rig.ino`. When it moved to the left, the two switches are swapped, one is loose, or the belt slips. If it stops with `position`, the cart is stuck or a switch did not open.

`cart` drives the cart gently back and forth for 12 seconds, with at most 25 N and about 0.3 m of travel. Start it once for each test. The tests are done from outside the screen:

```bash
.venv/bin/python -m rig cart --port /dev/ttyACM0
```

| While it moves | Expected |
| --- | --- |
| Press the emergency stop | brakes at once, and the motor loses power after 0.5 s |
| Press the emergency stop with the Teensy's stop wire bridged | no braking, but the motor still loses power after 0.5 s. Remove the bridge afterwards |
| Pull on the screen's door | it stays locked, and the cart keeps moving |
| Press the emergency stop, then pull on the door | it stays locked until the timer has run out. The same must hold when you unplug the 24 V supply |
| Pull the USB cable | brakes and stops within 0.1 s |

Then try to start in two states that you prepare with the supply unplugged. With the CAN connector pulled, and with the battery of joint 1 switched off, it must refuse.

Every stop must end the run and need a new start. **Do not fit the links until all of them work.**

**Before the first powered move**, check in the ODrive's own tool that its watchdog, current limit, speed limit and motor temperature limit are set, and that the ODrive stops when you warm the sensor past a low test limit. The motor sits on a plastic bracket.

These tests are gentle. A stop from full speed is much harder on the brake resistor, belt and buffers, and has not been tried on hardware. Braking from 5 m/s can return about 600 W for a moment, more than the resistor takes at 24 V. If the voltage passes 30 V, the ODrive switches off and the cart coasts. In the simulated tries that balanced, the cart stayed below 3.5 m/s.

## 4. Measure

Replace the estimates in [`configs/rigs/rig.toml`](../../configs/rigs/rig.toml).

1. **Links:** weigh one middle link and the last link with everything that turns with them, to 1 g. Include the next joint's bearings, sensor, board and battery. Find the balance point on a knife edge, to 1 mm, and measure from the joint. These are `mass` and `com`. From four links on, use the sections and values with `_metal` in their names. There, the heavier links near the cart have sections of their own, numbered like their parts. Four links start at number 2. All middle links must weigh the same within 1%.
2. **Cart:** run `cart` without links. It prints the moving mass and friction. Change `cart_mass` by the difference, so that the total fits. More than 5 N of friction means a tight carriage or belt, so fix that first.
3. **Joints:** unplug the 24 V supply, fit one link to joint 1 and clamp the cart. Start the command below, let the link go from about 20 degrees and wait. It prints inertia, friction and damping.

   ```bash
   .venv/bin/python -m rig swing --links 1 --port /dev/ttyACM0
   ```

4. Do the same for the other joints, one after the other, with the links above clamped, for example `--links 2 --joint 2`.

**Joint friction decides how many links you can balance.** The file assumes 0.00025 N m, which needs [washed and oiled bearings](build.md#prepare-the-bearings). Up to three links tolerate more.

The measured inertia should be within 10% of the value in the file. If it is not, check mass and balance point again.

A swing-up is stored for each number of links, and it only fits the values it was made for. If yours differ by more than 3%, the program refuses it. Then search for a new one, which takes minutes for three links and hours for five:

```bash
.venv/bin/python -m rig plan --links 3 --rig my_rig.toml
```

Then ask the simulation what your rig should do:

```bash
.venv/bin/python -m rig run --links 1 --simulate --rig my_rig.toml
```

Every command takes `--rig`. If this fails, do not go on.

## 5. First Swing-Up, One Link

Close the screen, stand in front of it and out of the plane of the link, and keep a hand on the emergency stop.

```bash
.venv/bin/python -m rig run --links 1 --seconds 5 --log runs/first.csv --port /dev/ttyACM0
```

It moves the cart slowly to both ends and back to the middle, waits until the link hangs still, and starts only after you press Enter. Afterwards it tells you when the links hang still. Keep the screen closed until then.

The program takes "hanging still" as straight down. Friction makes that slightly wrong, which the controller corrects while it runs. `swing` finds a better value, and you can pass it with `--zero`.

| What you see | Likely cause |
| --- | --- |
| It refuses to start: `not ready` | emergency stop open, a limit switch pressed, or the motor reports an error |
| It refuses to start: `not centered` | the cart rolled away while the links settled. Start the command again |
| Stops at once with `motor` | look at the ODrive's error with its own tool |
| Stops with `joint_sensor` | a battery is empty or a radio board is off |
| Swings the wrong way and stops on `position` | a sign from step 2 |
| Nearly upright, then falls | wrong `mass`, `com` or `inertia`, or play in the joint |
| Upright but moves slowly to and fro | cart friction; measure it again |
| Late solves | close other programs, and use mains power on a laptop |

## 6. More Links

Add **one link at a time**, and only when the present number succeeds ten times in a row for 20 seconds. Then repeat step 2 for the new joint, step 4 and step 5.

- **Stop at three links with the printed build.** Change to the [metal build](build.md#the-metal-build-for-four-and-five-links) before the fourth.
- **Every try ends with a fall.** After each one, wait until every link hangs still, unplug the 24 V supply and clamp the cart. Then look at the shafts, link ends, clamps and bearings before you start again. Replace a bearing that feels rough and a shaft that is no longer straight. Replace printed link ends at the first crack or white line, and after 50 hard falls at the latest. The 50 is a guess, because we only estimated single falls.
- **With five links, expect failed tries even when everything is right.** The [overview](README.md#expected-results) shows how many failed in simulation.

Keep the logs. The columns hold every reading, force and estimate, which shows where the machine and the model differ.
