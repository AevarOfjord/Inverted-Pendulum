# Control-Interval Sweep Summary for 6 Pendulums

## Overview

- Control intervals tested [ms]: 10, 20, 30, 40, 50, 60, 70, 80, 90, 100
- Horizons tested: 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75
- Total combinations: 150
- Successful runs: 32 / 150
- Real-time-safe runs: 2 / 150
- Converged runs: 28 / 150
- Strict-feasible runs: 0 / 150
- Relaxed-feasible runs: 2 / 150
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart pos| <= 0.100 m

## Recommendation

- Fallback recommendation:
  interval = 100 ms
  horizon = 20
  horizon time = 2.0 s
  score = 0
  convergence time = 2.9000000000000004 s
  p95 solve = 170.89960444984624 ms
  max solve = 173.1515000001309 ms
  max cart excursion = 0.8608822873449135 m

## Why This Won

- Ranked in `relaxed_max_solve` mode from 2 scored candidates.
- It is simultaneously the best row on convergence time and p95 solve time within the scored set.
- Strict real-time feasibility eliminated all candidates, so ranking fell back to successful in-track rows only.

## Failure / Exclusion Breakdown

- `failed_run`: 118
- `nonfinite_convergence`: 4
- `max_solve_exceeds_interval`: 2
- `track_limit_exceeded`: 26
- `strict_feasible`: 0
- fully relaxed candidates (success + finite convergence): 28

## Top Ranked Alternatives

| Rank | Interval [ms] | Horizon | Score | Mode | Convergence Time [s] | Max |cart pos| [m] | Max Solve [ms] |
| ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: |
| 1 | 100 | 20 | 0 | relaxed_max_solve | 2.9000000000000004 | 0.8608822873449135 | 173.1515000001309 |
| 2 | 60 | 35 | 2 | relaxed_max_solve | 3.6599999999999997 | 0.8148126941930217 | 521.8889589998525 |

## Best Special Cases

- Best final-angle result: 80 ms, horizon 20 with max wrapped angle 1.2903213779245337e-05 rad
- Fastest real-time-safe result: 90 ms, horizon 15 with average solve time 43.638676116789235 ms

## Full Results

| Interval [ms] | Horizon | Horizon Time [s] | Score | Status | Converged | Convergence Time [s] | Strict Feasible | Relaxed Feasible | Exclusion | Ranking Mode | Rank | Max Wrapped Angle [rad] | Max Angular Rate [rad/s] | Max |cart pos| [m] | Avg Solve [ms] | P95 [ms] | Max [ms] | Missed Deadlines | Real-Time Safe | Error |
| ---: | ---: | ---: | ---: | --- | --- | ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.141524318141596 | 8.903066065261402 | 1.800000004396628 | 14.484475577777781 | 15.420001800000138 | 26.378625000000433 | 360 | no | - |
| 10 | 10 | 0.1 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.1350994655171487 | 18.404672848955375 | 1.7973204400456413 | 30.72178229722224 | 44.45851279999964 | 67.140792 | 360 | no | - |
| 10 | 15 | 0.15 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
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
| 30 | 25 | 0.75 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 30 | 0.8999999999999999 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 35 | 1.05 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 40 | 1.2 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 45 | 1.3499999999999999 | - | success | yes | 3.03 | no | no | track_limit_exceeded | unranked | - | 0.0002762524194313258 | 0.000166126330908961 | 1.424442416261082 | 144.7036262284654 | 189.87148769998612 | 264.31070799998224 | 267 | no | - |
| 30 | 50 | 1.5 | - | success | yes | 3.3 | no | no | track_limit_exceeded | unranked | - | 3.199216643843193e-05 | 6.366595013406174e-05 | 1.351108058534404 | 178.40646044565003 | 259.0600835000032 | 325.9658750000085 | 276 | no | - |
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
| 40 | 30 | 1.2 | - | success | yes | 11.8 | no | no | track_limit_exceeded | unranked | - | 0.0015844290738609198 | 0.0006063490391273443 | 1.4574102438545342 | 90.9890754500021 | 103.93968715003156 | 219.19374999998809 | 360 | no | - |
| 40 | 35 | 1.4000000000000001 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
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
| 50 | 25 | 1.25 | - | success | yes | 7.050000000000001 | no | no | track_limit_exceeded | unranked | - | 0.000613599592137452 | 0.0003496501501495869 | 1.7072980757941973 | 80.9286210250003 | 105.85297289995877 | 135.02699999992274 | 240 | no | - |
| 50 | 30 | 1.5 | - | success | yes | 3.1500000000000004 | no | no | track_limit_exceeded | unranked | - | 6.48929516502159e-05 | 0.00011857285987580874 | 1.538624205868143 | 102.14563963580056 | 148.51604310000533 | 264.2863749999833 | 162 | no | - |
| 50 | 35 | 1.75 | - | success | yes | 3.3000000000000003 | no | no | track_limit_exceeded | unranked | - | 1.3676441973137436e-05 | 2.5671104873741526e-05 | 1.3568650593651275 | 149.3159033151552 | 310.8519912000247 | 316.29287500004466 | 165 | no | - |
| 50 | 40 | 2.0 | - | success | yes | 3.35 | no | no | track_limit_exceeded | unranked | - | 5.884673233367337e-05 | 0.0006959873550551747 | 1.0442824303907534 | 241.20634536747625 | 425.3937392500404 | 511.26108300002215 | 166 | no | - |
| 50 | 45 | 2.25 | - | success | yes | 3.5500000000000003 | no | no | track_limit_exceeded | unranked | - | 5.199155505805345e-05 | 0.00016117205298350886 | 1.7946459544509312 | 295.80404976470214 | 449.13269009998055 | 724.7233340000321 | 170 | no | - |
| 50 | 50 | 2.5 | - | success | yes | 3.8000000000000003 | no | no | track_limit_exceeded | unranked | - | 8.637753099703596e-05 | 7.917309899922288e-05 | 1.7999987396647772 | 303.4872114057115 | 495.7421455999906 | 655.0849999999855 | 175 | no | - |
| 50 | 55 | 2.75 | - | success | yes | 3.95 | no | no | track_limit_exceeded | unranked | - | 4.930166806333072e-05 | 0.00018726881937995647 | 1.799997866351507 | 363.34825444943533 | 586.4981919499203 | 804.089083000008 | 178 | no | - |
| 50 | 60 | 3.0 | - | success | yes | 5.9 | no | no | track_limit_exceeded | unranked | - | 6.948970419681303e-05 | 7.675001409940746e-05 | 1.6286284723499544 | 433.4308398248808 | 687.0392005999972 | 820.1754159999837 | 217 | no | - |
| 50 | 65 | 3.25 | - | success | yes | 5.65 | no | no | track_limit_exceeded | unranked | - | 0.0003425559236570869 | 0.0010182739495596298 | 1.799999914752976 | 526.1635825424555 | 910.7634062500607 | 1207.2412080000277 | 212 | no | - |
| 50 | 70 | 3.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 75 | 3.75 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.119562148907975 | 8.629386313080198 | 1.799999999688539 | 594.6981396777738 | 1079.013485749897 | 1505.8732079999118 | 360 | no | - |
| 60 | 5 | 0.3 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 10 | 0.6 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 15 | 0.8999999999999999 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 20 | 1.2 | - | success | yes | 2.6999999999999997 | no | no | track_limit_exceeded | unranked | - | 0.0006263585126717292 | 0.00034619250384639066 | 1.284769003696861 | 61.507778464560694 | 82.74702919991337 | 109.6757919999618 | 29 | no | - |
| 60 | 25 | 1.5 | - | success | yes | 3.2399999999999998 | no | no | track_limit_exceeded | unranked | - | 9.464922569237688e-05 | 0.0001367413596667084 | 1.4327627058540235 | 79.32137927940964 | 127.4391872498768 | 181.54979100017954 | 136 | no | - |
| 60 | 30 | 1.7999999999999998 | - | success | yes | 3.12 | no | no | track_limit_exceeded | unranked | - | 7.391061953763275e-05 | 0.0010045867944604204 | 1.2096771488431426 | 161.82145585075244 | 299.97136414990564 | 427.49612499983414 | 134 | no | - |
| 60 | 35 | 2.1 | 2 | success | yes | 3.6599999999999997 | no | yes | max_solve_exceeds_interval | relaxed_max_solve | 2 | 2.1633646244563276e-05 | 0.00014112561025741155 | 0.8148126941930217 | 236.16179541258535 | 398.86128779987763 | 521.8889589998525 | 143 | no | - |
| 60 | 40 | 2.4 | - | success | yes | 3.78 | no | no | track_limit_exceeded | unranked | - | 7.724132603353318e-05 | 0.00015965186150311848 | 1.799965948494756 | 243.35625841378462 | 395.89960859993874 | 406.64091700000426 | 145 | no | - |
| 60 | 45 | 2.6999999999999997 | - | success | yes | 4.02 | no | no | track_limit_exceeded | unranked | - | 0.00010859443545880424 | 0.0008402860262702747 | 1.7999926127561552 | 248.98142255704096 | 387.8086668000833 | 444.24133400002574 | 149 | no | - |
| 60 | 50 | 3.0 | - | success | yes | 4.859999999999999 | no | no | track_limit_exceeded | unranked | - | 0.0014382921242600641 | 0.006239628712574935 | 1.4580015274128213 | 344.53071066872343 | 514.7234464001485 | 605.0938749999659 | 163 | no | - |
| 60 | 55 | 3.3 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 60 | 3.5999999999999996 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 65 | 3.9 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 70 | 4.2 | - | success | no | nan | no | no | nonfinite_convergence | unranked | - | 3.1181592167253003 | 7.2676608850158 | 1.7999994188936312 | 417.14722408332307 | 807.7616145500087 | 990.1767499998186 | 360 | no | - |
| 60 | 75 | 4.5 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 5 | 0.35000000000000003 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 10 | 0.7000000000000001 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 15 | 1.05 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 20 | 1.4000000000000001 | - | success | yes | 3.1500000000000004 | no | no | track_limit_exceeded | unranked | - | 0.0007510336553760968 | 0.000441313731447678 | 1.6729346713873288 | 62.326995304364694 | 89.30035810010392 | 154.89016700007596 | 13 | no | - |
| 70 | 25 | 1.7500000000000002 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 30 | 2.1 | - | success | yes | 5.11 | no | no | track_limit_exceeded | unranked | - | 1.3015094867200268e-05 | 0.00023516317201917217 | 1.4075537792906208 | 168.553032321683 | 261.3526791998993 | 273.9291249999951 | 143 | no | - |
| 70 | 35 | 2.45 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 40 | 2.8000000000000003 | - | success | yes | 4.41 | no | no | track_limit_exceeded | unranked | - | 7.751420643010214e-05 | 0.0001976192444015848 | 1.7653708346673762 | 220.68279288722826 | 347.62140860007094 | 407.6867089997904 | 133 | no | - |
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
| 80 | 20 | 1.6 | - | success | yes | 3.04 | no | no | track_limit_exceeded | unranked | - | 1.2903213779245337e-05 | 7.209805754028176e-05 | 1.7504948232551327 | 59.18597726263261 | 65.68875889965966 | 104.45500000014363 | 2 | no | - |
| 80 | 25 | 2.0 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 30 | 2.4 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 35 | 2.8000000000000003 | - | success | yes | 5.68 | no | no | track_limit_exceeded | unranked | - | 0.000210449356017871 | 0.0008685641998579053 | 1.7663522573121162 | 269.9889605530436 | 389.9344878000875 | 421.1788330003401 | 132 | no | - |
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
| 90 | 15 | 1.3499999999999999 | - | success | yes | 7.38 | no | no | track_limit_exceeded | unranked | - | 0.0005541952802774938 | 0.00047294901371331256 | 1.6156100152961856 | 43.638676116789235 | 44.75219140003901 | 61.99679200017272 | 0 | yes | - |
| 90 | 20 | 1.7999999999999998 | - | failed | no | nan | no | no | failed_run | unranked | - | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 25 | 2.25 | - | success | yes | 3.96 | no | no | track_limit_exceeded | unranked | - | 5.192917731927502e-05 | 0.00012307123368415424 | 1.7995046449371925 | 129.83753118182582 | 206.67922529987658 | 216.20645900020463 | 79 | no | - |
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
| 100 | 15 | 1.5 | - | success | yes | 5.2 | no | no | track_limit_exceeded | unranked | - | 0.001067863195219903 | 0.0009654788040023385 | 1.601019961767181 | 47.26338164356895 | 77.41087500016874 | 86.56329100040239 | 0 | yes | - |
| 100 | 20 | 2.0 | 0 | success | yes | 2.9000000000000004 | no | yes | max_solve_exceeds_interval | relaxed_max_solve | 1 | 2.525226266208076e-05 | 9.562484989783876e-05 | 0.8608822873449135 | 84.51952133331221 | 170.89960444984624 | 173.1515000001309 | 16 | no | - |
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
