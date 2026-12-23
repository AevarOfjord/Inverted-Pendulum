# Extending The Controller

The current repo supports `1..8` links. Extending it further means updating the model, solver profile, CLI validation, and Makefile so the new case participates in the same sweep and run workflows.

## 1. Add The Physical Profile In `template_model.py`

Add a new profile entry in `_get_profile_overrides()` with:

- `link_masses`
- `link_lengths`
- `joint_damping`
- `n_horizon`
- `t_step`
- `simulation_steps`
- state and input limits
- cost weights
- initial conditions
- labels and filenames

Keep the profile internally consistent:

- `simulation_steps * t_step` should still cover the intended run duration
- the cart-position limits should match the track assumptions you want the scorer and controller to respect

## 2. Extend The Solver Profile In `template_mpc.py`

`_solver_profile()` uses the same SQP design for every link count. Links up to `EXPLICIT_INTEGRATOR_MAX_LINKS` use the explicit integrator, and longer chains use the implicit one. A new higher-link system gets the implicit integrator by default.

Then compute its swing-up plan with `main.py --links N --generate-plan`, which writes `configs/swingup_plans/N.json`.

## 3. Extend CLI Validation In `main.py`

Update `--links` validation so the new case participates in:

- `run-N`
- `run-native-N`
- `sweep-N`
- `results-N`
- `restore-N`
- `compare-N`
- `full-N`
- `robust-N`

## 4. Update The Makefile

Add the new link count to `LINK_COUNTS` in [`Makefile`](../Makefile).

That is what expands the per-link workflows:

- `run-N`
- `run-native-N`
- `sweep-N`
- `results-N`
- `restore-N`
- `compare-N`
- `full-N`

## 5. Keep The Track Limit Consistent

The scoring path uses global track-limit assumptions while the OCP uses the per-link profile limit.

If you change the physical track assumptions, update both the scoring-side and OCP-side bounds so you are not ranking against a different limit than the solver is enforcing.

## 6. Adjust The Sweep Range If Needed

The maintained defaults are:

- control interval: `10 ms` to `100 ms`
- horizon: `5` to `75`

For a new harder system, it is reasonable to expand that range from the CLI during bring-up:

```bash
./.venv/bin/python main.py --links 9 --sweep-control-intervals \
  --control-interval-start-ms 50 \
  --control-interval-stop-ms 200 \
  --control-interval-step-ms 10 \
  --sweep-start 10 \
  --sweep-stop 80 \
  --sweep-step 5
```

## 7. Keep Scoring Changes In `scoring.py`

If you want to change:

- hard feasibility gates
- fallback behavior
- score formula

edit [`scoring.py`](../scoring.py), not the doc-generating or run-entry logic.

## 8. Recommended Bring-Up Sequence

For a new link count, the safest order is:

1. add the new profile and Makefile support
2. run a reduced sweep range first
3. inspect the analyzed sweep outputs under `data/<N> Pendulum(s)/Tuning/Sweep/`
4. only then run the full pipeline

Once the new link count is wired into the Makefile, the normal workflow becomes:

```bash
make sweep-9
make results-9
make full-9
make run-9
```

## Related Docs

- [Launch overview](launch_overview.md)
- [Sweep methodology](sweep_methodology.md)
- [Solver design](solver_design.md)
