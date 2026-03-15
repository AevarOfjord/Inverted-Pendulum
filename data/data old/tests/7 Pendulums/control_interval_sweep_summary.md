# Control-Interval Sweep Summary for 7 Pendulums

## Overview

- Control intervals tested [ms]: 10, 20, 30, 40, 50, 60, 70, 80, 90, 100
- Horizons tested: 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75
- Total combinations: 150
- Successful runs: 12 / 150
- Real-time-safe runs: 0 / 150
- Converged runs: 6 / 150
- Strict-feasible runs: 0 / 150
- Relaxed-feasible runs: 0 / 150
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart pos| <= 0.100 m

## Recommendation

- Fallback recommendation:
  interval = 50 ms
  horizon = 40
  horizon time = 2.0 s
  score = 0.781
  convergence time = 3.6500000000000004 s
  p95 solve = 508.48037324999495 ms
  max solve = 520.1141249999637 ms
  max cart excursion = 1.4924286849120088 m

## Why This Won

- Ranked in `relaxed_max_solve_and_track` mode from 6 scored candidates.
- It is the fastest-converging scored row and still maintains a competitive p95 solve time.
- Strict real-time feasibility and then the in-track fallback both eliminated all candidates, so ranking fell back to all successful runs with finite convergence.

## Failure / Exclusion Breakdown

- `failed_run`: 138
- `nonfinite_convergence`: 6
- `max_solve_exceeds_interval`: 0
- `track_limit_exceeded`: 6
- `strict_feasible`: 0
- fully relaxed candidates (success + finite convergence): 6

## Top Ranked Alternatives

| Rank | Interval [ms] | Horizon | Score | Mode | Convergence Time [s] | Max |cart pos| [m] | Max Solve [ms] |
| ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: |
| 1 | 50 | 40 | 0.781 | relaxed_max_solve_and_track | 3.6500000000000004 | 1.4924286849120088 | 520.1141249999637 |
| 2 | 60 | 25 | 0.904 | relaxed_max_solve_and_track | 6.18 | 1.6105484734926907 | 203.1139579999035 |
| 3 | 50 | 30 | 1.154 | relaxed_max_solve_and_track | 6.45 | 1.3692457999876684 | 372.0782080000049 |
| 4 | 70 | 30 | 1.181 | relaxed_max_solve_and_track | 4.62 | 1.14778622765657 | 631.0745840000891 |
| 5 | 60 | 35 | 1.222 | relaxed_max_solve_and_track | 5.46 | 1.1712009855527232 | 581.028917000026 |

## Best Special Cases

- Best final-angle result: 50 ms, horizon 45 with max wrapped angle 1.410573057056161e-05 rad

## Full Results

| Interval [ms] | Horizon | Horizon Time [s] | Score | Status | Converged | Convergence Time [s] | Strict Feasible | Relaxed Feasible | Exclusion | Ranking Mode | Rank | Max Wrapped Angle [rad] | Max Angular Rate [rad/s] | Max |cart pos| [m] | Avg Solve [ms] | P95 [ms] | Max [ms] | Missed Deadlines | Real-Time Safe | Error |
| ---: | ---: | ---: | ---: | --- | --- | ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 10 | 0.1 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.133789218098025 | 19.39972455870669 | 1.999999999929106 | 45.64037083421056 | 57.94218480000044 | 103.63654200000028 | 380 | no | - |
| 10 | 15 | 0.15 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.139111896801682 | 17.591498169656244 | 1.9999999998653306 | 67.35396317368416 | 91.66863365000002 | 131.90395800000232 | 380 | no | - |
| 10 | 20 | 0.2 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.13738225824989 | 36.000000019620884 | 1.9999999990190283 | 98.38720191842118 | 180.68051105000507 | 246.20358299999623 | 380 | no | - |
| 10 | 25 | 0.25 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 30 | 0.3 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.140338472800531 | 36.0000000987064 | 1.849601888509175 | 178.68570613684255 | 288.9725291999994 | 378.042124999979 | 380 | no | - |
| 10 | 35 | 0.35000000000000003 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 40 | 0.4 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 45 | 0.45 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 50 | 0.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 55 | 0.55 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 60 | 0.6 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 65 | 0.65 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 70 | 0.7000000000000001 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 75 | 0.75 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 5 | 0.1 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.139408182876526 | 19.587408066475405 | 1.6441563948745752 | 21.75627623684157 | 23.41807114998461 | 46.612375000052 | 375 | no | - |
| 20 | 10 | 0.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 15 | 0.3 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 20 | 0.4 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 25 | 0.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 30 | 0.6 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 35 | 0.7000000000000001 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 40 | 0.8 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 45 | 0.9 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 50 | 1.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 55 | 1.1 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 60 | 1.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 65 | 1.3 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 70 | 1.4000000000000001 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 75 | 1.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 5 | 0.15 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 10 | 0.3 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 15 | 0.44999999999999996 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 20 | 0.6 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 25 | 0.75 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 30 | 0.8999999999999999 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 35 | 1.05 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 40 | 1.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 45 | 1.3499999999999999 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 50 | 1.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 55 | 1.65 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 60 | 1.7999999999999998 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 65 | 1.95 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 70 | 2.1 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 75 | 2.25 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 5 | 0.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 10 | 0.4 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 15 | 0.6 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 20 | 0.8 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 25 | 1.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 30 | 1.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 35 | 1.4000000000000001 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.833596736704316e-05 | 3.8310693764405346e-06 | 1.5936262275116566 | 154.47888071315748 | 198.83457920002462 | 267.5053749999847 | 380 | no | - |
| 40 | 40 | 1.6 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 45 | 1.8 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 50 | 2.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 55 | 2.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 60 | 2.4 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 65 | 2.6 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 70 | 2.8000000000000003 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 75 | 3.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 5 | 0.25 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 10 | 0.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 15 | 0.75 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 20 | 1.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 25 | 1.25 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 30 | 1.5 | 1.154 | success | yes | 6.45 | no | no | track_limit_exceeded | relaxed_max_solve_and_track | 3 | 0.000293927669933797 | 0.0004588066482123086 | 1.3692457999876684 | 142.56891849122778 | 218.93449429997224 | 372.0782080000049 | 228 | no | - |
| 50 | 35 | 1.75 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 40 | 2.0 | 0.781 | success | yes | 3.6500000000000004 | no | no | track_limit_exceeded | relaxed_max_solve_and_track | 1 | 2.3344076779562548e-05 | 0.0003318759535776136 | 1.4924286849120088 | 344.3185898488388 | 508.48037324999495 | 520.1141249999637 | 172 | no | - |
| 50 | 45 | 2.25 | 1.232 | success | yes | 4.3 | no | no | track_limit_exceeded | relaxed_max_solve_and_track | 6 | 1.410573057056161e-05 | 7.62698045237561e-05 | 1.9413239350395306 | 391.0134659999997 | 609.5869663999338 | 735.937665999927 | 185 | no | - |
| 50 | 50 | 2.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 55 | 2.75 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 60 | 3.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 65 | 3.25 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 70 | 3.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 75 | 3.75 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 5 | 0.3 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 10 | 0.6 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 15 | 0.8999999999999999 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 20 | 1.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 25 | 1.5 | 0.904 | success | yes | 6.18 | no | no | track_limit_exceeded | relaxed_max_solve_and_track | 2 | 0.0005534571416942506 | 0.0002215535724288956 | 1.6105484734926907 | 113.92425181621559 | 148.0948085999671 | 203.1139579999035 | 185 | no | - |
| 60 | 30 | 1.7999999999999998 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 35 | 2.1 | 1.222 | success | yes | 5.46 | no | no | track_limit_exceeded | relaxed_max_solve_and_track | 5 | 9.44503136293612e-05 | 0.00028269994506173896 | 1.1712009855527232 | 277.60096198844064 | 413.52694100003197 | 581.028917000026 | 173 | no | - |
| 60 | 40 | 2.4 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 45 | 2.6999999999999997 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 50 | 3.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 55 | 3.3 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 60 | 3.5999999999999996 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 65 | 3.9 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 70 | 4.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 75 | 4.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 5 | 0.35000000000000003 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 10 | 0.7000000000000001 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 15 | 1.05 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 20 | 1.4000000000000001 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 25 | 1.7500000000000002 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 30 | 2.1 | 1.181 | success | yes | 4.62 | no | no | track_limit_exceeded | relaxed_max_solve_and_track | 4 | 0.00017690788390838452 | 0.0008021480441803476 | 1.14778622765657 | 319.5849271176398 | 533.013802250025 | 631.0745840000891 | 136 | no | - |
| 70 | 35 | 2.45 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 40 | 2.8000000000000003 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 45 | 3.1500000000000004 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 50 | 3.5000000000000004 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 55 | 3.8500000000000005 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 60 | 4.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 65 | 4.550000000000001 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 70 | 4.9 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 75 | 5.250000000000001 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 5 | 0.4 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 10 | 0.8 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 15 | 1.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 20 | 1.6 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 25 | 2.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 30 | 2.4 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 35 | 2.8000000000000003 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 40 | 3.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 45 | 3.6 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 50 | 4.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 55 | 4.4 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 60 | 4.8 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 65 | 5.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 70 | 5.6000000000000005 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 75 | 6.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 5 | 0.44999999999999996 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 10 | 0.8999999999999999 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 15 | 1.3499999999999999 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 20 | 1.7999999999999998 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 25 | 2.25 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 30 | 2.6999999999999997 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 35 | 3.15 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 40 | 3.5999999999999996 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 45 | 4.05 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 50 | 4.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 55 | 4.95 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 60 | 5.3999999999999995 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 65 | 5.85 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 70 | 6.3 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 75 | 6.75 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 5 | 0.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 10 | 1.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 15 | 1.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 20 | 2.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 25 | 2.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 30 | 3.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 35 | 3.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 40 | 4.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 45 | 4.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 50 | 5.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 55 | 5.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 60 | 6.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 65 | 6.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 70 | 7.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 75 | 7.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
