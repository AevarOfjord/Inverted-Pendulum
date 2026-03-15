# Control-Interval Sweep Summary for 4 Pendulums

## Overview

- Control intervals tested [ms]: 10, 20, 30, 40, 50, 60, 70, 80, 90, 100
- Horizons tested: 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75
- Total combinations: 150
- Successful runs: 116 / 150
- Real-time-safe runs: 16 / 150
- Converged runs: 95 / 150
- Strict-feasible runs: 4 / 150
- Relaxed-feasible runs: 10 / 150
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart pos| <= 0.100 m

## Recommendation

- Recommended:
  interval = 80 ms
  horizon = 20
  horizon time = 1.6 s
  score = 0.554
  convergence time = 2.88 s
  p95 solve = 29.945866399975767 ms
  max solve = 55.87595900010456 ms
  max cart excursion = 0.7803100630179162 m

## Why This Won

- Ranked in `strict` mode from 4 scored candidates.
- It is the fastest-converging scored row and still maintains a competitive p95 solve time.

## Failure / Exclusion Breakdown

- `failed_run`: 34
- `nonfinite_convergence`: 21
- `max_solve_exceeds_interval`: 6
- `track_limit_exceeded`: 85
- `strict_feasible`: 4
- fully relaxed candidates (success + finite convergence): 95

## Top Ranked Alternatives

| Rank | Interval [ms] | Horizon | Score | Mode | Convergence Time [s] | Max |cart pos| [m] | Max Solve [ms] |
| ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: |
| 1 | 80 | 20 | 0.554 | strict | 2.88 | 0.7803100630179162 | 55.87595900010456 |
| 2 | 100 | 10 | 0.807 | strict | 5.300000000000001 | 0.9085408710636663 | 42.51700000031633 |
| 3 | 90 | 15 | 1.150 | strict | 3.33 | 0.815375687757119 | 51.25424999982897 |
| 4 | 60 | 15 | 1.299 | strict | 5.88 | 0.7707006576718834 | 42.49579099996481 |

## Best Special Cases

- Best final-angle result: 80 ms, horizon 20 with max wrapped angle 2.2402402668043483e-06 rad
- Fastest real-time-safe result: 80 ms, horizon 10 with average solve time 6.961761209378636 ms

## Full Results

| Interval [ms] | Horizon | Horizon Time [s] | Score | Status | Converged | Convergence Time [s] | Strict Feasible | Relaxed Feasible | Exclusion | Ranking Mode | Rank | Max Wrapped Angle [rad] | Max Angular Rate [rad/s] | Max |cart pos| [m] | Avg Solve [ms] | P95 [ms] | Max [ms] | Missed Deadlines | Real-Time Safe | Error |
| ---: | ---: | ---: | ---: | --- | --- | ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.136556523879627 | 13.303756152222325 | 1.3999999999946426 | 6.4494853750000045 | 6.980141349999858 | 10.027999999999926 | 1 | no | - |
| 10 | 10 | 0.1 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.1309851317675843 | 20.366246896015628 | 1.3999999770491776 | 14.014238281250034 | 20.42404164999936 | 29.36404200000009 | 320 | no | - |
| 10 | 15 | 0.15 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.139296443426858 | 23.999954793942024 | 1.3999999943122579 | 20.29446862187504 | 28.049981250000137 | 88.31104100000076 | 320 | no | - |
| 10 | 20 | 0.2 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.141256871392303 | 21.641588632485547 | 1.3735372566604995 | 26.835316684374913 | 37.651560449999124 | 56.788457999999764 | 320 | no | - |
| 10 | 25 | 0.25 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.1404430781792816 | 23.999999961875954 | 1.399999999298711 | 40.103974350000016 | 64.80397020000447 | 99.7262089999964 | 320 | no | - |
| 10 | 30 | 0.3 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 35 | 0.35000000000000003 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 40 | 0.4 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.1383189242544605 | 23.999999080086706 | 1.3999999379365375 | 68.17628139062535 | 124.33675480000163 | 332.20850000000013 | 320 | no | - |
| 10 | 45 | 0.45 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 50 | 0.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 55 | 0.55 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 60 | 0.6 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.141267793261215 | 0.25279012773097964 | 1.3999999872695728 | 76.83581614687435 | 104.15596250000264 | 130.46712499999558 | 320 | no | - |
| 10 | 65 | 0.65 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.1402389034822615 | 0.6565580615325007 | 1.4000001747625819 | 85.84062158437416 | 111.82356815000676 | 168.6932499999898 | 320 | no | - |
| 10 | 70 | 0.7000000000000001 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.137699926870042 | 22.239453479863965 | 1.4000000091909346 | 111.95494543125078 | 187.71274340000303 | 262.19591699998546 | 320 | no | - |
| 10 | 75 | 0.75 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 0.022140104437864606 | 0.0820966403027689 | 1.375685736936142 | 101.11256760625 | 131.82776489999668 | 180.6232080000143 | 320 | no | - |
| 20 | 5 | 0.1 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 10 | 0.2 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.1383200202115438 | 13.33386468656546 | 1.399999972419505 | 14.27814542812511 | 20.84779584999126 | 29.275500000011334 | 18 | no | - |
| 20 | 15 | 0.3 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 20 | 0.4 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 25 | 0.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 30 | 0.6 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 35 | 0.7000000000000001 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.139766928651697 | 23.99999975697812 | 1.4000000000956305 | 50.92231380000012 | 75.15260624998916 | 154.82150000002548 | 320 | no | - |
| 20 | 40 | 0.8 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 0.0009268811459971034 | 0.00025895278348448905 | 0.9948119980024875 | 31.20288541562406 | 66.35077144999856 | 102.79312500000515 | 142 | no | - |
| 20 | 45 | 0.9 | - | success | yes | 2.22 | no | no | track_limit_exceeded | unranked | - | 0.0015954997667930015 | 0.0008135517217259296 | 1.2116048768635912 | 48.350909393748864 | 77.49065559997064 | 108.64070800005265 | 261 | no | - |
| 20 | 50 | 1.0 | - | success | yes | 2.48 | no | no | track_limit_exceeded | unranked | - | 0.00023118382377369714 | 0.0036947684117343 | 1.2120389887608956 | 44.30865455937525 | 84.7519985500071 | 110.43362499998466 | 283 | no | - |
| 20 | 55 | 1.1 | - | success | yes | 2.52 | no | no | track_limit_exceeded | unranked | - | 0.0001333800191608597 | 0.003035754552884243 | 1.2526974685788987 | 51.0196312312484 | 83.3283743499635 | 104.92033299999548 | 295 | no | - |
| 20 | 60 | 1.2 | - | success | yes | 2.74 | no | no | track_limit_exceeded | unranked | - | 0.00014889243810656066 | 0.00029727811858846874 | 1.264140500171881 | 61.758736950000255 | 89.71528989995647 | 106.92983399997047 | 311 | no | - |
| 20 | 65 | 1.3 | - | success | yes | 2.52 | no | no | track_limit_exceeded | unranked | - | 2.793026017423956e-05 | 6.54184027150438e-05 | 1.156525421882593 | 68.33831169375006 | 88.3538901999799 | 120.99158400002352 | 301 | no | - |
| 20 | 70 | 1.4000000000000001 | - | success | yes | 3.58 | no | no | track_limit_exceeded | unranked | - | 0.001284391945763091 | 0.0017539828213945109 | 1.3999999755800694 | 88.84574470312589 | 116.5551728999958 | 150.8165829999939 | 320 | no | - |
| 20 | 75 | 1.5 | - | success | yes | 2.62 | no | no | track_limit_exceeded | unranked | - | 0.00014149620404222137 | 0.0003095530209014635 | 1.2025551863895458 | 84.50255546562424 | 96.64268299996195 | 125.90212500003872 | 320 | no | - |
| 30 | 5 | 0.15 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 10 | 0.3 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 15 | 0.44999999999999996 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 20 | 0.6 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 25 | 0.75 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 0.00369162874513027 | 0.013763564625891577 | 1.4000000000892128 | 28.033872224999538 | 36.34151635003775 | 56.264083000030496 | 45 | no | - |
| 30 | 30 | 0.8999999999999999 | - | success | yes | 2.46 | no | no | track_limit_exceeded | unranked | - | 0.0005698936081632818 | 0.0002609756878096462 | 1.0681506905099512 | 24.352029874999364 | 39.178787399981715 | 48.75070800000003 | 127 | no | - |
| 30 | 35 | 1.05 | - | success | yes | 2.46 | no | no | track_limit_exceeded | unranked | - | 0.0002449072557128635 | 0.0013426724391746017 | 1.1788778563661921 | 26.633976149195032 | 52.927783449996355 | 98.97366699999566 | 126 | no | - |
| 30 | 40 | 1.2 | - | success | yes | 2.61 | no | no | track_limit_exceeded | unranked | - | 0.00026319954453611513 | 0.0019912077366785637 | 1.260960730775075 | 34.732233355733484 | 57.48326659997928 | 97.40474999995286 | 167 | no | - |
| 30 | 45 | 1.3499999999999999 | - | success | yes | 2.76 | no | no | track_limit_exceeded | unranked | - | 0.00012007064817942111 | 0.00031096802962379496 | 1.144283190840347 | 46.65507671318003 | 64.5244329500457 | 134.81645799998887 | 223 | no | - |
| 30 | 50 | 1.5 | - | success | yes | 2.82 | no | no | track_limit_exceeded | unranked | - | 0.00027793543046125756 | 0.004944555913374147 | 1.1476259860843918 | 53.62566361538414 | 67.4728764499946 | 127.61195800010228 | 241 | no | - |
| 30 | 55 | 1.65 | - | success | yes | 3.12 | no | no | track_limit_exceeded | unranked | - | 2.9961946662095014e-05 | 4.015715648654123e-05 | 1.3045425498210452 | 63.58606900371047 | 79.2592794999905 | 117.96095800002604 | 270 | no | - |
| 30 | 60 | 1.7999999999999998 | - | success | yes | 2.94 | no | no | track_limit_exceeded | unranked | - | 3.5204914039539604e-05 | 3.7369090499543285e-05 | 1.3338576846254664 | 68.93854118560486 | 87.64982055002973 | 146.51133300003494 | 264 | no | - |
| 30 | 65 | 1.95 | - | success | yes | 2.88 | no | no | track_limit_exceeded | unranked | - | 3.3088835744608236e-05 | 5.726503310122054e-05 | 1.3030400741708081 | 75.58103610687382 | 93.37259375000143 | 110.18408300003557 | 262 | no | - |
| 30 | 70 | 2.1 | - | success | yes | 2.9699999999999998 | no | no | track_limit_exceeded | unranked | - | 3.345062392492695e-05 | 0.00010588258583620538 | 1.2490503067360157 | 82.00988019245312 | 100.98955019996083 | 207.1889999999712 | 265 | no | - |
| 30 | 75 | 2.25 | - | success | yes | 2.9099999999999997 | no | no | track_limit_exceeded | unranked | - | 2.8135011387933586e-05 | 0.0002022243576385455 | 1.1826140945607744 | 101.98457717871113 | 245.1700749999759 | 248.602791000053 | 263 | no | - |
| 40 | 5 | 0.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 10 | 0.4 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.1343873951363395 | 24.00000148086854 | 1.4000006811463297 | 15.325391040625291 | 22.973315249981855 | 30.751915999985613 | 0 | yes | - |
| 40 | 15 | 0.6 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 20 | 0.8 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 0.0010766953128452084 | 0.01342324905739855 | 1.0691725681530138 | 18.96032903749969 | 25.998271150024266 | 34.32883300001777 | 0 | yes | - |
| 40 | 25 | 1.0 | - | success | yes | 2.36 | no | no | track_limit_exceeded | unranked | - | 0.00023922054090259103 | 0.0030939052659664113 | 1.0728681466954366 | 20.0982978360689 | 36.47461250000106 | 42.32679199992617 | 5 | no | - |
| 40 | 30 | 1.2 | - | success | yes | 2.64 | no | no | track_limit_exceeded | unranked | - | 0.0005826400058353053 | 0.006617464540079489 | 1.2386644642965892 | 28.66154934210116 | 45.71628345001954 | 92.78554100001202 | 19 | no | - |
| 40 | 35 | 1.4000000000000001 | - | success | yes | 2.68 | no | no | track_limit_exceeded | unranked | - | 0.00032110688981442926 | 0.00286286254793761 | 1.2382212195533338 | 38.28130517277864 | 65.17912499998602 | 101.51616600001034 | 51 | no | - |
| 40 | 40 | 1.6 | - | success | yes | 2.96 | no | no | track_limit_exceeded | unranked | - | 8.687219293654287e-06 | 0.00012097895667134931 | 1.1097424390028727 | 45.145222888888235 | 59.74038394994063 | 88.07683299994551 | 184 | no | - |
| 40 | 45 | 1.8 | - | success | yes | 3.2800000000000002 | no | no | track_limit_exceeded | unranked | - | 1.3912667922292151e-05 | 3.549259796009521e-05 | 1.399998806547759 | 51.467419703881674 | 65.99395799997865 | 88.80245800003195 | 206 | no | - |
| 40 | 50 | 2.0 | - | success | yes | 2.88 | no | no | track_limit_exceeded | unranked | - | 3.071848986510005e-05 | 7.105720015909196e-05 | 1.279465433394025 | 58.48708142347004 | 74.85857299997178 | 91.3189999999986 | 196 | no | - |
| 40 | 55 | 2.2 | - | success | yes | 2.84 | no | no | track_limit_exceeded | unranked | - | 2.5607205236930126e-05 | 0.00017362717218134604 | 1.2207243318905079 | 64.68292505127849 | 81.98201709992642 | 156.5532910000229 | 195 | no | - |
| 40 | 60 | 2.4 | - | success | yes | 3.2800000000000002 | no | no | track_limit_exceeded | unranked | - | 7.777461284212799e-05 | 0.00027247448694723154 | 1.219437099579975 | 82.53641428154712 | 196.27100049996216 | 203.84520800007522 | 206 | no | - |
| 40 | 65 | 2.6 | - | success | yes | 3.56 | no | yes | max_solve_exceeds_interval | unranked | - | 0.00014973307503573854 | 0.0004204332238347409 | 0.7676747211230702 | 145.77576039905603 | 220.61945820003075 | 249.9852920000194 | 213 | no | - |
| 40 | 70 | 2.8000000000000003 | - | success | yes | 4.64 | no | no | track_limit_exceeded | unranked | - | 7.832105911865844e-05 | 7.106354938759498e-05 | 1.3999987295516543 | 167.61204233333302 | 245.6040666500371 | 331.5497080000114 | 240 | no | - |
| 40 | 75 | 3.0 | - | success | yes | 4.76 | no | no | track_limit_exceeded | unranked | - | 7.68732064704745e-05 | 0.00012705071366190073 | 1.3999996211102959 | 213.634931547324 | 357.8067332999921 | 636.9072080000251 | 243 | no | - |
| 50 | 5 | 0.25 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 10 | 0.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 15 | 0.75 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.141589766417938 | 0.001537077179409716 | 1.3490718232595509 | 9.00611746562987 | 19.695574999963135 | 27.779208999959337 | 0 | yes | - |
| 50 | 20 | 1.0 | - | success | yes | 2.2 | no | no | track_limit_exceeded | unranked | - | 0.00022892634506484075 | 0.00033782006031134046 | 1.0709586390595904 | 16.715073139854194 | 28.987716999995428 | 40.800291999971705 | 0 | yes | - |
| 50 | 25 | 1.25 | - | success | yes | 2.5500000000000003 | no | no | track_limit_exceeded | unranked | - | 0.0005007710498138967 | 0.006971834329766484 | 1.0468837637263688 | 25.444733359998583 | 39.40675015001031 | 82.63495899996087 | 5 | no | - |
| 50 | 30 | 1.5 | - | success | yes | 2.8000000000000003 | no | no | track_limit_exceeded | unranked | - | 0.0006805556256558994 | 0.007095266807320073 | 1.2282112762714739 | 36.66943357419651 | 52.637374999972046 | 92.33379199997671 | 11 | no | - |
| 50 | 35 | 1.75 | - | success | yes | 3.85 | no | yes | max_solve_exceeds_interval | unranked | - | 1.9097519470769697e-05 | 2.1048641759212228e-05 | 0.7532348866617022 | 46.21334657386326 | 67.23110374997532 | 103.40154100003929 | 30 | no | - |
| 50 | 40 | 2.0 | - | success | yes | 2.9000000000000004 | no | no | track_limit_exceeded | unranked | - | 3.110806937660652e-05 | 7.189300869193198e-05 | 1.3191481042027724 | 52.26723171337644 | 77.47204979998514 | 119.32937500000662 | 44 | no | - |
| 50 | 45 | 2.25 | - | success | yes | 3.0 | no | no | track_limit_exceeded | unranked | - | 2.700040546546073e-05 | 0.00019569408248045598 | 1.2521310356451079 | 60.52659877987069 | 101.20277469993651 | 133.81845900005374 | 159 | no | - |
| 50 | 50 | 2.5 | - | success | yes | 3.5 | no | no | track_limit_exceeded | unranked | - | 0.00010022465410966332 | 0.00030894728807555154 | 1.2200438296828677 | 124.77775126035206 | 230.675116999987 | 375.5177090000643 | 169 | no | - |
| 50 | 55 | 2.75 | - | success | yes | 4.65 | no | no | track_limit_exceeded | unranked | - | 9.462222694691194e-05 | 0.0003280555991599379 | 1.396249812390135 | 136.22646572395604 | 202.28149359992355 | 256.5065000000004 | 192 | no | - |
| 50 | 60 | 3.0 | - | success | yes | 4.75 | no | no | track_limit_exceeded | unranked | - | 8.531406000881602e-05 | 0.00012225877818029457 | 1.3999999153404576 | 164.18330691752993 | 258.32938979999653 | 341.1225419999937 | 194 | no | - |
| 50 | 65 | 3.25 | - | success | yes | 4.9 | no | no | track_limit_exceeded | unranked | - | 8.854185407482641e-05 | 7.73824579469073e-05 | 1.3999999995346386 | 241.91078848223367 | 558.2281503999861 | 1679.3766250000317 | 197 | no | - |
| 50 | 70 | 3.5 | - | success | yes | 5.15 | no | no | track_limit_exceeded | unranked | - | 7.372580790045391e-05 | 6.859312993932538e-05 | 1.399999981850791 | 196.78267902971734 | 265.33077675001095 | 1301.6999169999508 | 202 | no | - |
| 50 | 75 | 3.75 | - | success | yes | 5.3500000000000005 | no | no | track_limit_exceeded | unranked | - | 7.137369216021061e-05 | 4.975370439330262e-05 | 1.3999999962727008 | 200.96696844174718 | 281.532041499986 | 381.60133299993504 | 206 | no | - |
| 60 | 5 | 0.3 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 10 | 0.6 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 15 | 0.8999999999999999 | 1.299 | success | yes | 5.88 | yes | yes | strict_feasible | strict | 4 | 0.00035785331405470064 | 0.0016867650444289466 | 0.7707006576718834 | 11.550040994440122 | 23.141061850003553 | 42.49579099996481 | 0 | yes | - |
| 60 | 20 | 1.2 | - | success | yes | 2.58 | no | no | track_limit_exceeded | unranked | - | 0.0012868632647239332 | 0.016933112985471798 | 1.2304174993026142 | 19.113985360005245 | 29.350958599980004 | 57.42591600005653 | 0 | yes | - |
| 60 | 25 | 1.5 | - | success | yes | 2.76 | no | no | track_limit_exceeded | unranked | - | 9.85171631780944e-06 | 0.0001719389300181966 | 1.1747441222267423 | 27.49786621092376 | 34.66013354995994 | 61.6746250000233 | 1 | no | - |
| 60 | 30 | 1.7999999999999998 | - | success | yes | 2.6399999999999997 | no | yes | max_solve_exceeds_interval | unranked | - | 5.045695669330162e-05 | 7.666088998694783e-05 | 0.9905883264640203 | 37.19132373808926 | 60.750718750114174 | 74.0645000000768 | 7 | no | - |
| 60 | 35 | 2.1 | - | success | yes | 2.82 | no | no | track_limit_exceeded | unranked | - | 2.558482333170948e-05 | 0.00011868575272733893 | 1.3157221228449403 | 41.28583174420155 | 51.9397998000386 | 117.04604200008362 | 3 | no | - |
| 60 | 40 | 2.4 | - | success | yes | 3.3 | no | no | track_limit_exceeded | unranked | - | 7.06866386092973e-05 | 0.0002469264498646872 | 1.2793253716148798 | 66.01770672262776 | 131.88254099986807 | 137.40299999994932 | 44 | no | - |
| 60 | 45 | 2.6999999999999997 | - | success | yes | 3.5999999999999996 | no | no | track_limit_exceeded | unranked | - | 0.00013451157113606143 | 0.0004951547835147667 | 1.0090847517011712 | 102.84544602113559 | 152.8226038498815 | 181.95349999996324 | 91 | no | - |
| 60 | 50 | 3.0 | - | success | yes | 4.68 | no | no | track_limit_exceeded | unranked | - | 8.797009054620695e-05 | 0.00014514570706726472 | 1.3999999940201633 | 120.68531797500414 | 168.71275654997362 | 194.56933299989032 | 125 | no | - |
| 60 | 55 | 3.3 | - | success | yes | 5.1 | no | no | track_limit_exceeded | unranked | - | 7.861135472174556e-05 | 0.00013580538626389247 | 1.3999999900939852 | 141.19009258682178 | 196.46413769983155 | 282.4671660000604 | 163 | no | - |
| 60 | 60 | 3.5999999999999996 | - | success | yes | 5.279999999999999 | no | no | track_limit_exceeded | unranked | - | 5.86071552661463e-05 | 7.737197998674238e-05 | 1.3999999999465123 | 150.90479360000086 | 219.7495661500852 | 279.67629199997646 | 170 | no | - |
| 60 | 65 | 3.9 | - | success | yes | 5.58 | no | no | track_limit_exceeded | unranked | - | 4.9461873124163965e-05 | 0.000154466139466621 | 1.3999999999198458 | 151.04551955428178 | 219.95680819989047 | 255.76691600008417 | 175 | no | - |
| 60 | 70 | 4.2 | - | success | yes | 5.7 | no | no | track_limit_exceeded | unranked | - | 5.412524167975815e-05 | 0.00012368031615548909 | 1.3999999970543193 | 164.73480837287568 | 246.2999664000563 | 281.5694999999323 | 177 | no | - |
| 60 | 75 | 4.5 | - | success | yes | 5.1 | no | no | track_limit_exceeded | unranked | - | 0.0006346443476658927 | 0.0011144556398122597 | 1.3999999629541229 | 171.2602907006001 | 252.5952214000199 | 347.83183300010023 | 167 | no | - |
| 70 | 5 | 0.35000000000000003 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 10 | 0.7000000000000001 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 15 | 1.05 | - | success | yes | 2.66 | no | yes | max_solve_exceeds_interval | unranked | - | 0.0004904523808096113 | 0.010326923417644143 | 0.9981370060658099 | 44.511719518498936 | 179.15777325003998 | 276.42445899982704 | 15 | no | - |
| 70 | 20 | 1.4000000000000001 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 25 | 1.7500000000000002 | - | success | yes | 3.0100000000000002 | no | yes | max_solve_exceeds_interval | unranked | - | 5.8699100451882415e-06 | 4.240054582392911e-05 | 0.7845167249637532 | 64.95090605310511 | 88.05439199991267 | 110.86774999989757 | 25 | no | - |
| 70 | 30 | 2.1 | - | success | yes | 2.87 | no | no | track_limit_exceeded | unranked | - | 2.614741562254114e-05 | 8.957194771677229e-05 | 1.3457489805961056 | 92.37551386486344 | 125.41933299996799 | 208.74308299994482 | 109 | no | - |
| 70 | 35 | 2.45 | - | success | yes | 3.3600000000000003 | no | no | track_limit_exceeded | unranked | - | 8.751327106295173e-05 | 0.0011432379100892905 | 1.3999999635726417 | 96.59116915253882 | 150.0201625499926 | 265.82887500012475 | 88 | no | - |
| 70 | 40 | 2.8000000000000003 | - | success | yes | 4.62 | no | no | track_limit_exceeded | unranked | - | 7.937918645362196e-05 | 0.0005032839627081171 | 1.2814690944723028 | 184.99722211029734 | 373.600885500025 | 1618.0012499999066 | 127 | no | - |
| 70 | 45 | 3.1500000000000004 | - | success | yes | 4.69 | no | no | track_limit_exceeded | unranked | - | 9.553660236809982e-05 | 0.00018394616424750865 | 1.3999995065035138 | 175.58930140875498 | 496.9453163999786 | 1282.5754999998935 | 91 | no | - |
| 70 | 50 | 3.5000000000000004 | - | success | yes | 5.040000000000001 | no | no | track_limit_exceeded | unranked | - | 6.697111725707088e-05 | 4.661100269069178e-05 | 1.3999913025151778 | 196.48058570422424 | 497.713614900067 | 1426.8469999999525 | 110 | no | - |
| 70 | 55 | 3.8500000000000005 | - | success | yes | 4.48 | no | no | track_limit_exceeded | unranked | - | 0.0003162428563583843 | 0.0006932111568588738 | 1.3999999999773671 | 169.59894715670944 | 306.9342709499778 | 465.1386250000087 | 125 | no | - |
| 70 | 60 | 4.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 65 | 4.550000000000001 | - | success | yes | 5.250000000000001 | no | no | track_limit_exceeded | unranked | - | 0.0003254076805739156 | 0.0005510502066489097 | 1.3999999860521088 | 145.70858739999838 | 219.17670859997997 | 582.3635419999391 | 145 | no | - |
| 70 | 70 | 4.9 | - | success | yes | 5.53 | no | no | track_limit_exceeded | unranked | - | 0.0003054208319009973 | 0.0005597131340188778 | 1.3999953916070198 | 157.086221731547 | 242.11542499997446 | 737.0489580000594 | 149 | no | - |
| 70 | 75 | 5.250000000000001 | - | success | yes | 5.880000000000001 | no | no | track_limit_exceeded | unranked | - | 0.0003138583630335801 | 0.0006780554631928021 | 1.399999999405573 | 178.90820079221257 | 296.44158400008104 | 413.7654169999223 | 154 | no | - |
| 80 | 5 | 0.4 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 10 | 0.8 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.1415728581459055 | 0.002044614280263476 | 1.340396531369937 | 6.961761209378636 | 11.982191950005472 | 23.21783399997912 | 0 | yes | - |
| 80 | 15 | 1.2 | - | success | yes | 2.64 | no | no | track_limit_exceeded | unranked | - | 0.0038996856499665376 | 0.03741421241250227 | 1.1727771442846329 | 14.05972562765976 | 22.881596050058302 | 40.499042000192276 | 0 | yes | - |
| 80 | 20 | 1.6 | 0.554 | success | yes | 2.88 | yes | yes | strict_feasible | strict | 1 | 2.2402402668043483e-06 | 2.097552443255494e-05 | 0.7803100630179162 | 23.540569567016647 | 29.945866399975767 | 55.87595900010456 | 0 | yes | - |
| 80 | 25 | 2.0 | - | success | yes | 2.72 | no | no | track_limit_exceeded | unranked | - | 2.5402649807450654e-05 | 2.635127517888681e-05 | 1.399999999945377 | 29.3768025684274 | 39.625358100056474 | 65.68291700000373 | 0 | yes | - |
| 80 | 30 | 2.4 | - | success | yes | 3.12 | no | no | track_limit_exceeded | unranked | - | 3.662173692452731e-05 | 0.0003279455429495435 | 1.3999999996135615 | 52.981784609985425 | 100.3948451999463 | 100.72545799994259 | 26 | no | - |
| 80 | 35 | 2.8000000000000003 | - | success | yes | 4.48 | no | no | track_limit_exceeded | unranked | - | 5.6583038775321966e-05 | 0.0003883900795791942 | 1.047548233980174 | 83.01216629059546 | 123.44055040007332 | 158.87245900012203 | 59 | no | - |
| 80 | 40 | 3.2 | - | success | yes | 4.88 | no | no | track_limit_exceeded | unranked | - | 8.447521603405129e-05 | 0.00030132886777545166 | 1.39999710721132 | 97.92758808194948 | 138.96681730003593 | 139.76429100011956 | 67 | no | - |
| 80 | 45 | 3.6 | - | success | yes | 5.28 | no | no | track_limit_exceeded | unranked | - | 6.75520220112972e-05 | 6.48531042358413e-05 | 1.3999981011744174 | 107.88802859843335 | 152.8899668000122 | 173.87812499987376 | 73 | no | - |
| 80 | 50 | 4.0 | - | success | yes | 4.72 | no | no | track_limit_exceeded | unranked | - | 0.0003844697745713346 | 0.0008309217898691504 | 1.399999999467805 | 108.75696388333154 | 168.68988090009225 | 170.37954199986416 | 73 | no | - |
| 80 | 55 | 4.4 | - | success | yes | 6.24 | no | no | track_limit_exceeded | unranked | - | 8.398441085369331e-05 | 5.62703280663042e-05 | 1.3136537514554465 | 121.72101079136974 | 186.7472090000092 | 247.4467919998915 | 100 | no | - |
| 80 | 60 | 4.8 | - | success | yes | 5.44 | no | no | track_limit_exceeded | unranked | - | 0.00040254280632566426 | 0.000758924140776394 | 1.3999962582599275 | 132.84969283721722 | 203.69710860004488 | 204.07666599999175 | 103 | no | - |
| 80 | 65 | 5.2 | - | success | yes | 5.84 | no | no | track_limit_exceeded | unranked | - | 0.0003371206296996305 | 0.0006981907511068809 | 1.3999999924998274 | 141.56096764924 | 222.84774154994693 | 229.8580829999537 | 115 | no | - |
| 80 | 70 | 5.6000000000000005 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 75 | 6.0 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.095870221009693 | 7.292087156652738 | 1.3999999998871413 | 300.34799791249753 | 464.8467586499919 | 789.0892499999609 | 320 | no | - |
| 90 | 5 | 0.44999999999999996 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 10 | 0.8999999999999999 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 15 | 1.3499999999999999 | 1.150 | success | yes | 3.33 | yes | yes | strict_feasible | strict | 3 | 0.012203582932431501 | 0.19882371135836513 | 0.815375687757119 | 17.818719326096076 | 41.87863139999313 | 51.25424999982897 | 0 | yes | - |
| 90 | 20 | 1.7999999999999998 | - | success | yes | 3.06 | no | no | track_limit_exceeded | unranked | - | 9.477828156508938e-06 | 2.1841583939800322e-05 | 1.0002330487246072 | 22.639669000002694 | 23.075082799914526 | 25.25599999989936 | 0 | yes | - |
| 90 | 25 | 2.25 | - | success | yes | 2.9699999999999998 | no | no | track_limit_exceeded | unranked | - | 2.686717626464338e-05 | 0.00013850871248489665 | 1.399998103269154 | 30.826267988663343 | 43.93937500002488 | 72.43675000017902 | 0 | yes | - |
| 90 | 30 | 2.6999999999999997 | - | success | yes | 3.5999999999999996 | no | yes | max_solve_exceeds_interval | unranked | - | 0.00014209320959100336 | 0.0006009291098223129 | 0.9010653316863124 | 65.61515391578818 | 101.89310809992094 | 105.02829100005329 | 39 | no | - |
| 90 | 35 | 3.15 | - | success | yes | 4.95 | no | no | track_limit_exceeded | unranked | - | 7.684486262125706e-05 | 9.813468491296997e-05 | 1.3999858398030922 | 81.68506559090102 | 119.06115609989456 | 119.3588329999784 | 52 | no | - |
| 90 | 40 | 3.5999999999999996 | - | success | yes | 5.3999999999999995 | no | no | track_limit_exceeded | unranked | - | 6.10714353671246e-05 | 0.00010135135391290824 | 1.3999999946031334 | 98.9093898521807 | 138.2428921001292 | 154.256875000101 | 64 | no | - |
| 90 | 45 | 4.05 | - | success | yes | 6.029999999999999 | no | no | track_limit_exceeded | unranked | - | 5.454162833664504e-05 | 9.87387883791004e-05 | 1.3999999928366027 | 105.8766564918068 | 155.68920209990438 | 158.25249999988955 | 68 | no | - |
| 90 | 50 | 4.5 | - | success | yes | 6.4799999999999995 | no | no | track_limit_exceeded | unranked | - | 5.7383208336328186e-05 | 7.456121902868425e-05 | 1.2024668190690135 | 103.89269192125188 | 174.6883212000284 | 181.0112090001894 | 73 | no | - |
| 90 | 55 | 4.95 | - | success | yes | 5.58 | no | no | track_limit_exceeded | unranked | - | 0.0004442535782234487 | 0.0008834698574207023 | 1.39999997974126 | 121.62958406836171 | 192.81164139988505 | 211.31866700011415 | 86 | no | - |
| 90 | 60 | 5.3999999999999995 | - | success | yes | 7.109999999999999 | no | no | track_limit_exceeded | unranked | - | 4.8970093014222e-05 | 0.00013527998271494518 | 1.3999999996670007 | 188.0769764104367 | 348.61802939993817 | 601.0805000000801 | 110 | no | - |
| 90 | 65 | 5.85 | - | success | yes | 10.17 | no | no | track_limit_exceeded | unranked | - | 4.4139428540401074e-05 | 0.00021260369979321481 | 1.399999999876696 | 239.99895732143946 | 381.5878124000733 | 465.53175000008196 | 148 | no | - |
| 90 | 70 | 6.3 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 75 | 6.75 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.0387315503585213 | 8.574229464309372 | 1.3999999999886243 | 210.21586574999986 | 473.38258925003635 | 518.9517080000314 | 293 | no | - |
| 100 | 5 | 0.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 10 | 1.0 | 0.807 | success | yes | 5.300000000000001 | yes | yes | strict_feasible | strict | 2 | 0.00027754778333288256 | 0.0008105223770428449 | 0.9085408710636663 | 9.367406088247163 | 15.13234375024694 | 42.51700000031633 | 0 | yes | - |
| 100 | 15 | 1.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 20 | 2.0 | - | success | yes | 2.9000000000000004 | no | no | track_limit_exceeded | unranked | - | 2.1452849211581003e-05 | 2.6941722041124995e-05 | 1.3999974530498518 | 24.046806115416658 | 34.31348130000059 | 48.88758300012341 | 0 | yes | - |
| 100 | 25 | 2.5 | - | success | yes | 3.6 | no | no | track_limit_exceeded | unranked | - | 7.303787470152559e-05 | 0.0002444501379361459 | 1.399998838319648 | 49.596932811768696 | 87.12572439981159 | 91.23754199981704 | 0 | yes | - |
| 100 | 30 | 3.0 | - | success | yes | 4.7 | no | no | track_limit_exceeded | unranked | - | 7.674421909913579e-05 | 0.00018932816757527655 | 1.383388175514195 | 77.61272570835824 | 118.98067674985668 | 426.09941699993215 | 46 | no | - |
| 100 | 35 | 3.5 | - | success | yes | 5.2 | no | no | track_limit_exceeded | unranked | - | 6.590579619411557e-05 | 4.876778369719288e-05 | 1.3999999740974074 | 86.83888450493872 | 146.23875000006592 | 193.88408399981927 | 42 | no | - |
| 100 | 40 | 4.0 | - | success | yes | 4.7 | no | no | track_limit_exceeded | unranked | - | 0.00039980774014075496 | 0.0008614562559937695 | 1.3999999995848145 | 100.20017366664054 | 166.80302100019162 | 246.98904199976823 | 47 | no | - |
| 100 | 45 | 4.5 | - | success | yes | 6.2 | no | no | track_limit_exceeded | unranked | - | 5.713734052965636e-05 | 0.00010435611738241304 | 1.2320894507014823 | 93.51019072073132 | 152.52050000003692 | 170.78441699959512 | 49 | no | - |
| 100 | 50 | 5.0 | - | success | yes | 5.7 | no | no | track_limit_exceeded | unranked | - | 0.0003621067633024657 | 0.0007412993424408539 | 1.3999999783924375 | 125.84723069811037 | 220.4236979999905 | 268.31383299986555 | 65 | no | - |
| 100 | 55 | 5.5 | - | success | yes | 7.2 | no | no | track_limit_exceeded | unranked | - | 4.308283986357737e-05 | 0.00010370667528659085 | 1.3999999998833157 | 193.52437569419214 | 315.8170000001519 | 356.82558299959055 | 100 | no | - |
| 100 | 60 | 6.0 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.0359641619939732 | 6.7946534509326355 | 1.400000000008331 | 217.31820963751574 | 396.265646150323 | 516.457542000353 | 234 | no | - |
| 100 | 65 | 6.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 70 | 7.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 100 | 75 | 7.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
