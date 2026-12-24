# The Chain Solver

`cpp_solver/` holds a solver written for this one problem: [the cost and the pendulum](solver_design.md) over the horizon, with a limited force, soft limits on the cart and the rates, and an LQR cost at the end. It needs a C++17 compiler and nothing else.

The project first used [acados](https://docs.acados.org), a general solver that generates code for a given model. On the same benchmark the chain solver finished a whole control step 5 to 7 times faster for 1 to 4 links, 13 times for 5, and about 30 times for 6 and 7. That made 6 to 8 links possible in real time. The old version is in the git history.

The tests check the solver against independent references: the equations of motion and their derivatives against a symbolic model in CasADi, the cost against the same model, and a solution with active limits against the general-purpose solver IPOPT.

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
3. Shorten the step until a merit function, the cost plus weighted dynamics errors, improves.

Up to 7 links get at most 3 iterations per control interval, and 8 links get 6. The loop also stops if another iteration would not fit.

## Joint Friction And Feedback

The solver has two features for control from sensor readings:

- `set_joint_friction()` adds damping and dry friction in the joints to the prediction. The state estimator supplies the values.
- `feedback` holds how the first force changes with the start state. It comes out of the Riccati sweep for free, and corrects the force when a newer estimate arrives (see [solver_design.md](solver_design.md)).

## Limits

- Limits on the cart and link rates must be soft, as in every profile here.
- Speed was measured on an x86 server. The code also builds without AVX and gives the same answers, but it has not been run on an Arm Mac.
