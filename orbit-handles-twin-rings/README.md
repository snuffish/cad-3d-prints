# Canted Twin Finger-Rings ("Orbit Loops" · Option 2A)

Parametric **Build123d (OpenCASCADE B-Rep)** ergonomic twin finger-ring handles engineered as a zero-clench drop-in upgrade for all **2-Handle Classic Orbit** spinners in this repository (`led-orbit-spinner`, `led-orbit-spinner-aero-tri`, and `led-orbit-spinner-ion`), paired with a **9-minute XS–XL PETG Finger-Sizing Gauge Strip** for **Bambu Lab A1 (PETG)**.

Two anatomically canted (`±8°`) and staggered (`+2.5 mm` middle-finger MCP offset) oval hoops print flat on `Z = 0` so **5–6 unbroken concentric PETG wall loops** carry 100% of orbit pull tension without fist clenching. A reinforced `13.5 mm` **Dual-Mode Central Bridge** lets you rig either a **zero-slip recessed dorsal stopper knot** (through a self-supporting `42°` teardrop `Ø4.2 mm` bore) or a **3-second quick-swap girth-hitch loop** across the `6.4 × 0.8 mm` top waist groove — with **0.07–0.12% overhang** and **zero supports**.

![Hero Render](preview_twin_rings_hero.png)
![Complete Kit & Exploded Cord](preview_twin_rings_exploded.png)

---

## 1. Project Files

| File | Purpose |
|---|---|
| `handles_pair_twin_rings_A1_PETG.gcode.3mf` | **Ready-to-Print Plate 2 (Matched R+L Pair).** Pre-sliced for Bambu Lab A1 (`High Temp Plate`, `Bambu PETG HF`, `0.12mm Fine`, 5 walls, 25% Gyroid, Seam = Back, Ironing OFF, Supports OFF — **`50m` · `22.83 g`**) |
| `sizing_gauge_twin_rings_A1_PETG.gcode.3mf` | **Ready-to-Print Plate 1 (Print First!).** Pre-sliced for Bambu Lab A1 (`High Temp Plate`, `Bambu PETG HF`, `0.16mm Optimal`, 4 walls, 20% Gyroid, Seam = Back, Ironing OFF, Supports OFF — **`36m` · `14.43 g`**) |
| `handles_pair_twin_rings.stl` | Raw combined Right + Left Pair STL. Medium default (`US 9–10`: Index `21.0 × 22.8 mm`, Middle `22.0 × 23.8 mm`, `65.4 × 34.6 × 12.6 mm` each), arranged flat on `Z = 0` (`14 mm` spacing, `0` supports, debossed `R` / `L` bridge underside IDs) |
| `handle_twin_rings_right.stl` / `.step` | Individual Right-hand Twin Finger-Ring (`9,971 mm³`, `4.4 mm` solid hoop walls, `38.5°` bottom chamfer, `R2.0 mm` top comfort fillet, Dual-Mode `42°` teardrop bridge, `0.12%` overhang) |
| `handle_twin_rings_left.stl` / `.step` | Exact Y-Z mirrored Left-hand Twin Finger-Ring (`9,972 mm³`, `0.07%` overhang, debossed `L` underside ID) |
| `sizing_gauge_twin_rings.stl` / `.step` | Raw 5-hole progressive oval sizing card (`145.5 × 40.8 × 4.2 mm`: `XS 18.5`, `S 19.5`, `M 21`, `L 22.5`, `XL 24`) + bonus `Ø4.2 mm` double-cord clearance test hole (`36m`, `14.43 g` PETG) |
| `twin_rings_assembly.step` | Combined 2-part B-Rep verification assembly (`TwinRing_Right_M` + seated dual-strand orbit leash & dorsal stopper knot; `0` collisions, `mechanically_connected == True`, valid B-Rep) |
| `build_handle_twin_rings.py`, `build_sizing_gauge.py`, `build_assembly.py` | Parametric Build123d source scripts (all finger widths, cant angle, stagger, and bore dimensions at top of each script) |
| `assembly_wiring_diagram.png` | High-res exploded rigging & sizing poster (transparent Cycles render, `Y-Z` dual-mode bridge cutaway, `42°` teardrop roof proof, Method 1 & Method 2 rigging steps, XS–XL calibration table) |
| `visual_comparison.png` | Side-by-side visual comparison gate vs. prior straight T2 Torpedo baseline (`hero`, `top`, `bottom R/L`, and full kit renders) |
| `preview_twin_rings_top.png`, `preview_twin_rings_bottom.png` | Blender Cycles top plan view and flipped underside view illuminating the `R`/`L` debossed IDs and `38.5°` comfort chamfers |

---

## 2. Bill of Materials

### Filament (PETG)
* **Twin Finger-Rings (`handles_pair_twin_rings.stl`):** **Bambu PETG HF** (Charcoal, Slate Blue, or Black — recommended for smooth satin finger-skin feel and high flexural toughness) or **Bambu PETG Translucent** to match the Ion Orbit hoop.
* **Sizing Gauge Strip (`sizing_gauge_twin_rings.stl`):** Any PETG roll you plan to print the final handles with (ensures exact shrinkage/die-swell match).

### Hardware & Cord
* **Zero extra mechanical hardware required** (100% 3D-printed PETG).
* **Existing Orbit Leashes:** Compatible with standard `1.5–2.0 mm` braided nylon or satin orbit cord (`2× ~1.0–1.2 m` leashes — directly reuses your existing `led-orbit-spinner`, `aero-tri`, or `ion` Option A 2-handle leashes!).

---

## 3. Printing on a Bambu Lab A1 (PETG)

### Essential PETG Preparation (High Temp Smooth PEI Plate)
1. **Dry PETG (`65 °C` for `6–8 h`)** before printing so the `42°` teardrop bore roofs, `Ø4.2 mm` cord holes, and debossed `R`/`L` + `XS–XL` labels stay crisp and string-free.
2. **Apply a thin layer of glue stick or Bambu Liquid Glue** on the **High Temp Plate (Smooth PEI)** *(mandatory release agent for PETG on Smooth PEI)*, and **cool the bed below `40 °C`** before removing parts.
3. **Keep Ironing OFF** (ironing PETG causes nozzle blobs), use **Gyroid infill**, and keep part cooling modest (`20–40%`).
4. **100% Solid Concentric Hoop Strength:** Set **Wall loops = 5** (`0.4 mm` nozzle) on the Twin Finger-Rings so the `4.4 mm` ring bands print as continuous unbroken concentric PETG perimeters around each finger.
5. **Velvety Inner-Bore Comfort:** Set **Seam position = Back** so the Z-seam lands on the outer dorsal wall and the inner finger loops feel silky-smooth right off the bed with zero sanding.
6. **Fit Calibration (`X-Y hole compensation`):** Print `sizing_gauge_twin_rings_A1_PETG.gcode.3mf` first (`36m`, `14.43 g`). If your chosen oval size feels slightly tight over the knuckle due to PETG die-swell, set **Quality › X-Y hole compensation = `0.1 mm`** in Bambu Studio (or tune `INDEX_BORE_X` / `MIDDLE_BORE_X` directly in `build_handle_twin_rings.py`).

### Pre-Sliced Bambu Lab A1 Plates (`High Temp Plate` · **Supports OFF**)

| Plate | Pre-Sliced File | Qty | Process Preset | Filament (Nozzle / Bed) | Walls / Infill | Est. Time & Weight |
|---|---|---:|---|---|---|---|
| **1 (Test First)** | `sizing_gauge_twin_rings_A1_PETG.gcode.3mf` | 1 | `0.16mm Optimal @BBL A1` | `Bambu PETG HF` (`230/240 °C` / `70 °C`) | **4** / **20% Gyroid** | **`36m`** · `14.43 g` |
| **2 (Matched Pair)** | `handles_pair_twin_rings_A1_PETG.gcode.3mf` | 1 (L+R) | `0.12mm Fine @BBL A1` | `Bambu PETG HF` (`230/240 °C` / `70 °C`) | **5** / **25% Gyroid** | **`50m`** · `22.83 g` |

*(Both plates have **Seam = Back**, **Ironing OFF**, **Supports OFF**, and **Brim OFF**. Re-slice anytime via `tools/make_bambu_3mf.py` with `--set "curr_bed_type=High Temp Plate"`.)*

---

## 4. Exploded Rigging, Bridge Cutaway & Sizing Calibration

![Exploded Rigging & Sizing Diagram](assembly_wiring_diagram.png)

### Visual Comparison vs. Prior T2 Torpedo Baseline

![Visual Comparison vs T2 Torpedo](visual_comparison.png)

### Dual-Mode Cord Rigging Instructions (Fits All 3 Orbit Spinners)
Wear the **`R`** ring on your **Right** index + middle fingers (shorter `21.0 mm` oval on index, staggered `+2.5 mm` `22.0 mm` oval on middle, flat `Z = 0` chamfered face toward your palm or fingertips — whichever feels best!) and the mirrored **`L`** ring on your **Left** hand. The cord exits radially toward your palm right between index and middle fingers:

* **Method 1 — Flush Recessed Dorsal Knot (Recommended · Zero Slip):**
  1. Push both free ends of your `2 mm` orbit leash **from the palm side** (the `45°` flared exit) straight through the `Ø4.2 mm` horizontal teardrop bore out into the back-of-hand **`Ø6.6 mm` dorsal knot bay**.
  2. Match left and right leash lengths precisely (`~45–55 cm` per side for Option A classic orbit), tie one bulky **double-overhand or Figure-8 stopper knot**, trim tails to `~5 mm`, and lightly melt the tips.
  3. Pull firmly on the leash so the stopper knot seats flush against the internal `45°` taper cone — completely hidden inside the dorsal bay with zero finger contact!
* **Method 2 — 3-Second Quick-Swap Girth-Hitch (Lark's Head):**
  1. Tie the two free ends of each leash into a closed loop.
  2. Pass the closed loop bight over the **`6.4 × 0.8 mm` ramped top girth-hitch channel** on the central bridge, pass the leash through the bight, and cinch tight.
  3. Swap between Twin Finger-Rings and T2 Torpedo handles in 3 seconds without untying a single knot!

---

## 5. Parametric Finger Sizing & Custom Tuning

Edit the top constants of `build_handle_twin_rings.py` and re-run to regenerate exact mirrored Right/Left `.step`, `.stl`, and combined pair plate STLs in under 2 seconds:

| Preset | Approx. US Ring Size | `INDEX_BORE_X` (Oval `X × Y`) | `MIDDLE_BORE_X` (Oval `X × Y`) | Notes |
|---|---|---|---|---|
| **XS** | US 6–7 | `18.5 mm` (`18.5 × 20.3`) | `19.5 mm` (`19.5 × 21.3`) | Extra-small fingers (+1.8 mm slip clearance) |
| **S** | US 7–8 | `19.5 mm` (`19.5 × 21.3`) | `20.5 mm` (`20.5 × 22.3`) | Small hands |
| **M (Default)** | **US 9–10** | **`21.0 mm` (`21.0 × 22.8`)** | **`22.0 mm` (`22.0 × 23.8`)** | **Default exported STLs & pair plate** |
| **L** | US 10.5–11.5 | `22.5 mm` (`22.5 × 24.3`) | `23.5 mm` (`23.5 × 25.3`) | Medium-large hands |
| **XL** | US 12–13 | `24.0 mm` (`24.0 × 25.8`) | `25.0 mm` (`25.0 × 26.8`) | Large knuckles |

* **Mixed Finger Sizes:** Because `INDEX_BORE_X` and `MIDDLE_BORE_X` are independent parameters, you can mix sizes freely (e.g. `S` index `19.5 mm` + `M` middle `21.0 mm`) based directly on your `sizing_gauge_twin_rings.stl` test print!
* **Knuckle Comfort Knobs:** Adjust `CANT_DEG` (`0°–12°`, default `8.0°`), `STAGGER_Y` (`0–4.0 mm`, default `2.5 mm`), and `BAND_H` (`11.5–13.5 mm`, default `12.6 mm`).
