# Extending The Controller

## Adding A New Link Count

The current project supports 1 to 7 links. Adding an 8th link means updating the model, solver profile, CLI validation, and Make targets so the new case participates in the same sweep and run pipeline as the existing ones.

## 1. Add The Physical Profile In `template_model.py`

Add a new profile entry in `_get_profile_overrides()` with:

- `link_masses`
- `link_lengths`
- `joint_damping`
- `n_horizon`
- `t_step`
- `simulation_steps`
- state and input limits
- weight values
- labels / filenames
- `initial_theta`

Also extend the base mass and length arrays if the new link count needs additional entries.

Keep the profile internally consistent:

- `simulation_steps * t_step` should still cover the full run duration you want.
- `cart_position_limit` should match the physical assumptions you want to enforce.

## 2. Extend The Solver Profile In `template_mpc.py`

`_solver_profile()` currently supports 1 to 7 links only.

- 1 to 3 links use `SQP_RTI`
- 4 to 7 links use full `SQP` with link-count-dependent `nlp_solver_max_iter`, `tol`, and `qp_solver_iter_max`

If you add 8 links, decide whether it should stay on the 4 to 7 style SQP branch or whether it needs an even more conservative profile.

The current full-SQP scaling is:

| Links | `nlp_solver_max_iter` | `tol` | `qp_solver_iter_max` |
| ---: | ---: | ---: | ---: |
| 4 | 4 | `1e-4` | 400 |
| 5 | 6 | `5e-4` | 500 |
| 6 | 8 | `1e-3` | 600 |
| 7 | 8 | `1e-3` | 600 |

An 8-link case will probably need to start at least this conservatively.

## 3. Extend CLI Validation In `main.py`

`--links` is validated in `parse_args()`. Add the new link count there so:

- single runs
- sweeps
- results generation
- default updates
- runtime preparation

all accept the new case.

## 4. Update The Makefile

Add the new link count to `LINK_COUNTS` in [Makefile](../Makefile).

That automatically expands:

- `runN`
- `run-nativeN`
- `testN`
- `resultsN`
- `updateN`
- `fullN`

Also update `TEST_SWEEP_TOTAL_ALL`, which is currently hardcoded around the number of supported link counts.

## 5. Keep The Track Limit Consistent

The sweep filter uses `TRACK_HALF_LENGTH_M` from [constants.py](../constants.py).

The OCP constraint uses `cart_position_limit` from the per-link profile in [template_model.py](../template_model.py).

If you change the physical track assumptions, update both so:

- scoring uses the correct track bound
- the solver enforces the same bound you think you are ranking against

## 6. Adjust The Sweep Range If Needed

The default sweep is:

- control interval: `10 ms` to `100 ms`
- horizon: `5` to `75`
- total: `150` runs

Override it from the CLI when bringing up a harder system:

```bash
./.venv/bin/python main.py --links 8 --sweep-control-intervals \
  --control-interval-start-ms 50 \
  --control-interval-stop-ms 200 \
  --control-interval-step-ms 10 \
  --sweep-start 10 \
  --sweep-stop 80 \
  --sweep-step 5
```

There is no tolerance-multiplier sweep to configure anymore.

## 7. Update Scoring Only In `scoring.py`

Control-interval sweep ranking is now centralized in [scoring.py](../scoring.py), not `main.py`.

If you want to change:

- strict feasibility rules
- fallback behavior
- score formula
- plot/report title suffixes

edit `compute_control_interval_score()` and its helpers in that file.

## 8. Recommended Bring-Up Sequence

For a new link count:

```bash
make test8
make results8
make update8
make run8
```

During early bring-up it is often safer to:

1. use a reduced sweep range
2. inspect `data/tests/8 Pendulums/control_interval_sweep_summary.csv`
3. confirm whether any row is `strict`
4. only then accept the recommended winner as a default

## Related Docs

- [Sweep methodology](sweep_methodology.md)
- [Solver design](solver_design.md)
- [Hardware deployment](hardware_deployment.md)
