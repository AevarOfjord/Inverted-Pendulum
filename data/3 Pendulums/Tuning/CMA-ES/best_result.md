# CMA-ES Weight Tuning Result

- Link count: `3`
- Objective version: `cmaes_fast_feasible_balance_v2`
- Seed: `7`
- Requested sweep mode: `deadline_enforced`
- Winner mode used for timing: `deadline_enforced`
- Frozen control interval: `40 ms`
- Frozen horizon: `25`
- Best objective score: `33.208696`
- Feasible variants: `4/5`

## Tuned Weights

- `input_regularization = 0.017974097`
- `w_energy_stage = 21.328944`
- `w_upright_stage = 4.0910338`
- `w_angular_velocity_stage = 0.16797926`
- `w_cart_position_stage = 0.13665849`
- `w_cart_velocity_stage = 0.087439063`
- `w_energy_terminal = 4.4318923`
- `w_upright_terminal = 105.45792`
- `w_angular_velocity_terminal = 0.66670739`
- `w_cart_position_terminal = 13.288029`
- `w_cart_velocity_terminal = 3.3296565`

## Variant Outcomes

- `variant_1`: score=164.963482, converged=1, hold=10.040s, track=0.985m, failures=deadline_missed
- `variant_2`: score=0.262857, converged=1, hold=10.040s, track=0.833m, failures=none
- `variant_3`: score=0.268571, converged=1, hold=10.040s, track=0.988m, failures=none
- `variant_4`: score=0.274286, converged=1, hold=10.040s, track=0.930m, failures=none
- `variant_5`: score=0.274286, converged=1, hold=10.040s, track=1.047m, failures=none
