# Robustness Benchmark

One successful swing-up shows that a swing-up is possible. This benchmark measures how often the controller succeeds when the start and the pendulum are not exactly what it was tuned on.

## What One Trial Does

1. Draw each link's start angle within 0.2 rad (about 11 degrees) of hanging straight down.
2. Scale each link's mass and inertia by a random error of up to 0%, 2% or 5%. The controller is not told, and has to find out from the motion.
3. Run the closed loop, charging the controller for its solve time as described in [solver_design.md](solver_design.md).
4. Count a success if the chain reaches the balance band within 7 s and stays in it for 3 unbroken seconds, with the cart on the track throughout.

The balance band is the one used everywhere in the project: every link within 0.05 rad, every rate below 0.25 rad/s, and the cart within 0.1 m of center.

The same starts are used for every mass error, so the columns can be compared directly. The 20 ms deadline is enforced for every link count. With `PENDULUM_SOLVER=acados` it is enforced only up to 5 links, because longer chains take acados too long.

## With Sensor Noise

`make robust-noise-N` replaces the exact state by simulated sensors. The cart position and each link angle are read once per millisecond, and every reading gets independent Gaussian noise. Rates are not measured. The controller has to work out the rest, as described in [solver_design.md](solver_design.md). Link masses are off by up to 5% in every trial. The controller is told how large the noise is, as it would be from a sensor's data sheet, but not the masses.

The noise levels are standard deviations in radians, and in meters for the cart:

| Noise | Comparable encoder rounding error |
| ---: | --- |
| 1e-05 | 17 bits per turn |
| 3e-05 | 16 bits |
| 1e-04 | 14 bits |
| 3e-04 | 13 bits |
| 1e-03 | 11 bits |

Success means the same as above, judged on the true motion and not on the estimate. A run that ends upright but outside the balance band gets the outcome `upright_outside_band` and counts as a failure.

Long chains hit a physical limit here. Each link makes the chain amplify small errors more, so the noise alone eventually fills the balance band. `scripts/sensor_noise_limit.py` estimates that limit with linear analysis, for a nearly ideal controller at the same 20 ms interval that uses readings 1 ms old:

| Links | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Largest noise | 5e-02 | 7e-03 | 1e-03 | 2e-04 | 5e-05 | 1e-05 | 2e-06 |

A longer chain therefore needs better sensors, not only a better controller.

## Tuning And Reported Seeds

Published results use seeds from 1000 up. Tune only on lower seeds (`--robustness-first-seed 0`). Otherwise the published rate measures how well the controller was fitted to those starts.

## Running It

```bash
make robust-3                                   # 50 starts per mass error
make robust-5 ROBUST_TRIALS=20 ROBUST_WORKERS=3
make robust-noise-5                             # 50 starts per noise level
```

`python main.py --links 3 --robustness --robustness-controller native` tests the complete C++ controller instead of the Python one, from the same starts. Its results go to `data/robustness/native/`.

Results are saved in `data/robustness/<N>_link.json` and `data/robustness/sensor_noise/<N>_link.json`, with every trial listed. `make update` refreshes the README table from them.

Solve times depend on the machine and on what else it is doing. Keep `ROBUST_WORKERS` below the number of physical cores, or trials will slow each other down and solves will be counted as late. Each file records the machine it was made on.

## What It Does Not Cover

Joint friction errors, link length errors, sensor bias (such as a misaligned zero angle), sensor delay, force actuator lag and external pushes are not simulated.
