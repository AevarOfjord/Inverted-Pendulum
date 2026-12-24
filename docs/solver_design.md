# MPC Solver Design

The controller solves a nonlinear MPC problem every 20 ms. One design covers every link count. Only the integrator, the horizon and the weights change with chain length.

Two solvers can solve that problem. The default is the project's own [chain solver](chain_solver.md). The acados solver described below under Solver Settings is the reference it was built against, and is still available. Timing remarks on this page are about acados unless they say otherwise.

## What Happens In One Control Interval

A solve takes time, and the pendulum keeps moving while it runs. The controller accounts for that:

1. Measure the state at the start of interval `k`, and use it to update the link mass estimate.
2. Predict the state at the start of interval `k+1`, using the force that is already being applied during `k`.
3. Solve the MPC problem from that predicted state.
4. Apply the result during interval `k+1`.

The solver therefore has the whole interval to finish. If it finishes late in `Real Time Feasible` mode, its result is thrown away and the cart gets the force that the previous solve planned for that interval. The next solve then also starts from that previous plan, because a plan built on a force the cart never received is a poor starting point. The simulation, the robustness benchmark and the C++ runtime all delay commands by one interval in this way. Set `compensate_solve_time` to `false` to get the older behavior, where a command takes effect the instant the state is measured.

The time charged to the controller covers the mass estimate, the prediction, the solve and any recovery. It does not cover the Python code that shifts the previous solution between solves. In the C++ controller it covers everything.

## Solver Settings (acados)

| Parameter | Value |
| --- | --- |
| `nlp_solver_type` | `SQP` |
| `nlp_solver_max_iter` | `3` |
| `globalization` | `MERIT_BACKTRACKING` |
| `qp_solver` | `PARTIAL_CONDENSING_HPIPM` |
| `qp_solver_cond_N` | `10` |
| `cost_type`, `hessian_approx` | `NONLINEAR_LS`, `GAUSS_NEWTON` |
| `regularize_method` | `CONVEXIFY` |
| `levenberg_marquardt` | `1e-2` |
| `tol_*` | `1e-4` |

| Links | Horizon | Prediction integrator |
| ---: | ---: | --- |
| 1 to 4 | 50 steps, 1.0 s | explicit RK4, 10 ms steps |
| 5 | 60 steps, 1.2 s | explicit RK4, 10 ms steps |
| 6 to 8 | 75 steps, 1.5 s | implicit Runge-Kutta, 20 ms steps |

## Why It Is Built This Way

**Several SQP iterations with a line search, not one real-time iteration.** A single full step (`SQP_RTI`) is faster, but it often diverged when the swing-up began away from the one start angle the controller had been tuned on. In `Real Time Feasible` mode the iterations stop early if another one would not fit in the interval.

**An LQR terminal cost.** The terminal cost is the exact cost-to-go of the linearized problem at the upright position. It tells the solver what happens after the horizon ends, so balancing does not depend on a hand-tuned terminal weight. Its strength is `terminal_lqr_scale`. It is reduced for 5 and 6 links and off for 7 and 8, chosen by trial. See [cost_function.md](cost_function.md).

**Soft state bounds.** Cart position, cart velocity and link rate limits are penalized rather than hard, so a small violation does not make the problem infeasible. The cart bound sits `cart_position_margin` (5 cm) inside the real track end.

**Link masses estimated while running.** A long chain cannot be balanced with a model whose masses are a few percent off. One control interval after each measurement, `mass_estimator.py` compares where the chain is with where the model expected it, and corrects one scale factor per link with a recursive least-squares step. Within about 0.2 s of motion the masses are known to a fraction of a percent. The scales are runtime parameters of the solver, so the dynamics, the energy target and the LQR terminal cost all follow them without recompiling. The LQR matrix changes many times over within a 5% mass error, so its Cholesky factor is expanded to first order in the scales. The estimator assumes that mass and inertia change together and that everything else in the model is known. Set `estimate_link_masses` to `false` to trust the nominal masses.

**A state estimate from encoder readings.** With real sensors only positions are read, and differentiating them multiplies their noise. `state_estimator.py` is an extended Kalman filter that combines the readings, taken every millisecond, with the model, and replaces `mass_estimator.py` in this mode. Besides the state it estimates everything about the machine that a parts list does not tell:

- the link masses
- the damping and dry friction of the cart and of every joint, and the speeds at which dry friction is fully developed
- the zero offset of every joint encoder, which shows because the chain only moves the way it does if upright is where it really is
- the delay between a force command and the motor's force

The 20 readings of one control interval are processed as one block at its end, which takes about 2 ms for 5 links. In the first second, while little is known, each interval is linearized again around the improved estimate. Without that the filter became too sure of wrong values, and masses stayed off by up to 2.5% instead of about 0.1%. When the readings are far less likely than they should be, something pushed the chain. The filter then lets an unknown force act during that interval, so that a push does not spoil what it has learned.

**Friction in the plan and in the force.** The solver plans with the estimated damping and dry friction of the joints, which are run-time parameters like the masses. Cart friction is not in the plan. It acts where the motor does, so the controller adds the expected friction to the force, tick by tick. The solver also starts from the state at which its force will take effect, the motor's delay after the interval begins.

**A fast correction near upright.** The force applied during an interval was computed from a prediction, so without a correction it is based on readings that are up to 40 ms old by the time the next force replaces it. The solver also knows how its first force changes with the start state, which is the feedback gain of its last Riccati sweep. `correct_near_upright()` in `simulation.py` multiplies that gain by the difference between the prediction and the newest estimate. The correction takes effect as soon as the estimate is ready, about 2 ms into the interval. The next solve starts from a prediction that includes it. In linear analysis such a correction raises the noise that 5 links can take from 3e-5 to 5e-5 rad.

**A hand-derived Jacobian of the dynamics.** Most of the solve time used to go into the sensitivities of the dynamics. `build_dynamics_function()` differentiates the equation of motion `M(q) a = r` itself instead of the elimination that solves it. This needs about a sixth of the operations for 5 links and gives the same numbers.

**10 ms prediction steps for 5 links.** With 20 ms steps the prediction was sometimes wrong by more than 0.1 rad/s after one interval, when a link whips around quickly. The plan then no longer matched the real motion and the next solves failed. The cheaper Jacobian made room for the finer step.

**A limit of 40 QP iterations for 5 links.** Normal solves need 5 to 15. A solve that needs hundreds takes many control intervals and rarely gives a useful plan.

**Explicit integration up to 5 links.** RK4 is much cheaper than the implicit scheme on the 5-link model. With 6 or more links the angular rates are too high for RK4 at an affordable step.

**A stored swing-up plan as the first guess.** From rest, the solver has a poor local solution, which is to do nothing. `configs/swingup_plans/` holds one plan per link count, computed offline from many starting guesses. It is only a first guess: the controller re-optimizes it from the measured state at every step. The plan is used when the first predicted state is near hanging at rest. Regenerate a plan with `make plan-N` after changing the model or weights.

**Recovery from failed solves.** When a solve fails, the solver memory is cleared, the previous plan is simulated from the current state to get a consistent guess, and the problem is solved again. When the deadline is enforced this second solve is limited to one iteration. If that fails too, the next force of the previous plan is applied.

## Limits

- **6 or more links need the chain solver.** With acados they take far longer than 20 ms to solve on the test machine.
- **Long chains need the mass estimate.** Linear analysis of the upright position shows that a fixed LQR gain, computed for the nominal masses, still stabilizes 4 links in every sampled case with errors of up to 5%. With 6 links it does so in only 2 to 15 of 40 cases, and with 8 links it mostly fails at 1%. With estimation switched off, 5 links balance in 5 of 50 tuning trials at 5% error.
- **5 links need precise sensors.** With 1 to 4 links, noise of 1e-4 rad per reading (about a 14-bit encoder) is no problem. With 5 links, noise of 3e-5 rad (16 bits) works, while at 1e-4 rad the chain stays upright but in 20 of 50 trials sways outside the balance band. That is close to what linear analysis allows, see [robustness.md](robustness.md#with-sensor-noise).
- **`make run-N` and the sweeps give the controller the exact state.** The state estimate is used in the sensor noise and realism benchmarks, on the rig, and in the C++ runtime with `--sensor-noise`. To control from readings in Python, pass `reading_std` to `attach_controller_models()` and call `control_from_readings()` once per interval. In C++, see [hardware_deployment.md](hardware_deployment.md#using-the-controller-on-hardware).
- **Pushes are hard for 3 links and 5 links.** With 3 links the usual failure is running out of track (15 of 50 trials). With 5 links the chain falls or is still swaying after 5 s, in 22 of 50. Limiting the correction or changing the weights did not clearly help in practice runs.
- **Not everything is estimated.** Wrong lengths or a wrong cart mass would be mistaken for wrong link masses. With an exactly measured state only the masses are estimated, and friction errors would be mistaken for them too.
- **Firmware must not over-compensate cart friction.** A machine with more compensation than friction pushes itself along. In practice runs 4 and 5 links then swayed. The controller needs no compensation in the firmware.

## Cache Behavior

The compiled solver cache signature is defined in `template_mpc.py` by `_solver_signature()`. If you change solver options that affect the generated acados export, the signature must change as well so stale compiled artifacts are rebuilt.

## Related Docs

- [Chain solver](chain_solver.md)
- [Robustness benchmark](robustness.md)
- [MPC cost function](cost_function.md)
- [Sweep methodology](sweep_methodology.md)
- [Hardware deployment notes](hardware_deployment.md)
