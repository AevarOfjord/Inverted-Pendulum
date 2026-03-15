# Control-Interval Sweep Summary for 5 Pendulums

## Overview

- Control intervals tested [ms]: 10, 20, 30, 40, 50, 60, 70, 80, 90, 100
- Horizons tested: 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75
- Total combinations: 150
- Successful runs: 60 / 150
- Real-time-safe runs: 3 / 150
- Converged runs: 48 / 150
- Strict-feasible runs: 0 / 150
- Relaxed-feasible runs: 6 / 150
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart pos| <= 0.100 m

## Recommendation

- Fallback recommendation:
  interval = 70 ms
  horizon = 25
  horizon time = 1.7500000000000002 s
  score = 0.093
  convergence time = 3.1500000000000004 s
  p95 solve = 65.0944126999775 ms
  max solve = 89.88779099991007 ms
  max cart excursion = 0.9447334615846795 m

## Why This Won

- Ranked in `relaxed_max_solve` mode from 6 scored candidates.
- It has the lowest p95 solve time among scored rows while still converging competitively.
- Strict real-time feasibility eliminated all candidates, so ranking fell back to successful in-track rows only.

## Failure / Exclusion Breakdown

- `failed_run`: 90
- `nonfinite_convergence`: 12
- `max_solve_exceeds_interval`: 6
- `track_limit_exceeded`: 42
- `strict_feasible`: 0
- fully relaxed candidates (success + finite convergence): 48

## Top Ranked Alternatives

| Rank | Interval [ms] | Horizon | Score | Mode | Convergence Time [s] | Max |cart pos| [m] | Max Solve [ms] |
| ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: |
| 1 | 70 | 25 | 0.093 | relaxed_max_solve | 3.1500000000000004 | 0.9447334615846795 | 89.88779099991007 |
| 2 | 60 | 30 | 0.362 | relaxed_max_solve | 3.54 | 0.8241323157475069 | 163.14233299999614 |
| 3 | 50 | 35 | 0.409 | relaxed_max_solve | 3.0500000000000003 | 0.6431386542977888 | 137.79512499991142 |
| 4 | 40 | 40 | 0.614 | relaxed_max_solve | 2.92 | 0.6623258984861337 | 217.77420799992342 |
| 5 | 40 | 45 | 1.177 | relaxed_max_solve | 3.36 | 0.8779528167178243 | 358.4672079999791 |

## Best Special Cases

- Best final-angle result: 50 ms, horizon 30 with max wrapped angle 4.097753262201172e-06 rad
- Fastest real-time-safe result: 70 ms, horizon 15 with average solve time 26.313687947368276 ms

## Full Results

| Interval [ms] | Horizon | Horizon Time [s] | Score | Status | Converged | Convergence Time [s] | Strict Feasible | Relaxed Feasible | Exclusion | Ranking Mode | Rank | Max Wrapped Angle [rad] | Max Angular Rate [rad/s] | Max |cart pos| [m] | Avg Solve [ms] | P95 [ms] | Max [ms] | Missed Deadlines | Real-Time Safe | Error |
| ---: | ---: | ---: | ---: | --- | --- | ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.1402708540033037 | 8.713923590855126 | 1.6000002802393998 | 13.884081000000034 | 15.840433649999987 | 22.708207999999175 | 336 | no | - |
| 10 | 10 | 0.1 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.139483522719982 | 17.667455035948098 | 1.6000000470851568 | 26.150351232352993 | 30.687322300001263 | 56.74162499999902 | 340 | no | - |
| 10 | 15 | 0.15 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.136470715567587 | 27.999999723303723 | 1.5999991920698755 | 42.47014494411758 | 56.231981250000565 | 103.44154199999878 | 340 | no | - |
| 10 | 20 | 0.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 25 | 0.25 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 30 | 0.3 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 35 | 0.35000000000000003 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 40 | 0.4 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 45 | 0.45 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 50 | 0.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 55 | 0.55 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 60 | 0.6 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 65 | 0.65 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 70 | 0.7000000000000001 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 75 | 0.75 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 5 | 0.1 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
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
| 30 | 25 | 0.75 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.1414643367244013 | 0.006370760081263386 | 1.502879691463275 | 60.0959751058827 | 80.19795834999854 | 155.5532909999897 | 312 | no | - |
| 30 | 30 | 0.8999999999999999 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.0957754856258854 | 19.910207894767503 | 1.600000019933812 | 90.7546121264703 | 149.4988437500126 | 254.3120409999915 | 340 | no | - |
| 30 | 35 | 1.05 | 1.442 | success | yes | 5.3999999999999995 | no | yes | max_solve_exceeds_interval | relaxed_max_solve | 6 | 0.0005565427575832965 | 0.0008407765699513659 | 0.7533834684313369 | 73.7127934999992 | 129.0526517500112 | 263.9145420000091 | 340 | no | - |
| 30 | 40 | 1.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 45 | 1.3499999999999999 | - | success | yes | 2.85 | no | no | track_limit_exceeded | unranked | - | 6.539377612374347e-06 | 1.1701131851924356e-05 | 1.3818013287473454 | 135.55634177011498 | 228.6785000000009 | 1318.0082079999806 | 261 | no | - |
| 30 | 50 | 1.5 | - | success | yes | 2.9099999999999997 | no | no | track_limit_exceeded | unranked | - | 0.0023653351771255686 | 0.05377290022469727 | 1.06898877297114 | 133.33430844106704 | 182.17943329999568 | 377.9595409999956 | 248 | no | - |
| 30 | 55 | 1.65 | - | success | yes | 3.21 | no | no | track_limit_exceeded | unranked | - | 1.0514472208985053e-05 | 1.4484589437462119e-05 | 1.5996202955746475 | 155.27716832234557 | 216.12881660001904 | 355.11812499998996 | 273 | no | - |
| 30 | 60 | 1.7999999999999998 | - | success | yes | 2.9699999999999998 | no | no | track_limit_exceeded | unranked | - | 2.242183203866791e-05 | 2.5389713539334847e-05 | 1.5999889537519993 | 171.1465490490593 | 237.66078360000614 | 448.5750409999696 | 265 | no | - |
| 30 | 65 | 1.95 | - | success | yes | 2.9699999999999998 | no | no | track_limit_exceeded | unranked | - | 3.104504114088742e-05 | 3.2487182204964796e-05 | 1.5996494115540194 | 195.99849574339373 | 379.04588359998553 | 455.5456669999671 | 265 | no | - |
| 30 | 70 | 2.1 | - | success | yes | 2.94 | no | no | track_limit_exceeded | unranked | - | 4.626358722319295e-05 | 5.163945330637012e-05 | 1.5849172486754886 | 238.94734609090975 | 384.1193598499899 | 843.8263329999245 | 264 | no | - |
| 30 | 75 | 2.25 | - | success | yes | 3.12 | no | no | track_limit_exceeded | unranked | - | 7.870717365308531e-05 | 8.15622483964874e-05 | 1.5999999979771846 | 397.68832871111283 | 692.7777767500231 | 999.1967500000101 | 270 | no | - |
| 40 | 5 | 0.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 10 | 0.4 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 15 | 0.6 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 20 | 0.8 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 25 | 1.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 30 | 1.2 | - | success | yes | 2.7600000000000002 | no | no | track_limit_exceeded | unranked | - | 0.00016410490910148936 | 0.0022835277204655154 | 1.5289885611318994 | 80.94261202072018 | 105.01515799996919 | 233.6293339999429 | 180 | no | - |
| 40 | 35 | 1.4000000000000001 | - | success | yes | 2.88 | no | no | track_limit_exceeded | unranked | - | 6.978359718209083e-06 | 1.209877417800067e-05 | 1.1318556338182584 | 96.41570894388228 | 127.81981225006689 | 154.03070900003968 | 195 | no | - |
| 40 | 40 | 1.6 | 0.614 | success | yes | 2.92 | no | yes | max_solve_exceeds_interval | relaxed_max_solve | 4 | 1.1056538236763182e-05 | 2.393568511605063e-05 | 0.6623258984861337 | 115.9160391421291 | 153.95600859994826 | 217.77420799992342 | 197 | no | - |
| 40 | 45 | 1.8 | 1.177 | success | yes | 3.36 | no | yes | max_solve_exceeds_interval | relaxed_max_solve | 5 | 6.221612761870617e-06 | 3.419951716640015e-05 | 0.8779528167178243 | 130.22399414423091 | 209.86973759996198 | 358.4672079999791 | 208 | no | - |
| 40 | 50 | 2.0 | - | success | yes | 3.84 | no | no | track_limit_exceeded | unranked | - | 2.5146627741651425e-05 | 7.933076456494185e-05 | 1.2757326500485513 | 210.9252820181883 | 393.55716520003625 | 512.8148339999825 | 220 | no | - |
| 40 | 55 | 2.2 | - | success | yes | 3.04 | no | no | track_limit_exceeded | unranked | - | 3.31125548014562e-05 | 0.0003962384348818324 | 1.5999957406670873 | 313.3395270749986 | 494.62759310000575 | 1663.6857500000133 | 200 | no | - |
| 40 | 60 | 2.4 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.141592629574594 | 1.6609160903789032e-06 | 0.3092125968611407 | 199.95124451764826 | 240.8787955000208 | 408.8684999999259 | 340 | no | - |
| 40 | 65 | 2.6 | - | success | yes | 3.88 | no | no | track_limit_exceeded | unranked | - | 7.595407926415549e-05 | 0.00010682790846967634 | 1.5999999525243809 | 423.8631179954757 | 629.7661249999464 | 1605.770833000065 | 221 | no | - |
| 40 | 70 | 2.8000000000000003 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.1373022964373054 | 6.684515730569881 | 1.5999835653325982 | 218.1923447411711 | 262.0161416499968 | 334.2286670001613 | 340 | no | - |
| 40 | 75 | 3.0 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.10093955188455 | 6.928507529057382 | 1.5999981724283643 | 200.32690452940386 | 231.16166845010184 | 463.23466700005156 | 340 | no | - |
| 50 | 5 | 0.25 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 10 | 0.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 15 | 0.75 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 20 | 1.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 25 | 1.25 | - | success | yes | 2.6 | no | no | track_limit_exceeded | unranked | - | 6.519854839096488e-05 | 0.00011734254964025542 | 1.3636099078197594 | 52.714823986761324 | 65.47558299996581 | 112.37195800003974 | 143 | no | - |
| 50 | 30 | 1.5 | - | success | yes | 2.75 | no | no | track_limit_exceeded | unranked | - | 4.097753262201172e-06 | 6.973545191509261e-06 | 1.0164010527936786 | 68.7058338831235 | 124.04734145015937 | 144.304042000158 | 154 | no | - |
| 50 | 35 | 1.75 | 0.409 | success | yes | 3.0500000000000003 | no | yes | max_solve_exceeds_interval | relaxed_max_solve | 3 | 1.1433395856535137e-05 | 3.9953925176428884e-05 | 0.6431386542977888 | 72.9595301749967 | 116.74088334999612 | 137.79512499991142 | 160 | no | - |
| 50 | 40 | 2.0 | - | success | yes | 3.3000000000000003 | no | no | track_limit_exceeded | unranked | - | 0.00015079429416778453 | 0.00238061001234043 | 1.599999958784593 | 119.50228365456525 | 224.39974999992955 | 271.39791699983107 | 165 | no | - |
| 50 | 45 | 2.25 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.141532095043726 | 0.16298241080750858 | 0.8870635135152279 | 101.88494583235564 | 102.38403689995721 | 107.5273339999967 | 340 | no | - |
| 50 | 50 | 2.5 | - | success | yes | 3.6 | no | no | track_limit_exceeded | unranked | - | 7.56955614879087e-05 | 0.00011643854600342566 | 1.5999979322109614 | 191.7681734912229 | 273.91791699994883 | 275.99766599996656 | 171 | no | - |
| 50 | 55 | 2.75 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.1328154183461607 | 5.9662912432373565 | 1.5999998650171456 | 123.71552787058536 | 131.03680450003594 | 153.09129199999916 | 340 | no | - |
| 50 | 60 | 3.0 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.0740866325087044 | 6.975283662175913 | 1.5999999611774598 | 135.34583442352977 | 143.1328794999672 | 170.6928749999861 | 340 | no | - |
| 50 | 65 | 3.25 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 70 | 3.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 75 | 3.75 | - | success | yes | 6.1000000000000005 | no | no | track_limit_exceeded | unranked | - | 8.183129088755925e-05 | 0.00011820935979836027 | 1.5999999997139533 | 279.1967395837118 | 421.14645800006656 | 570.9702500000731 | 221 | no | - |
| 60 | 5 | 0.3 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 10 | 0.6 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 15 | 0.8999999999999999 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 20 | 1.2 | - | success | yes | 5.04 | no | no | track_limit_exceeded | unranked | - | 0.0005125591636787418 | 0.0006538383182854929 | 1.4347343781802662 | 39.68856071084526 | 70.89916674999586 | 87.56616699997721 | 13 | no | - |
| 60 | 25 | 1.5 | - | success | yes | 2.82 | no | no | track_limit_exceeded | unranked | - | 5.401555773000056e-06 | 9.228403271940933e-06 | 1.1802510109165254 | 49.42397351161768 | 70.60226679996047 | 120.33474999998361 | 12 | no | - |
| 60 | 30 | 1.7999999999999998 | 0.362 | success | yes | 3.54 | no | yes | max_solve_exceeds_interval | relaxed_max_solve | 2 | 1.8669486441683534e-05 | 5.5128606811280326e-05 | 0.8241323157475069 | 60.0926528226932 | 81.29954099990755 | 163.14233299999614 | 23 | no | - |
| 60 | 35 | 2.1 | - | success | yes | 3.3 | no | no | track_limit_exceeded | unranked | - | 9.838416486530283e-05 | 0.0009061880556866526 | 1.553231472138007 | 113.91879077372535 | 190.28659180012255 | 190.49795799992353 | 137 | no | - |
| 60 | 40 | 2.4 | - | success | yes | 3.96 | no | no | track_limit_exceeded | unranked | - | 7.265394256900884e-05 | 0.0005387766860143225 | 1.5999999601245969 | 151.51342289188682 | 220.09658135010568 | 247.90491700014172 | 148 | no | - |
| 60 | 45 | 2.6999999999999997 | - | success | yes | 4.8 | no | no | track_limit_exceeded | unranked | - | 0.0001322687533518559 | 0.00044848292739717467 | 1.4968478938238026 | 165.66383153086142 | 245.05823510007758 | 249.01524999995672 | 162 | no | - |
| 60 | 50 | 3.0 | - | success | yes | 5.52 | no | no | track_limit_exceeded | unranked | - | 7.188308427397688e-05 | 5.5562445475801505e-05 | 1.4130836158040154 | 184.62272367242286 | 274.6271171000217 | 282.201915999849 | 174 | no | - |
| 60 | 55 | 3.3 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 60 | 3.5999999999999996 | - | success | yes | 5.88 | no | no | track_limit_exceeded | unranked | - | 8.448133950357074e-05 | 5.703325805662051e-05 | 1.5999999535420948 | 200.96434816109775 | 332.1114228999022 | 338.80324999995537 | 180 | no | - |
| 60 | 65 | 3.9 | - | success | yes | 6.3 | no | no | track_limit_exceeded | unranked | - | 8.161830022244435e-05 | 5.850270394034698e-05 | 1.5999961938860339 | 242.0463025828869 | 388.133566700162 | 511.67870900007983 | 187 | no | - |
| 60 | 70 | 4.2 | - | success | yes | 7.319999999999999 | no | no | track_limit_exceeded | unranked | - | 7.215041682432136e-05 | 0.0002878273773715136 | 1.5999999997361944 | 368.235852343135 | 612.9870044499398 | 640.6990829998449 | 204 | no | - |
| 60 | 75 | 4.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 5 | 0.35000000000000003 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 10 | 0.7000000000000001 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 15 | 1.05 | - | success | yes | 12.39 | no | no | track_limit_exceeded | unranked | - | 0.0003831123950309206 | 0.00014352788838218765 | 1.3316212337171238 | 26.313687947368276 | 28.89376239991179 | 45.029915999975856 | 0 | yes | - |
| 70 | 20 | 1.4000000000000001 | - | success | yes | 3.6400000000000006 | no | no | track_limit_exceeded | unranked | - | 4.894382801534979e-06 | 9.281792348225793e-06 | 1.2141918349898169 | 39.85391253278797 | 56.700320800018744 | 67.12716699985322 | 0 | yes | - |
| 70 | 25 | 1.7500000000000002 | 0.093 | success | yes | 3.1500000000000004 | no | yes | max_solve_exceeds_interval | relaxed_max_solve | 1 | 8.329299552781845e-06 | 2.9342037431961435e-05 | 0.9447334615846795 | 48.56421519129783 | 65.0944126999775 | 89.88779099991007 | 4 | no | - |
| 70 | 30 | 2.1 | - | success | yes | 4.0600000000000005 | no | no | track_limit_exceeded | unranked | - | 4.743382364128702e-05 | 0.00040398480245665866 | 1.5616467596528294 | 102.5591721875081 | 165.54564549991255 | 165.80058399995323 | 77 | no | - |
| 70 | 35 | 2.45 | - | success | yes | 3.9200000000000004 | no | no | track_limit_exceeded | unranked | - | 8.094492327223766e-05 | 0.00021308922813091422 | 1.599999999582713 | 131.7404724920636 | 194.2277190000823 | 211.5068330001577 | 107 | no | - |
| 70 | 40 | 2.8000000000000003 | - | success | yes | 5.040000000000001 | no | no | track_limit_exceeded | unranked | - | 6.876356427805705e-05 | 0.00019154932381464448 | 1.5999989635574396 | 153.1852936619851 | 224.6437181499232 | 260.9213749999526 | 142 | no | - |
| 70 | 45 | 3.1500000000000004 | - | success | yes | 5.53 | no | no | track_limit_exceeded | unranked | - | 7.474304327191426e-05 | 5.495441210594524e-05 | 1.5445932249073597 | 170.7701401342321 | 257.08400820008137 | 257.95895800001745 | 149 | no | - |
| 70 | 50 | 3.5000000000000004 | - | success | yes | 6.370000000000001 | no | no | track_limit_exceeded | unranked | - | 0.00016208205261804856 | 0.00016140990248376185 | 1.5999999995631367 | 193.52583093789954 | 295.81145900010597 | 573.3877080001548 | 161 | no | - |
| 70 | 55 | 3.8500000000000005 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 60 | 4.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 65 | 4.550000000000001 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 70 | 4.9 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.1270537143749206 | 9.96844654563577 | 1.5999999997736496 | 360.0520405411958 | 707.5669017499422 | 799.6182500000941 | 340 | no | - |
| 70 | 75 | 5.250000000000001 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 5 | 0.4 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 10 | 0.8 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 15 | 1.2 | - | success | yes | 4.0 | no | no | track_limit_exceeded | unranked | - | 0.0003871659312232945 | 0.00021513538450436293 | 1.3335670144179719 | 40.161876153126435 | 54.454395499988095 | 77.37308299965662 | 0 | yes | - |
| 80 | 20 | 1.6 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 25 | 2.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 30 | 2.4 | - | success | yes | 4.16 | no | no | track_limit_exceeded | unranked | - | 6.383484899528624e-05 | 0.000269825268734345 | 1.5203140174217755 | 140.31485620354331 | 222.06672520005668 | 235.24795799994536 | 90 | no | - |
| 80 | 35 | 2.8000000000000003 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 40 | 3.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 45 | 3.6 | - | success | yes | 5.92 | no | no | track_limit_exceeded | unranked | - | 8.287050185113671e-05 | 6.225576382881887e-05 | 1.5999999983228321 | 198.41308980740334 | 321.62477049978406 | 378.81483299997853 | 135 | no | - |
| 80 | 50 | 4.0 | - | success | yes | 9.92 | no | no | track_limit_exceeded | unranked | - | 8.291634536459135e-05 | 0.00017397303835410617 | 1.5999999996419039 | 299.2976273135158 | 542.7695671997753 | 607.4754999999641 | 185 | no | - |
| 80 | 55 | 4.4 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 60 | 4.8 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 65 | 5.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 70 | 5.6000000000000005 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 75 | 6.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 5 | 0.44999999999999996 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 10 | 0.8999999999999999 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 15 | 1.3499999999999999 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 20 | 1.7999999999999998 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 25 | 2.25 | - | success | yes | 3.69 | no | no | track_limit_exceeded | unranked | - | 4.662802006958389e-05 | 0.00013866991841804402 | 1.5027743162036595 | 108.22464494794322 | 192.2204685001816 | 200.05412499995145 | 50 | no | - |
| 90 | 30 | 2.6999999999999997 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 35 | 3.15 | - | success | yes | 5.31 | no | no | track_limit_exceeded | unranked | - | 5.62800168762139e-05 | 4.641137818931686e-05 | 1.5948342123606527 | 135.06216304385657 | 217.3253164500693 | 234.52558300004966 | 90 | no | - |
| 90 | 40 | 3.5999999999999996 | - | success | yes | 5.85 | no | no | track_limit_exceeded | unranked | - | 6.917447761367184e-05 | 6.108110344414113e-05 | 1.5999999618121852 | 165.48166634169093 | 360.30965799986916 | 420.85050000014235 | 109 | no | - |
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
| 100 | 20 | 2.0 | - | success | yes | 3.7 | no | no | track_limit_exceeded | unranked | - | 2.1510401599171275e-05 | 4.2817675641476875e-05 | 1.4794157011606222 | 55.05755280231359 | 90.15885425026227 | 130.73620899967864 | 4 | no | - |
| 100 | 25 | 2.5 | - | success | yes | 4.3 | no | no | track_limit_exceeded | unranked | - | 4.198343313177028e-05 | 0.00017817314371207916 | 1.5998660460572813 | 112.4213464347972 | 225.60519755008957 | 246.60708300007173 | 45 | no | - |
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
