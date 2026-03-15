# Control-Interval Sweep Summary for 3 Pendulums

## Overview

- Control intervals tested [ms]: 10, 20, 30, 40, 50, 60, 70, 80, 90, 100
- Horizons tested: 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75
- Total combinations: 150
- Successful runs: 29 / 150
- Real-time-safe runs: 28 / 150
- Converged runs: 24 / 150
- Converged and real-time-safe runs: 23 / 150
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart pos| <= 0.100 m
- Recommended: 50 ms, horizon 30 (score 0, converges in 2.35 s, p95 solve 2.3991459999983533 ms)
- Best final-angle result: 60 ms, horizon 20 with max wrapped angle 2.973978173227819e-11 rad
- Fastest real-time-safe result: 10 ms, horizon 15 with average solve time 1.245346383333335 ms

## Top 10 Lowest-Score Combinations

| Rank | Interval [ms] | Horizon | Score | Convergence Time [s] | Max |cart pos| over run [m] | Max Solve [ms] |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 50 | 30 | 0 | 2.35 | 0.6395312184757722 | 3.049875000002089 |
| 2 | 50 | 35 | 0.222 | 2.45 | 0.926410859770943 | 3.0515420000014615 |
| 3 | 40 | 35 | 0.505 | 2.68 | 0.6185579603394075 | 4.544332999998346 |
| 4 | 20 | 65 | 1.044 | 2.54 | 0.5423925148591692 | 5.732125000001531 |
| 5 | 20 | 40 | 1.089 | 3.04 | 0.8937901179748694 | 3.761541000001145 |
| 6 | 20 | 60 | 1.152 | 2.74 | 0.9690411055571094 | 5.450291000002494 |
| 7 | 20 | 75 | 1.303 | 2.62 | 0.7459843574076669 | 6.796416000000249 |
| 8 | 40 | 65 | 1.799 | 3.24 | 0.754709701270492 | 5.5948340000000485 |

## Results

| Interval [ms] | Horizon | Horizon Time [s] | Score | Status | Converged | Convergence Time [s] | Max Wrapped Angle [rad] | Max Angular Rate [rad/s] | Max |cart pos| over run [m] | Avg Solve [ms] | P95 [ms] | Max [ms] | Missed Deadlines | Real-Time Safe | Error |
| ---: | ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 10 | 0.1 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 15 | 0.15 | - | success | no | nan | 3.1300255939669706 | 19.313853869048977 | 1.1395392938795048 | 1.245346383333335 | 1.3778517500000476 | 1.4560409999999635 | 0 | yes | - |
| 10 | 20 | 0.2 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 25 | 0.25 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 30 | 0.3 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 35 | 0.35000000000000003 | - | success | no | nan | 3.1349767312452923 | 19.997247451481517 | 1.2000000000387672 | 2.8460027766666642 | 3.1728535499997657 | 3.691333000000352 | 0 | yes | - |
| 10 | 40 | 0.4 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 45 | 0.45 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 50 | 0.5 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 55 | 0.55 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 60 | 0.6 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 65 | 0.65 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 70 | 0.7000000000000001 | - | success | no | nan | 0.038824370196612196 | 0.06187635011487796 | 0.5019123386098533 | 5.178882933333312 | 5.616447600000152 | 5.987082999999949 | 0 | yes | - |
| 10 | 75 | 0.75 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 5 | 0.1 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 10 | 0.2 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 15 | 0.3 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 20 | 0.4 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 25 | 0.5 | - | success | no | nan | 3.125111236868784 | 3.072856877762281 | 0.9418683560862976 | 1.9294576133332642 | 2.0738520500001023 | 2.2593330000013623 | 0 | yes | - |
| 20 | 30 | 0.6 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 35 | 0.7000000000000001 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 40 | 0.8 | 1.089 | success | yes | 3.04 | 0.0010460940905015895 | 0.0020125890142249263 | 0.8937901179748694 | 2.974498309999909 | 3.451979449999598 | 3.761541000001145 | 0 | yes | - |
| 20 | 45 | 0.9 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 50 | 1.0 | - | success | yes | 2.46 | 0.0001714179896378249 | 0.00036373489648567275 | 1.1712639676515642 | 3.6993153866666444 | 3.9561916500004735 | 4.44966699999938 | 0 | yes | - |
| 20 | 55 | 1.1 | - | success | yes | 2.44 | 2.6252937156931575e-05 | 6.757769337453279e-05 | 1.133380361801945 | 4.066093193333249 | 4.359935399999326 | 4.883292000000594 | 0 | yes | - |
| 20 | 60 | 1.2 | 1.152 | success | yes | 2.74 | 0.00017297818179589635 | 0.00026505621704248067 | 0.9690411055571094 | 4.425824740000065 | 4.795791999999466 | 5.450291000002494 | 0 | yes | - |
| 20 | 65 | 1.3 | 1.044 | success | yes | 2.54 | 0.00020665900280952194 | 0.00027879054196212476 | 0.5423925148591692 | 4.788477919999939 | 5.187318749999115 | 5.732125000001531 | 0 | yes | - |
| 20 | 70 | 1.4000000000000001 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 75 | 1.5 | 1.303 | success | yes | 2.62 | 0.0004283769521407168 | 0.0006060447092610142 | 0.7459843574076669 | 5.498038479999998 | 5.755858299997207 | 6.796416000000249 | 0 | yes | - |
| 30 | 5 | 0.15 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 10 | 0.3 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 15 | 0.44999999999999996 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 20 | 0.6 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 25 | 0.75 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 30 | 0.8999999999999999 | - | success | yes | 3.15 | 2.002241905227947e-05 | 3.72365663920227e-05 | 1.1999999998156814 | 2.2182409520295603 | 2.4141454999995204 | 2.939708999999624 | 0 | yes | - |
| 30 | 35 | 1.05 | - | success | yes | 2.52 | 3.603105002760274e-06 | 8.844407746954233e-06 | 1.1972887915213946 | 2.6003809999999983 | 2.820710050000485 | 2.982791999997403 | 0 | yes | - |
| 30 | 40 | 1.2 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 45 | 1.3499999999999999 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 50 | 1.5 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 55 | 1.65 | - | success | yes | 2.9099999999999997 | 3.349959980694276e-05 | 4.46908678474205e-05 | 1.1864725283823658 | 4.064382281368749 | 4.420379099997973 | 5.205415999999019 | 0 | yes | - |
| 30 | 60 | 1.7999999999999998 | - | success | yes | 3.0 | 4.039066311833344e-05 | 6.533110543262124e-05 | 1.0743742371636562 | 4.397154439849652 | 4.766135749999734 | 5.128582999997633 | 0 | yes | - |
| 30 | 65 | 1.95 | - | success | yes | 2.9699999999999998 | 4.302376755388577e-05 | 4.304068182850194e-05 | 1.0584136816982364 | 4.800253762264174 | 5.203942199997869 | 5.999582999997699 | 0 | yes | - |
| 30 | 70 | 2.1 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 75 | 2.25 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 5 | 0.2 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 10 | 0.4 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 15 | 0.6 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 20 | 0.8 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 25 | 1.0 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 30 | 1.2 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 35 | 1.4000000000000001 | 0.505 | success | yes | 2.68 | 8.547092129848272e-06 | 1.1135399633322351e-05 | 0.6185579603394075 | 2.594848162303823 | 2.849458499998292 | 4.544332999998346 | 0 | yes | - |
| 40 | 40 | 1.6 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 45 | 1.8 | - | success | yes | 3.08 | 2.4564831923702372e-05 | 2.5785919322502606e-05 | 1.1726907566511293 | 3.3415470796021904 | 3.6728749999994648 | 3.947790999994538 | 0 | yes | - |
| 40 | 50 | 2.0 | - | success | yes | 3.08 | 1.7614965881434697e-05 | 9.23091954343466e-05 | 1.143970066282687 | 4.119212716417948 | 4.818790999998157 | 40.98695899999427 | 1 | no | - |
| 40 | 55 | 2.2 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 60 | 2.4 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 65 | 2.6 | 1.799 | success | yes | 3.24 | 0.00011971417637454135 | 0.0004956577716122175 | 0.754709701270492 | 4.777217863414104 | 5.082141399995521 | 5.5948340000000485 | 0 | yes | - |
| 40 | 70 | 2.8000000000000003 | - | success | yes | 4.92 | 5.5219024392587635e-05 | 4.074698082262605e-05 | 1.1999999997622355 | 5.167410279352531 | 5.653224999996809 | 6.253291000000161 | 0 | yes | - |
| 40 | 75 | 3.0 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 5 | 0.25 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 10 | 0.5 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 15 | 0.75 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 20 | 1.0 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 25 | 1.25 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 30 | 1.5 | 0 | success | yes | 2.35 | 2.27913483070186e-05 | 9.648743370136256e-05 | 0.6395312184757722 | 2.23021515753413 | 2.3991459999983533 | 3.049875000002089 | 0 | yes | - |
| 50 | 35 | 1.75 | 0.222 | success | yes | 2.45 | 5.44673360843135e-05 | 7.661456871871083e-05 | 0.926410859770943 | 2.5872387364864085 | 2.7655250000044873 | 3.0515420000014615 | 0 | yes | - |
| 50 | 40 | 2.0 | - | success | yes | 2.85 | 1.6996275041729702e-05 | 7.751821181737192e-05 | 1.2000000001067463 | 2.9592099294871352 | 3.158979500000214 | 3.641541999996889 | 0 | yes | - |
| 50 | 45 | 2.25 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 50 | 2.5 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 55 | 2.75 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 60 | 3.0 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 65 | 3.25 | - | success | yes | 4.4 | 0.0002728905237996398 | 0.0005763474047505264 | 1.2000000002345315 | 4.984120374331497 | 5.408879199998751 | 32.38520899999742 | 0 | yes | - |
| 50 | 70 | 3.5 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 75 | 3.75 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 5 | 0.3 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 10 | 0.6 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 15 | 0.8999999999999999 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 20 | 1.2 | - | success | no | nan | 2.973978173227819e-11 | 3.145764532125055e-09 | 1.1355760068904357 | 1.6117796033337346 | 1.6922333499980624 | 1.8855829999964158 | 0 | yes | - |
| 60 | 25 | 1.5 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 30 | 1.7999999999999998 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 35 | 2.1 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 40 | 2.4 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 45 | 2.6999999999999997 | - | success | yes | 3.6599999999999997 | 0.00019910523702134118 | 0.00047670237821311904 | 1.1490880531755308 | 3.3381448181819433 | 3.6366877999988394 | 3.957666999994558 | 0 | yes | - |
| 60 | 50 | 3.0 | - | success | yes | 4.9799999999999995 | 8.348463874259585e-05 | 6.750999600632324e-05 | 1.1999999996783743 | 3.689359157576005 | 4.030699400001936 | 4.573082999996814 | 0 | yes | - |
| 60 | 55 | 3.3 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 60 | 3.5999999999999996 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 65 | 3.9 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 70 | 4.2 | - | success | yes | 7.199999999999999 | 0.00012067350708704179 | 0.00012932342445232215 | 1.1999999987078003 | 5.198490935643399 | 5.7170565499998105 | 6.032124999997279 | 0 | yes | - |
| 60 | 75 | 4.5 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 5 | 0.35000000000000003 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 10 | 0.7000000000000001 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 15 | 1.05 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 20 | 1.4000000000000001 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 25 | 1.7500000000000002 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 30 | 2.1 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 35 | 2.45 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 40 | 2.8000000000000003 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 45 | 3.1500000000000004 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 50 | 3.5000000000000004 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 55 | 3.8500000000000005 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 60 | 4.2 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 65 | 4.550000000000001 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 70 | 4.9 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 75 | 5.250000000000001 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 5 | 0.4 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 10 | 0.8 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 15 | 1.2 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 20 | 1.6 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 25 | 2.0 | - | success | yes | 2.88 | 1.3360129625142677e-05 | 2.6080013436105345e-05 | 1.1999998561753322 | 1.8793565670103904 | 2.0331083999963084 | 2.140750000002356 | 0 | yes | - |
| 80 | 30 | 2.4 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 35 | 2.8000000000000003 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 40 | 3.2 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 45 | 3.6 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 50 | 4.0 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 55 | 4.4 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 60 | 4.8 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 65 | 5.2 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 70 | 5.6000000000000005 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 75 | 6.0 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 5 | 0.44999999999999996 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 10 | 0.8999999999999999 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 15 | 1.3499999999999999 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 20 | 1.7999999999999998 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 25 | 2.25 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 30 | 2.6999999999999997 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 35 | 3.15 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 40 | 3.5999999999999996 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 45 | 4.05 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 50 | 4.5 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 55 | 4.95 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 60 | 5.3999999999999995 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 65 | 5.85 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 70 | 6.3 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 75 | 6.75 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 5 | 0.5 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 10 | 1.0 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 15 | 1.5 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 20 | 2.0 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 25 | 2.5 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 30 | 3.0 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 35 | 3.5 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 40 | 4.0 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 45 | 4.5 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 50 | 5.0 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 55 | 5.5 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 60 | 6.0 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 65 | 6.5 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 70 | 7.0 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 75 | 7.5 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
