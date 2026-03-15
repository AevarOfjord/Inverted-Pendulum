# Control-Interval Sweep Summary for 5 Pendulums

## Overview

- Control intervals tested [ms]: 10, 20, 30, 40, 50, 60, 70, 80, 90, 100
- Horizons tested: 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75
- Total combinations: 150
- Successful runs: 60 / 150
- Real-time-safe runs: 1 / 150
- Converged runs: 48 / 150
- Converged and real-time-safe runs: 1 / 150
- Balance thresholds: |theta| <= 0.050 rad, |dtheta| <= 0.250 rad/s, |cart pos| <= 0.100 m
- Best final-angle result: 50 ms, horizon 30 with max wrapped angle 4.097753262201172e-06 rad
- Fastest real-time-safe result: 70 ms, horizon 15 with average solve time 26.85472300405485 ms

## Results

| Interval [ms] | Horizon | Horizon Time [s] | Score | Status | Converged | Convergence Time [s] | Max Wrapped Angle [rad] | Max Angular Rate [rad/s] | Max |cart pos| over run [m] | Avg Solve [ms] | P95 [ms] | Max [ms] | Missed Deadlines | Real-Time Safe | Error |
| ---: | ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 10 | 5 | 0.05 | - | success | no | nan | 3.1402708540033037 | 8.713923590855126 | 1.6000002802393998 | 9.533292644117621 | 9.867258350000174 | 15.545041000000204 | 15 | no | - |
| 10 | 10 | 0.1 | - | success | no | nan | 3.139483522719982 | 17.667455035948098 | 1.6000000470851568 | 19.81246533529403 | 23.40956394999969 | 96.15850000000137 | 340 | no | - |
| 10 | 15 | 0.15 | - | success | no | nan | 3.136470715567587 | 27.999999723303723 | 1.5999991920698755 | 29.575204417647146 | 34.9334152000001 | 68.18983299999815 | 340 | no | - |
| 10 | 20 | 0.2 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 25 | 0.25 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 30 | 0.3 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 35 | 0.35000000000000003 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 40 | 0.4 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 45 | 0.45 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 50 | 0.5 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 55 | 0.55 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 60 | 0.6 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 65 | 0.65 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 70 | 0.7000000000000001 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 10 | 75 | 0.75 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 5 | 0.1 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 10 | 0.2 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 15 | 0.3 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 20 | 0.4 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 25 | 0.5 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 30 | 0.6 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 35 | 0.7000000000000001 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 40 | 0.8 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 45 | 0.9 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 50 | 1.0 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 55 | 1.1 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 60 | 1.2 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 65 | 1.3 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 70 | 1.4000000000000001 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 20 | 75 | 1.5 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 5 | 0.15 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 10 | 0.3 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 15 | 0.44999999999999996 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 20 | 0.6 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 25 | 0.75 | - | success | no | nan | 3.1414643367244013 | 0.006370760081263386 | 1.502879691463275 | 52.67974924411593 | 73.76238125002888 | 148.3309579999741 | 312 | no | - |
| 30 | 30 | 0.8999999999999999 | - | success | no | nan | 3.0957754856258854 | 19.910207894767503 | 1.600000019933812 | 80.92009093823532 | 126.30055210001959 | 198.66762499998458 | 340 | no | - |
| 30 | 35 | 1.05 | - | success | yes | 5.3999999999999995 | 0.0005565427575832965 | 0.0008407765699513659 | 0.7533834684313369 | 64.82144022941158 | 104.5296972499813 | 273.610208999969 | 227 | no | - |
| 30 | 40 | 1.2 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 30 | 45 | 1.3499999999999999 | - | success | yes | 2.85 | 6.539377612374347e-06 | 1.1701131851924356e-05 | 1.3818013287473454 | 109.97160838314267 | 160.69979200000262 | 330.3840419999915 | 261 | no | - |
| 30 | 50 | 1.5 | - | success | yes | 2.9099999999999997 | 0.0023653351771255686 | 0.05377290022469727 | 1.06898877297114 | 117.30041908745268 | 174.88577939997745 | 322.7725829999599 | 248 | no | - |
| 30 | 55 | 1.65 | - | success | yes | 3.21 | 1.0514472208985053e-05 | 1.4484589437462119e-05 | 1.5996202955746475 | 132.69445693772622 | 181.7670917999862 | 338.8441660000012 | 273 | no | - |
| 30 | 60 | 1.7999999999999998 | - | success | yes | 2.9699999999999998 | 2.242183203866791e-05 | 2.5389713539334847e-05 | 1.5999889537519993 | 129.53737984905212 | 178.8683586000615 | 333.4015839999438 | 265 | no | - |
| 30 | 65 | 1.95 | - | success | yes | 2.9699999999999998 | 3.104504114088742e-05 | 3.2487182204964796e-05 | 1.5996494115540194 | 152.81275141131994 | 303.42683319991 | 387.7989579999621 | 265 | no | - |
| 30 | 70 | 2.1 | - | success | yes | 2.94 | 4.626358722319295e-05 | 5.163945330637012e-05 | 1.5849172486754886 | 237.96112707954623 | 389.8898001000475 | 437.814249999974 | 264 | no | - |
| 30 | 75 | 2.25 | - | success | yes | 3.12 | 7.870717365308531e-05 | 8.15622483964874e-05 | 1.5999999979771846 | 289.06265297407316 | 427.42582949998655 | 685.8687919999511 | 270 | no | - |
| 40 | 5 | 0.2 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 10 | 0.4 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 15 | 0.6 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 20 | 0.8 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 25 | 1.0 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 40 | 30 | 1.2 | - | success | yes | 2.7600000000000002 | 0.00016410490910148936 | 0.0022835277204655154 | 1.5289885611318994 | 55.09871115025822 | 73.1508087999373 | 165.24474999994254 | 179 | no | - |
| 40 | 35 | 1.4000000000000001 | - | success | yes | 2.88 | 6.978359718209083e-06 | 1.209877417800067e-05 | 1.1318556338182584 | 66.23021131632791 | 85.12932249999494 | 98.663833000046 | 195 | no | - |
| 40 | 40 | 1.6 | - | success | yes | 2.92 | 1.1056538236763182e-05 | 2.393568511605063e-05 | 0.6623258984861337 | 77.54305284771561 | 103.11165059999894 | 146.47345899993525 | 197 | no | - |
| 40 | 45 | 1.8 | - | success | yes | 3.36 | 6.221612761870617e-06 | 3.419951716640015e-05 | 0.8779528167178243 | 90.32341303365362 | 127.54689364999192 | 226.00516600004994 | 208 | no | - |
| 40 | 50 | 2.0 | - | success | yes | 3.84 | 2.5146627741651425e-05 | 7.933076456494185e-05 | 1.2757326500485513 | 144.2972121318183 | 270.50573479999116 | 277.01924999996663 | 220 | no | - |
| 40 | 55 | 2.2 | - | success | yes | 3.04 | 3.31125548014562e-05 | 0.0003962384348818324 | 1.5999957406670873 | 204.9231004099943 | 297.8783916500504 | 304.7745000000077 | 200 | no | - |
| 40 | 60 | 2.4 | - | success | no | nan | 3.141592629574594 | 1.6609160903789032e-06 | 0.3092125968611407 | 126.92951959117755 | 128.8639409999746 | 139.46450000003097 | 340 | no | - |
| 40 | 65 | 2.6 | - | success | yes | 3.88 | 7.595407926415549e-05 | 0.00010682790846967634 | 1.5999999525243809 | 268.3930173303242 | 352.40179100014757 | 356.6232080000873 | 221 | no | - |
| 40 | 70 | 2.8000000000000003 | - | success | no | nan | 3.1373022964373054 | 6.684515730569881 | 1.5999835653325982 | 148.2592581264739 | 150.8224372000086 | 198.8107909999144 | 340 | no | - |
| 40 | 75 | 3.0 | - | success | no | nan | 3.10093955188455 | 6.928507529057382 | 1.5999981724283643 | 158.56036540294554 | 161.51726665015076 | 172.6391249999324 | 340 | no | - |
| 50 | 5 | 0.25 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 10 | 0.5 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 15 | 0.75 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 20 | 1.0 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 25 | 1.25 | - | success | yes | 2.6 | 6.519854839096488e-05 | 0.00011734254964025542 | 1.3636099078197594 | 47.92383499999166 | 59.54122900004677 | 101.6704999999547 | 16 | no | - |
| 50 | 30 | 1.5 | - | success | yes | 2.75 | 4.097753262201172e-06 | 6.973545191509261e-06 | 1.0164010527936786 | 61.478005974021315 | 115.06745855009511 | 130.05087500005175 | 154 | no | - |
| 50 | 35 | 1.75 | - | success | yes | 3.0500000000000003 | 1.1433395856535137e-05 | 3.9953925176428884e-05 | 0.6431386542977888 | 71.54246901874473 | 108.90421249986264 | 128.33975000012288 | 160 | no | - |
| 50 | 40 | 2.0 | - | success | yes | 3.3000000000000003 | 0.00015079429416778453 | 0.00238061001234043 | 1.599999958784593 | 117.89725199393588 | 221.29932539996844 | 224.66704200019194 | 165 | no | - |
| 50 | 45 | 2.25 | - | success | no | nan | 3.141532095043726 | 0.16298241080750858 | 0.8870635135152279 | 102.98045329118061 | 104.93196455005318 | 186.86095799989744 | 340 | no | - |
| 50 | 50 | 2.5 | - | success | yes | 3.6 | 7.56955614879087e-05 | 0.00011643854600342566 | 1.5999979322109614 | 192.11480384212223 | 277.33754150006007 | 280.94720800004325 | 171 | no | - |
| 50 | 55 | 2.75 | - | success | no | nan | 3.1328154183461607 | 5.9662912432373565 | 1.5999998650171456 | 124.06538378529872 | 130.93342535005377 | 155.41570799996407 | 340 | no | - |
| 50 | 60 | 3.0 | - | success | no | nan | 3.0740866325087044 | 6.975283662175913 | 1.5999999611774598 | 138.68330736764244 | 148.14947534999874 | 303.0190000001767 | 340 | no | - |
| 50 | 65 | 3.25 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 70 | 3.5 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 50 | 75 | 3.75 | - | success | yes | 6.1000000000000005 | 8.183129088755925e-05 | 0.00011820935979836027 | 1.5999999997139533 | 285.57742097285063 | 438.17137499991077 | 763.1717919998664 | 221 | no | - |
| 60 | 5 | 0.3 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 10 | 0.6 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 15 | 0.8999999999999999 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 20 | 1.2 | - | success | yes | 5.04 | 0.0005125591636787418 | 0.0006538383182854929 | 1.4347343781802662 | 40.58160772289618 | 73.79932300000291 | 90.6395419999626 | 13 | no | - |
| 60 | 25 | 1.5 | - | success | yes | 2.82 | 5.401555773000056e-06 | 9.228403271940933e-06 | 1.1802510109165254 | 50.60690924806154 | 71.85388319999218 | 124.70283300012852 | 12 | no | - |
| 60 | 30 | 1.7999999999999998 | - | success | yes | 3.54 | 1.8669486441683534e-05 | 5.5128606811280326e-05 | 0.8241323157475069 | 64.0761583900754 | 84.6115419999478 | 188.92008300008456 | 41 | no | - |
| 60 | 35 | 2.1 | - | success | yes | 3.3 | 9.838416486530283e-05 | 0.0009061880556866526 | 1.553231472138007 | 126.14952743065992 | 228.31082480006438 | 287.5072500000897 | 137 | no | - |
| 60 | 40 | 2.4 | - | success | yes | 3.96 | 7.265394256900884e-05 | 0.0005387766860143225 | 1.5999999601245969 | 159.59935834460006 | 237.8070148000802 | 269.7273750000022 | 148 | no | - |
| 60 | 45 | 2.6999999999999997 | - | success | yes | 4.8 | 0.0001322687533518559 | 0.00044848292739717467 | 1.4968478938238026 | 170.35061212964644 | 256.5338148998876 | 276.119792000145 | 162 | no | - |
| 60 | 50 | 3.0 | - | success | yes | 5.52 | 7.188308427397688e-05 | 5.5562445475801505e-05 | 1.4130836158040154 | 185.94000927586472 | 279.60055184995554 | 291.06575000014345 | 174 | no | - |
| 60 | 55 | 3.3 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 60 | 60 | 3.5999999999999996 | - | success | yes | 5.88 | 8.448133950357074e-05 | 5.703325805662051e-05 | 1.5999999535420948 | 203.3622328611096 | 337.8166848001456 | 366.4755419999892 | 180 | no | - |
| 60 | 65 | 3.9 | - | success | yes | 6.3 | 8.161830022244435e-05 | 5.850270394034698e-05 | 1.5999961938860339 | 243.50928295187254 | 393.8208667000025 | 521.4588750000075 | 187 | no | - |
| 60 | 70 | 4.2 | - | success | yes | 7.319999999999999 | 7.215041682432136e-05 | 0.0002878273773715136 | 1.5999999997361944 | 368.49649571569347 | 609.5948848999342 | 640.7992089998515 | 204 | no | - |
| 60 | 75 | 4.5 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 5 | 0.35000000000000003 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 10 | 0.7000000000000001 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 15 | 1.05 | - | success | yes | 12.39 | 0.0003831123950309206 | 0.00014352788838218765 | 1.3316212337171238 | 26.85472300405485 | 30.02539199992497 | 48.31129099989084 | 0 | yes | - |
| 70 | 20 | 1.4000000000000001 | - | success | yes | 3.6400000000000006 | 4.894382801534979e-06 | 9.281792348225793e-06 | 1.2141918349898169 | 46.443763286885364 | 67.63710864985342 | 227.11379199995463 | 5 | no | - |
| 70 | 25 | 1.7500000000000002 | - | success | yes | 3.1500000000000004 | 8.329299552781845e-06 | 2.9342037431961435e-05 | 0.9447334615846795 | 51.503005799994476 | 71.43733760001395 | 102.03629200009345 | 7 | no | - |
| 70 | 30 | 2.1 | - | success | yes | 4.0600000000000005 | 4.743382364128702e-05 | 0.00040398480245665866 | 1.5616467596528294 | 108.50834962498723 | 183.04207499999166 | 190.65695799986315 | 78 | no | - |
| 70 | 35 | 2.45 | - | success | yes | 3.9200000000000004 | 8.094492327223766e-05 | 0.00021308922813091422 | 1.599999999582713 | 136.77029926190613 | 209.03280200002428 | 226.6355830001885 | 116 | no | - |
| 70 | 40 | 2.8000000000000003 | - | success | yes | 5.040000000000001 | 6.876356427805705e-05 | 0.00019154932381464448 | 1.5999989635574396 | 187.96460532395082 | 296.24646460015356 | 305.7385840002098 | 142 | no | - |
| 70 | 45 | 3.1500000000000004 | - | success | yes | 5.53 | 7.474304327191426e-05 | 5.495441210594524e-05 | 1.5445932249073597 | 223.99953409397762 | 402.8994331999456 | 544.7416249999151 | 149 | no | - |
| 70 | 50 | 3.5000000000000004 | - | success | yes | 6.370000000000001 | 0.00016208205261804856 | 0.00016140990248376185 | 1.5999999995631367 | 234.99382974534836 | 431.0262089998105 | 577.4162499997146 | 161 | no | - |
| 70 | 55 | 3.8500000000000005 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 60 | 4.2 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 65 | 4.550000000000001 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 70 | 70 | 4.9 | - | success | no | nan | 3.1270537143749206 | 9.96844654563577 | 1.5999999997736496 | 317.16072356762464 | 633.379750649965 | 711.4007089999177 | 340 | no | - |
| 70 | 75 | 5.250000000000001 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 5 | 0.4 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 10 | 0.8 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 15 | 1.2 | - | success | yes | 4.0 | 0.0003871659312232945 | 0.00021513538450436293 | 1.3335670144179719 | 52.44173572073369 | 95.33345849990837 | 344.0758339997956 | 10 | no | - |
| 80 | 20 | 1.6 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 25 | 2.0 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 30 | 2.4 | - | success | yes | 4.16 | 6.383484899528624e-05 | 0.000269825268734345 | 1.5203140174217755 | 170.97453615930232 | 290.53689959991965 | 481.33595799981777 | 108 | no | - |
| 80 | 35 | 2.8000000000000003 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 40 | 3.2 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 45 | 3.6 | - | success | yes | 5.92 | 8.287050185113671e-05 | 6.225576382881887e-05 | 1.5999999983228321 | 256.34706758517626 | 528.4963873998094 | 1141.7389580001327 | 135 | no | - |
| 80 | 50 | 4.0 | - | success | yes | 9.92 | 8.291634536459135e-05 | 0.00017397303835410617 | 1.5999999996419039 | 365.46764711350545 | 824.589833400114 | 1116.4543340000819 | 185 | no | - |
| 80 | 55 | 4.4 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 60 | 4.8 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 65 | 5.2 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 70 | 5.6000000000000005 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 80 | 75 | 6.0 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 5 | 0.44999999999999996 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 10 | 0.8999999999999999 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 15 | 1.3499999999999999 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 20 | 1.7999999999999998 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 25 | 2.25 | - | success | yes | 3.69 | 4.662802006958389e-05 | 0.00013866991841804402 | 1.5027743162036595 | 103.57849651041325 | 176.75726024981486 | 188.35887500017634 | 44 | no | - |
| 90 | 30 | 2.6999999999999997 | - | failed | no | nan | nan | nan | nan | nan | nan | nan | -1 | no | acados solver failed with status 4. |
| 90 | 35 | 3.15 | - | success | yes | 5.31 | 5.62800168762139e-05 | 4.641137818931686e-05 | 1.5948342123606527 | 156.41283993859122 | 249.65988575024767 | 255.13904199988247 | 98 | no | - |
| 90 | 40 | 3.5999999999999996 | - | success | yes | 5.85 | 6.917447761367184e-05 | 6.108110344414113e-05 | 1.5999999618121852 | 191.88402294167494 | 408.27062944988484 | 438.17941699990115 | 120 | no | - |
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
| 100 | 20 | 2.0 | - | success | yes | 3.7 | 2.1510401599171275e-05 | 4.2817675641476875e-05 | 1.4794157011606222 | 60.64719625581791 | 95.7258749998573 | 191.70441599999322 | 4 | no | - |
| 100 | 25 | 2.5 | - | success | yes | 4.3 | 4.198343313177028e-05 | 0.00017817314371207916 | 1.5998660460572813 | 95.5315960108504 | 156.29870204975305 | 162.81662499977756 | 39 | no | - |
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
