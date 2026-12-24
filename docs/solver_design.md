# How The Controller Works

The controller solves a nonlinear model predictive control (MPC) problem every 20 ms. One design covers every link count. Only the settings in `configs/profiles.json` change with chain length.

## The Pendulum

The state is the cart position, the angle of every link, and their rates. Angles are measured from upright, so 0 is upright and pi is hanging. The only input is the force on the cart.

The equations of motion follow from the Lagrangian of the chain:

```text
M(q) q'' = Q - C(q, q')
```

`M` is the mass matrix, `C` holds the Coriolis, centrifugal and gravity terms, and `Q` the motor force and the damping. By default the cart weighs 1 kg and each link 0.25 kg at 0.25 m length. The motor gives up to 80 N, and the track is 1.5 m long to each side.

## The Cost

The controller looks for the forces with the lowest cost over its horizon.

| Term | Purpose |
| --- | --- |
| Energy error | bring the chain to the energy it has when upright |
| Angle error | pull the links toward vertical |
| Link rates | damp the swinging |
| Cart position and velocity | stay near the center, calmly |
| Force | save effort |
| LQR cost at the end of the horizon | account for everything after it |

The energy term makes one cost enough for the whole motion. While the chain hangs, it rewards pumping energy in. Near the top it stops pumping, and the other terms take over. There is no switch between a swing-up and a balance mode.

| Links | Horizon | Prediction steps |
| ---: | ---: | --- |
| 1 to 4 | 50 intervals, 1.0 s | RK4, 10 ms |
| 5 | 60 intervals, 1.2 s | RK4, 10 ms |
| 6 to 8 | 75 intervals, 1.5 s | RK4, 5 ms |

The project's own [chain solver](chain_solver.md) solves this problem.

## What Happens In One Control Interval

A solve takes time, and the pendulum keeps moving while it runs. The controller accounts for that:

1. Measure the state at the start of interval `k`, and use it to update the link mass estimate.
2. Predict the state at the start of interval `k+1`, using the force that is already being applied during `k`.
3. Solve the MPC problem from that predicted state.
4. Apply the result during interval `k+1`.

The solver therefore has the whole interval to finish. If it finishes late, its result is thrown away and the cart gets the force that the previous solve planned for that interval. The next solve then also starts from that previous plan, because a plan built on a force the cart never received is a poor starting point.

The time charged to the controller covers the whole control step: the estimate, the prediction, the solve and any recovery.

## Why It Is Built This Way

**Several iterations with a line search, not one.** A single full step per interval is faster, but it often diverged when the swing-up began away from the one start angle the controller had been tuned on. The iterations stop early if another one would not fit in the interval.

**An LQR terminal cost.** The terminal cost is the exact cost-to-go of the linearized problem at the upright position. It tells the solver what happens after the horizon ends, so balancing does not depend on a hand-tuned terminal weight. Its strength is `terminal_lqr_scale`. It is reduced for 5 and 6 links and off for 7 and 8, chosen by trial. It follows the estimated link masses, and each angle error enters as a sine, so it stays bounded far from upright.

**Soft state bounds.** Cart position, cart velocity and link rate limits are penalized rather than hard, so a small violation does not make the problem impossible to solve. The cart bound sits `cart_position_margin` (5 cm) inside the real track end.

**Link masses estimated while running.** A long chain cannot be balanced with a model whose masses are a few percent off. One control interval after each measurement, the mass estimator compares where the chain is with where the model expected it, and corrects one scale factor per link with a recursive least-squares step. Within about 0.2 s of motion the masses are known to a fraction of a percent. The scales are runtime parameters of the solver, so the dynamics, the energy target and the LQR terminal cost all follow them. The LQR matrix changes many times over within a 5% mass error, so its Cholesky factor is expanded to first order in the scales. The estimator assumes that mass and inertia change together and that everything else in the model is known. Set `estimate_link_masses` to `false` to trust the nominal masses.

**A state estimate from encoder readings.** With real sensors only positions are read, and differentiating them multiplies their noise. The state estimator is an extended Kalman filter that combines the readings, taken every millisecond, with the model, and replaces the mass estimator in this mode. Besides the state it estimates everything about the machine that a parts list does not tell:

- the link masses
- the damping and dry friction of the cart and of every joint, and the speeds at which dry friction is fully developed
- the zero offset of every joint encoder, which shows because the chain only moves the way it does if upright is where it really is
- the delay between a force command and the motor's force

The 20 readings of one control interval are processed as one block at its end, which takes a fraction of a millisecond. In the first second, while little is known, each interval is linearized again around the improved estimate. Without that the filter became too sure of wrong values, and masses stayed off by up to 2.5% instead of about 0.1%. When the readings are far less likely than they should be, something pushed the chain. The filter then lets an unknown force act during that interval, so that a push does not spoil what it has learned.

**Friction in the plan and in the force.** The solver plans with the estimated damping and dry friction of the joints, which are run-time parameters like the masses. Cart friction is not in the plan. It acts where the motor does, so the controller adds the expected friction to the force, tick by tick. The solver also starts from the state at which its force will take effect, the motor's delay after the interval begins.

**A fast correction near upright.** The force applied during an interval was computed from a prediction, so without a correction it is based on readings that are up to 40 ms old by the time the next force replaces it. The solver also knows how its first force changes with the start state, which is the feedback gain of its last Riccati sweep. The controller multiplies that gain by the difference between the prediction and the newest estimate. The correction takes effect as soon as the estimate is ready. The next solve starts from a prediction that includes it. In linear analysis such a correction raises the noise that 5 links can take from 3e-5 to 5e-5 rad.

**Prediction steps shorter than the control interval.** With 20 ms steps the prediction for 5 links was sometimes wrong by more than 0.1 rad/s after one interval, when a link whips around quickly. The plan then no longer matched the real motion and the next solves failed.

**A stored swing-up plan as the first guess.** From rest, the solver has a poor local solution, which is to do nothing. `configs/swingup_plans/` holds one plan per link count, computed offline from many starting guesses. It is only a first guess: the controller re-optimizes it from the measured state at every step. The plan is used when the first predicted state is near hanging at rest. Regenerate a plan with `main.py plan LINKS` after changing the model or weights.

**Recovery from failed solves.** When a solve fails, the solver memory is cleared, the previous plan is simulated from the current state to get a consistent guess, and the problem is solved again. When the deadline is enforced this second solve is limited to one iteration. If that fails too, the next force of the previous plan is applied.

## Limits

- **Long chains need the mass estimate.** Linear analysis of the upright position shows that a fixed LQR gain, computed for the nominal masses, still stabilizes 4 links in every sampled case with errors of up to 5%. With 6 links it does so in only 2 to 15 of 40 cases, and with 8 links it mostly fails at 1%. With estimation switched off, 5 links balance in 5 of 50 tuning trials at 5% error.
- **5 links need precise sensors.** With 1 to 4 links, noise of 1e-4 rad per reading (about a 14-bit encoder) is no problem. With 5 links, noise of 3e-5 rad (16 bits) works, while at 1e-4 rad the chain often sways outside the balance band. That is close to what linear analysis allows, see [robustness.md](robustness.md#with-sensor-noise).
- **Not everything is estimated.** Wrong lengths or a wrong cart mass would be mistaken for wrong link masses. With an exactly measured state only the masses are estimated, and friction errors would be mistaken for them too.
- **Firmware must not over-compensate cart friction.** A machine with more compensation than friction pushes itself along. In practice runs 4 and 5 links then swayed. The controller needs no compensation in the firmware.

## Related

- [The solver](chain_solver.md)
- [The benchmark](robustness.md)
- [The C++ controller](cpp_controller.md)
