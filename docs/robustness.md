# The Benchmark

One successful swing-up shows that a swing-up is possible. This benchmark measures how often the controller succeeds when the start and the pendulum are not exactly what it was tuned on.

## What One Trial Does

1. Draw each link's start angle within 0.2 rad (about 11 degrees) of hanging straight down.
2. Scale each link's mass and inertia by a random error of up to 0%, 2% or 5%. The controller is not told, and has to find out from the motion.
3. Run the closed loop, charging the controller for its solve time as described in [solver_design.md](solver_design.md).
4. Count a success if the chain reaches the balance band within 7 s and stays in it for 3 unbroken seconds, with the cart on the track throughout.

The balance band is the one used everywhere in the project: every link within 0.05 rad, every rate below 0.25 rad/s, and the cart within 0.1 m of center.

The same starts are used for every mass error, so the columns can be compared directly. The 20 ms deadline is enforced for every link count. The results are in the [README](../README.md#results).

## With Sensor Noise

`make benchmark-noise` replaces the exact state by simulated sensors. The cart position and each joint angle (each link relative to the one below) are read once per millisecond, and every reading gets independent Gaussian noise. Rates are not measured. The controller has to work out the rest, as described in [solver_design.md](solver_design.md). Link masses are off by up to 5% in every trial. The controller is told how large the noise is, as it would be from a sensor's data sheet, but not the masses.

The noise levels are standard deviations in radians, and in meters for the cart:

| Noise | Comparable encoder rounding error |
| ---: | --- |
| 1e-05 | 17 bits per turn |
| 3e-05 | 16 bits |
| 1e-04 | 14 bits |
| 3e-04 | 13 bits |
| 1e-03 | 11 bits |

Success means the same as above, judged on the true motion and not on the estimate. A run that ends upright but outside the balance band gets the outcome `upright_outside_band` and counts as a failure.

"Swaying" counts these runs in the table.

<!-- SENSOR_NOISE_TABLE_START -->
| Links | noise 1e-05 | noise 3e-05 | noise 1e-04 | noise 3e-04 | noise 1e-03 | Median solve [ms] | Late solves |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50/50 | 50/50 | 50/50 | 50/50 | 50/50 | 0.1 | 0 of 65820 |
| 2 | 50/50 | 50/50 | 50/50 | 50/50 | 50/50 | 0.2 | 0 of 65747 |
| 3 | 50/50 | 50/50 | 50/50 | 50/50 | 50/50 | 0.4 | 0 of 65362 |
| 4 | 50/50 | 50/50 | 49/50 (+1 swaying) | 50/50 | 0/50 (+50 swaying) | 0.7 | 0 of 75327 |
| 5 | 50/50 | 48/50 (+2 swaying) | 39/50 (+10 swaying) | 0/50 (+47 swaying) | 0/50 (+41 swaying) | 1.3 | 0 of 80431 |
<!-- SENSOR_NOISE_TABLE_END -->

Long chains hit a physical limit here. Each link makes the chain amplify small errors more, so the noise alone eventually fills the balance band. `scripts/sensor_noise_limit.py` estimates that limit with linear analysis, for a nearly ideal controller at the same 20 ms interval that uses readings 1 ms old:

| Links | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Largest noise | 5e-02 | 7e-03 | 1e-03 | 2e-04 | 5e-05 | 1e-05 | 2e-06 |

A longer chain therefore needs better sensors, not only a better controller.

## With The Flaws Of A Real Machine

`make benchmark-realism` adds what separates a real machine from the model. The controller knows none of it and has to find out from the encoders while it swings the chain up. Every trial draws the actual sizes at random, up to these limits:

| Case | What it adds |
| --- | --- |
| friction | damping off by up to 30%, up to 3 N of dry friction on the cart, up to 0.5 mN m in every joint |
| encoder offsets | zero points of the joint encoders off by up to 3 mrad (0.17 degrees) either way |
| late motor | the force follows the command with a time constant of 1 ms, after a pure delay of 0 or 1 ms |
| push | 0.05 N s on a random link, spread over 0.1 s |
| all but push, all | the above together |

Sensor noise is 3e-5 in every case, and masses are off by up to 5%. The sizes are engineering estimates for a small rig, not measurements of one.

In a trial with a push the chain first has to balance for one second. Then it is pushed, and has to begin the unbroken 3 second hold within 5 seconds.

Dry friction fades out below a threshold speed, which is drawn too: 0.005 to 0.03 m/s for the cart and 0.035 to 0.14 rad/s for the joints. The simulated friction follows a different curve around zero speed than the controller assumes, because nobody would know the exact one.

<!-- REALISM_TABLE_START -->
| Links | friction | encoder offsets | late motor | push | all but push | all | Median solve [ms] | Late solves |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50/50 | 50/50 | 50/50 | 50/50 | 50/50 | 50/50 | 0.1 | 0 of 89631 |
| 2 | 50/50 | 50/50 | 50/50 | 50/50 | 50/50 | 50/50 | 0.2 | 2 of 93479 |
| 3 | 50/50 | 50/50 | 50/50 | 44/50 | 50/50 | 45/50 | 0.3 | 0 of 92742 |
| 4 | 49/50 | 50/50 | 48/50 (+2 swaying) | 43/50 (+1 swaying) | 43/50 (+2 swaying) | 41/50 (+4 swaying) | 0.7 | 0 of 103727 |
| 5 | 50/50 | 49/50 (+1 swaying) | 45/50 (+3 swaying) | 30/50 (+9 swaying) | 47/50 (+1 swaying) | 23/50 (+8 swaying) | 1.2 | 2 of 106208 |
<!-- REALISM_TABLE_END -->

In the trials that fail after a push, 3 links usually run out of track. Longer chains run out of track, fall, or are still swaying when the 5 seconds are over.

## Tuning And Reported Seeds

Published results use seeds from 1000 up. Tune only on lower seeds (`--first-seed 0`). Otherwise the published rate measures how well the controller was fitted to those starts.

## Running It

```bash
make benchmark LINKS=3             # 50 starts per mass error
make benchmark-noise LINKS=5       # 50 starts per noise level
make benchmark-realism LINKS=5     # 50 starts per flaw
.venv/bin/python main.py benchmark 5 --trials 20 --workers 3
```

They test the C++ controller. `main.py benchmark 3 --controller python` tests the Python reference from the same starts.

Results are saved in `data/robustness/<N>_link.json`, and in `sensor_noise/` and `realism/` beside it, with every trial listed. `make tables` refreshes the documentation from them.

Solve times depend on the machine and on what else it is doing. Keep `WORKERS` below the number of physical cores, or trials will slow each other down and solves will be counted as late. Each file records the machine it was made on.

Even an idle machine does not repeat a run exactly, because how long the estimate takes decides when its correction reaches the motor. One and two links do not notice. In repeated runs of the realism benchmark, 4 and 5 links gained or lost up to about 5 of 50 starts. With 8 links the main benchmark gave 147 of 150 once, with 29 late solves, and 150 of 150 the next time, with one.

## What It Does Not Cover

Link length errors, a bent or flexible link, encoder errors that change with the angle, readings that arrive late, friction that is larger at standstill than in motion, backlash, and a cart mass that is off are not simulated.
