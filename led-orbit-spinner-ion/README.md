# Ion Orbit LED Spinner (Scaled Ø143.25 mm · Clear Translucent PETG Edition)

A parametric **Build123d (OpenCASCADE B-Rep)** scaled adaptation of the **GloFX 3-LED Ion Orbit**, engineered to match the exact **`Ø143.25 mm` diameter (`450.03 mm` circumference)** of `led-orbit-spinner` and `led-orbit-spinner-aero-tri` while delivering an agile open-hoop silhouette, **100% solid concentric fiber-optic light-pipe rim**, and **ground-up wire-free 3-pod electronics** on a **Bambu Lab A1 (PETG)**.

Three straight-flanked faceted diamond pods (`90°`, `210°`, `330°`) surround an open `~63%` negative-space frame ringed by a sleek `6.4 mm` solid translucent hoop. Each pod houses a self-contained **CR2032 + radial 6 mm RGB LED + side-recessed `SS12D00` switch** — **zero wires cross the central hub**, giving mathematically exact **`0.000 mm` rotational balance** (`COM = [0.000, 0.000, 5.850] mm`) and letting you stagger-switch Slow-Flashing RGB LEDs `~1 s` apart for tri-color out-of-phase rainbow trails.

![Hero Render](preview_ion_hero.png)
![Top View](preview_ion_top.png)

---

## 1. Project Files

| File | Purpose |
|---|---|
| `shell_bottom_ion.stl` / `shell_bottom_ion.step` | **Print ×1.** `Ø143.25 × 5.80 mm` bottom clamshell (`7.20 mm` with `3×` castellated rim lock tabs, `3×` pod alignment pins, `3×` CR2032 bays, `3×` split radial 6 mm LED cradles, `3×` side-recessed `SS12D00` pockets, `3×` hidden underside `M2×8` bores, flush central `M3` hex nut pocket, `4×` chamfered `Ø3.2 mm` cord holes, `0` supports) |
| `shell_top_ion.stl` / `shell_top_ion.step` | **Print ×1.** `Ø143.25 × 5.80 mm` top clamshell (`6.20 mm` with `3×` integrated **X-Clip** battery pressure ribs, `3×` female rim lock recesses, `3×` radial LED upper cradles, `3×` upper switch pockets, `3×` blind `M2` thread pilots, captive `"Never Lose a Screw"` `M3` hub collar, `4×` chamfered cord holes, `0` supports) |
| `handle_t2_ion.stl` / `handle_t2_ion.step` | **Print ×2** *(classic GloFX 2-handle orbit)* **or ×4** *(4-handle buzzing)*. `56.0 × 14.35 × 10.67 mm` GloFX T2-inspired tapered torpedo handle with central quick-hitch waist groove, `Ø4.2 mm` cord bore, and `Ø6.8 mm` recessed knot pocket (`0.0%` overhangs) |
| `shell_bottom_ion_A1_PETG.gcode.3mf` | **Ready-to-print Plate 1.** Pre-sliced for Bambu Lab A1 (`High Temp Plate`, `Bambu PETG Translucent`, `0.16mm Optimal`, 8 solid walls, 25% Gyroid, `2h 26m`, `47.9 g`) |
| `shell_top_ion_A1_PETG.gcode.3mf` | **Ready-to-print Plate 2.** Pre-sliced for Bambu Lab A1 (`High Temp Plate`, `Bambu PETG Translucent`, `0.16mm Optimal`, 8 solid walls, 25% Gyroid, `2h 28m`, `47.9 g`) |
| `handles_x2_ion_A1_PETG.gcode.3mf` | **Ready-to-print Plate 3A (Classic 2-Handle Orbit).** Pre-sliced for Bambu Lab A1 (`High Temp Plate`, `Bambu PETG HF`, `0.12mm Fine`, 2× cloned T2 handles, 4 walls, 25% Gyroid, `30m`, `8.2 g`) |
| `handles_x4_ion_A1_PETG.gcode.3mf` | **Ready-to-print Plate 3B (4-Handle Buzzing Mode).** Pre-sliced for Bambu Lab A1 (`High Temp Plate`, `Bambu PETG HF`, `0.12mm Fine`, 4× cloned T2 handles, 4 walls, 25% Gyroid, `1h 00m`, `16.3 g`) |
| `spinner_assembly_ion.step` | Combined 2-part B-Rep assembly (`Ø143.25 × 11.60 mm`, verified `0` collisions, mechanically connected, **`0.000 mm` COM radial offset**) |
| `build_shell_bottom.py`, `build_shell_top.py`, `build_handle.py`, `build_assembly.py` | Parametric Build123d source scripts (all dimensions in mm at top of each script) |
| `assembly_wiring_diagram.png` | High-res exploded assembly & wiring poster (real Cycles CAD render, wire-free 3-pod circuit callouts, X-Clip stack-up cross-section, and T2 cord-rigging inset) |
| `circuit_wiring_map.png` | Ground-up wire-free 3-pod circuit schematic & physical bottom-shell cavity map |
| `cord_rigging_guide.png` | Step-by-step visual guide for threading both 2-handle GloFX orbit leashes (Option A) and 4-handle buzzing loops (Option B) through the 4 hub holes and T2 handles |
| `visual_comparison.png` | Orientation-matched visual verification gate comparing reference photos vs. final Blender renders |
| `preview_ion_exploded.png`, `preview_ion_bottom.png` | Blender Cycles exploded 50/50 clamshell & underside fastener views |

---

## 2. Bill of Materials

### Filament (PETG)
* **Bottom & Top Clamshells (`shell_bottom_ion.stl` + `shell_top_ion.stl`):** **Bambu PETG Translucent (Clear)** *(recommended — lights up the solid `6.4 mm` outer hoop like a fiber-optic neon ring and illuminates all 3 crystal pods from within; also prints cleanly in **Smoked Grey Translucent** or **Opaque Black PETG HF**)*
* **T2 Torpedo Handles (`handle_t2_ion.stl` × 2 or × 4):** **Bambu PETG HF (Black / Charcoal)** or matching Clear Translucent

### Electronics & Hardware
* **3× CR2032** 3V lithium coin cells (`20.0 × 3.2 mm`)
* **3× 6 mm (or 5 mm) Slow-Flashing RGB LEDs** (`~3.0–3.2 V`, radial mount; lightly scuff clear domes with 800-grit sandpaper for maximum 360° light-pipe coupling into the clear outer rim)
* **3× SS12D00** mini slide switches (`4 mm` lever; body pocket `9.0 × 4.0 × 4.0 mm`)
* **1× M3×10** socket or button head screw + **1× M3 hex nut** (`5.5 mm` AF — central `"Never Lose a Screw"` hub fastener)
* **3× M2×8** self-tapping screws (driven from underneath; stop `1.6 mm` safely below the smooth top face)
* **Copper foil tape** (`~10 × 10 mm` square per CR2032 pocket floor)
* **30 AWG insulated wire** (`~6 cm` total — just `1× 18 mm` jumper per pod!)
* **2× ~1.2 m (120 cm)** braided nylon or `2 mm` satin orbit cord

---

## 3. Printing on a Bambu Lab A1 (PETG)

### Essential PETG Preparation (Smooth High Temp PEI / Textured PEI)
1. **Dry PETG (`65 °C` for `6–8 h`)** before printing so the Clear Translucent outer hoop prints crystal-bright and the `Ø1.7 mm` M2 pilots and `Ø3.2 mm` cord holes stay string-free.
2. **Apply a thin layer of glue stick or Bambu Liquid Glue** on the Textured PEI Plate (or High Temp Smooth PEI Plate) as a PETG release agent.
3. **Cool the bed below `40 °C`** before removing parts so both `Ø143.25 mm` clamshell halves stay dead-flat.
4. **Keep Ironing OFF** (ironing PETG causes nozzle blobs), use **Gyroid infill** for symmetric rotational mass, and keep part cooling modest (`20–40%`).
5. **Solid Light-Pipe Hoop Setting:** Set **Wall loops = 6–8** on both shells so the `6.4 mm` outer perimeter hoop prints **100% solid concentric Clear PETG** with zero infill voids — dramatically boosting fiber-optic light piping around the full circumference!
6. **Fit Tuning:** Print `shell_bottom_ion.stl` first and test-fit a CR2032, LED, SS12D00 switch, and M3 hex nut. If PETG die-swell makes pockets snug, set **Quality › X-Y hole compensation = `0.1 mm`** in Bambu Studio.

### Pre-Sliced Bambu Studio Plates (`Bambu Lab A1 0.4 nozzle` · `High Temp Plate` · **Supports OFF**)
Open any `.gcode.3mf` directly in Bambu Studio / Bambu Handy and send to the A1 (or slice the raw STLs flat on `Z = 0` with these exact settings):

| Plate | Pre-Sliced File | Qty | Process Preset | Filament (Nozzle / Bed) | Walls / Infill | Est. Time & Weight |
|---|---|---:|---|---|---|---|
| **1** | `shell_bottom_ion_A1_PETG.gcode.3mf` | 1 | `0.16mm Optimal @BBL A1` | `Bambu PETG Translucent` (`250/245 °C` / `70 °C`) | **8** / **25% Gyroid** | **`2h 26m`** · `47.9 g` |
| **2** | `shell_top_ion_A1_PETG.gcode.3mf` | 1 | `0.16mm Optimal @BBL A1` | `Bambu PETG Translucent` (`250/245 °C` / `70 °C`) | **8** / **25% Gyroid** | **`2h 28m`** · `47.9 g` |
| **3A** | `handles_x2_ion_A1_PETG.gcode.3mf` | 2 | `0.12mm Fine @BBL A1` | `Bambu PETG HF` (`230/240 °C` / `70 °C`) | **4** / **25% Gyroid** | **`30m`** · `8.2 g` |
| **3B** | `handles_x4_ion_A1_PETG.gcode.3mf` | 4 | `0.12mm Fine @BBL A1` | `Bambu PETG HF` (`230/240 °C` / `70 °C`) | **4** / **25% Gyroid** | **`1h 00m`** · `16.3 g` |

*(All 4 plates have **Ironing OFF**, **Supports OFF**, **Brim OFF**, and **Seam = Back**. Both shells print within `0.05 g` of each other with 8 concentric wall loops for a 100% solid fiber-optic light-pipe rim. Re-slice anytime with `tools/make_bambu_3mf.py`.)*

---

## 4. Ground-Up Wire-Free Electronics & Exploded Assembly

![Exploded Assembly & Wiring Diagram](assembly_wiring_diagram.png)

![Wire-Free 3-Pod Circuit Schematic and Cavity Map](circuit_wiring_map.png)

![Exploded 50/50 Clamshell Assembly](preview_ion_exploded.png)

### Independent Pod Circuit Schematic (Repeat ×3 at `90°`, `210°`, `330°`)
```text
   ┌──── Uncut LED (+) Long Leg (clamped flat by Top Shell X-Clip rib) ────┐
   │                                                                       ▼
[CR2032 #N (+ UP)]                                                  [6mm Radial RGB]
   │  (r = 37.5 mm)                                                   (r = 62..70.6)
   │                                                                       │
   └── 1× 18 mm 30 AWG wire ◄── [SS12D00 Pin 3 / Pin 2] ◄── Short (-) Leg ─┘
      to (-) copper foil pad         (side cheek)
```

### Wiring & Mechanical Assembly Steps
1. **Install Central M3 Hardware:** Press `1× M3 hex nut` into the flush center hex pocket on the outside bottom of `shell_bottom_ion.stl`. Thread `1× M3×10 screw` gently through the `0.8 mm` captive PETG collar inside `shell_top_ion.stl` once — it now stays captured inside the top shell whenever you swap batteries ("Never Lose a Screw").
2. **Apply Copper Tape `−` Pads:** Stick a `~10 × 10 mm` square of **copper foil tape** flat onto the floor (`Z = 1.6 mm`) of each of the 3 CR2032 pockets (`90°`, `210°`, `330°`).
3. **Wire Each Self-Contained Pod (×3):** Trim the `SS12D00` pins to `~2 mm`. Solder one `18 mm` 30 AWG wire from **Pin 3 (outer)** to the CR2032 pocket's copper tape `−` pad, routing it down the perpendicular wire groove. Drop a `6 mm` (or `5 mm`) RGB LED horizontally into the split radial cradle (`flange at r = 61.8 mm`, dome tip resting `1.0 mm` safely inside the `Ø143.25 mm` rim U-notch). Solder the **short `−` leg** directly to **Pin 2 (center)** of the `SS12D00` and seat the switch sideways in the `+v` cheek pocket (lever projecting `1.8 mm` into the open window).
4. **Route the Uncut `+` Anode Leg:** Leave the LED's **long `+` leg** uncut and bend it straight back across the center of the CR2032 pocket (`r = 37.5 mm`).
5. **Drop Cells & Test Phase Stagger:** Place `3× CR2032` cells **`+` side UP** underneath each bent `+` leg and press gently to verify each pod lights cleanly when its side switch is flipped ON. Flip the 3 Slow-Flashing RGB switches `~1 s` apart to see them cycle **out of phase**!
6. **Close the 50/50 Clamshell:** Align the 3 pod neck pins and 3 castellated outer rim locks (`30°`, `150°`, `270°`), press `shell_top_ion.stl` straight down (its three **`+`-shaped X-Clip ribs** protrude `0.40 mm` into each cell bay to clamp every uncut `+` anode leg flat onto its CR2032 top face with zero rattle or flicker, while acting as visual `+`-side-UP polarity markers!), tighten the central **M3×10** screw, and snug the **3× underside M2×8** screws until flush.

---

## 5. Dual Cord Rigging (T2 Handles · 2-Handle OR 4-Handle)

![Cord & T2 Torpedo Handle Rigging Guide](cord_rigging_guide.png)

The 4 compass-arranged `Ø3.2 mm` chamfered hub holes (`0°`, `90°`, `180°`, `270°` at `r = 9.5 mm` — `19 mm` opposing span) natively support both rigging styles:

### Option A — Classic GloFX 2-Handle Orbit (`2× handle_t2_ion.stl`, Recommended First Build)
Use `2× ~1.0–1.2 m` (`2 mm` satin or braided) cords — one **Blue (Left Leash)** and one **Orange (Right Leash)**:
1. **Left Leash (Blue):** Starting on the **Top Face** (M3 screw side), push one end of the Blue cord down through the **`TOP (90°)`** hole, bridge flat across the **Bottom Face** (over the flush M3 hex nut), and push it back up through **`BOT (270°)`**. Pull until both Blue tails exiting the Top Face are equal length (`~45–55 cm`). The U-bridge on the Bottom Face physically locks the leash so it can never pull through.
2. **Flip & Right Leash (Orange):** Flip the disc to the **Bottom Face**, push one end of the Orange cord down through **`LEFT (180°)`**, bridge flat across the **Top Face** (over the flush M3 screw head), and push it back up through **`RIGHT (0°)`**. Pull both Orange tails equal to the Blue leash (`0.0 mm` wobble, coaxial `19 mm` torque arm).
3. **Attach `2×` T2 Torpedo Handles:** **Method 1 (Recommended — Zero-Slip):** Push both ends of each leash up through the **`Ø4.2 mm` center bore** from the flat `Z = 0` chamfered side, match left & right lengths precisely, tie one bulky double-overhand or figure-8 stopper knot tucked flush inside the top **`Ø6.8 mm` pocket**, trim to `~5 mm`, and lightly melt the tips. **Method 2 (Quick-Swap):** Tie each leash's two ends into a closed loop and **girth-hitch (lark's head)** the loop around the **`9.2 mm` central waist groove** for 3-second handle swaps.

### Option B — 4-Handle Buzzing Mode (`4× handle_t2_ion.stl`)
For each of the `2× ~1.2 m` cords, fold in half and tie **one overhand stopper knot right at the midpoint**, seat it inside one handle's `Ø6.8 mm` pocket, pass both strands straight through **2 adjacent hub holes** (`TOP 90° + LEFT 180°` for Loop 1; `RIGHT 0° + BOT 270°` for Loop 2), feed both ends into the opposite handle, equalize lengths, and tie one knot inside its `Ø6.8 mm` pocket. Hold **2 handles per hand** (1 from each loop).

---

## 6. Visual Verification & Parametric Tuning

![Side-by-Side Reference vs Final CAD Verification](visual_comparison.png)

All key dimensions sit at the top of [build_shell_bottom.py](build_shell_bottom.py), [build_shell_top.py](build_shell_top.py), and [build_handle.py](build_handle.py):
* `DISC_OD`, `RIM_W`, `HALF_H`, `OUTER_BEVEL` — `Ø143.25 mm` circumference (`450.03 mm`), `6.425 mm` solid light-pipe hoop, `5.80 + 5.80 = 11.60 mm` split, and `45°` crystal bevels
* `POD_NECK_U/V`, `POD_SHOULDER_U/V`, `POD_TIP_U/V`, `MEDALLION_R` — straight-flanked diamond pod geometry and `45°` V-groove circular medallions
* `NOTCH_HALF_W`, `LED_FLANGE_U0/U1`, `LED_BARREL_D`, `XCLIP_TOP_Z` — radial 6 mm LED cradle, `1.0 mm` recessed rim protection, and top X-Clip battery contact pressure
* `LOCK_ARC_DEG`, `LOCK_R_IN`, `LOCK_TAB_H`, `M3_CAPTIVE_D` — `6×` castellated rim interlocks (`0.15 mm` PETG clearance) and captive central M3 hub retention
