# Flying Orb 90

A `Ø90 mm` flying ball with one propeller inside a printed PETG cage, designed from scratch after the hand-tossed "flying orb" toys. You toss it, the motor starts in the air, it holds about `1.2 m` above the floor for 8 seconds and then lands itself.

**Status: experimental and not flown.** The geometry is checked and the flight logic passes its tests in simulation. Nobody has printed, assembled or flown it yet. Do the [thrust test](#4-thrust-test-do-this-before-building-the-cage) before you build the cage.

![Flying Orb 90](preview_orb_hero.png)

## What it can and cannot do

- It weighs about `30 g` ready to fly, of which `11.2 g` is PETG.
- One propeller lifts but cannot steer. The orb drifts the way you toss it, and the cage spins the opposite way to the propeller. That spin is what keeps it upright.
- It does not sense hands and it does not come back like the toy can.
- Expected hover current is about `2.5 A`, which gives roughly 5 minutes of total flying per charge. This is an estimate from the motor maker's data, not a measurement.

## Safety

- Openings in the cage are up to `16 mm` wide. **A finger fits through and can reach the propeller.** This is not a toy for children.
- Wear eye protection, and fly indoors with clear space around you.
- The motor stays off while you hold the orb. It starts only in free fall, within 8 seconds of arming.
- It cuts the motor on impact, on loss of lift, on a low battery, and when it reaches the floor. If the height sensor stops working, it sinks and cuts the motor within about 9 seconds.
- Unplug the battery whenever you touch the inside. Charge LiHV cells only on a LiHV charger, and never leave them charging alone.

## Parts to buy

| Part | Needed | Specification that matters |
|---|---|---|
| Motor | 1 | `1103` brushless, about `11000 KV`, `1.5 mm` shaft, `3 × M1.4` holes on a `6.6–7.0 mm` circle, e.g. Happymodel EX1103 (`3.8 g`) |
| Propeller | 1 | `65 mm` two-blade, `1.5 mm` bore, e.g. Gemfan 65mm (`0.43 g`). Buy a set with both directions |
| ESC | 1 | Single brushless ESC that runs on **1S**, `7 A`, BLHeli_S, e.g. DYS XSD7A (`16.4 × 11.2 × 4 mm`, `0.83 g`) |
| Battery | 1 or more | 1S LiHV `300 mAh`, `60C`, at most `51 × 11 × 7 mm`, PH2.0 plug, e.g. GNB 300 (`7 g`) |
| Controller | 1 | Seeed Studio **XIAO nRF52840 Sense** (the Sense version has the motion sensor) |
| Height sensor | 1 | `VL53L1X` breakout, at most `18 × 13 mm`, sensor in the middle, accepts `3.3 V` |
| LEDs | 4 | `3 mm`, any colour or slow-flashing RGB, with a `100 Ω` resistor each |
| Screws | 3 | `M1.4 × 3 mm`. Longer screws can touch the windings and short the motor |
| Small items | | PH2.0 pigtail, thin silicone wire, thin foam tape, two small rubber bands, thin CA glue |

Several shops showed the EX1103 motor and the XSD7A ESC as out of stock on 24 December 2026. Any part that meets the specification will fit.

## Print

Bambu Lab A1, `0.4 mm` nozzle, PETG HF, **High Temp Plate (Smooth PEI)**. No supports.

| Plate | Contents | PETG |
|---|---|---|
| `plate_1_ribs.stl` | 16 ribs and 2 spares | `5.1 g` |
| `plate_2_rings_hubs_core.stl` | 5 rings, 2 hubs, core | `6.7 g` |

The single parts are there too (`orb_rib`, `orb_ring_equator`, `orb_ring_mid`, `orb_ring_polar`, `orb_hub`, `orb_core`).

Slice on the PC, from the repo root:

```
python3 tools/make_bambu_3mf.py --input flying-orb-90/plate_1_ribs.stl \
  --output flying-orb-90/plate_1_ribs_A1_PETG.gcode.3mf \
  --process "0.20mm Strength @BBL A1" --filament "Bambu PETG HF @BBL A1" \
  --set "curr_bed_type=High Temp Plate" --set sparse_infill_density=100%

python3 tools/make_bambu_3mf.py --input flying-orb-90/plate_2_rings_hubs_core.stl \
  --output flying-orb-90/plate_2_rings_hubs_core_A1_PETG.gcode.3mf \
  --process "0.20mm Strength @BBL A1" --filament "Bambu PETG HF @BBL A1" \
  --set "curr_bed_type=High Temp Plate" --set sparse_infill_density=100%
```

- Dry the PETG at `65 °C` for `6–8 h`.
- Put a thin layer of glue stick or Bambu Liquid Glue on the plate. PETG can bond permanently to smooth PEI without it.
- Let the bed cool below `40 °C` before you lift the ribs. They are only `1 mm` thick and bend while warm.
- Keep ironing off and part cooling at `20–40%`. The parts are too thin for gyroid infill to matter, so print them solid.
- If ribs do not enter the slots, set `X-Y hole compensation` to `0.1 mm`.

## Assembly

![Exploded assembly and wiring](assembly_wiring_diagram.png)

### 1. Wire it on the bench

Follow the map below. Leave the propeller off. Make the height sensor wires about `40 mm` long so they reach the bottom hub.

![Wiring map](circuit_wiring_map.png)

### 2. Load the firmware

1. In the Arduino IDE, install the board package "Seeed nRF52 mbed-enabled Boards".
2. Install the libraries "Seeed Arduino LSM6DS3" and "VL53L1X" by Pololu.
3. Open `firmware/flying_orb/flying_orb.ino` and upload it.

A slow blue blink means it is ready. Fast red means the motion sensor was not found, and fast purple means the height sensor was not found.

### 3. Fill the core

1. Screw the motor onto the flat side of the core, from the tunnel side.
2. Push the four LEDs up through the holes in the arms.
3. Tape the ESC to one long side of the battery tunnel.
4. Tape the controller under the tunnel, between the two rails, chips facing down. Point the USB port straight out to the side, at right angles to the battery.
5. Slide the battery in and hook a rubber band from peg to peg around each end.

### 4. Thrust test: do this before building the cage

1. Weigh everything, including all printed parts and glue. Call this **W**.
2. Fill a tall bottle with water, stand it on a kitchen scale and tape the core upright on the cap, propeller on top and free to spin. Tare the scale. The propeller now pulls the bottle upwards, so the thrust shows as a **negative** weight. Air hitting the bottle makes the reading a little low, which errs on the safe side. Keep hands and face away.
3. Open the serial monitor at `115200` baud with the battery plugged in. Send `t 20`, then go up in steps of 10. Each run lasts 3 seconds and `x` stops it.
4. **Go on only if the best reading is at least 1.5 × W** (about `45 g`). If it is lower, check the propeller direction first.
5. Find the throttle where the reading equals W. Write it as a fraction in `hoverThrottle` in `orb_logic.h` and upload again.

### 5. Build the cage around the core

1. Tape the height sensor over the hole in one hub, on the slotted side, with the sensor looking out through the hole.
2. Stand the 16 ribs in that hub's slots, with the arm stops closer to this hub.
3. Slide the lower polar ring and the lower middle ring up from below until they click into their notches.
4. Lower the core in from above. Spread the ribs a little so that each arm fork grips one rib between its two stops. Turn the core so that the battery can slide out between two ribs.
5. Slide on the equator ring, the upper middle ring and the upper polar ring from above, then press on the top hub.
6. Check that the propeller turns freely. Then put one small drop of thin CA glue on every joint. Keep glue away from the motor.

## Fly

1. Plug in the battery and wait for the slow blue blink.
2. Tap the orb firmly three times within 1.5 seconds. The light turns yellow.
3. Hold it upright and still for a second. It blinks green quickly when armed.
4. Within 8 seconds, toss it gently upwards and level, and let go.

Start over a sofa or a bed, about `1.5 m` up. In simulation it peaks at `1.5–2.3 m` when `hoverThrottle` is within 10 % of the true value.

## Checks done

| Check | Result |
|---|---|
| Solids valid, collisions between all parts | 0 invalid, 0 collisions (`check_assembly.py`) |
| Propeller to cage or core | `9.4 mm` smallest gap |
| Battery and USB plug (`11 × 6.5 mm`) pass through the cage | Clear |
| STL files watertight and flat on the bed | All pass |
| Flight logic on a PC | 36 checks pass (`firmware/test_orb_logic.cpp`) |
| Sketch | Syntax checked with stand-in libraries, **not compiled for the board** |
| Full FDM check (`gemcad_check_step`), sliced plates | **Not done**, both need the PC |
| Side-by-side with the original product | **Not done**, needs a photo of the product |

## Change the design

All dimensions are at the top of `build_flying_orb.py`. For another battery change `BATT`, `TUN_W` and `TUN_H`. For another motor change `MOTOR_SCREW_R`. Then run, from the repo root:

```
.venv/bin/python flying-orb-90/build_flying_orb.py
.venv/bin/python flying-orb-90/check_assembly.py
```

Weights and balance are written to `mass_report.json`. Weights for the controller, height sensor, LEDs, wiring and glue are estimates.

## Views

![Top](preview_orb_top.png)
![Bottom](preview_orb_bottom.png)

The exploded view without labels is in `preview_orb_exploded.png`.

## Sources

- Motor data: [Happymodel EX1103 manual](https://www.rotorama.com/assets/docs/d22a208ee0deff9ede1a3ec8c684ddad/49147-1/happymodel-ex1103-kv11000-manual-en.pdf)
- ESC: [DYS XSD7A](https://www.getfpv.com/dys-xsd7a-7a-blheli-s-1-2s-fpv-racing-brushless-esc.html)
- Battery: [GNB 300 mAh 1S](https://rotorvillage.ca/gnb-300mah-1s-hv-60c-lipo-ph2-0)
- Propeller: [Gemfan 65mmS](https://www.hobbydrone.cz/gemfan-65mms-2-pc-shaft-1-5mm-clear-blue-4ccw-4cw-/)
- Controller: [Seeed XIAO nRF52840 wiki](https://wiki.seeedstudio.com/XIAO_BLE/)
