# Building The Rig

The design and what to expect are in the [overview](README.md). When the rig is built, continue with the [bring-up](bring_up.md).

**Nobody has built or tested this.** Everything here comes from drawings, data sheets and simulation. Have someone with mechanical and electrical experience check it before you power it. The 3D models show the machine with its screws in place, but not the screen, its door lock, the stop button or the wires. **You need those too before the motor gets power.** There are two models: the [printed build](https://claude.ai/artifact/1qeLeFypwh9x5dsw4ZH4xb) for one to three links, and the [metal build](https://claude.ai/artifact/JGeDnUnb5A3eausoBoTus9) for four and five (private until their owner shares them).

## Safety

- **Build one to three links with the printed parts. Four and five need the [metal build](#the-metal-build-for-four-and-five-links).** Never hang a fourth link on printed ends.
- **The links swing fast and fall hard after every try.** Five falling links can pull on the first joint with several hundred newtons. Nobody stands in the plane of the links or within their reach. Build the [screen](#the-screen) before the first swing-up, and wear eye protection behind it too.
- **Stopping the motor does not stop the links.** They turn almost without friction and can swing hard for minutes. **Keep the screen closed until every link hangs still.** The program tells you when. Then unplug the 24 V supply and hold the cart to the beam with a clamp before you touch anything.
- **The belt can pull in fingers.** A rim around each pulley leaves only two slots for the belt. The long strands between them are open. Keep hands off the track while the motor has power.
- **The emergency stop brakes first and cuts the power half a second later.** The microcontroller brakes, and a relay cuts the power whatever the microcontroller does. If the microcontroller has failed, the cart coasts into the foam buffers. At full speed they may not save the cart.
- **The rig hangs on a wall.** Screw it into wooden studs or use anchors made for your wall. Do not use drywall anchors.
- **Lithium cells** ride on the links. Use cells with a protection circuit, take them off to charge them, keep each one behind its screwed cover, and replace any that is dented or swollen.
- **Mains voltage:** the power supply has open mains terminals. Have an electrician mount it in a closed, earthed metal box with a fused mains inlet. Connect the box's earth to the aluminium beam. Unplug it before you touch the wiring.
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

The height is centered on the first joint, because the links reach as far up as down. **Hang the rig so that the first joint is 1.1 m above the floor for one to three links, 1.4 m for four and 1.7 m for five.** Check that the ceiling is high enough. The width covers the links at both ends of the track.

**Start with one link, even if you want five.** Each added link uses the same parts again.

## The Metal Build For Four And Five Links

Balancing pulls on the joints with about 40 N. The fall after a try is what breaks things. In the worst simulated falls, three links pulled on the first joint with 170 N, four with 430 N and five with 980 N. The longer chain also bends the first joints sideways, because each link swings in front of the one before.

The metal build differs from the printed one in this:

| | One to three links | Four links | Five links |
| --- | --- | --- | --- |
| Rails | one, in the upper slot of the beam | **two**, 40 mm apart | **two** |
| Cart body and link ends | printed | aluminium | aluminium |
| Shafts and pairs of bearings, from the cart outwards | 10 mm, 6000 at every joint | 15 mm, 6202<br>12 mm, 6201<br>10 mm, 6000<br>10 mm, 6000 | 17 mm, 6203<br>15 mm, 6202<br>12 mm, 6201<br>10 mm, 6000<br>10 mm, 6000 |
| Link on its shaft | bought hub and collar | the link end clamps the shaft, and a washer screwed to the shaft's end keeps it on | the same |

**The metal parts are numbered as in a build with five links. Four links use links 2 to 5** on a cart body with a smaller bearing seat. For the fifth link, add link 1 at the cart and change the cart body. Link 1 is so heavy that four links work better without it: in a first test with 24 tries, 19 worked with it and 22 without.

Hand calculations for the worst simulated falls of five links:

| | Joint 1 | Joint 2 | Joint 3 | Joint 4 |
| --- | ---: | ---: | ---: | ---: |
| Largest bending moment | 100 N m | 65 N m | 37 N m | 16 N m |
| Load on the front bearing | 3.3 kN | 3.0 kN | 2.3 kN | 1.3 kN |
| [Static rating](https://www.fbj-bearings.com/pdf_bearings_table/Deep%20Groove%20Ball%20Bearings.pdf) of the bearing | 4.75 kN | 3.75 kN | 3.10 kN | 1.96 kN |
| Bending stress in the shaft, which yields at about 655 MPa | 220 MPa | 210 MPa | 240 MPa | 180 MPa |

With four links, joint 2 sits at the cart and gets 46 N m at most. The rails take the tilting as about 1.2 kN on each rail screw at most. A steel M3 screw of class 12.9 is good for about 2.9 kN, but a slot nut holds less. Buy steel slot nuts made for M3, and check them after the first falls.

The margin of the bearings is small, 1.3 to 1.5 times. Hard falls may dent them over time. Feel for rough spots after every session, and replace bearings that click.

You can start with the printed build and change to the metal one later. The beam, belt, motor, electronics and sensors stay.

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
| Beam splice | steel flat bar 6 mm (1/4 in), 300 mm long: one 80 mm wide, one 40 mm wide, with twelve M8 x 16 screws and slot nuts | $25 *est.* |
| Wall mounts | 40 x 40 mm extrusion, slot 8: four of 340 mm and eight of 100 mm | $50 *est.* |
| Corner brackets | 26 cast brackets 40 x 40 mm, slot 8, with M8 x 16 screws and slot nuts | $60 *est.* |
| Rail | MGN15: one of 1640 mm and one of 1240 mm, with ends made to be joined, and two MGN15H carriages. Four and five links also need one of 1600 mm, one of 1200 mm and two more carriages | $160 *est.* |
| Belt | HTD 5M, **25 mm wide, steel cords**, open, 6.7 m. [Zoro](https://www.zoro.com/megadyne-timing-belt-chloroprene-polymer-neoprene-5-mm-pitch-l5m-25us-l5m-25us/i/G011082795/) asks $16.29, apparently per foot, which makes about $360. Look for a cheaper seller | $100 to $360 |
| Buffers | two soft foam buffers, 40 mm thick, M8, cellular polyurethane: 80 mm long for the printed cart, 60 mm for the metal one | $20 *est.* |
| Idler bearings | two 608-ZZ | $3 *est.* |
| Joint 1 | the parts for one joint, below | |
| Power supply | 24 V, 25 A from a known maker, such as the [Mean Well PSP-600-24](https://uk.rs-online.com/web/p/switching-power-supplies/6448278) | $150 *est.* |
| Mains box | closed metal box with a fused mains inlet, vents and strain relief, fitted by an electrician | $60 *est.*, plus the work |
| Stop chain | stop button with two normally closed contacts, 24 V contactor for 40 A DC, 25 A fuse, two normally closed roller switches, a 90 °C thermostat for the brake resistor | $60 *est.* |
| Stop delay | 24 V off-delay relay, set to 0.5 s, with a contact for the contactor's coil | $25 *est.* |
| Door lock | 24 V safety switch with guard locking, power to release, escape release, two contacts for "closed and locked", and a timer relay of 10 minutes or more | $150 *est.* |
| Signals | 3.3 V CAN transceiver, USB isolator for 480 Mbit/s, shielded cable | $50 *est.* |
| Mounting board | plywood, 700 x 300 x 12 mm | $15 *est.* |
| Screws, slot nuts, heat-set inserts | M2.5 to M8, wall screws 8 x 90 mm. The 3D models list each size | $70 *est.* |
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

That is roughly **$1,600 to $1,950 for one link**, and about **$55 for each further link**.

**For four and five links**, also order from an online machining service. We guess $700 to $1,500 for a set. The STEP files are in [`hardware/metal/`](../../hardware/metal).

| Parts | Material | Four links | Five links |
| --- | --- | ---: | ---: |
| `cart_body_four` | 6061-T6 | 1 | |
| `cart_body` | 6061-T6 | | 1 |
| `upper_1`, `lower_1` | 7075-T6 | | 1 of each |
| `upper_2`, `lower_2` | 7075-T6 | 1 of each | 1 of each |
| `upper_3` | 7075-T6 | 1 | 1 |
| `lower_3`, for links 3 and 4 | 7075-T6 | 2 | 2 |
| `upper_4`, for links 4 and 5 | 7075-T6 | 2 | 2 |
| `shaft_1` | 4140, hardened and tempered | | 1 |
| `shaft_2`, `shaft_3` | 4140, hardened and tempered | 1 of each | 1 of each |
| `shaft_4`, for links 4 and 5 | 4140, hardened and tempered | 2 | 2 |

Ask for M4 threads in the 3.3 mm holes of the `upper` parts, M3 in the two 2.5 mm holes of the cart body, M5 in the ends of shafts 1 to 3 and M4 in shaft 4. Bearing seats and shafts should fit the bearings with light finger pressure.

Buy with them: the bearings in the table above, DIN 471 retaining rings for 17, 15, 12 and 10 mm, washers for the shaft ends, and tube for link 1 of 1 in with 0.065 in wall, for link 2 of 3/4 in with 0.065 in wall. The other links use the 0.049 in tube. All tubes but the last are 256 mm long, the last 260 mm. The hubs and collars are not needed.

### Confirm Before You Order

1. **Hub:** only its bore and hole pattern are published. Measure it before you print or order `upper_end`.
2. **Sensor and radio boards:** measure their outline and holes. Boards sold under the same name differ.
3. **Motor:** we assumed four M3 holes on a 31 mm circle on its turning face.
4. **Rail:** ask for pieces with matched ends. The upper rail is joined 200 mm to the right of the middle and the lower one 200 mm to the left, so that no rail joint sits where the beams meet.
5. **OA1:** its outline in the model is a guess. Print `sensor_holder` last.

## Printed Parts

The files in [`hardware/printed/`](../../hardware/printed) are for a **Bambu Lab A1** with a 0.4 mm nozzle and PETG. The A1 mini is too small. PLA is the wrong choice, because it creeps and softens near a warm motor. **Walls and infill are part of the strength estimate.**

| File | How many, for N links | Walls | Infill | Supports |
| --- | --- | ---: | ---: | --- |
| `cart_body` | 1 | 8 | 75% | |
| `upper_end` | N - 1 | 8 | 80% | yes |
| `lower_end` | N - 1 | 8 | 80% | yes |
| `upper_end_tip` | 1 | 8 | 80% | yes |
| `tip_end` | 1 | 4 | 40% | |
| `link_cover` | N - 1 | 3 | 100% | |
| `cart_cover` | 2 | 3 | 100% | |
| `inner_spacer`, `outer_spacer`, `sensor_cap` | N of each | 4 | 100% | |
| `motor_bracket` | 1 | 9 | 80% | yes |
| `drive_pulley`, `idler_pulley` | 1 of each | 6 | 60% | |
| `end_plate`, `end_plate_mirrored`, `idler_back` | 1 of each | 5 | 40% | |
| `belt_clamp` | 1 | 5 | 60% | |
| `belt_clamp_plate` | 1 | 4 | 60% | |
| `sensor_holder` | 1 | 4 | 60% | |
| `switch_holder` | 2 | 4 | 100% | |
| `receiver_box` | 1 | 3 | 30% | |

**Four and five links** use the folder [`four_and_five/`](../../hardware/printed/four_and_five) instead of `cart_body`, `upper_end`, `lower_end`, `upper_end_tip`, `link_cover`, `cart_cover`, the spacers and `sensor_cap`:

| File | How many | Walls | Infill |
| --- | --- | ---: | ---: |
| `sensor_cap_1` to `_4`, `outer_spacer_1` to `_4`, `inner_spacer_1` to `_4` | one for the joint at the top of each link. Link 5 uses number 4. Four links do not need number 1 | 4 | 100% |
| `battery_holder_link_1` and its cover | 1, only for five links | 3 | 30% and 100% |
| `battery_holder` and its cover | one for every other link but the last | 3 | 30% and 100% |
| `cart_battery_box` and its cover | 1 | 3 | 30% and 100% |

Keep each part in the position it has in the file. The layers then lie along the largest loads. The motor bracket and the cart body take about 0.75 kg of filament each.

Print `lower_end` once first and try a bearing in it. It should slide in with firm thumb pressure. If not, change `seat_d` in the 3D model.

## Prepare The Bearings

**This matters more than any other detail for five links.** The grease in new bearings causes most of their friction. In an earlier simulation of five links, removing the joint friction raised the successes from 7 to 13 of 18.

1. Remove the shields of the 6000 bearings, wash out the grease with a solvent outdoors, and let them dry.
2. Add one drop of light machine oil.
3. A link should swing for minutes. The [bring-up](bring_up.md#4-measure) measures the friction. The goal is 0.00025 N m or less.

Do not do this to the idler bearings.

## Assembly

1. Melt in the heat-set inserts. Do not use a screw that turns its insert.
2. Fix the four 340 mm wall bars to studs at ±406 mm and ±1219 mm from the middle, two wall screws each. This fits studs that are 16 in apart. For other walls, move the bars, but keep the motor's room behind the right end of the beam free.
3. Bolt the 100 mm arms and both beams to them. The beams meet in the middle. Bridge the joint with the wide steel plate on the back and the narrow one on top, twelve M8 screws in all, 30 mm or more from each end of a plate. Level the beams within 1 mm over the whole length.
4. Screw the rail into the slot 20 mm below the top edge. The second one of the metal build goes into the slot 40 mm lower. Tighten it last, while the cart moves over it, so that the two do not fight each other. Push the joint together, and align with a straight edge while a carriage slides over it. You should not feel the joint.
5. Fit the cart body on all carriages with four M3 screws each.
6. **Joint 1:** slide the two bearings with the spacers and the collar into the cart body. Push the shaft through, with the magnet glued to its rear end. The magnet must sit within 0.2 mm of the shaft's center. Close with the sensor cap. The sensor chip sits about 1 mm behind the magnet.
7. **Links:** put a tube in its two ends, use the holes in the ends to guide a 3 mm drill, and bolt it with M3 screws and lock nuts. Every link but the last gets a `lower_end`. The last one gets the `tip_end`. **Do not add weight to the tip.** It makes the chain harder to balance.
8. Fit bearings, sensor, radio board and battery into every `lower_end` as in step 6. Measure the battery with its protection board before you order: it must fit a pocket of 31 x 21 x 5.5 mm. **Never press it in.** Put a strip of thin foam behind the battery and the board, so that they cannot rattle. Lay the wires in the channel at the lower edge of the `link_cover`, slide it down the tube over both, and close it with two M2.5 x 6 mm screws. **Check that no wire is under the edge of the cover.** Smooth the holes and the channel with a file first. **Put the cover on the tube before the `upper_end`**, because it does not fit over it. To charge a battery, take out the two screws and slide the cover up. The battery and the board on the cart sit behind a `cart_cover` each, with two M2.5 x 8 mm screws.
9. Clamp each link's hub on the shaft of the joint before it, and tighten the collar behind the front bearing, so that the shaft cannot slide out. Put medium threadlocker on both screws, tighten them to the makers' torque, mark them with a paint line, and check the marks before every run. Each link swings in front of the one before.
10. Bolt the motor bracket to the right end and both idler plates to the left end. The idler bolt must be held by **both** plates.
11. Clamp the belt with its teeth in the grooves. Slide the idler until each strand pulls with about 100 N. A free strand of length L (m) then hums at `sqrt(100 / belt mass per meter) / (2 L)` Hz.
12. **Metal build, instead of steps 6 to 9:** put the front bearing in its seat, then the shaft with its retaining ring from behind, the outer spacer and the rear bearing, and close with the sensor cap. Slide the inner spacer and the link end on the shaft, push lightly until the play is gone, and tighten both M4 clamp screws. Then screw the washer to the shaft's end. The batteries and radio boards go into the printed holders, and the covers close them. A cable tie above each holder keeps it down on the link end.
13. Mount the buffers so that the cart touches them at ±1300 mm. The switches sit on top of the beam. Each must open at ±1250 mm and stay open until the buffer.
14. Put the stop button in front of the screen, at least 1.5 m from the wall, where the person running the rig stands. Do not hang it beside the track, because the links swing in that plane.

## The Screen

It keeps people out and stops parts that come loose. We did not calculate or test it.

- **Where:** across the front, at least 0.75 m from the wall, and across both ends. The wall closes the back.
- **How high:** from the floor to at least 2.4 m for one to three links, 3.0 m for four and 3.5 m for five, with the first joint at the height given [above](#choose-the-number-of-links-first). If the joint hangs higher, make the screen higher by the same amount. If it would reach the ceiling, close it there.
- **How wide:** 200 mm more than the free width in that table.
- **How:** a frame of 2 x 4 in lumber, screwed to the wall and the floor, covered with welded steel mesh of 1/2 in, 16 gauge or thicker. Put 3/16 in clear polycarbonate on the part you look through. Do not use acrylic, which breaks into sharp pieces.
- **Door:** one, with a normally closed safety switch in series with the stop button. Never tape or bridge it. Nothing in this guide needs the motor while the door is open: the cart finds the ends of the track by itself. That switch only stops the motor, and the links swing on for minutes. So the door also needs a lock:
- **Door lock:** a safety switch with guard locking that stays locked without power ("power to release") and has an escape release on the inside. Release it through a timer relay that starts when the contactor drops out. Set the timer longer than the longest time you measure until every link hangs still, and start with 10 minutes. Test both before the first swing-up: the door must stay shut when the motor stops, and when the power fails.
- **Sign on the door:** *Keep closed until every link hangs still. Then unplug the 24 V supply.*

Plan about $150 *est.* for one link and $300 *est.* for five.

## Wiring

Nothing on the cart or the links needs a cable. Each joint has its own battery and radio.

| From | To |
| --- | --- |
| Teensy 0 (RX), 1 (TX) | receiver board TX (D6), RX (D7) |
| Teensy 3.3 V, GND | receiver board 3V3, GND |
| Teensy 4 | second stop button contact, in series with a second contact of the door switch, to ground (closed is safe) |
| Teensy 5, 6 | limit switches at the -x and +x end, normally closed, to ground |
| Teensy 22, 23 | CAN transceiver TX, RX |
| Teensy USB | isolator, then the computer |
| Joint board 3V3, GND | sensor VDD, GND |
| Joint board D7, D8, D9, D10 | sensor CS, SCK, MISO, MOSI |
| Joint board D1 | sensor CAL_EN |
| Joint board BAT+, BAT- | battery, through a small switch |

- **Motor power:** 24 V supply, fuse, contactor, ODrive. The first stop button contact, the door switch and the brake resistor's thermostat, all in series, feed the off-delay relay, and that relay feeds the contactor coil, with a flyback diode across the coil. Pressing the button makes the Teensy brake at once, and cuts the power 0.5 s later. A broken wire does the same.
- **Motor power wires:** 10 AWG copper from the supply to the ODrive and the motor.
- **Brake resistor:** a driver that fails could heat it with almost 300 W, and the fuse would not blow. Screw a normally closed thermostat that opens at 90 °C to it, and wire that in series with the stop button. Put a perforated metal cover over it. Connect it to the ODrive and mount it on the aluminium beam, at least 100 mm from plywood, plastic and cables. It gets hot.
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
odrv0.axis0.config.motor.current_soft_max = 55      # A; 80 N needs about 31 A, 120 N about 46 A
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
