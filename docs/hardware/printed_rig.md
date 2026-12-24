# The Printed Rig (V3)

The same pendulum as the [first rig](README.md), changed so that every part is either **bought ready-made or 3D printed in plastic**. Nothing is machined. Shafts and extrusions are ordered cut to length.

**Nobody has built or tested this.** All results below are calculations or simulations. Have someone with mechanical experience check the design before you power it.

- [3D model](https://claude.ai/artifact/JGeDnUnb5A3eausoBoTus9), with a moving simulation and the strength tests (private until its owner shares it)
- Print files: [`hardware/printed/`](../../hardware/printed)
- Values for the software: [`configs/rigs/printed_rig.toml`](../../configs/rigs/printed_rig.toml)

## Assumptions

The print files are made for a **Bambu Lab A1** with a 256 x 256 mm bed. The A1 mini is too small. We chose the rest, because no plastic or budget was given:

- **PETG** and the 0.4 mm nozzle that comes with the printer. Bambu lists PETG as ideal for the A1. PLA is the wrong choice: it creeps more under steady load and softens near a warm motor
- one or two links of 0.25 m, as before

## What Changed From The First Rig

| | First rig | Printed rig |
| --- | --- | --- |
| Custom metal parts | about 20 | none |
| Travel from the center | 0.65 m used, 0.75 m to the bumpers | 0.45 m used, 0.60 m to the bumpers |
| Beam and rail | 2.0 m and 1.7 m | 1.7 m and 1.4 m |
| Joint 1 | 10 mm shaft, machined hub | 12 mm hollow shaft, printed clamp and steel collars |
| Joint 2 | 6 mm shaft, pressed bearings | 8 mm shaft, two 608 bearings |
| Weight at the tip | turned steel | five M12 fender washers |
| Stands | 10 mm plate | 40 x 40 mm extrusion and corner brackets |
| Motor sensor | in the ODrive | separate ODrive OA1 behind the motor |

### Where Plastic Is Not Used

The shafts, collars, bearings, rail, beam, stands and bumper brackets stay metal. The links are clamped on by plastic, which relaxes over time. **Steel collars therefore stop each link from sliding off if its clamp comes loose.** Do not leave them out.

## Parts To Buy

Prices marked *est.* are guesses. The others were read on 2026-12-24 and exclude shipping. Suppliers are examples.

| Part | Choice | Price |
| --- | --- | ---: |
| Motor and driver | [ODrive S1 and M8325s kit](https://eu.odriverobotics.com/shop/odrive-s1-and-m8325s-motor-kit) with brake resistor | €314 |
| Motor sensor | [ODrive OA1](https://shop.odriverobotics.com/products/odrive-rs485-magnetic-encoder) and a cable for the S1's RS485 port. It was sold out in the US shop | $39 |
| Microcontroller | [Teensy 4.1](https://www.sparkfun.com/teensy-4-1.html) | $31.50 |
| Joint 1 encoder | [US Digital E6](https://www.usdigital.com/products/encoders/incremental/kit/e6/), 5000 lines, 12 mm bore, index, differential, cover for a through shaft | €130 *est.* |
| Joint 2 encoder (2 links) | [Same Sky AMT222B-V](https://www.digikey.com.au/en/products/detail/same-sky-formerly-cui-devices/AMT222B-V/9838236) with the 8 mm sleeve and cable | AU$115 |
| Slip ring (2 links) | 22 mm capsule, 12 wires, for example [Adafruit 1196](https://www.adafruit.com/product/1196) | $20 |
| Rail and carriages | MGN15, 1400 mm in one piece, with two MGN15H carriages, compatible brand | €110 *est.* |
| Beam | 40 x 80 mm extrusion, slot 8, 1700 mm | €40 *est.* |
| Stands | 40 x 40 mm extrusion, slot 8: two of 200 mm, two of 240 mm | €15 *est.* |
| Corner brackets | 20 cast brackets, 40 x 40 mm, slot 8, with M8 x 16 screws and slot nuts | €30 *est.* |
| Shaft 1 | [12 mm h6 hollow shaft](https://ooznest.co.uk/product/hardened-ground-bearing-linear-shaft-hollow-cut-to-size/), 4 mm bore, cut to 102 mm | €10 *est.* |
| Shaft 2 (2 links) | [8 mm h6 shaft](https://www.motedis.com/en/Precision-shaft-12-mm-h6-steel-hardened-and-ground), cut to 80 mm | €5 *est.* |
| Shaft collars | DIN 705: two A12 (22 x 12 mm) and three A8 (16 x 8 mm) | €8 *est.* |
| Bearings | two 6001-ZZ and four 608-ZZ. Metal shields, because rubber seals drag | €10 *est.* |
| Belt | HTD 5M, 15 mm wide, open, 4 m, steel or glass cords | €22 *est.* |
| Tip weight | five M12 fender washers, 13 x 37 x 3 mm (ten if you also build the single link) | €3 *est.* |
| Shims | 12 x 18 mm (1.5 mm in total), 8 x 14 x 0.5 mm (two) and 8 x 14 x 2 mm (two) | €5 *est.* |
| Bumpers | two **soft** rubber buffers, 30 x 40 mm, M8 | €10 *est.* |
| Screws and inserts | M3, M4, M5 and M8 set, slot nuts, M3, M4 and M5 heat-set inserts. The 3D model lists each size | €40 *est.* |
| Filament | 3 kg PETG: everything takes about 2.1 kg, the rest is for test and spare prints | €60 *est.* |
| Power, stop, signals, cables | as for the [first rig](build.md#parts-to-buy): 24 V supply, stop button, contactor, fuse, switches, transceivers, isolator, cable chain | €270 *est.* |

Together this is roughly **€1,150**, and nothing goes to a machine shop. Leaving out the two-link parts saves about €100.

### Confirm Before You Order

1. **E6 encoder:** that the 12 mm bore, 5000 lines and through-shaft cover can be ordered together.
2. **Rail:** that the seller ships 1400 mm in one piece.
3. **Shaft 1:** the 4 mm bore must pass six thin wires, about 1.2 mm each or less.
4. **AMT222B-V:** we assumed two mounting holes 16 mm apart. Check the [data sheet](https://www.sameskydevices.com/product/resource/amt22.pdf) and change `encoder_plate` if they differ.
5. **Motor:** we assumed four M3 holes on the 31 mm circle of its turning face.
6. **OA1:** only its holes are published, so the outline in the model is a guess. Print `sensor_holder` last, with the sensor in your hand.

## Printing

| File | Count | Face on the bed | Walls | Infill |
| --- | ---: | --- | ---: | ---: |
| `cart_body` | 1 | back | 8 | 75% |
| `link_1` (2 links) | 1 | front | 5 | 25% |
| `link_2` (2 links) | 1 | front | 5 | 25% |
| `link_single` (1 link) | 1 | front | 5 | 25% |
| `motor_bracket` | 1 | back | 7 | 60% |
| `end_plate` | 1, and 1 mirrored | front | 5 | 40% |
| `idler_back` | 1 | back | 5 | 40% |
| `drive_pulley`, `idler_pulley` | 1 each | front flange | 6 | 60% |
| `belt_clamp`, `belt_clamp_plate` | 1 each | side, bottom | 5, 4 | 60% |
| `bearing_cap`, `encoder_plate`, `weight_lid` | 1 each | flat outer face | 4 | 100% |
| `bearing_spacer_1`, `bearing_spacer_2` | 1 each | end | 4 | 100% |
| `slip_ring_bracket`, `sensor_holder` | 1 each | back, top | 4 | 40%, 60% |
| `controller_box` | 1 | front | 3 | 30% |
| `switch_cam` | 1, and 1 mirrored | back | 4 | 60% |

Print from the seven `all_parts-plate-*.3mf` files, which carry these settings:

| Plate | Parts |
| ---: | --- |
| 1 | `link_1` |
| 2 | `link_2` |
| 3 | `link_single` |
| 4 | `cart_body`, `bearing_cap`, `encoder_plate`, `controller_box`, `bearing_spacer_1` |
| 5 | `motor_bracket`, one `end_plate`, `sensor_holder`, `weight_lid` |
| 6 | the other `end_plate`, `idler_back`, both pulleys, `slip_ring_bracket`, one `switch_cam`, `bearing_spacer_2` |
| 7 | the other `switch_cam`, `belt_clamp`, `belt_clamp_plate` |

For one link, skip plates 1 and 2. For two links, skip plate 3.

Every part stays at least 12 mm from the edges of the bed and out of its front left corner, which some Bambu printers cannot reach.

In Bambu Studio:

1. Choose the A1 with the 0.4 mm nozzle, a PETG filament and the plate that is on your printer.
2. Open a plate. **Check that the walls and infill match the table** under Process > Objects, below the part. We checked the files themselves, but have not opened them in Bambu Studio.
3. Only `motor_bracket` needs supports, in four screw recesses 4 mm high.
4. Add a brim to `belt_clamp`. It is 72 mm tall on a small foot, and the A1 moves its bed.

[Bambu's advice for PETG](https://wiki.bambulab.com/en/general/filament-guide-material-table): dry it for 8 hours at 70 °C, set the bed to 60 to 80 °C, use glue, and do not use the Cool Plate. Avoid carbon or glass fiber plastics, which Bambu does not recommend on the A1.

The `.stl` files are for single spare parts. They lie on the right face but carry no settings.

**The walls and infill are part of the strength calculation.** Fewer walls make weaker parts.

**Print `bearing_fit_test.stl` first.** Its two rings have the same seats as the real parts, 0.1 mm wider than the bearings (28.1 and 22.1 mm). Print it with 5 walls. Bearings should slide in with firm thumb pressure. If they do not, change `seat_d` in the 3D model of `cart_body` or `link_1`, and print the test again. Do not hammer them in or let them rattle.

## Assembly

1. Melt in the heat-set inserts and let them cool. Do not use a screw that turns its insert.
2. Build the two stands and bolt them to the back of the beam at ±560 mm. Screw their feet to the front edge of a heavy bench. The links reach 0.52 m below joint 1, so leave 0.6 m free below.
3. Screw the rail into the slot 20 mm below the top edge, centered. Align it with a straight edge while a carriage slides along.
4. Fit the cart body on both carriages, with all eight screws. It must glide freely by hand.
5. **Joint 1:** slide the rear 6001 bearing, the spacer and the front bearing into the cart body, with one A12 collar inside the spacer. Close with the bearing cap. Push the shaft through and tighten the collar's set screw through the hole in the top of the barrel.
6. Fit the E6 on the back with its own centering tool.
7. **Joint 2:** do the same in link 1 with two 608 bearings, spacer and A8 collar, then fit the encoder plate and AMT22.
8. Fill the pocket of link 2 with the five washers, add the lid, and use an M5 x 25 countersunk screw with a lock nut. The washers must not rattle.
9. Clamp link 1 on shaft 1 and link 2 on shaft 2. **Then fit the steel collar in front of each link.** Tighten its set screw firmly. For one link, clamp `link_single` on shaft 1 instead.
10. Run the encoder wires from joint 2 along the back of link 1, through its hole, and into the hollow shaft to the slip ring.
11. Bolt the motor bracket to the right end of the beam and the idler plates to the left end. The idler bolt must be held by **both** plates.
12. Glue the magnet to the center of the motor shaft's rear end and fit the OA1. Its chip should sit about 1 mm from the magnet and within 0.5 mm of its center.
13. Clamp the belt with its teeth in the grooves. Slide the idler until each strand pulls with about 50 N. A free strand of length L (m) then hums at `sqrt(50 / belt mass per meter) / (2 L)` Hz.
14. Mount the bumpers so that the cart touches them at ±600 mm. Each limit switch must open at ±550 mm and stay open until the bumper.

Wiring, motor settings and the Teensy program are the same as for the [first rig](build.md#wiring), with two differences:

- The ODrive sits on the bench and reads the motor through the OA1. Set `rs485_encoder_group0.config.mode` to `Rs485EncoderMode.ODRIVE_OA1` and select it as commutation and load encoder, as the [OA1 page](https://docs.odriverobotics.com/v/latest/hardware/oa1-datasheet.html) describes.
- Set the motor temperature limit to about 60 °C, because the bracket softens near 80 °C. Mount the brake resistor on metal, away from every plastic part.

Then follow the [bring-up](bring_up.md) with `--rig configs/rigs/printed_rig.toml`, and use 0.55 m wherever it says 0.70 m. Start with one link. Weigh and measure your own printed parts, because their mass depends on the print.

## Hazards

- **The links swing fast**, and a printed part can break without warning. Stay out of the plane of the links, wear eye protection, and put a clear polycarbonate screen in front.
- **The belt can pull in fingers.** The end plates cover only the outer half of each pulley. The side where the belt runs in from the cart is open. Keep hands off the track while the motor has power.
- **The emergency stop cuts the motor, but the cart coasts** until the bumpers stop it.
- **Plastic creeps.** Tighten the link clamps, belt clamp and bracket bolts again after a day, after a week and then monthly, and check the belt tension. Stop using a part that shows a crack, whitening or a permanent bend.
- **Mains voltage:** use a covered power supply.

## Strength

These are finite element estimates for one part at a time, with ideal supports and an assumed strength for printed PETG. They are not proof that a part holds. Layer bonding varies a lot between printers.

| Part | Load | Goal | Lowest factor |
| --- | --- | ---: | ---: |
| `cart_body` | hits a bumper with 900 N | 2 | 2.05 |
| `cart_body` | links knocked sideways | 2 | 2.8 |
| `cart_body` | full motor force, repeated | 3 | 13 |
| `belt_clamp` | belt pull, repeated | 3 | 48 |
| `motor_bracket` | belt tension for 1000 h, warm | 2 | 3.2 |
| `idler_back`, `end_plate` | belt tension for 1000 h | 2 | 11.8, 5.3 |
| Bumper bracket | hit by the cart | 2 | 4.1 |
| `link_1` | swinging, repeated | 3 | 5.3 |
| `link_1` | knocked sideways, bends 8 mm | 2 | 4.6 |
| `link_2` | swinging, repeated | 3 | 6.1 |
| `link_2` | knocked sideways, bends 7 mm | 2 | 4.6 |
| `link_single` | swinging, repeated | 3 | 7.7 |
| `link_single` | knocked sideways, bends 5 mm | 2 | 7.9 |

The cart body has almost no margin beyond its goal when it hits a bumper. Hard bumpers would raise that force, so use soft ones and replace the cart body after a hard hit. Clamps, screws, inserts, bearings and pulley teeth were not calculated.

## Expected Results

`python -m rig benchmark --rig configs/rigs/printed_rig.toml --links 2` runs the same test as for the [first rig](README.md#expected-results), with the same unknown errors in friction and mass.

| | 1 link | 2 links |
| --- | ---: | ---: |
| Successes | 50 of 50 | 50 of 50 |
| Upright after (median) | 1.1 s | 1.1 s |
| Worst tilt in the last 5 s | 0.0014 rad | 0.086 rad |
| Worst distance from the center in the last 5 s | 0.018 m | 0.069 m |
| Largest travel | 0.39 m | 0.46 m |
| Highest speed | 1.1 m/s | 1.9 m/s |
| Highest mechanical power | 50 W | 74 W |
| Late solves | 1 | 0 |

**Two links have little margin.** The worst sway, 0.086 rad, is close to the 0.1 rad that counts as a failure. It comes from the assumed joint friction, so choose a slip ring and bearings that turn easily, and measure the friction.

**Keep the control computer free.** The rig stops itself when the computer answers late twice in a row. We repeated the two-link test while six other programs sorted large arrays on the same four cores:

| Two links, busy computer | Successes | Late solves |
| --- | ---: | ---: |
| C++ controller, used now | 50 of 50 | 2 |
| Python controller, used before | 49 of 50 | 18 |

The C++ controller handles load better, but it does not make a normal desktop computer a real-time one.

**Not simulated:** bending links, belt stretch, play in printed clamps, and a beam that moves. The printed links bend more than metal ones, 2 to 4 mm at the tip while swinging, so these gaps matter more here than for the first rig.
