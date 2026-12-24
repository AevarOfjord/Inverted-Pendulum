# Building The Rig

The design is explained in the [overview](README.md). When the rig is built, continue with the [bring-up](bring_up.md).

**Nobody has built this yet.** The drawings pass a computer check for overlaps through the whole range of motion, but check every purchased part against its own data sheet before you cut metal. Values marked *est.* are estimates.

## Safety

- The cart weighs about 2.5 kg with the motor's inertia, moves at up to 2 m/s and pushes with 60 N. In simulation the tip of the second link reaches 3.5 m/s in a normal swing-up, and it can be faster when a run fails. Keep everyone out of the plane of the links, and put a clear polycarbonate screen in front if others can come near.
- The belt runs into both pulleys with nothing in front of them, and the cart meets the bumpers and limit switch cams with up to 60 N. Cover the pulleys before the first powered run, and keep hands off the track while the motor supply is on.
- An emergency stop cuts the motor supply. **The cart then coasts**, so the bumpers must stop it: about 6 J at 2 m/s and 10 J at the trip speed of 2.6 m/s.
- The microcontroller limits are the second line of defense. They are software and not a certified safety system.
- Mains wiring must be enclosed and earthed. Buy a power supply with covered terminals or a ready cable if you are not used to this.

## Parts To Buy

Prices were read on 2026-12-24 unless marked *est.*, and exclude shipping. Suppliers are examples.

| Part | Choice | Price |
| --- | --- | ---: |
| Motor and driver | [ODrive S1 and M8325s kit](https://eu.odriverobotics.com/shop/odrive-s1-and-m8325s-motor-kit), with magnet, harness and 2 Ω, 50 W brake resistor | €314 |
| Microcontroller | [Teensy 4.1](https://www.sparkfun.com/teensy-4-1.html) | $31.50 |
| Joint 1 encoder | [US Digital E5](https://www.usdigital.com/products/encoders/incremental/kit/E5): 5000 lines, 10 mm bore, index, differential, cover with hole for a through shaft; centering tool and cable | €130 *est.* |
| Joint 2 encoder (2 links only) | [Same Sky AMT222B-V](https://www.digikey.com.au/en/products/detail/same-sky-formerly-cui-devices/AMT222B-V/9838236), 14 bit, SPI, with cable | AU$115 |
| Slip ring (2 links only) | 22 mm body, 12 wires, for example [Adafruit 1196](https://www.adafruit.com/product/1196). Choose the lowest friction you can find | $20 |
| Rail, 1.7 m | MGN15, one piece. [HIWIN](https://www.damencnc.com/en/hiwin-profile-rails-narrow-type-mgnr-15-h/a1946) costs €295 per meter. A compatible brand is enough here | €80 *est.* or €500 |
| Two carriages | [MGN15H](https://damencnc.com/en/hiwin-carriage-mgn-narrow-type-mgn-15-h-z0-hm-long/a1950), light preload, same maker as the rail | €86 |
| Beam | 40 x 80 mm aluminium extrusion, 2.0 m, with slot nuts, feet or clamps | €60 *est.* |
| Belt | HTD 5M, 15 mm wide, 4.2 m, open, steel or glass cords | €25 *est.* |
| Pulleys | two HTD 5M, 40 teeth, 15 mm; the idler with bearings on a 10 mm bolt | €45 *est.* |
| Bearings | two 6000-2RS, two 686-ZZ. Wash out thick grease and use light oil | €10 *est.* |
| Power supply | 24 V, 15 A or more, enclosed | €60 *est.* |
| Emergency stop | button with two normally closed contacts, 24 V contactor rated for 30 A DC, 40 A fuse | €60 *est.* |
| Limit switches | two roller microswitches with normally closed contacts | €10 *est.* |
| Signal parts | 3.3 V CAN transceiver (for example SN65HVD230), AM26LV32 receiver, USB isolator that supports 480 Mbit/s, 5 V 1 A supply | €60 *est.* |
| Bumpers | four rubber or polyurethane buffers, together good for 10 J within about 15 mm | €20 *est.* |
| Cable chain, wire, screws, stock metal | shielded twisted pair for encoder, CAN | €100 *est.* |

Together this is roughly **€1,100** with a compatible rail and €1,500 with a HIWIN rail. The machined parts come on top if someone else makes them. For one link alone, leave out the joint 2 encoder, slip ring and link 2 parts, which saves about €100.

**The ODrive must sit right behind the motor**, because its sensor reads a magnet on the motor shaft. Our 3D model of this rig wrongly shows it on the bench. To put it there, add an [ODrive OA1](https://shop.odriverobotics.com/products/odrive-rs485-magnetic-encoder) sensor behind the motor, as the [printed rig](printed_rig.md) does.

The E5 has many order codes. We read `E5-5000-394-IE-D-H` plus a base and a packaging code from its data sheet. Confirm the code in the maker's configurator.

## Parts To Make

STEP files are in [`hardware/cad/step/`](../../hardware/cad/step). `hardware/cad/parts.py` generates them and checks clearances. Holes for threads are drawn at tap size.

| Part | Material | Process |
| --- | --- | --- |
| `cart_plate`, `motor_plate`, `idler_plate` | 8 mm aluminium | milled or water-jet cut, then drilled and tapped |
| `stand_upright`, `stand_base`, `stand_gusset`, two of each | 10 mm aluminium | milled or water-jet cut, then drilled and tapped |
| `bumper_bracket`, one as drawn and one mirrored | aluminium | milled |
| `switch_cam`, one as drawn and one mirrored | printed or aluminium | |
| `link_1`, `link_2` | 8 and 5 mm aluminium | milled or water-jet cut, center hole reamed |
| `bearing_housing`, `hub_1`, `hub_2` | aluminium | turned; bearing seats 26 mm H7 |
| `joint_2_housing`, `end_weight_1`, `end_weight_2` | steel | turned; bearing seats 13 mm H7 |
| `shaft_1`, `shaft_2` | ground h6 steel with a yield strength of at least 415 MPa, such as 42CrMo4 (4140); 10 mm with 6 mm bore, and 6 mm | cut; file flats for the set screws |
| `belt_clamp`, `belt_clamp_plate` | aluminium; the grooved plate can be printed | milled |
| `slip_ring_bracket` | printed or 4 mm aluminium | |

Tolerances that matter: bearing seats and shaft fits, and both seats of one housing in line within 0.02 mm. The rest can be 0.2 mm. The link masses are heavier than strength needs, because heavy links are disturbed less by joint friction.

Without a lathe and mill, an online machining service can work from the STEP files. Add the fits above as notes, because STEP files do not carry them.

## Assembly

1. Bolt the two stands to the back of the beam at ±0.7 m, and screw their bases to the front edge of a heavy bench, wide face of the beam forward. The stands leave room for the belt and the motor plates, which reach 180 mm below the top of the beam. The links swing in front of it and reach 0.52 m below joint 1, so leave at least 0.6 m free below. Level the beam within 1 mm over its length.
2. Screw the rail into the slot 20 mm below the top edge. Align it with a straight edge while a carriage slides along, and tighten from the middle outwards. The carriage must run freely over the whole length.
3. Fit the cart plate on the two carriages, 90 mm apart.
4. Bolt the motor plate at +0.93 m and the slotted idler plate at -0.93 m, behind the beam on 30 mm spacers. Use the bare motor as a drill template for the pulley: its output face has M3 holes on a 31 mm circle and a 3 mm locating pin. The pin only centers and must not carry load.
5. Lay the belt around both pulleys and clamp both ends under the cart. Move the idler until each strand pulls with about 80 N. A free strand of length L (m) then hums at `sqrt(80 / belt mass per meter) / (2 L)` Hz.
6. Press the bearings into the housing, slide the shaft through, and preload lightly with a thin spring washer. The joint must spin freely with no play that you can feel at the link tip.
7. Mount the E5 disc with its centering tool. Off-center mounting causes an angle error once per turn.
8. For one link, fit `end_weight_1`. For two links, fit `joint_2_housing`, the AMT22, shaft 2, link 2 and `end_weight_2`, and run the six encoder wires through the hollow shaft to the slip ring. The cross hole of shaft 1 points sideways when the link hangs, in line with the hole in `hub_1`. Secure the screws of the links and end weights with thread locker.
9. Mount the bumpers on their brackets so that the cart touches them at ±0.75 m. Nothing there may stand more than 37 mm in front of the beam, because the encoder of joint 2 swings past at 39 mm.
10. Mount both limit switches on the cart and a cam at each end of the beam. Each switch must click at ±0.70 m **and stay pressed until the bumper**. The holes for the switches are not in the cart plate drawing, so drill them to suit yours.
11. Weigh every moving part before it goes on. You need the numbers in the [bring-up](bring_up.md#4-measure).

## Wiring

The Teensy rides on the cart, close to both encoders. A cable chain carries USB, CAN, 5 V, ground and the emergency stop loop.

**Teensy pins accept 3.3 V only.** The E5 gives 5 V signals, which would destroy them without the AM26LV32 receiver running at 3.3 V.

| Teensy pin | Goes to |
| --- | --- |
| 2, 3 | joint 1 channels A and B, from the AM26LV32 outputs |
| 4 | second emergency stop contact, to ground (closed is safe) |
| 5 | limit switch at the -x end, normally closed, to ground |
| 6 | limit switch at the +x end, normally closed, to ground |
| 10, 11, 12, 13 | AMT22 chip select, MOSI, MISO, clock, through the slip ring |
| 22, 23 | CAN transceiver TX and RX |
| VIN, GND | 5 V supply. Cut the VUSB pad on the board when USB is also connected |
| USB | isolator, then the computer |

- **Motor power:** 24 V supply, fuse, contactor, ODrive. The first emergency stop contact feeds the contactor coil, with a flyback diode across the coil. A broken wire therefore also stops the motor.
- **Brake resistor:** connect it to the ODrive. Braking returns energy that the power supply cannot take.
- **CAN:** twisted pair at 1 Mbit/s, with 120 Ω at both ends and a shared ground wire.
- **Encoders:** 120 Ω across each differential pair at the receiver. Put 0.1 µF and 10 µF on the AMT22 supply at the encoder. Two slip ring circuits in parallel for 5 V and two for ground.
- **Shields:** connect at the Teensy end only. Keep motor phase wires short and out of the cable chain.

## Motor Controller Settings

Install the maker's tool with `pip install odrive`, connect the ODrive by USB, and follow the [kit guide](https://docs.odriverobotics.com/v/latest/guides/s1-kit.html) to calibrate the motor **without the belt**. Then set:

```python
odrv0.config.brake_resistor0.resistance = 2.0
odrv0.config.brake_resistor0.enable = True
odrv0.config.dc_bus_overvoltage_trip_level = 30
odrv0.config.dc_max_positive_current = 15           # not above the power supply's rating
odrv0.axis0.config.motor.current_soft_max = 30      # A; 60 N needs about 23 A
odrv0.axis0.controller.config.enable_torque_mode_vel_limit = True
odrv0.axis0.controller.config.vel_limit = 15        # turns/s, 3 m/s at the cart
odrv0.axis0.controller.config.vel_gain = 0.4        # N m per turn/s; lower values cut torque below 2 m/s
odrv0.axis0.config.can.node_id = 0
odrv0.axis0.config.can.heartbeat_msg_rate_ms = 10
odrv0.axis0.config.can.encoder_msg_rate_ms = 1
odrv0.can.config.baud_rate = 1000000
odrv0.axis0.config.watchdog_timeout = 0.05          # s without a torque message
odrv0.axis0.config.enable_watchdog = True           # last: it trips until the Teensy runs
odrv0.save_configuration()
```

We found most of these names in the ODrive manual, but could not confirm `heartbeat_msg_rate_ms`, `encoder_msg_rate_ms`, `baud_rate` and `watchdog_timeout` there. If a name is refused, look it up in the [reference](https://docs.odriverobotics.com/v/latest/fibre_types/com_odriverobotics_ODrive.html) and do not skip it, least of all the watchdog. The ODrive's own ENABLE pin is [not an emergency stop](https://docs.odriverobotics.com/v/latest/manual/hardware-config.html), so it does not replace the contactor.

## Microcontroller Program

Install the Arduino IDE with [Teensyduino](https://www.pjrc.com/teensy/teensyduino.html), open `hardware/firmware/pendulum_rig/pendulum_rig.ino`, choose Teensy 4.1 and upload. The three constants at the top are the only things to change.

Its safety logic is tested on a computer. The file with the pin code has only been checked for syntax against stand-ins for the Teensy libraries, because we could not run the Teensy compiler. Expect to fix small things there.

## Sources

[ODrive S1](https://docs.odriverobotics.com/v/latest/hardware/s1-datasheet.html), [M8325s motor](https://docs.odriverobotics.com/v/latest/hardware/odrive-motors.html), [ODrive CAN protocol](https://docs.odriverobotics.com/v/latest/manual/can-protocol.html), [AMT22](https://www.sameskydevices.com/product/resource/amt22.pdf), [Teensy 4.1](https://pjrc.com/store/teensy41.html). A comparable machine with full drawings is described in [arXiv 2205.06231](https://arxiv.org/abs/2205.06231).
