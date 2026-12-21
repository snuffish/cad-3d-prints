# Featherweight Ø95 Zero-Strain LED Orbit Spinner (Clear Translucent PETG)

A parametric **Build123d (OpenCASCADE B-Rep)** closed-discus LED orbit spinner engineered specifically to eliminate **shoulder and upper-arm muscle fatigue** on a **Bambu Lab A1 (PETG)**.

By shrinking the diameter to a nimble **`Ø95.0 × 10.0 mm` closed aerodynamic saucer** (zero open wind-catching spokes), hollowing both clamshells down to **`1.25 mm` translucent aero skins**, and tucking **`2×` CR2032 coin cells right against the center hub (`r = 21.5 mm`)**, the Featherweight Ø95 cuts assembled weight by **62%** (`~44–46.9 g` vs. `123.2 g`), slashes exact OpenCASCADE rotational inertia by **6.5×** (`48.9 g·cm²` vs. `317.2 g·cm²`), and cuts aerodynamic drag scaling (`R⁵`) by **7.8×+** compared to the `Ø143.25 mm` spinners in this repository. Pair it with a **chest-width `75–85 cm` slick cord** and [orbit-handles-twin-rings](../orbit-handles-twin-rings/README.md) to spin effortlessly with **your elbows resting comfortably at your ribs**.

![Hero Render](preview_feather_hero.png)
![Top Plan View](preview_feather_top.png)

---

## Why It Takes the Load Off Your Shoulders & Upper Arms

| Measured Metric (OpenCASCADE B-Rep) | `Ø143.25 mm` Ion Orbit | **Featherweight Ø95** | Ergonomic Impact |
|---|---:|---:|---|
| **Total Assembled Mass** | `123.2 g` | **`44–46.9 g`** | **62% less gravity sag** between pulls (arms can actually relax) |
| **Rotational Inertia (`Iz`)** | `317.2 g·cm²` | **`48.9 g·cm²`** | **6.5× lower acceleration/reversal pull force** |
| **Battery Inertia Contribution** | `3×` cells at `r = 37.5 mm` | **`2×` cells at `r = 21.5 mm`** | **~14× lower battery inertia** |
| **Aerodynamic Drag (`R⁵` + Shape)** | Open spokes · `100%` | **Closed `38.3°` discus · `12.8%`** | **7.8×+ lower air drag** — coasts smoothly off tiny wrist flicks |
| **Rotational Balance (COM Offset)** | `0.000 mm` | **`0.000 mm`** | Exact `180°` C2 symmetry — zero wobble, zero counterweight |
| **Recommended Leash Span** | `110–120 cm` | **`75–85 cm` (`38–42 cm`/side)** | **Elbows rest by your sides** (zero wide shoulder abduction) |

---

## 1. Project Files

| File | Purpose |
|---|---|
| `shell_bottom_feather.stl` / `.step` | **Print ×1.** `Ø95.0 × 5.90 mm` bottom clamshell (`14.75 cm³`, `~18.7 g` solid PETG, `38.3°` outer aero bevel, `1.25 mm` hollow skin, stepped concentric registration lip, `2×` center-loaded CR2032 pockets with pry notches, `2×` radial 6 mm LED lower cradles, `2×` upright `SS12D00` switch pockets, flush `M3` hex nut pocket, `4×` diagonal chamfered `Ø3.2 mm` cord holes, `2×` underside `M2` countersinks, `0.23%` overhang, `0` supports) |
| `shell_top_feather.stl` / `.step` | **Print ×1.** `Ø95.0 × 5.30 mm` top clamshell (`14.85 cm³`, `~18.9 g` solid PETG, matching `38.3°` aero bevel, `2×` integrated `+` **X-Clip** battery clamping ribs, `2×` flush chamfered stadium switch slots, captive `"Never Lose a Screw"` `M3` hub collar, `2×` blind `M2` pilots, `2×` alignment sockets, `0.17%` overhang, `0` supports) |
| `shell_bottom_feather_A1_PETG.gcode.3mf` | **Pre-sliced Bambu Lab A1 plate** (`High Temp Plate`, `0.16mm Optimal`, 5 walls, 15% Gyroid, `Bambu PETG Translucent`, `58m` · `17.82 g`) |
| `shell_top_feather_A1_PETG.gcode.3mf` | **Pre-sliced Bambu Lab A1 plate** (`High Temp Plate`, `0.16mm Optimal`, 5 walls, 15% Gyroid, `Bambu PETG Translucent`, `59m` · `17.93 g`) |
| `spinner_assembly_feather.step` | Combined 2-part B-Rep verification assembly (`Ø95.0 × 10.0 mm`, `0` collisions, `mechanically_connected == True`, linear `+Z` lift-off verified, `0.0000 mm` COM radial offset) |
| `build_shell_bottom.py`, `build_shell_top.py`, `build_assembly.py` | Parametric Build123d source scripts (all dimensions in mm at top of each script + automated exact B-Rep inertia audit) |
| `assembly_wiring_diagram.png` | High-res exploded assembly & wiring poster (transparent Cycles render, `X-Z` X-Clip stack-up & `38.3°` aero discus cutaway, B-Rep physics table, assembly checklist) |
| `circuit_wiring_map.png` | Top-down scale cavity map, independent 2-pod wire-free schematic, and chest-width zero-strain rigging guide |
| `visual_comparison.png` | Side-by-side visual comparison gate vs. prior `Ø143.25 mm` Ion Orbit baseline |
| `preview_feather_exploded.png`, `preview_feather_bottom.png` | Blender Cycles exploded 50/50 clamshell & flipped underside hardware renders |

---

## 2. Bill of Materials (BOM)

### Filament (PETG)
* **Bottom & Top Clamshells (`shell_bottom_feather.stl` + `shell_top_feather.stl`):** **Bambu PETG Translucent (Clear)** *(recommended — lights up the `3.3 mm` solid perimeter hoop like a continuous 360° fiber-optic halo and glows softly through both `1.25 mm` frosted saucer skins; also looks sleek in **Smoked Grey Translucent**)*

### Electronics & Hardware
* **2× CR2032** 3V lithium coin cells (`20.0 × 3.2 mm`, `6.0 g` total)
* **2× 6 mm (or 5 mm) Slow-Flashing RGB LEDs** (`~3.0–3.2 V`, radial mount — lightly scuff clear domes with 800-grit sandpaper for maximum 360° rim light-pipe scatter)
* **2× SS12D00** mini slide switches (`4 mm` lever; `9.0 × 4.0 × 3.8 mm` body)
* **1× M3×8** button or socket head screw + **1× M3 hex nut** (`5.5 mm` AF — central `"Never Lose a Screw"` hub clamp)
* **2× M2×6** *(or M2×8)* self-tapping pan-head screws (hidden underside clamps at `90°` & `270°`)
* **Copper foil tape** (`2× ~10 × 10 mm` squares for CR2032 `−` floor pads)
* **30 AWG insulated wire** (`~6 cm` total — just `2× 15 mm` jumpers per pod: Orange GND + Blue Cathode)
* **2× ~75–85 cm** slick `1.2–1.5 mm` smooth satin or micro-braided nylon cord (**chest-width span!**)
* **Handles:** Drop-in compatible with [orbit-handles-twin-rings](../orbit-handles-twin-rings/README.md) (recommended zero-clench upgrade) or `handle_t2_ion.stl`

---

## 3. Printing on a Bambu Lab A1 (PETG)

### Essential PETG Preparation (High Temp Smooth PEI Plate)
1. **Dry PETG (`65 °C` for `6–8 h`)** before printing so the `3.3 mm` Clear Translucent light-pipe hoop prints crystal-bright and the `Ø1.7 mm` M2 pilots and `Ø3.2 mm` cord holes stay string-free.
2. **Apply a thin layer of glue stick or Bambu Liquid Glue** on the **High Temp Plate (Smooth PEI)** *(mandatory release agent for PETG on Smooth PEI)*, and **cool the bed below `40 °C`** before removing parts so both `Ø95.0 mm` saucer halves stay dead-flat.
3. **Keep Ironing OFF** (ironing PETG causes nozzle blobs), use **Gyroid infill** for symmetric rotational mass, and keep part cooling modest (`20–40%`).
4. **Solid Light-Pipe Hoop + Featherweight Weight:** Set **Wall loops = 5** (`0.4 mm` nozzle) and **15% Gyroid infill** — this prints the `3.3 mm` outer light-pipe hoop as **100% solid concentric Clear PETG** while keeping every interior boss light (`~17.5 g` per half, `~44 g` total assembled).
5. **Fit Tuning:** Print `shell_bottom_feather.stl` first and test-fit a CR2032, 6 mm LED, `SS12D00` switch, and M3 hex nut. If PETG die-swell makes pockets snug, set **Quality › X-Y hole compensation = `0.1 mm`** in Bambu Studio.

### Pre-Sliced Bambu Lab A1 Plates (`High Temp Plate` · **Supports OFF**)

| Plate | Pre-Sliced `.gcode.3mf` (STL) | Qty | Process Preset | Filament (Nozzle / Bed) | Walls / Infill | Est. Time / Filament |
|---|---|---:|---|---|---|---|
| **1** | `shell_bottom_feather_A1_PETG.gcode.3mf` (`shell_bottom_feather.stl`) | 1 | `0.16mm Optimal @BBL A1` | `Bambu PETG Translucent` (`250/245 °C` / `70 °C`) | **5** / **15% Gyroid** | `58m` · `17.82 g` (`5.93 m`) |
| **2** | `shell_top_feather_A1_PETG.gcode.3mf` (`shell_top_feather.stl`) | 1 | `0.16mm Optimal @BBL A1` | `Bambu PETG Translucent` (`250/245 °C` / `70 °C`) | **5** / **15% Gyroid** | `59m` · `17.93 g` (`5.96 m`) |

*(All plates use `seam=back`, `ironing=OFF`, `support=OFF`, `brim=OFF`, and `curr_bed_type=High Temp Plate`. Combined PETG across both shells is `35.75 g` / `~1h 57m`. Re-slice anytime via `tools/make_bambu_3mf.py` with `--set "curr_bed_type=High Temp Plate"`.)*

---

## 4. Exploded Assembly, Wire-Free Circuit & Visual Comparison

![Exploded Assembly & Wiring Diagram](assembly_wiring_diagram.png)

![2-Pod Wire-Free Circuit & Chest-Width Rigging Map](circuit_wiring_map.png)

### Visual Comparison vs. Prior Ø143.25 mm Ion Orbit Baseline

![Visual Comparison vs Ion Orbit](visual_comparison.png)

### Independent Pod Circuit Schematic (Repeat ×2 at `0°` and `180°`)
```text
   ┌─── Uncut LED (+) Long Leg (clamped flat by Top Shell "+" X-Clip) ───┐
   │                                                                     ▼
[CR2032 (+ UP)]                                                  [6mm Radial RGB]
   │  (r = 21.5 mm)                                              (r = 34.4..43.5)
   │                                                                     │
   └── 15 mm Orange 30 AWG ◄── [SS12D00 Pin 3 | Pin 2] ◄── 15 mm Blue ───┘
      to (−) copper foil pad        (flush top slot)        to LED (−) leg
```

### 5-Minute Assembly Steps
1. **Install Central M3 Hardware:** Press `1× M3 hex nut` into the flush center hex pocket on the underside of `shell_bottom_feather.stl`. Thread `1× M3×8` screw once through the `0.80 mm` captive PETG collar in `shell_top_feather.stl` so it stays retained during future battery changes.
2. **Copper Tape `−` Pads:** Stick `1× 10 × 10 mm` conductive copper foil tape square flat onto the floor (`Z = 1.25 mm`) of each of the `2×` CR2032 pockets (`0°` and `180°`).
3. **Wire Each Independent Pod (×2):** Trim `SS12D00` pins to `~1.5 mm`. Solder one `15 mm` **Orange** 30 AWG wire from **Pin 3 (outer)** down the ground channel onto the copper tape pad, and one `15 mm` **Blue** 30 AWG wire from **Pin 2 (center)** down the cathode channel to the LED's **short `−` leg**. Seat the switch upright in its pocket (`(±27.5, ±14.4)`) and drop the 6 mm RGB LED horizontally into the radial cradle pointing outward into the solid Clear PETG hoop.
4. **Route Uncut `+` Anode Leg & Insert Cells:** Leave the LED's **long `+` leg** uncut and bend it straight across the center of the CR2032 pocket (`r = 21.5 mm`). Drop `2× CR2032` cells **`+` side UP** underneath each bent `+` leg and flip both switches `~1.5 s` apart to confirm smooth dual-phase RGB color drift.
5. **Close the 50/50 Aero Clamshell:** Align the `2×` conical pins (`90° / 270°`) and concentric perimeter registration lip, press `shell_top_feather.stl` straight down (its `+` X-Clip ribs clamp both LED `+` legs flat onto the CR2032 cells with zero rattle), tighten the center **M3×8** screw, and snug the **`2×` underside M2×6** screws until flush.

---

## 5. Shoulder-Friendly Chest-Width Cord Rigging
To minimize shoulder and upper-arm strain, rig **2-Handle Classic Orbit mode** at **chest-width span (`75–85 cm` total / `38–42 cm` per side)** using slick `1.2–1.5 mm` smooth satin or micro-braided nylon cord:
1. **Left Leash (Blue):** From the **Top Face**, pass one end down through the **`45°`** cord hole, bridge flat across the bottom hub, and pass it back up through **`225°`**. Equalize both Blue tails (`~38–42 cm`).
2. **Right Leash (Orange):** Flip to the **Bottom Face**, pass one end down through **`135°`**, bridge flat across the top hub, and pass it back up through **`315°`**. Match the exact length of the Blue leash.
3. **Attach Handles:** Rig onto [orbit-handles-twin-rings](../orbit-handles-twin-rings/README.md) (Method 1 recessed dorsal knot or Method 2 3-second girth hitch). Keep your **elbows relaxed at your ribs** and pulse gently with your wrists and forearms — the `44 g` closed saucer will accelerate and coast effortlessly with zero shoulder elevation.

---

## 6. Parametric Tuning
All key geometry constants sit at the top of [build_shell_bottom.py](build_shell_bottom.py) and [build_shell_top.py](build_shell_top.py):
* `DISC_OD` (`95.0 mm`), `HALF_H` (`5.0 mm`), `BEVEL_R_START` (`44.7 mm`), `BEVEL_Z_TOP` (`3.55 mm`) — outer discus diameter, total height, and `38.3°` self-supporting aero bevel
* `SKIN_FLOOR_Z` (`1.25 mm`), `RIM_LIGHTPIPE_R_IN` (`44.2 mm`) — hollow aero skin thickness and solid fiber-optic rim width
* `CELL_U` (`21.5 mm`), `CORD_R` (`7.6 mm`) — center-loaded battery radius and `15.2 mm` cord torque arm
