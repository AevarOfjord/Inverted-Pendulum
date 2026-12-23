# Launch Overview

This project explores nonlinear MPC swing-up and balance for `1..8` linked inverted pendulums on a cart. It combines one symbolic dynamics stack, acados-generated solvers, a native C++ runtime, and an automated sweep plus CMA-ES tuning pipeline to study what remains real-time safe as the chain gets harder.

## Key Achievements

- solve time is charged in simulation, and the controller compensates for it
- one controller stack scales across `1..8` link counts without changing the core modeling or optimization architecture
- the repo cleanly separates **Real Time Feasible** results from **Non Real Time Feasible** results instead of hiding the real-time tradeoff
- timing selection is automated through control-interval and horizon sweeps with serial revalidation of the best candidates
- weight tuning is automated through CMA-ES and then checked again in a second timing sweep plus showdown stage
- the same generated acados artifacts can be executed through Python or through a native C++ runtime

## What Scales, And What Does Not

What scales:

- symbolic N-link modeling in CasADi
- acados-based nonlinear MPC generation
- the public run, sweep, compare, and full-pipeline workflows
- the dual-mode ranking story: deadline-safe versus unconstrained quality

What does not scale cleanly yet:

- worst-case solver latency for the large-link full-SQP cases
- launch-safe deployability claims beyond the lower-link systems
- useful 8-link closed-loop behavior under the current solver/runtime budget

## Real Time Feasible vs Non Real Time Feasible

- **Real Time Feasible**
  - solver deadline enforced
  - best lens for deployability-oriented evaluation
- **Non Real Time Feasible**
  - solver deadline removed
  - best lens for control-quality evaluation

If an unconstrained result is also deadline-safe and ranks better, it can be promoted into the feasible winner. Otherwise the two modes remain intentionally distinct.

## What The Tuning Pipeline Does

The maintained `make full-N` pipeline is:

```text
purge
  -> pre-sweep
  -> cmaes
  -> post-sweep
  -> showdown
  -> results
  -> update
```

In plain terms:

1. find a strong timing pair with the current profile
2. tune weights at that timing
3. re-sweep timing with the tuned weights
4. rerun the best candidates from both passes
5. keep the best feasible winner when one exists

## What The Native Runtime Adds

The native runtime:

- loads the same generated acados artifacts directly
- removes Python from the control loop
- is the right path for timing-sensitive execution and eventual hardware integration work

It does **not** by itself make the project hardware-validated. It just gives the repo a cleaner path toward that future step.

## Current Limits

- `1..4` links are reliable in simulation in real time, from random starts and with moderately wrong masses
- `5` links run in real time and are reliable with masses off by up to 5%
- `6..7` links balance only when solve time is ignored, less often when the masses are off
- `8` links are not solved
- control from noisy position readings works for 1 to 5 links, but 5 links need sensors of about 16 bits or better
- there is no hardware validation yet

The [robustness benchmark](robustness.md) has the measured success rates.

## How To Run It

```bash
make install
source .venv/bin/activate
make build-native

make run-3
make robust-3
make sweep-3
make full-3
make compare-3
```

For the maintained command list, run `make help`.

## What To Highlight Publicly

- one nonlinear MPC stack reused across a wide link-count range
- explicit real-time-versus-quality separation instead of sweeping that tradeoff under the rug
- acados + CasADi + native runtime as the core technical stack
- automated sweep, CMA-ES, and showdown pipeline instead of one-off manual tuning
- measured success rates over random starts and wrong masses, not only one tuned run, with clear current limits
