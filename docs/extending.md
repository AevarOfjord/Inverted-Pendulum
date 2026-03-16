# Extending the Controller

## Adding a New Link Count

The controller currently supports 1–7 links. Adding link count N requires changes in four places.

### 1. Physical parameters — `template_model.py`

Add a new entry to the `profiles` dictionary in `_get_profile_overrides()`. Every key must be present:

```python
profiles: Dict[int, Dict[str, Any]] = {
    # ... existing entries ...
    8: {
        "link_masses": BASE_LINK_MASSES[:8].copy(),   # must define BASE_LINK_MASSES for index 7
        "link_lengths": BASE_LINK_LENGTHS[:8].copy(), # same
        "joint_damping": np.array([0.030, 0.025, 0.020, 0.018, 0.016, 0.014, 0.012, 0.010], dtype=float),
        "n_horizon": 40,
        "simulation_steps": 400,
        "force_limit": 130.0,
        "cart_position_limit": 2.2,
        "cart_velocity_limit": 13.0,
        "angular_velocity_limit": 40.0,
        # stage weights
        "w_energy_stage": 40.0,
        "w_upright_stage": 5.5,
        "w_angular_velocity_stage": 0.20,
        "w_cart_position_stage": 0.75,
        "w_cart_velocity_stage": 0.20,
        # terminal weights
        "w_energy_terminal": 20.0,
        "w_upright_terminal": 70.0,
        "w_angular_velocity_terminal": 4.2,
        "w_cart_position_terminal": 7.5,
        "w_cart_velocity_terminal": 2.0,
        "system_label": "Octuple Inverted Pendulum on a Cart",
        "gif_filename": "octuple_inverted_pendulum.gif",
        "initial_theta": np.array([...], dtype=float),  # 8 angles near π
    },
}
```

Also extend `BASE_LINK_LENGTHS` and `BASE_LINK_MASSES` arrays at the top of the file to include indices for the new links.

### Weight tuning guidance

Weights increase roughly linearly with link count. As a starting point, extrapolate from the existing progression:

| Weight | Per-link increment (approx) |
|---|---|
| `w_energy_stage` | +4 per link |
| `w_upright_stage` | +0.5 per link |
| `w_upright_terminal` | +6 per link |
| `w_energy_terminal` | +2 per link |

After the first run, adjust `w_energy_stage` up if swing-up fails to start, and `w_upright_terminal` up if balance is unstable.

### Initial angles

Angles near `π` (hanging) with small alternating perturbations to break symmetry work well:
```python
"initial_theta": np.array([np.pi - 0.22, np.pi + 0.13, np.pi - 0.10, np.pi + 0.08,
                            np.pi - 0.06, np.pi + 0.04, np.pi - 0.03, np.pi + 0.02], dtype=float)
```

---

### 2. Solver profile — `template_mpc.py`

The `_solver_profile()` function hardcodes the boundary at 4 links and only accepts 1–7. Update the guard:

```python
def _solver_profile(n_links: int) -> Dict[str, Any]:
    if n_links <= 3:
        return { ... }  # SQP_RTI profile — unchanged

    if 4 <= n_links <= 8:   # extend upper bound
        return { ... }      # Full SQP profile — unchanged or tighten further

    raise ValueError(f"Unsupported pendulum count for solver profile: {n_links}.")
```

For 8+ links, the full SQP profile already uses the most conservative settings. You may need to increase `nlp_solver_max_iter` (e.g., to 6) or `qp_solver_iter_max` (e.g., to 600) if the solver fails to converge. Be aware that each additional iteration adds to solve time.

### 3. CLI argument validation — `main.py`

The `--links` argument uses `choices=(1, 2, 3, 4, 5, 6, 7)`. Add 8 to the tuple:

```python
parser.add_argument(
    "--links",
    type=int,
    choices=(1, 2, 3, 4, 5, 6, 7, 8),
    ...
)
```

### 4. Makefile targets

The `run-N`, `testN`, and `test-resultsN` targets are all generated automatically via `foreach` loops. To include link count 8, update the `LINK_COUNTS` variable at the top of the Makefile:

```makefile
LINK_COUNTS := 1 2 3 4 5 6 7 8
```

This automatically generates `run-8`, `test8`, `test-results8`, adds them to `.PHONY`, and includes them in `run-all`, `test-all`, and `test-results-all`. No further Makefile changes are needed.

Also update `TEST_SWEEP_TOTAL_ALL` if you rely on the total count display — it currently hardcodes `* 7`; change to `* 8`.

---

## Changing the Solver Profile Boundary

The 4-link boundary between SQP_RTI and full SQP exists because HPIPM MINSTEP failures appear reliably at 4+ links during swing-up. If you have a reason to move this boundary (e.g., you have a hardware constraint that requires RTI even for 4 links, or you find that 3-link swing-up needs more robustness), change the condition in `_solver_profile()`:

```python
if n_links <= 3:   # change to <= 2 or <= 4 as needed
    return { ... }  # SQP_RTI
```

If you extend RTI to 4 links, expect to tune `levenberg_marquardt` and `qp_solver_iter_max` carefully — the MINSTEP failure mode is likely to reappear during swing-up.

---

## Changing the Track Length

The track half-length hard filter is defined as a constant in `main.py`:

```python
TRACK_HALF_LENGTH_M = 1.0
```

If you change the track, update this value. The cart position constraint in the OCP is separately controlled by `cart_position_limit` in the per-configuration parameters in `template_model.py`. These should be kept consistent — `cart_position_limit` sets the MPC constraint, `TRACK_HALF_LENGTH_M` sets the sweep filter threshold.

---

## Adjusting Sweep Ranges

The default sweep (10–100 ms control interval, N=5–75, step 5, tolerance multipliers 0.1×/1.0×/10.0×) can be overridden. Control interval and horizon ranges are set on the command line:

```bash
python3 main.py --links 5 --sweep-control-intervals \
  --control-interval-start-ms 50 \
  --control-interval-stop-ms 200 \
  --control-interval-step-ms 25 \
  --sweep-start 10 \
  --sweep-stop 60 \
  --sweep-step 5
```

Tolerance multipliers are configured in `configs/default.toml` under `[sweep.solver_params]`:

```toml
tol_multipliers = [0.1, 1.0, 10.0]
```

Set to `[1.0]` to disable tolerance sweeping and reduce the matrix to 150 points. Each multiplier scales all four HPIPM KKT tolerances together relative to the solver profile's default.

For 8-link systems, expect solve times to make most short control intervals infeasible. Start with a sweep range of 100–500 ms.

---

## Adding a New Metric to the Score

The scoring function in `main.py` computes:

```python
score = norm(convergence_time_s) + norm(p95_solve_ms)
```

By default, `compute_control_interval_score()` scores only strict-feasible rows. If that set is empty, it first falls back to successful in-track rows with the max-solve hard filter relaxed. If that still produces no candidates, it falls back once more to successful rows with finite convergence even if they exceed the track-excursion limit.

To add a third metric, extend `compute_control_interval_score()`:

```python
# Example: add average solve time with half the weight of the other two
avg_vals = np.array([float(r["avg_solve_ms"]) for r in feasible])
avg_range = float(avg_vals.max() - avg_vals.min())

for row, cv, pv, av in zip(feasible, conv_vals, p95_vals, avg_vals):
    norm_conv = (cv - conv_vals.min()) / conv_range if conv_range > 0 else 0.0
    norm_p95  = (pv - p95_vals.min()) / p95_range  if p95_range  > 0 else 0.0
    norm_avg  = (av - avg_vals.min()) / avg_range   if avg_range  > 0 else 0.0
    row["score"] = float(norm_conv + norm_p95 + 0.5 * norm_avg)
```

Bump `cache_version` in `_solver_signature()` in `template_mpc.py` if you change any solver parameters, to invalidate the cached compiled solver.

---

## Source

Physical parameters: [`template_model.py`](../template_model.py) — `_get_profile_overrides()`, `BASE_LINK_LENGTHS`, `BASE_LINK_MASSES`

Solver profiles: [`template_mpc.py`](../template_mpc.py) — `_solver_profile()`

Sweep scoring: [`main.py`](../main.py) — `compute_control_interval_score()`

CLI: [`main.py`](../main.py) — `parse_args()`

Build: [`Makefile`](../Makefile)
