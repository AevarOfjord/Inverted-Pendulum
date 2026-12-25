# Building The Rig

The design and what to expect are in the [overview](README.md). When the rig is built, continue with the [bring-up](bring_up.md).

**Nobody has built or tested this.** Everything here comes from drawings, data sheets and simulation. Have someone with mechanical and electrical experience check it before you power it. The [3D model](https://claude.ai/artifact/JGeDnUnb5A3eausoBoTus9) shows every part and screw in place (private until its owner shares it).

## Safety

- **Build one to three links from this plan. Do not build four or five yet.** Their controller works in simulation, but the track, the first shafts and the bearings are not strong enough for the falls. See [below](#what-four-and-five-links-still-need).
- **The links swing fast and fall hard after every try.** Five falling links can pull on the first joint with several hundred newtons. Nobody stands in the plane of the links or within their reach. Build a fixed screen of 5 mm clear polycarbonate across the front and both ends of the swing area, on its own frame, before the first swing-up. It is not in the 3D model or the prices. Wire a switch on its door in series with the emergency stop button, so that opening it stops the motor. Wear eye protection.
- **The belt can pull in fingers.** The end plates cover only the outer half of each pulley. The side where the belt runs in is open. Keep it behind the screen, and keep hands off the track while the motor has power.
- **The emergency stop cuts the motor, but the cart coasts** until the foam buffers stop it. At full speed the buffers cannot save the printed cart body. The microcontroller has to stop the cart before that.
- **The rig hangs on a wall.** Screw it into wooden studs or use anchors made for your wall. Do not use drywall anchors.
- **Lithium cells** ride on the links. Use cells with a protection circuit, take them off to charge them, hold each one with a strap, and replace any that is dented or swollen.
- **Mains voltage:** buy an enclosed power supply with a UL or ETL mark and a mains socket of its own, so that you do not wire mains yourself. Connect its earth to the aluminium beam. Unplug it before you touch the wiring.
- The limits in the microcontroller are not a certified safety system.

## Choose The Number Of Links First

Only the links change. The track, cart drive, electronics and software are the same for every count.

| Links | Link ends and cart body | Free height | Free width |
| ---: | --- | ---: | ---: |
| 1 | printed | 0.8 m | 3.6 m |
| 2 | printed | 1.4 m | 4.2 m |
| 3 | printed | 2.0 m | 4.7 m |
| 4 | aluminium | 2.6 m | 5.2 m |
| 5 | aluminium | 3.2 m | 5.7 m |

The height is centered on the first joint, because the links reach as far up as down. The width covers the links at both ends of the track.

**Start with one link, even if you want three.** Each added link uses the same parts again.

**Why aluminium from four links on?** Balancing pulls on the joints with about 40 N. The fall after a try is what breaks things. In simulated falls, three links pulled with up to 170 N, four with up to 445 N and five with up to 930 N, and the longer chain also bends the first joint sideways. The printed ends failed a strength estimate for five links by a factor of about ten. The aluminium ones passed.

### What Four And Five Links Still Need

The aluminium parts passed, but the bought parts around them did not. These are hand calculations for the worst simulated fall:

| | 3 links | 4 links | 5 links | Good for about |
| --- | ---: | ---: | ---: | ---: |
| Load on each bearing of joint 1 | 0.9 kN | 2.6 kN | 5.3 kN | 2 kN |
| Bending stress in shaft 1 | 143 MPa | 438 MPa | 896 MPa | depends on the steel |
| Pull on each M3 rail screw, if five share it | 0.5 kN | 1.5 kN | 3.1 kN | 2.9 kN, slot nuts less |

A second rail in the lower slot of the beam, and larger shafts and bearings at the first joints, would be the way to solve this. Both change the moving weight, so the strength, the swing-ups and the results would have to be checked again. That has not been done.

## Parts To Buy

US prices were read on 2026-12-24 or 2026-12-25 where a link is given. The rest are estimates, marked *est.* Tax and shipping come on top.

### Once, For Any Number Of Links

| Part | Choice | Price |
| --- | --- | ---: |
| Motor and driver | [ODrive S1 and M8325s kit](https://shop.odriverobotics.com/products/s1-and-m8325s-start-kit). It was sold out in the US shop | $314 |
| Brake resistor | for the ODrive, 2 Ω, 50 W | $19 |
| Motor sensor | [ODrive OA1](https://shop.odriverobotics.com/products/odrive-rs485-magnetic-encoder) with cable. Also sold out in the US | $39 |
| Microcontroller | [Teensy 4.1](https://www.sparkfun.com/teensy-4-1.html) | $31.50 |
| Radio receiver | one Seeed XIAO nRF52840, [3 for $25.90](https://www.seeedstudio.com/Seeed-Studio-XIAO-nRF52840-3PCS-p-5921.html) | $9 |
| Beam | 40 x 80 mm extrusion, slot 8: two of 1610 mm | $90 *est.* |
| Wall mounts | 40 x 40 mm extrusion, slot 8: four of 340 mm and eight of 100 mm | $50 *est.* |
| Corner brackets | 26 cast brackets 40 x 40 mm, slot 8, with M8 x 16 screws and slot nuts | $60 *est.* |
| Rail | MGN15: two of 1400 mm, made to be joined, and two MGN15H carriages | $160 *est.* |
| Belt | HTD 5M, **25 mm wide, steel cords**, open, 6.7 m. [Zoro](https://www.zoro.com/megadyne-timing-belt-chloroprene-polymer-neoprene-5-mm-pitch-l5m-25us-l5m-25us/i/G011082795/) asks $16.29, apparently per foot, which makes about $360. Look for a cheaper seller | $100 to $360 |
| Buffers | two soft foam buffers, 40 x 80 mm, M8, cellular polyurethane | $20 *est.* |
| Idler bearings | two 608-ZZ | $3 *est.* |
| Joint 1 | the parts for one joint, below | |
| Power supply | 24 V, 25 A, enclosed, UL or ETL listed, with a mains socket | $50 *est.* |
| Stop chain | stop button with two normally closed contacts, 24 V contactor for 40 A DC, 25 A fuse, two normally closed roller switches | $60 *est.* |
| Signals | 3.3 V CAN transceiver, USB isolator for 480 Mbit/s, shielded cable | $50 *est.* |
| Mounting board | plywood, 700 x 300 x 12 mm | $15 *est.* |
| Screws, slot nuts, heat-set inserts | M2.5 to M8, wall screws 8 x 90 mm. The 3D model lists each size | $70 *est.* |
| Filament | 3 kg PETG | $50 *est.* |

### For Every Link

| Part | Choice | Price |
| --- | --- | ---: |
| Joint sensor | MT6835 board, 21 bit, SPI, with a 10 x 2.5 mm magnet magnetized across its diameter, for example [this one](https://www.walmart.com/ip/Misright-High-Precise-Magnetic-Encoders-Module-21Bit-Resolution-PWM-SPI-Compactly/19051069249). It was out of stock | $12.49 |
| Radio board | Seeed XIAO nRF52840 | $9 |
| Battery | 3.7 V lithium polymer cell, 250 mAh, size 502030, with protection | $6 *est.* |
| Bearings | two 6000-ZZ (10 x 26 x 8 mm) | $4 *est.* |
| Shaft | 10 mm h6, **hardened**, 48 mm long | $8 *est.* |
| Hub | [goBILDA 1301-0016-0010](https://www.gobilda.com/1301-series-clamping-hub-10mm-bore/), 10 mm bore | $6.99 |
| Collar and shims | DIN 705 A10 collar, two 10 x 16 x 1 mm shims | $3 *est.* |
| Tube | 6061-T6 aluminium, 3/4 in outside, 0.049 in wall, 260 mm | $4 *est.* |

That is roughly **$1,300 to $1,600 for one link**, and about **$55 for each further link**.

**For four or five links** (not ready to build, see above), the plan is three or four metal `upper_end` and `lower_end` in 7075-T6 aluminium and one metal `cart_body` in 6061-T6 from an online machining service. We guess $400 to $900. The STEP files are in [`hardware/metal/`](../../hardware/metal).

### Confirm Before You Order

1. **Hub:** only its bore and hole pattern are published. Measure it before you print or order `upper_end`.
2. **Sensor and radio boards:** measure their outline and holes. Boards sold under the same name differ.
3. **Motor:** we assumed four M3 holes on a 31 mm circle on its turning face.
4. **Rail:** ask for two pieces with matched ends. Join them over the middle of one beam, not where the beams meet.
5. **OA1:** its outline in the model is a guess. Print `sensor_holder` last.

## Printed Parts

The files in [`hardware/printed/`](../../hardware/printed) are for a **Bambu Lab A1** with a 0.4 mm nozzle and PETG. The A1 mini is too small. PLA is the wrong choice, because it creeps and softens near a warm motor. **Walls and infill are part of the strength estimate.**

| File | How many, for N links | Walls | Infill | Supports |
| --- | --- | ---: | ---: | --- |
| `cart_body` | 1, for up to three links | 8 | 75% | |
| `upper_end` | N - 1, for up to three links | 8 | 80% | yes |
| `lower_end` | N - 1, for up to three links | 8 | 80% | yes |
| `upper_end_tip` | 1 | 8 | 80% | yes |
| `tip_end` | 1 | 4 | 40% | |
| `pod` | N - 1, only for four and five links | 3 | 20% | |
| `inner_spacer`, `outer_spacer`, `sensor_cap` | N of each | 4 | 100% | |
| `motor_bracket` | 1 | 9 | 80% | yes |
| `drive_pulley`, `idler_pulley` | 1 of each | 6 | 60% | |
| `end_plate`, `end_plate_mirrored`, `idler_back` | 1 of each | 5 | 40% | |
| `belt_clamp` | 1 | 5 | 60% | |
| `belt_clamp_plate` | 1 | 4 | 60% | |
| `sensor_holder` | 1 | 4 | 60% | |
| `switch_holder` | 2 | 4 | 100% | |
| `receiver_box` | 1 | 3 | 30% | |

Keep each part in the position it has in the file. The layers then lie along the largest loads. The motor bracket and the cart body take about 0.75 kg of filament each.

Print `lower_end` once first and try a bearing in it. It should slide in with firm thumb pressure. If not, change `seat_d` in the 3D model.

`upper_end`, `lower_end` and `cart_body` are only for one to three links. With metal ends, print one `pod` for every link but the last. It carries the radio board and battery that are built into the printed `lower_end`.

## Prepare The Bearings

**This matters more than any other detail for five links.** The grease in new bearings causes most of their friction. In an earlier simulation of five links, removing the joint friction raised the successes from 7 to 13 of 18.

1. Remove the shields of the 6000 bearings, wash out the grease with a solvent outdoors, and let them dry.
2. Add one drop of light machine oil.
3. A link should swing for minutes. The [bring-up](bring_up.md#4-measure) measures the friction. The goal is 0.00025 N m or less.

Do not do this to the idler bearings.

## Assembly

1. Melt in the heat-set inserts. Do not use a screw that turns its insert.
2. Fix the four 340 mm wall bars to studs at ±406 mm and ±1219 mm from the middle, two wall screws each. This fits studs that are 16 in apart. For other walls, move the bars, but keep the motor's room behind the right end of the beam free.
3. Bolt the 100 mm arms and both beams to them. The beams meet in the middle. Level them within 1 mm over the whole length.
4. Screw both rails into the slot 20 mm below the top edge. Push the joint together, and align with a straight edge while a carriage slides over it. You should not feel the joint.
5. Fit the cart body on both carriages with all eight M3 screws.
6. **Joint 1:** slide the two bearings with the spacers and the collar into the cart body. Push the shaft through, with the magnet glued to its rear end. The magnet must sit within 0.2 mm of the shaft's center. Close with the sensor cap. The sensor chip sits about 1 mm behind the magnet.
7. **Links:** put a tube in its two ends, use the holes in the ends to guide a 3 mm drill, and bolt it with M3 screws and lock nuts. Every link but the last gets a `lower_end`. The last one gets the `tip_end`. **Do not add weight to the tip.** It makes the chain harder to balance.
8. Fit bearings, sensor, radio board and battery into every `lower_end` as in step 6. Hold the battery and the board with a tight strap around the part. Line metal pockets with insulating film first, because bare metal can short the battery.
9. Clamp each link's hub on the shaft of the joint before it, and tighten the collar behind the front bearing, so that the shaft cannot slide out. Put medium threadlocker on both screws, tighten them to the makers' torque, mark them with a paint line, and check the marks before every run. Each link swings in front of the one before.
10. Bolt the motor bracket to the right end and both idler plates to the left end. The idler bolt must be held by **both** plates.
11. Clamp the belt with its teeth in the grooves. Slide the idler until each strand pulls with about 100 N. A free strand of length L (m) then hums at `sqrt(100 / belt mass per meter) / (2 L)` Hz.
12. Mount the buffers so that the cart touches them at ±1300 mm. Each limit switch must open at ±1250 mm and stay open until the buffer.
13. Put the stop button in front of the screen, at least 1.5 m from the wall, where the person running the rig stands. Do not hang it beside the track, because the links swing in that plane.

## Wiring

Nothing on the cart or the links needs a cable. Each joint has its own battery and radio.

| From | To |
| --- | --- |
| Teensy 0 (RX), 1 (TX) | receiver board TX (D6), RX (D7) |
| Teensy 3.3 V, GND | receiver board 3V3, GND |
| Teensy 4 | second stop button contact, to ground (closed is safe) |
| Teensy 5, 6 | limit switches at the -x and +x end, normally closed, to ground |
| Teensy 22, 23 | CAN transceiver TX, RX |
| Teensy USB | isolator, then the computer |
| Joint board 3V3, GND | sensor VDD, GND |
| Joint board D7, D8, D9, D10 | sensor CS, SCK, MISO, MOSI |
| Joint board D1 | sensor CAL_EN |
| Joint board BAT+, BAT- | battery, through a small switch |

- **Motor power:** 24 V supply, fuse, contactor, ODrive. The first stop button contact feeds the contactor coil, with a flyback diode across the coil. A broken wire then also stops the motor.
- **Motor power wires:** 10 AWG copper from the supply to the ODrive and the motor.
- **Brake resistor:** connect it to the ODrive and mount it on the aluminium beam, at least 100 mm from plywood, plastic and cables. It gets hot. It is not in the 3D model.
- **CAN:** twisted pair at 1 Mbit/s, with 120 Ω at both ends and a shared ground wire.
- **OA1:** to the RS485 port of the ODrive.
- Keep motor wires short and away from the receiver board.

## Motor Controller Settings

Install the maker's tool with `pip install odrive`, connect the ODrive by USB, and follow the [kit guide](https://docs.odriverobotics.com/v/latest/guides/s1-kit.html) to calibrate the motor **without the belt**. Then set:

```python
odrv0.config.brake_resistor0.resistance = 2.0
odrv0.config.brake_resistor0.enable = True
odrv0.config.dc_bus_overvoltage_trip_level = 30
odrv0.config.dc_max_positive_current = 25           # not above the power supply's rating
odrv0.axis0.config.motor.current_soft_max = 45      # A; 80 N needs about 31 A, 100 N about 39 A
odrv0.axis0.controller.config.enable_torque_mode_vel_limit = True
odrv0.axis0.controller.config.vel_limit = 30        # turns/s, 6 m/s at the cart
odrv0.axis0.controller.config.vel_gain = 0.4        # N m per turn/s; lower values cut torque at high speed
odrv0.axis0.config.can.node_id = 0
odrv0.axis0.config.can.heartbeat_msg_rate_ms = 10
odrv0.axis0.config.can.encoder_msg_rate_ms = 1
odrv0.can.config.baud_rate = 1000000
odrv0.axis0.config.watchdog_timeout = 0.05          # s without a torque message
odrv0.axis0.config.enable_watchdog = True           # last: it trips until the Teensy runs
odrv0.save_configuration()
```

We found most of these names in the ODrive manual, but could not confirm `heartbeat_msg_rate_ms`, `encoder_msg_rate_ms`, `baud_rate` and `watchdog_timeout` there. If a name is refused, look it up in the [reference](https://docs.odriverobotics.com/v/latest/fibre_types/com_odriverobotics_ODrive.html) and do not skip it, least of all the watchdog. The ODrive's own ENABLE pin is [not an emergency stop](https://docs.odriverobotics.com/v/latest/manual/hardware-config.html), so it does not replace the contactor.

The motor sensor is the OA1: set `rs485_encoder_group0.config.mode` to `Rs485EncoderMode.ODRIVE_OA1` and select it as commutation and load encoder, as the [OA1 page](https://docs.odriverobotics.com/v/latest/hardware/oa1-datasheet.html) describes. **Also set the motor temperature limit to about 60 °C.** It is not in the list above, because we could not confirm its name. Do not skip it: the printed bracket softens near 80 °C.

## Programs For The Boards

Install the Arduino IDE.

1. **Teensy:** add [Teensyduino](https://www.pjrc.com/teensy/teensyduino.html), open `hardware/firmware/pendulum_rig/pendulum_rig.ino` and upload it.
2. **Radio boards:** add Seeed's nRF52 boards, open `hardware/firmware/joint_radio/joint_radio.ino`, set `ROLE` for each board, and upload it. The receiver is `RECEIVER`. The joint at the cart is 0, the next one 1, and so on.
3. **Calibrate each joint sensor once.** Connect its board by USB, turn the shaft steadily with a drill at 400 to 800 turns per minute, and send `c` in the serial monitor. The sensor then corrects its own error. Without this, the errors are far too large for four or five links.

The safety logic, the radio messages and the averaging are tested on a computer. The code that touches the pins and the radio has only been checked for syntax. Expect to fix small things there.
