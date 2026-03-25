# CMA-ES Weight Tuning Result

- Link count: `3`
- Objective version: `cmaes_fast_feasible_balance_v1`
- Seed: `7`
- Requested sweep mode: `deadline_enforced`
- Winner mode used for timing: `deadline_enforced`
- Frozen control interval: `50 ms`
- Frozen horizon: `25`
- Best objective score: `3217.550500`
- Feasible variants: `2/5`

## Tuned Weights

- `input_regularization = 0.0018944932`
- `w_energy_stage = 64.971924`
- `w_upright_stage = 12.453398`
- `w_angular_velocity_stage = 0.076683567`
- `w_cart_position_stage = 0.98454699`
- `w_cart_velocity_stage = 0.086497217`

## Variant Outcomes

- `variant_1`: score=1517.000000, converged=0, hold=0.000s, track=140.320m, failures=nonfinite_metrics,failed_run,track_limit_exceeded,incomplete_hold
- `variant_2`: score=2.650000, converged=1, hold=10.050s, track=1.164m, failures=none
- `variant_3`: score=1517.000000, converged=0, hold=0.000s, track=320.342m, failures=nonfinite_metrics,failed_run,track_limit_exceeded,incomplete_hold
- `variant_4`: score=2.550000, converged=1, hold=10.050s, track=1.111m, failures=none
- `variant_5`: score=178.350500, converged=1, hold=10.050s, track=1.191m, failures=deadline_missed
