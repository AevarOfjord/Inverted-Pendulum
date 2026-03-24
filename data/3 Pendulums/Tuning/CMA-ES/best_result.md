# CMA-ES Weight Tuning Result

- Link count: `3`
- Objective version: `cmaes_fast_feasible_balance_v1`
- Seed: `7`
- Requested sweep mode: `deadline_enforced`
- Winner mode used for timing: `deadline_enforced`
- Frozen control interval: `30 ms`
- Frozen horizon: `30`
- Best objective score: `1528.460000`
- Feasible variants: `4/5`

## Tuned Weights

- `input_regularization = 0.049806987`
- `w_energy_stage = 1.6834006`
- `w_upright_stage = 12.81795`
- `w_angular_velocity_stage = 0.33311506`
- `w_cart_position_stage = 0.10327531`
- `w_cart_velocity_stage = 0.34298284`

## Variant Outcomes

- `variant_1`: score=2.460000, converged=1, hold=10.020s, track=1.332m, failures=none
- `variant_2`: score=2.400000, converged=1, hold=10.020s, track=1.228m, failures=none
- `variant_3`: score=1517.000000, converged=0, hold=0.000s, track=67.989m, failures=nonfinite_metrics,failed_run,track_limit_exceeded,incomplete_hold
- `variant_4`: score=4.110000, converged=1, hold=10.020s, track=1.328m, failures=none
- `variant_5`: score=2.490000, converged=1, hold=10.020s, track=1.355m, failures=none
