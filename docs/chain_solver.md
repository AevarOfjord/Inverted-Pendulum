# The Chain Solver

`chain_solver.py` and `cpp_solver/` hold a solver written for this one problem. It is the default for simulated runs, sweeps and the robustness benchmark, and the native C++ runtime uses it too. The acados solver is still in the repo and solves the same problem, so the two can be compared at any time:

```bash
make robust-5                          # chain solver
PENDULUM_SOLVER=acados make robust-5   # acados
```

Both commands write `data/robustness/5_link.json`, which records the solver used.

## What It Solves

Exactly the optimal control problem described in [solver_design.md](solver_design.md) and [cost_function.md](cost_function.md): same dynamics, weights, horizon, force limit, soft state limits, LQR terminal cost and 1e-2 damping term. The horizon steps are the ones in the table there. The one difference is that 6 to 8 links are integrated with RK4 at 5 ms instead of an implicit scheme at 20 ms.

The tests check it against independent references: dynamics and derivatives against the CasADi model, the cost against the residuals acados uses, and a solution with active force and rate limits against the general-purpose solver IPOPT.

## Why It Is Fast

A general solver has to work for any model. This one uses what is special about a chain on a cart.

**The equations of motion are short.** With absolute link angles, the mass matrix entry for links `j` and `k` is a constant times `cos(θj - θk)`. One evaluation needs one sine and cosine per link and a small factorization, and the derivatives reuse that factorization.

**Horizon stages are computed side by side.** The intervals of the horizon are independent while the problem is linearized. `simd.hpp` puts 8 of them (AVX-512), 4 (AVX) or 2 (SSE, Arm) in one register, so one pass over the equations advances several intervals.

**There is one motor.** The Riccati recursion that solves the linearized problem divides by a single number per interval, where a general solver factorizes a matrix.

**Most linearized problems have no active limit.** The solver first ignores the limits, which takes one Riccati sweep. If the answer respects them, it is the exact solution. Only otherwise does an interior-point method take over, starting from that answer.

**No code generation.** Masses, weights, horizon and limits are run-time numbers. The library is compiled once per machine, in a few seconds, on first use.

## One Iteration

1. Integrate every interval from the current guess, with derivatives.
2. Solve the linearized problem for a step.
3. Shorten the step until a merit function (cost plus weighted dynamics errors) improves.

Up to 7 links get at most 3 iterations per control interval, and 8 links get 6. When the deadline is enforced the loop also stops if another iteration would not fit.

## Joint Friction And Feedback

Two things exist only here and not in the acados version:

- `set_joint_friction()` adds damping and dry friction in the joints to the prediction. The state estimator supplies the values.
- `feedback` holds how the first force changes with the start state. It comes out of the Riccati sweep for free, and corrects the force when a newer estimate arrives (see [solver_design.md](solver_design.md)).

## Limits

- Limits on the cart and link rates must be soft (`soft_state_bounds`), as in every profile here.
- Solver options in `configs/profiles.json` such as `qp_solver` or `nlp_solver_max_iter` only affect acados. Weights, horizon and interval affect both.
- Speed was measured on an x86 server. The code also builds without AVX and gives the same answers, but it has not been run on an Arm Mac.
