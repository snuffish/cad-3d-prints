# LED Orbit Spinner (PETG · Bidirectional Flashing RGB Edition)

A parametric **Build123d (OpenCASCADE B-Rep)** string whirligig ("buzzer") with **bidirectional 2-Up / 2-Down 6 mm flashing RGB LEDs**, **CR2032 coin cells**, a **single master slide switch**, and an **Option 1 Frosted Vortex Window** cover—engineered to be printed in **PETG on a Bambu Lab A1**.

When spun, the 2 top-facing LEDs (`r = 53.0 mm` & `r = 63.5 mm`) and 2 bottom-facing LEDs (`r = 53.0 mm` & `r = 63.5 mm`) draw **two glowing RGB orbits on both sides**, while the `0.6 mm` frosted vortex windows diffuse the shifting colors across the rim.

![Hero Render](preview_option1_verify_hero.png)
![Top View](preview_option1_verify_top.png)

## Table of Contents
1. [Project Files](#1-project-files)
2. [Bill of Materials (BOM)](#2-bill-of-materials-bom)
3. [Printing on a Bambu Lab A1 (PETG)](#3-printing-on-a-bambu-lab-a1-petg)
4. [Electronics & Wiring](#4-electronics--wiring)
5. [Final Mechanical & Cord Assembly](#5-final-mechanical--cord-assembly)
6. [Parametric Tuning (Optional)](#6-parametric-tuning-optional)

---

## 1. Project Files

| File | Purpose |
|---|---|
| `disc_remake_A1_PETG.gcode.3mf` | **Print directly on Bambu Lab A1.** Pre-sliced PETG HF plate (`0.20mm Strength`, 6 walls, 40% gyroid, Textured PEI, ~`2h 35m`, `69.5 g`) |
| `cover_remake_A1_PETG.gcode.3mf` | **Print directly on Bambu Lab A1.** Pre-sliced PETG Translucent plate (`0.12mm Fine`, 4 walls, 40% gyroid, Textured PEI, ~`1h 38m`, `27.1 g`) |
| `handles_x4_A1_PETG.gcode.3mf` | **Print directly on Bambu Lab A1.** Pre-sliced 4× handle plate in PETG HF (`0.12mm Fine`, 4 walls, 25% gyroid, Textured PEI, ~`57m`, `17.3 g`) |
| `disc_remake.stl` / `disc_remake.step` | **Print ×1.** Ø143.25 × 8.2 mm disc (`r = 71.63 mm`, `C = 450.0 mm`): 6 Vortex spokes, 4-hole bell-mouthed hub, 4× CR2032 pockets with pry notches, 2-Up/2-Down 6 mm LED seats, bus channel, `45°` switch pocket, `225°` counterweight pocket, and registration lip |
| `cover_remake.stl` / `cover_remake.step` | **Print ×1.** Ø143.25 × 3.4 mm cover ring: 4× Z-stepped frosted vortex windows (`0.6 mm` diffuser floors), 2× top LED craters, chamfered `45°` switch slot, M2 screw pilots, and matching registration groove |
| `handle_remake.stl` / `handle_remake.step` | **Print ×4.** 52 × 14 mm ergonomic waisted toggle handle with recessed knot pocket and bell-mouthed cord entry |
| `spinner_assembly_remake.step` | Combined 2-part B-Rep assembly (`Spinner_Disc_Bidirectional` + `Spinner_Cover_Option1_Vortex`) |
| `build_disc.py`, `build_cover.py`, `build_handle.py`, `build_assembly.py` | Parametric Build123d source scripts (all dimensions in mm at top of each file) |
| `circuit_schematic.png` | Electrical circuit schematic & physical ring wiring map |
| `assembly_wiring_diagram.jpg` | Exploded assembly & bus-wiring diagram |
| `cord_assembly_guide.jpg` | Step-by-step cord threading, knot, and spinning guide |

---

## 2. Bill of Materials (BOM)

| Category | Item | Qty | Spec / Size | Notes |
|---|---|---:|---|---|
| **Filament** | Bambu PETG HF (Disc) | `~70 g` | `1.75 mm` (Red or bold opaque) | `disc_remake_A1_PETG.gcode.3mf` (`69.53 g` est.) |
| **Filament** | Bambu PETG Translucent (or White PETG HF) | `~27 g` | `1.75 mm` (Clear / Natural / White) | `cover_remake_A1_PETG.gcode.3mf` (`27.08 g` est.); diffuses `0.6 mm` windows |
| **Filament** | Bambu PETG HF (Handles) | `~18 g` | `1.75 mm` (Charcoal / Brown / Accent) | `handles_x4_A1_PETG.gcode.3mf` (`17.29 g` est. for 4×) |
| **Electronics** | CR2032 3V lithium coin cells | **4** | `20.0 × 3.2 mm` | Seated `+` side UP (`~12.0 g` total) |
| **Electronics** | 6 mm Flashing RGB LEDs | **4** | `~3.0–3.2 V`, built-in RGB IC | 2× UP (`0°, 180°`) + 2× DOWN (`90°, 270°`) |
| **Electronics** | SS12D00 mini slide switch | **1** | `4 mm` lever (`9.0 × 4.0 × 3.8 mm` body) | Master power switch at `45°` |
| **Wiring** | Copper foil tape | **4 pads** | `~10 × 10 mm` squares (conductive adhesive) | `−` contact pads on each CR2032 pocket floor |
| **Wiring** | 30 AWG insulated wire | `~1 m` | Thin wire-wrap wire (2 colors recommended) | Bus A (LED `−` cathodes) & Bus B (cell `−` pads) |
| **Hardware** | M2×8 self-tapping screws | **4** | `M2 × 8 mm` pan/button head | Driven from underneath (`345°, 75°, 165°, 255°`) |
| **Hardware** | Counterweight | **1** | `~0.5–0.8 g` (M3 nut, solder, or hot glue) | Placed in `225°` pocket opposite `45°` switch |
| **Cords** | Braided nylon or kite cord | **2** | `~1.2 m (120 cm)` each, `Ø1.0–1.5 mm` | 1× Left Loop + 1× Right Loop (`0.9–1.0 m` for young kids) |
| **Tools** | Soldering iron + rosin-core solder | **1** | Fine tip + wire strippers & flush cutters | For Bus A / Bus B, LED `−` legs, and switch pins |
| **Tools** | PH0 / PH1 screwdriver & tweezers | **1** | Small precision driver | For M2×8 screws and bending LED legs |
| **Tools** | Glue stick or Bambu Liquid Glue | **1** | PVA bed-release glue | **Required** for PETG on High Temp / Textured PEI |

---

## 3. Printing on a Bambu Lab A1 (PETG)

### Essential PETG Preparation
1. **Dry your PETG** before printing (`65 °C` for `6–8 hours` if not freshly opened) to prevent stringing inside the `Ø1.7 mm` screw pilots and `Ø3.0 mm` cord holes.
2. **Apply a thin layer of glue stick** onto the **Textured PEI Plate**. PETG can bond *too* aggressively to bare PEI; glue acts as a clean release agent.
3. **Cool before removing:** Let the bed cool **below `40 °C`** before flexing parts off so the `Ø143.25 mm` disc and cover stay dead-flat.
4. **Print `disc_remake.stl` first** and test-fit a CR2032 cell, a 6 mm LED, the SS12D00 switch, and an M2×8 screw. If holes feel snug due to PETG die-swell, set **Quality › X-Y hole compensation = `0.1 mm`** in Bambu Studio.

### Ready-to-Print Bambu Lab `.gcode.3mf` Files
All three plates are pre-configured and pre-sliced for **Bambu Lab A1 (0.4 mm nozzle · Textured PEI Plate · PETG)**—send them straight to your printer via Bambu Studio, Bambu Handy, or microSD card:

* `disc_remake_A1_PETG.gcode.3mf` — ~`2h 35m`, `69.53 g` (`Bambu PETG HF`)
* `cover_remake_A1_PETG.gcode.3mf` — ~`1h 38m`, `27.08 g` (`Bambu PETG Translucent`)
* `handles_x4_A1_PETG.gcode.3mf` — ~`57m`, `17.29 g` (`Bambu PETG HF`, all 4 handles arranged)

### Bambu Studio Slicer Settings (`Bambu Lab A1 0.4 nozzle` · `Textured PEI Plate`)
All STLs are exported in mm and already oriented flat on `Z = 0`—**do not rotate them** and **leave Supports OFF**.

| Plate | File | Qty | Process Preset | Wall Loops | Infill | Seam | Notes |
|---|---|---:|---|---:|---|---|---|
| **1** | `disc_remake.stl` | 1 | `0.20mm Strength @BBL A1` | **6** | **40% Gyroid** | Back | Gyroid keeps rotational mass symmetric |
| **2** | `cover_remake.stl` | 1 | `0.12mm Fine @BBL A1` | **4** | **40% Gyroid** *(or 100% Concentric for Translucent PETG)* | Back | **Ironing OFF** (ironing PETG causes blobs) |
| **3** | `handle_remake.stl` | 4 | `0.12mm Fine @BBL A1` | **4** | **25% Gyroid** | Back | Clone to 4 copies and press **A** to auto-arrange |

* **PETG Cooling Tip:** Keep part cooling fan modest (`20–40%`, standard Bambu PETG HF profile) for strong layer-to-layer adhesion on the spokes and cord hub.

---

## 4. Electronics & Wiring

![Electrical Circuit Schematic & Ring Wiring Map](circuit_schematic.png)

![Exploded Assembly & Wiring Diagram](assembly_wiring_diagram.jpg)

### Circuit Schematic
```text
CR2032 1 (+) ── LED 1 (UP,   0°,   r=53.0 mm) ──┐
CR2032 2 (+) ── LED 2 (DOWN, 90°,  r=53.0 mm) ──┤
CR2032 3 (+) ── LED 3 (UP,   180°, r=63.5 mm) ──┼── Bus A (cathodes) ── Switch ── Bus B ──┬── all 4× CR2032 (−)
CR2032 4 (+) ── LED 4 (DOWN, 270°, r=63.5 mm) ──┘                                         └── (copper tape pads)
```
Each cell drives only its own LED so cells never charge each other, and the switch breaks the shared negative return path. Because each flashing RGB LED has its own internal IC, the 4 LEDs naturally drift out of phase into a shifting RGB spiral.

### Wiring Steps
1. **Lay Bus A & Bus B:** Run two **30 AWG insulated wires** around the `3.0 mm` circular bus channel (`r = 59.0 mm`, dipping under all 4 cell pockets). Start and end both wires at the **`45°` switch pocket**.
2. **Copper Tape `−` Pads:** At each of the 4 cell pockets, strip a short spot on **Bus B** (keep **Bus A** insulated underneath). Stick a `~10 × 10 mm` square of **copper foil tape** onto the pocket floor and solder the stripped Bus B spot flat onto the copper tape.
3. **Seat the 4× 6 mm Flashing RGB LEDs (2 Up, 2 Down):**
   * **Top-Facing (`0°` at `r = 53.0 mm` & `180°` at `r = 63.5 mm`):** Drop **dome-up** into the top flange seats (`Ø7.4 mm`).
   * **Bottom-Facing (`90°` at `r = 53.0 mm` & `270°` at `r = 63.5 mm`):** Drop **upside-down (dome-down)** from the top of the disc until the flange rests on the internal `Z = 2.2 mm` shelf and the dome sits inside the bottom crater.
   * **For all 4 LEDs:** Bend the **long leg (`+` anode)** along the wide `2.4 mm` channel so it lies across the top of its cell pocket. Route the **short leg (`−` cathode)** down the narrow `1.4 mm` slot and solder it to a stripped spot on **Bus A** (never touching the cell).
4. **Install the Switch (`45°`):** Trim the SS12D00 pins to `~2 mm`. Solder **Bus A** to the **center pin** and **Bus B** to **one outer pin**. Press the switch into the `45°` pocket with the lever pointing up.
5. **Insert Cells & Test:** Drop all 4 CR2032 cells **`+` side UP** into the `20.6 mm` pockets so each LED's long `+` leg rests on top of its cell. Flip the switch to verify all 4 RGB LEDs flash (2 on top, 2 on bottom). *(Use the semi-circular **pry notch** on the edge of each pocket to pop a cell out later.)*
6. **Balance (`225°` pocket):** Weigh the switch (`~0.5–0.8 g`) and place an equal mass (small M3 nut, solder, or hot glue) into the empty `225°` pocket opposite the switch.

---

## 5. Final Mechanical & Cord Assembly

### Cover & Screws
1. Align the switch lever with the `45°` stadium slot and press `cover_remake.stl` onto the disc's registration lip until the seam closes flush.
2. Flip the spinner over and drive **4× M2×8 self-tapping screws** in from underneath (`345°`, `75°`, `165°`, `255°`). Do not overtighten in PETG—snug is plenty.

### Cords & Handles

![Cord & Handle Assembly Guide](cord_assembly_guide.jpg)

1. **Left Loop (`~1.2 m`):** Thread down from the **Top-Left Handle** → down through the **Top-Left hub hole** → through the **Bottom-Left Handle** → back up through the **Bottom-Left hub hole** → up into the **Top-Left Handle**.
2. **Knot:** Tie both ends together in a square/overhand knot and tuck it into the **Recessed Knot Pocket** of the Top-Left Handle. *(Optional: tie a quick overhand knot or girth hitch at the Bottom-Left Handle so it stays centered when not spinning.)*
3. **Right Loop (`~1.2 m`):** Repeat the exact same steps on the **2 right hub holes** with the remaining 2 handles.
4. **How to Spin:** Hold the **2 handles on one side** in your left hand and the **2 handles on the other side** in your right hand. Swing the disc in circles to wind up the cords, then pull your hands apart and relax in rhythm.

---

## 6. Parametric Tuning (Optional)
All dimensions are defined at the top of [build_disc.py](build_disc.py), [build_cover.py](build_cover.py), and [build_handle.py](build_handle.py). Key fit parameters if you ever need to adjust for a different printer/filament:
* `CELL_D`, `CELL_H` — CR2032 pocket diameter (`20.6 mm`) and depth (`3.8 mm`)
* `LED_HOLE_D`, `LED_FLANGE_D` — 6 mm LED bore (`6.3 mm`) and flange seat (`7.4 mm`)
* `LIP_CLEAR` — Radial & axial clearance on the disc-to-cover registration lip (`0.15 mm`)
* `SCREW_CLEAR_D`, `SCREW_PILOT_D` — M2 clearance (`2.4 mm`) and cover pilot (`1.7 mm`)
* `HOLE_D` — Hub cord holes (`3.0 mm`)
