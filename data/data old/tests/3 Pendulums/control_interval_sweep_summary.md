# Control-Interval Sweep Summary for 3 Pendulums

## Overview

- Control intervals tested [ms]: 10, 20, 30, 40, 50, 60, 70, 80, 90, 100
- Horizons tested: 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75
- Total combinations: 150
- Successful runs: 29 / 150
- Real-time-safe runs: 28 / 150
- Converged runs: 24 / 150
- Strict-feasible runs: 7 / 150
- Relaxed-feasible runs: 8 / 150
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart pos| <= 0.100 m

## Recommendation

- Recommended:
  interval = 50 ms
  horizon = 30
  horizon time = 1.5 s
  score = 0
  convergence time = 2.35 s
  p95 solve = 2.6722502500007295 ms
  max solve = 3.1381249999995475 ms
  max cart excursion = 0.6395312184757722 m

## Why This Won

- Ranked in `strict` mode from 7 scored candidates.
- It is simultaneously the best row on convergence time and p95 solve time within the scored set.

## Failure / Exclusion Breakdown

- `failed_run`: 121
- `nonfinite_convergence`: 5
- `max_solve_exceeds_interval`: 1
- `track_limit_exceeded`: 16
- `strict_feasible`: 7
- fully relaxed candidates (success + finite convergence): 24

## Top Ranked Alternatives

| Rank | Interval [ms] | Horizon | Score | Mode | Convergence Time [s] | Max |cart pos| [m] | Max Solve [ms] |
| ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: |
| 1 | 50 | 30 | 0 | strict | 2.35 | 0.6395312184757722 | 3.1381249999995475 |
| 2 | 50 | 35 | 0.248 | strict | 2.45 | 0.926410859770943 | 3.5682079999972416 |
| 3 | 40 | 35 | 0.488 | strict | 2.68 | 0.6185579603394075 | 3.475041999998041 |
| 4 | 20 | 65 | 1.040 | strict | 2.54 | 0.5423925148591692 | 8.215499999998599 |
| 5 | 20 | 60 | 1.133 | strict | 2.74 | 0.9690411055571094 | 6.731459000000939 |

## Best Special Cases

- Best final-angle result: 60 ms, horizon 20 with max wrapped angle 2.973978173227819e-11 rad
- Fastest real-time-safe result: 10 ms, horizon 15 with average solve time 1.380597310000007 ms

## Full Results

| Interval [ms] | Horizon | Horizon Time [s] | Score | Status | Converged | Convergence Time [s] | Strict Feasible | Relaxed Feasible | Exclusion | Ranking Mode | Rank | Max Wrapped Angle [rad] | Max Angular Rate [rad/s] | Max |cart pos| [m] | Avg Solve [ms] | P95 [ms] | Max [ms] | Missed Deadlines | Real-Time Safe | Error |
| ---: | ---: | ---: | ---: | --- | --- | ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 10 | 0.1 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 15 | 0.15 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.1300255939669706 | 19.313853869048977 | 1.1395392938795048 | 1.380597310000007 | 1.5609604000000221 | 1.6627080000000127 | 0 | yes | - |
| 10 | 20 | 0.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 25 | 0.25 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 30 | 0.3 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 35 | 0.35000000000000003 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.1349767312452923 | 19.997247451481517 | 1.2000000000387672 | 3.2126494500000025 | 3.632608949999794 | 6.454708000000586 | 0 | yes | - |
| 10 | 40 | 0.4 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 45 | 0.45 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 50 | 0.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 55 | 0.55 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 60 | 0.6 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 65 | 0.65 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 70 | 0.7000000000000001 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 0.038824370196612196 | 0.06187635011487796 | 0.5019123386098533 | 5.94873279333331 | 6.698537800000315 | 7.032042000000516 | 0 | yes | - |
| 10 | 75 | 0.75 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 5 | 0.1 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 10 | 0.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 15 | 0.3 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 20 | 0.4 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 25 | 0.5 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.125111236868784 | 3.072856877762281 | 0.9418683560862976 | 2.1483327900000524 | 2.3291610499994952 | 2.577290999999704 | 0 | yes | - |
| 20 | 30 | 0.6 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 35 | 0.7000000000000001 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 40 | 0.8 | - | success | yes | 3.04 | no | yes | max_solve_exceeds_interval | unranked | - | 0.0010460940905015895 | 0.0020125890142249263 | 0.8937901179748694 | 3.836933896666697 | 4.546401799999701 | 47.885541999999504 | 1 | no | - |
| 20 | 45 | 0.9 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 50 | 1.0 | - | success | yes | 2.46 | no | no | track_limit_exceeded | unranked | - | 0.0001714179896378249 | 0.00036373489648567275 | 1.1712639676515642 | 4.304581386666584 | 4.735663949999936 | 5.707333000000148 | 0 | yes | - |
| 20 | 55 | 1.1 | - | success | yes | 2.44 | no | no | track_limit_exceeded | unranked | - | 2.6252937156931575e-05 | 6.757769337453279e-05 | 1.133380361801945 | 4.619704003333425 | 4.980850349998178 | 6.389041999998568 | 0 | yes | - |
| 20 | 60 | 1.2 | 1.133 | success | yes | 2.74 | yes | yes | strict_feasible | strict | 5 | 0.00017297818179589635 | 0.00026505621704248067 | 0.9690411055571094 | 5.068207219999709 | 5.604235100001098 | 6.731459000000939 | 0 | yes | - |
| 20 | 65 | 1.3 | 1.040 | success | yes | 2.54 | yes | yes | strict_feasible | strict | 4 | 0.00020665900280952194 | 0.00027879054196212476 | 0.5423925148591692 | 5.533070140000097 | 6.16217229999787 | 8.215499999998599 | 0 | yes | - |
| 20 | 70 | 1.4000000000000001 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 75 | 1.5 | 1.303 | success | yes | 2.62 | yes | yes | strict_feasible | strict | 6 | 0.0004283769521407168 | 0.0006060447092610142 | 0.7459843574076669 | 6.332889729999991 | 6.894699700001361 | 7.3928329999972675 | 0 | yes | - |
| 30 | 5 | 0.15 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 10 | 0.3 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 15 | 0.44999999999999996 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 20 | 0.6 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 25 | 0.75 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 30 | 0.8999999999999999 | - | success | yes | 3.15 | no | no | track_limit_exceeded | unranked | - | 2.002241905227947e-05 | 3.72365663920227e-05 | 1.1999999998156814 | 2.5745113911438806 | 2.7772500000011746 | 3.5287079999974935 | 0 | yes | - |
| 30 | 35 | 1.05 | - | success | yes | 2.52 | no | no | track_limit_exceeded | unranked | - | 3.603105002760274e-06 | 8.844407746954233e-06 | 1.1972887915213946 | 2.931838999999812 | 3.3493436000005863 | 3.831542000000354 | 0 | yes | - |
| 30 | 40 | 1.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 45 | 1.3499999999999999 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 50 | 1.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 55 | 1.65 | - | success | yes | 2.9099999999999997 | no | no | track_limit_exceeded | unranked | - | 3.349959980694276e-05 | 4.46908678474205e-05 | 1.1864725283823658 | 4.722543467680528 | 5.154858399998474 | 6.484582999998878 | 0 | yes | - |
| 30 | 60 | 1.7999999999999998 | - | success | yes | 3.0 | no | no | track_limit_exceeded | unranked | - | 4.039066311833344e-05 | 6.533110543262124e-05 | 1.0743742371636562 | 5.084645345864614 | 5.525947999998948 | 5.910917000001348 | 0 | yes | - |
| 30 | 65 | 1.95 | - | success | yes | 2.9699999999999998 | no | no | track_limit_exceeded | unranked | - | 4.302376755388577e-05 | 4.304068182850194e-05 | 1.0584136816982364 | 5.439799845283207 | 5.796292200001574 | 6.53258400000567 | 0 | yes | - |
| 30 | 70 | 2.1 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 75 | 2.25 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 5 | 0.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 10 | 0.4 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 15 | 0.6 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 20 | 0.8 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 25 | 1.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 30 | 1.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 35 | 1.4000000000000001 | 0.488 | success | yes | 2.68 | yes | yes | strict_feasible | strict | 3 | 8.547092129848272e-06 | 1.1135399633322351e-05 | 0.6185579603394075 | 2.950070853403049 | 3.166082999999986 | 3.475041999998041 | 0 | yes | - |
| 40 | 40 | 1.6 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 45 | 1.8 | - | success | yes | 3.08 | no | no | track_limit_exceeded | unranked | - | 2.4564831923702372e-05 | 2.5785919322502606e-05 | 1.1726907566511293 | 3.9015292288555155 | 4.346542000000397 | 4.702791999996236 | 0 | yes | - |
| 40 | 50 | 2.0 | - | success | yes | 3.08 | no | no | track_limit_exceeded | unranked | - | 1.7614965881434697e-05 | 9.23091954343466e-05 | 1.143970066282687 | 4.207146781094605 | 4.605125000004762 | 4.907707999997513 | 0 | yes | - |
| 40 | 55 | 2.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 60 | 2.4 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 65 | 2.6 | 1.804 | success | yes | 3.24 | yes | yes | strict_feasible | strict | 7 | 0.00011971417637454135 | 0.0004956577716122175 | 0.754709701270492 | 5.5300427365856075 | 6.069099400004063 | 6.839124999999058 | 0 | yes | - |
| 40 | 70 | 2.8000000000000003 | - | success | yes | 4.92 | no | no | track_limit_exceeded | unranked | - | 5.5219024392587635e-05 | 4.074698082262605e-05 | 1.1999999997622355 | 6.220698878542712 | 6.9543168000024025 | 8.432832999993423 | 0 | yes | - |
| 40 | 75 | 3.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 5 | 0.25 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 10 | 0.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 15 | 0.75 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 20 | 1.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 25 | 1.25 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 30 | 1.5 | 0 | success | yes | 2.35 | yes | yes | strict_feasible | strict | 1 | 2.27913483070186e-05 | 9.648743370136256e-05 | 0.6395312184757722 | 2.5336489931506936 | 2.6722502500007295 | 3.1381249999995475 | 0 | yes | - |
| 50 | 35 | 1.75 | 0.248 | success | yes | 2.45 | yes | yes | strict_feasible | strict | 2 | 5.44673360843135e-05 | 7.661456871871083e-05 | 0.926410859770943 | 3.0627198310807904 | 3.245249999999089 | 3.5682079999972416 | 0 | yes | - |
| 50 | 40 | 2.0 | - | success | yes | 2.85 | no | no | track_limit_exceeded | unranked | - | 1.6996275041729702e-05 | 7.751821181737192e-05 | 1.2000000001067463 | 3.345867198717793 | 3.6039789999957605 | 3.847292000003222 | 0 | yes | - |
| 50 | 45 | 2.25 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 50 | 2.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 55 | 2.75 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 60 | 3.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 65 | 3.25 | - | success | yes | 4.4 | no | no | track_limit_exceeded | unranked | - | 0.0002728905237996398 | 0.0005763474047505264 | 1.2000000002345315 | 6.192355839572237 | 6.835370699999288 | 7.738124999995932 | 0 | yes | - |
| 50 | 70 | 3.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 75 | 3.75 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 5 | 0.3 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 10 | 0.6 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 15 | 0.8999999999999999 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 20 | 1.2 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 2.973978173227819e-11 | 3.145764532125055e-09 | 1.1355760068904357 | 1.9443430633330885 | 2.0313731999983986 | 2.499458000002619 | 0 | yes | - |
| 60 | 25 | 1.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 30 | 1.7999999999999998 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 35 | 2.1 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 40 | 2.4 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 45 | 2.6999999999999997 | - | success | yes | 3.6599999999999997 | no | no | track_limit_exceeded | unranked | - | 0.00019910523702134118 | 0.00047670237821311904 | 1.1490880531755308 | 3.963762517482377 | 4.507383599999315 | 5.935541999996019 | 0 | yes | - |
| 60 | 50 | 3.0 | - | success | yes | 4.9799999999999995 | no | no | track_limit_exceeded | unranked | - | 8.348463874259585e-05 | 6.750999600632324e-05 | 1.1999999996783743 | 4.312766939393953 | 4.613824999998428 | 5.002125000004298 | 0 | yes | - |
| 60 | 55 | 3.3 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 60 | 3.5999999999999996 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 65 | 3.9 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 70 | 4.2 | - | success | yes | 7.199999999999999 | no | no | track_limit_exceeded | unranked | - | 0.00012067350708704179 | 0.00012932342445232215 | 1.1999999987078003 | 6.456404331683066 | 7.986166700004198 | 12.484667000002503 | 0 | yes | - |
| 60 | 75 | 4.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 5 | 0.35000000000000003 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 10 | 0.7000000000000001 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 15 | 1.05 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 20 | 1.4000000000000001 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 25 | 1.7500000000000002 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 30 | 2.1 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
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
| 80 | 25 | 2.0 | - | success | yes | 2.88 | no | no | track_limit_exceeded | unranked | - | 1.3360129625142677e-05 | 2.6080013436105345e-05 | 1.1999998561753322 | 2.1371717835052975 | 2.316358199996671 | 2.4557500000028654 | 0 | yes | - |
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
