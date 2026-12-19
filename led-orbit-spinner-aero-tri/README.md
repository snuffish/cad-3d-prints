# Aero-Tri LED Orbit Spinner (Monocoque Bidirectional PETG Edition)

A parametric **Build123d (OpenCASCADE B-Rep)** monocoque string whirligig ("buzzer") modeled after the **AeroCoach Thunderbolt tri-spoke wheel**, engineered for **effortless, direction-agnostic CW ⇄ CCW control** and **3D whole-disc persistence-of-vision (POV) light tricks** on a **Bambu Lab A1 (PETG)**.

Three bold straight-flanked **`17.6 mm` symmetric Aero-Hex blades** (`60°`, `180°`, `300°`) with dramatic **`3.0 mm × 45°` upper & lower aero bevels** slash spoke drag by ~82% while behaving identically in both spin directions. Printed in **Bambu PETG Translucent (Smoked Grey or Clear)** with **zero exterior LED cutouts or separate lens parts**, both halves integrate **seamless flush `0.60 mm` frosted diffusers with built-in `0.6–0.9 mm` air gaps** directly over **all 4 LEDs** (2 top at `18° / 198°` + 2 bottom at `108° / 288°`). Light scatters laterally into the translucent rim for soft, wide **`Ø14–16 mm` feathered neon halos** visible from steep 3D tumbling angles, while looking 100% stealthy and smooth when OFF.

![Hero Render](preview_aero_tri_hero.png)
![Top View](preview_aero_tri_top.png)

---

## 1. Project Files

| File | Purpose |
|---|---|
| `disc_aero_tri.stl` / `disc_aero_tri.step` | **Print ×1.** `Ø143.25 × 8.4 mm` monocoque bottom shell (`R_in = 48.0 mm`, `17.6 mm` symmetric `45°`-beveled blades, `6×` tapered blade alignment bosses, recessed `Ø18.8 mm` 4-hole hub, `4×` CR2032 pockets, deep `Z = 1.8 mm` UP-LED seats with wire risers, `2×` seamless `0.60 mm` bottom translucent diffusers with built-in air-gap dome seats at `108° / 288°`, `r = 59.8 mm` bus ring, `45°` switch pocket, `225°` counterweight pocket, `4×` M2×8 bottom screw bores) |
| `cover_aero_tri.stl` / `cover_aero_tri.step` | **Print ×1.** `Ø143.25 × 4.2 mm` full monocoque top shell (matches all 3 blades + hub seamlessly, `3.0 mm × 45°` upper aero bevels, `2×` seamless internal `0.60 mm` translucent diffusers over LED 1 & LED 3, `3.0 mm` underside DOWN-LED reliefs & lead slots, `6×` alignment sockets, chamfered `45°` switch slot, blind M2 screw pilots) |
| `handle_aero_tri.stl` / `handle_aero_tri.step` | **Print ×4.** `52 × 14 mm` waisted toggle handle with `Ø4.2 mm` cord bore and `Ø7.4 × 3.8 mm` recessed knot pocket |
| `disc_aero_tri_A1_PETG.gcode.3mf` | **Ready-to-print Plate 1.** Pre-sliced for Bambu Lab A1 (`High Temp Plate`, `Bambu PETG Translucent`, `0.20mm Strength`, 6 walls, 40% Gyroid, `3h 23m`, `66.3 g`) |
| `cover_aero_tri_A1_PETG.gcode.3mf` | **Ready-to-print Plate 2.** Pre-sliced for Bambu Lab A1 (`High Temp Plate`, `Bambu PETG Translucent`, `0.12mm Fine`, 4 walls, 40% Gyroid, Ironing OFF, `2h 16m`, `37.0 g`) |
| `handles_x4_aero_tri_A1_PETG.gcode.3mf` | **Ready-to-print Plate 3.** Pre-sliced for Bambu Lab A1 (`High Temp Plate`, `Bambu PETG HF`, `0.12mm Fine`, 4× cloned handles, 4 walls, 25% Gyroid, `57m`, `17.3 g`) |
| `spinner_assembly_aero_tri.step` | Combined 2-part B-Rep assembly (`Ø143.25 × 11.6 mm`, verified `0` collisions, mechanically connected, `0.016 mm` COM offset) |
| `build_disc.py`, `build_cover.py`, `build_handle.py`, `build_assembly.py` | Parametric Build123d source scripts (all dimensions in mm at top of each script) |
| `circuit_wiring_map.png` | Isolated 4-branch circuit schematic & exact Aero-Tri physical ring wiring map |
| `preview_aero_tri_exploded.png`, `preview_aero_tri_bottom.png` | Blender Cycles exploded assembly & seamless flush bottom view |

---

## 2. Bill of Materials

### Filament (PETG)
* **Disc & Monocoque Cover (`disc_aero_tri.stl` + `cover_aero_tri.stl`):** **Bambu PETG Translucent (Smoked Grey / Grey)** *(or Clear / Natural / White PETG HF)* — stealth dark smoked-graphite look when OFF, lush lateral subsurface light scatter (`Ø14–16 mm` feathered neon halos) through the built-in `0.60 mm` diffusers on BOTH sides when ON
* **Handles (`handle_aero_tri.stl` × 4):** **Bambu PETG HF** (Charcoal, Black, Brown, or matching Smoked Translucent)

### Electronics & Hardware (100% Drop-In Reusable from `led-orbit-spinner`)
* **4× CR2032** 3V lithium coin cells (`20.0 × 3.2 mm`)
* **4× 6 mm (or 5 mm) Slow-Flashing RGB LEDs** (`~3.0–3.2 V`, fits both full-height `8.6 mm` dome LEDs and shorter `5–6 mm` straw-hat LEDs; *optional: use Fast-Flashing RGB on outer LEDs 3 & 4 for a strobe-spark hybrid*)
* **1× SS12D00** mini slide switch (`4 mm` lever; body pocket `9.0 × 4.0 × 3.8 mm`)
* **4× M2×8** self-tapping screws (driven from underneath; stop `1.4 mm` safely below the flush cover top)
* **Copper foil tape** (`~10 × 10 mm` square per CR2032 pocket floor)
* **30 AWG insulated wire** (`~1 m` total — **Blue = Bus A**, **Orange = Bus B**)
* **2× ~1.2 m (120 cm)** braided nylon or kite cord (`1.0–1.5 mm` diameter)
* **Counterweight** for the `225°` pocket (`~0.5–0.8 g`, e.g., small M3 nut or solder matching the switch)

---

## 3. Printing on a Bambu Lab A1 (PETG)

### Essential PETG Preparation (High Temp Smooth PEI / Textured PEI)
1. **Dry PETG (`65 °C` for `6–8 h`)** before printing to keep the `Ø1.7 mm` screw pilots, `Ø3.0 mm` hub cord holes, and seamless `0.60 mm` translucent diffuser skins clean and bubble-free.
2. **Apply a thin layer of glue stick or Bambu Liquid Glue** across the **High Temp Plate (Smooth PEI)** *(or Textured PEI Plate)* as a mandatory PETG release agent.
3. **Cool below `40 °C`** before removing parts so the `Ø143.25 mm` monocoque disc and cover stay dead-flat.
4. **Keep Ironing OFF** (ironing PETG causes nozzle blobs), use **Gyroid infill** for symmetric rotational mass, and keep part cooling modest (`20–40%`).
5. **Fit Tuning:** Print `disc_aero_tri.stl` first and test-fit a CR2032, LED, switch, and M2×8 screw. If PETG die-swell makes holes snug, set **Quality › X-Y hole compensation = `0.1 mm`** in Bambu Studio.

### Pre-Sliced Bambu Studio Plates (`Bambu Lab A1 0.4 nozzle` · `High Temp Plate` · **Supports OFF**)
Open any `.gcode.3mf` directly in Bambu Studio / Bambu Handy and send to the A1 (or slice the raw STLs flat on `Z = 0` with these exact settings):

| Plate | Pre-Sliced File | Qty | Process Preset | Filament (Nozzle / Bed) | Walls / Infill | Est. Time & Weight |
|---|---|---:|---|---|---|---|
| **1** | `disc_aero_tri_A1_PETG.gcode.3mf` | 1 | `0.20mm Strength @BBL A1` | `Bambu PETG Translucent` (`250/245 °C` / `70 °C`) | **6** / **40% Gyroid** | **`3h 23m`** · `66.3 g` |
| **2** | `cover_aero_tri_A1_PETG.gcode.3mf` | 1 | `0.12mm Fine @BBL A1` | `Bambu PETG Translucent` (`250/245 °C` / `70 °C`) | **4** / **40% Gyroid** | **`2h 16m`** · `37.0 g` |
| **3** | `handles_x4_aero_tri_A1_PETG.gcode.3mf` | 4 | `0.12mm Fine @BBL A1` | `Bambu PETG HF` (`230/240 °C` / `70 °C`) | **4** / **25% Gyroid** | **`57m`** · `17.3 g` |

*(All 3 plates have **Ironing OFF**, **Supports OFF**, **Brim OFF**, and **Seam = Back**. Re-slice anytime with `tools/make_bambu_3mf.py`.)*

---

## 4. Electronics, Wiring & Exploded Assembly

![Circuit Schematic and Aero-Tri Wiring Map](circuit_wiring_map.png)

![Exploded Monocoque Assembly](preview_aero_tri_exploded.png)

### Circuit Schematic
```text
CR2032 #1 (0°)   (+) ─ LED 1 (UP,   18°,  r=56.2, Top 0.6mm) ─┐
CR2032 #2 (90°)  (+) ─ LED 2 (DOWN, 108°, r=56.2, Bot 0.6mm) ─┤
CR2032 #3 (180°) (+) ─ LED 3 (UP,   198°, r=63.4, Top 0.6mm) ─┼─► Bus A (Blue)
CR2032 #4 (270°) (+) ─ LED 4 (DOWN, 288°, r=63.4, Bot 0.6mm) ─┘        │
                                                                  [SS12D00 Switch]
                     4× CR2032 (−) copper pads ◄── Bus B (Orange) ─────┘
```

### Wiring & Mechanical Steps
1. **Lay Bus A (Blue) & Bus B (Orange):** Run both **30 AWG insulated wires** around the circular `r = 59.8 mm` bus ring (`Z = 2.4 mm`), starting and ending at the **`45°` switch pocket**.
2. **Copper Tape `−` Pads:** At each of the 4 CR2032 pockets (`0°`, `90°`, `180°`, `270°`), strip a short spot on **Bus B (Orange)** while keeping **Bus A (Blue)** insulated underneath. Stick a `~10 × 10 mm` square of **copper foil tape** onto each pocket floor and solder the stripped Bus B spot flat to the tape.
3. **Seat the 2× UP LEDs (`18°` at `r = 56.2 mm` & `198°` at `r = 63.4 mm`):** Drop **dome-up** deep onto the `Z = 1.8 mm` shelf (`9.2 mm` headroom up to the cover's seamless `0.60 mm` frosted ceiling — gives a `0.6+ mm` air gap to soften hotspots and drive wide lateral rim scatter). Bend the **long leg (`+` anode)** up through the cell-facing vertical wire-riser notch into the shallow top groove so it rests across the top of its CR2032 cell. Route the **short leg (`−` cathode)** into the radial slot and solder to **Bus A (Blue)**.
4. **Seat the 2× DOWN LEDs (`108°` at `r = 56.2 mm` & `288°` at `r = 63.4 mm`):** Drop **dome-down** into the internal air-gap bore (the `Ø4.4 mm` step seats `6 mm` LEDs `0.94 mm` and `5 mm` LEDs `0.59 mm` above the flush `0.60 mm` bottom diffuser skin; cover underside `3.0 mm` relief pockets and lead slots clear full `8.6 mm` flanges and bent `+` leads). Bend the **long leg (`+`)** into the top groove over its CR2032 cell and solder the **short leg (`−`)** to **Bus A (Blue)**.
5. **Install Switch (`45°`) & Counterweight (`225°`):** Trim SS12D00 pins to `~2 mm`, solder **Bus A (Blue)** to the **center pin** and **Bus B (Orange)** to **one outer pin**, and press the switch into the `45°` pocket (lever pointing up). Add an equal `~0.5–0.8 g` counterweight into the `225°` pocket.
6. **Insert Cells & Close Monocoque Cover:** Drop all 4 CR2032 cells **`+` side UP**, test the switch, then drop `cover_aero_tri.stl` straight down onto the **6 tapered blade alignment bosses** (zero separate lenses or glue needed!). Flip over and fasten **4× M2×8 self-tapping screws** from underneath (`345°`, `75°`, `165°`, `255°`) until snug.

---

## 5. Cord Rigging (Mandatory Midpoint Knot)

For each of the **2× ~1.2 m cords**:
1. **Fold the cord in half** and tie **one overhand stopper knot right at the midpoint** (keeps the loop locked inside the bottom handle's `Ø7.4 mm` pocket so it cannot slip back through the `Ø4.2 mm` bore).
2. **Seat the Bottom Handle:** Feed both free ends through the Bottom Handle starting from the **recessed knot pocket side**, seating the midpoint knot snugly inside the pocket.
3. **Thread the Hub:** Pass one strand through **each of the 2 left hub holes** (for Loop 1) or **2 right hub holes** (for Loop 2).
4. **Seat the Top Handle:** Feed both ends into the Top Handle from the plain side, verify both halves are equal length so the disc stays dead-center, tie both free ends together into one knot tucked inside its `Ø7.4 mm` pocket, and trim excess.
5. **Spin & 3D POV Tricks:** Hold **2 handles per hand** (one strand from each loop per hand), wind up, pull apart smoothly as the cords unwind, and relax as they pass zero twist. Once buzzing, tilt or orbit your hands in 3D to paint full **soft glowing spheres, spirograph tubes, and feathered neon ribbons** through the seamless smoked-translucent rim on both sides.

---

## 6. Parametric Tuning

All parameters sit at the top of [build_disc.py](build_disc.py), [build_cover.py](build_cover.py), and [build_handle.py](build_handle.py):
* `SPOKE_W`, `BLADE_CHAMFER`, `WINDOW_FILLET_RIM`, `WINDOW_FILLET_HUB` — Thunderbolt blade width (`17.6 mm`), `45°` bevel depth (`3.0 mm`), and D-window corner radii
* `DIFFUSER_FLOOR_H`, `DIFFUSER_MOUTH_D`, `DIFFUSER_ROOF_D`, `DOWN_GAP_POCKET_D` — seamless `0.60 mm` frosted diffuser skins (top & bottom) and built-in air-gap dispersion pockets
* `CELL_D`, `LED_HOLE_D`, `LED_FLANGE_D`, `ALIGN_SOCK_R`, `SCREW_PILOT_D` — PETG hardware & alignment clearances
