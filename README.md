# N-Link Inverted Pendulum

One motor pushes a cart. On the cart hangs a chain of up to **eight links**, and every joint swings freely. The controller swings the chain up from hanging and balances it upright, planning 50 times per second.

<p align="center">
  <a href="media/showcase.mp4"><img src="media/one_to_eight.gif" alt="Chains of one to eight links swinging up and balancing" width="860"></a>
</p>
<p align="center"><b><a href="media/showcase.mp4">Watch the one-minute film</a></b></p>

> **Everything here is simulated. No hardware has been built yet.** There is a [design for a real one](#can-it-be-built).

## Highlights

- **One controller for 1 to 8 links.** Only the settings change with the length of the chain.
- **Its own solver.** The nonlinear optimization behind each step is written for this problem in C++, with no libraries. A complete step typically takes 0.1 ms for one link and 7 ms for eight.
- **It learns the pendulum while swinging it up.** Link masses can be off by 5%. From encoder readings alone it also finds friction, encoder offsets and the delay of the motor.
- **Measured, not picked.** Success rates come from random starts that were never used for tuning. The videos show runs from the same benchmark.

## Results

Successful swing-ups out of 50 random starts, with each link up to 11 degrees away from hanging. A success balances for 3 unbroken seconds and stays on the 3 m track. The controller knows the exact state of the chain here, but it is not told that the masses are wrong. It has 20 ms for each step, and an answer that comes later is not used.

<!-- ROBUSTNESS_TABLE_START -->
| Links | exact masses | masses off by up to 2% | masses off by up to 5% | Median solve [ms] | Late solves |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50/50 | 50/50 | 50/50 | 0.1 | 0 of 39390 |
| 2 | 50/50 | 50/50 | 50/50 | 0.1 | 0 of 39529 |
| 3 | 50/50 | 50/50 | 50/50 | 0.2 | 0 of 38880 |
| 4 | 50/50 | 50/50 | 50/50 | 0.4 | 0 of 40560 |
| 5 | 50/50 | 50/50 | 50/50 | 0.5 | 0 of 41334 |
| 6 | 50/50 | 50/50 | 50/50 | 2.2 | 0 of 40996 |
| 7 | 50/50 | 50/50 | 50/50 | 3.2 | 1 of 40494 |
| 8 | 50/50 | 50/50 | 50/50 | 7.4 | 1 of 42369 |
<!-- ROBUSTNESS_TABLE_END -->

<table>
<tr>
<td width="50%"><img src="media/eight_links.gif" alt="Eight links swinging up"><br><b>Eight links.</b> Two meters of chain, one motor.</td>
<td width="50%"><img src="media/fifty_starts.gif" alt="Fifty runs drawn on top of each other"><br><b>Fifty starts.</b> The same five links from 50 random starts, all with different masses.</td>
</tr>
</table>

### Closer to a real machine

<img align="right" src="media/push.gif" alt="Three links recovering from a push" width="420">

A real machine has no perfect sensors. In a second set of tests the controller only reads noisy encoders, and the chain has friction, encoder offsets and a late motor that it is not told about.

- **1 to 5 links** still succeed in at least 43 of 50 starts with all of these together.
- **A push** while balancing is harder. 1 and 2 links always recover from the tested one, 3 links in 44 of 50 trials, 4 links in 43 and 5 links in 30.
- **Everything plus a push** leaves 50, 50, 45, 41 and 23 of 50 for 1 to 5 links.
- **Longer chains need better encoders.** Five links need about 16 bits per turn. Chains of 6 to 8 links have only been tested with an exactly known state.

All tables, the method and what it does not cover are in [the benchmark description](docs/robustness.md).

<br clear="right">

## Can It Be Built?

There is a complete [design for a real pendulum](docs/hardware/README.md): parts and prices, print files, wiring, firmware, and a simulation of the whole machine with its friction, belt stretch, radio delay and sensor errors. **It has not been built.**

| Links | What the simulated machine does | Parts |
| ---: | --- | --- |
| 1 to 3 | balances in 50 of 50 tries | 3D printed, strong enough by estimate |
| 4 | balances in 48 of 50 | aluminium link ends and cart, strong enough by estimate |
| 5 | balances in 11 of 50, stays up in 16 | aluminium link ends and cart, strong enough by estimate |
| 6 to 8 | six never stayed up | simulation only |

**Five links is the limit we found for a real machine.** Each added link makes the chain amplify small angle errors several times more. With six links, the best small sensor we found to buy is already too coarse for a controller that acts every 20 ms.

These tries last 15 seconds, count success differently and use 0.30 m links instead of 0.25 m, so don't compare them directly with the numbers above.

## Try It

You need Python 3.9 or newer, `make`, and a C++ compiler (GCC or Clang) on Linux or macOS. The video also needs `ffmpeg`.

```bash
git clone https://github.com/AevarOfjord/Inverted-Pendulum.git
cd Inverted-Pendulum
make install
make run LINKS=5
```

This saves a video, a plot and the numbers of one swing-up in `results/5_link/`.

| Command | What it does |
| --- | --- |
| `make run LINKS=5` | simulate one swing-up |
| `make benchmark LINKS=5` | measure the success rate over 150 trials |
| `make benchmark-noise LINKS=5` | the same with noisy encoders |
| `make benchmark-realism LINKS=5` | the same with friction, offsets, a late motor and pushes |
| `make run-native LINKS=5` | run the C++ program, without Python in the loop (needs CMake) |
| `make videos` | record all videos on this page again |
| `make test` | run the tests and the linter |

`.venv/bin/python main.py run --help` lists more options, such as the random seed, sensor noise and pushes:

```bash
.venv/bin/python main.py run 3 --seed 1001 --flaws all
```

## How It Works

```mermaid
flowchart LR
  S[Sensors] --> E[Estimate<br>state, masses, friction]
  E --> P[Predict<br>one step ahead]
  P --> M[Optimize<br>the next 1.0 to 1.5 s]
  M --> F[Force on the cart]
  F --> C[Cart and chain]
  C --> S
```

The controller is a nonlinear **model predictive controller** (MPC). Every 20 ms it simulates the chain ahead, looks for the forces that bring it upright at the lowest cost, applies the first one, and starts over. There is no separate swing-up mode. The same cost pumps energy into the chain while it hangs and calms it down near the top.

Computing takes time and the chain keeps moving meanwhile. So each solve starts from where the chain *will* be when its force takes effect.

| Read more | |
| --- | --- |
| [How the controller works](docs/solver_design.md) | the model, the cost, the estimators, and why each part is there |
| [The solver](docs/chain_solver.md) | what makes it fast |
| [The benchmark](docs/robustness.md) | every result, how it is measured and what is not covered |
| [The C++ controller](docs/cpp_controller.md) | how to use it in your own program |
| [Building a rig](docs/hardware/README.md) | the hardware design |
| [Code overview](ARCHITECTURE.md) | which file does what |

## Limits

- Nothing has been tested on hardware. Real-time here means that the steps finished within 20 ms on a server CPU, next to a simulated pendulum.
- Eight links are the edge for this computer. The whole benchmark was run twice: 147 of 150 swing-ups in the first run, when 29 steps came too late, and 150 in the second, when one did.
- Lengths and the cart's mass are assumed to be known. Bending links, play in the joints and friction that grips at standstill are not simulated.

## License

[MIT](LICENSE)
