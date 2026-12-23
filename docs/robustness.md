# Robustness Benchmark

One successful swing-up shows that a swing-up is possible. This benchmark measures how often the controller succeeds when the start and the pendulum are not exactly what it was tuned on.

## What One Trial Does

1. Draw each link's start angle within 0.2 rad (about 11 degrees) of hanging straight down.
2. Scale each link's mass and inertia by a random error of up to 0%, 2% or 5%. The controller is not told, and has to find out from the motion.
3. Run the closed loop, charging the controller for its solve time as described in [solver_design.md](solver_design.md).
4. Count a success if the chain reaches the balance band within 7 s and stays in it for 3 unbroken seconds, with the cart on the track throughout.

The balance band is the one used everywhere in the project: every link within 0.05 rad, every rate below 0.25 rad/s, and the cart within 0.1 m of center.

The same starts are used for every mass error, so the columns can be compared directly. The 20 ms deadline is enforced for every link count. With `PENDULUM_SOLVER=acados` it is enforced only up to 5 links, because longer chains take acados too long.

## Tuning And Reported Seeds

Published results use seeds from 1000 up. Tune only on lower seeds (`--robustness-first-seed 0`). Otherwise the published rate measures how well the controller was fitted to those starts.

## Running It

```bash
make robust-3                                   # 50 starts per mass error
make robust-5 ROBUST_TRIALS=20 ROBUST_WORKERS=3
```

Results are saved in `data/robustness/<N>_link.json`, with every trial listed. `make update` refreshes the README table from them.

Solve times depend on the machine and on what else it is doing. Keep `ROBUST_WORKERS` below the number of physical cores, or trials will slow each other down and solves will be counted as late. Each file records the machine it was made on.

## What It Does Not Cover

Sensor noise, joint friction errors, link length errors, force actuator lag and external pushes are not simulated.
