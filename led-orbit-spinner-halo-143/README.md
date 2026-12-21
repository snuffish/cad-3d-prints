# Featherweight Ø143.25 Dual-Ring Halo LED Orbit Spinner (Clear Translucent PETG)

A parametric **Build123d (OpenCASCADE B-Rep)** open-spoke LED orbit spinner engineered to deliver **full-size `Ø143.25 mm` (`14.3 cm`) sweeping light trails** at **under half the weight (`59.3 g` printed)** and **`2.41×` lower rotational inertia** than the `Ø143.25 mm` Ion Orbit — with **6× Dual-Ring RGB LEDs** lighting the **outer "front" equator edge AND both flat faces equally** on a **Bambu Lab A1 (PETG)**.

All heavy components (`3×` CR2032 cells at `r = 23.2 mm`, `3×` flush-top `SS12D00` switches, and `1×` M3 + `3×` M2 fasteners) stay packed tightly inside the compact center hub (`r < 35 mm`), leaving only a razor-slim **`3.40 mm` solid Clear PETG fiber-optic halo** and `0.35 g` LEDs at the outer perimeter. Pair it with a **chest-width `80–90 cm` slick cord** and [orbit-handles-twin-rings](../orbit-handles-twin-rings/README.md) for big, dramatic multi-color swirls with **elbows relaxed at your ribs**.

![Hero Render](preview_halo143_hero.png)
![Top Plan View](preview_halo143_top.png)

---

## Why It Delivers Giant Ø143 Trails Without Shoulder Strain

| Verified Metric (OpenCASCADE B-Rep & Bambu A1 Slice) | `Ø143.25 mm` Ion Orbit | **Featherweight Ø143 Halo** | Ergonomic & Optical Impact |
|---|---:|---:|---|
| **Outer Trail Diameter** | `Ø143.25 mm` | **`Ø143.25 mm`** (exact match!) | Full `14.3 cm` sweeping arcs — `2×` wider than stock `Ø70 mm` Ion |
| **Printed PETG Mass (Bambu A1)** | `95.8 g` (`4h 54m`) | **`44.14 g` (`2h 39m`)** | **54% less plastic** & **2h 15m faster** to print |
| **Total Assembled Mass (Printed)** | `123.2 g` | **`59.3 g`** *(66.0 g @ 100% solid)* | **51.9% lighter** in your hands — far less gravity sag |
| **Rotational Inertia (`Iz`)** | `3165.3 g·cm²` | **`1313.9 g·cm²`** | **`2.41×` lower acceleration & reversal effort** |
| **Battery Radius (`3×` CR2032)** | `r = 37.5 mm` | **`r = 23.2 mm`** | **`2.6×` lower battery inertia** (`I = m · r²`) |
| **Rotational Balance (COM Offset)** | `0.0000 mm` | **`0.0000 mm`** | Exact `120°` C3 symmetry — zero wobble |
| **LED Optical Coverage** | `3×` rim LEDs | **`6×` Dual-Ring RGB LEDs** | **Front Equator (`Ø143`) + Both Flat Faces (`Ø96` 50/50)** |

---

## 1. Project Files

| File | Purpose |
|---|---|
| `shell_bottom_halo143.stl` / `.step` | **Print ×1.** `Ø143.25 × 5.90 mm` bottom clamshell (`19.14 cm³`, `21.42 g` printed PETG, `3.40 mm` solid light-pipe halo, `3×` castellated rim interlock tabs, `3×` center CR2032 pockets @ `r = 23.2 mm` with pry notches, `3×` upright `SS12D00` switch pockets, `3×` slim hollow aero spokes, `3×` Mid-Ring `0.80 mm` frosted jewel diffuser lenses, `3×` Outer Equator open U-notches, flush M3 hex nut pocket, `4×` chamfered `Ø3.2 mm` cord holes, `3×` hidden underside M2 countersinks, `0` supports) |
| `shell_top_halo143.stl` / `.step` | **Print ×1.** `Ø143.25 × 5.00 mm` top clamshell (`20.94 cm³`, `22.72 g` printed PETG, matching `3.40 mm` clear halo, `3×` symmetric `0.80 mm` top jewel diffuser lenses, `3×` integrated `+` **X-Clip** battery clamping ribs, `3×` flush chamfered stadium switch slots, captive `"Never Lose a Screw"` M3 hub collar, `3×` blind M2 pilots, `3×` alignment sockets & rim interlock recesses, `0` supports) |
| `shell_bottom_halo143_A1_PETG.gcode.3mf` / `.gcode` | **Pre-sliced Bambu Lab A1 Plate 1** (`High Temp Plate`, `0.16mm Optimal`, 5 walls, 15% Gyroid, `Bambu PETG Translucent`, **`1h 18m` · `21.42 g`**) |
| `shell_top_halo143_A1_PETG.gcode.3mf` / `.gcode` | **Pre-sliced Bambu Lab A1 Plate 2** (`High Temp Plate`, `0.16mm Optimal`, 5 walls, 15% Gyroid, `Bambu PETG Translucent`, **`1h 21m` · `22.72 g`**) |
| `spinner_assembly_halo143.step` | Combined 2-part B-Rep verification assembly (`Ø143.25 × 10.00 mm`, `0` collisions, `mechanically_connected == True`, linear `+Z` lift-off verified, `0.0000 mm` COM offset) |
| `build_shell_bottom.py`, `build_shell_top.py`, `build_assembly.py` | Parametric Build123d source scripts (all dimensions in mm at top of each script + automated B-Rep inertia audit) |
| `assembly_wiring_diagram.png` | High-res exploded assembly & optics poster (transparent Cycles render, radial `X-Z` Dual-Ring optical cutaway, B-Rep physics comparison, 5-step assembly order) |
| `circuit_wiring_map.png` | Top-down scale cavity & 3-pod parallel wire routing map + chest-width `80–90 cm` rigging guide |
| `visual_comparison.png` | Side-by-side visual comparison gate vs. `Ø143.25 mm` Ion Orbit baseline |
| `preview_halo143_exploded.png`, `preview_halo143_bottom.png` | Blender Cycles exploded 50/50 clamshell & flipped underside hardware renders |

---

## 2. Bill of Materials (BOM)

### Filament (PETG)
* **Bottom & Top Clamshells (`shell_bottom_halo143.stl` + `shell_top_halo143.stl`):** **Bambu PETG Translucent (Clear)** *(required for the `3.40 mm` solid 360° fiber-optic perimeter halo and the `6×` symmetric `0.80 mm` Top & Bottom frosted jewel diffuser lenses)*

### Electronics & Hardware
* **3× CR2032** 3V lithium coin cells (`20.0 × 3.2 mm`, `9.0 g` total)
* **6× 6 mm (or 5 mm) Slow-Flashing RGB LEDs** (`~3.0–3.2 V`, `2×` per pod: `3×` Outer Rim Equator LEDs + `3×` Mid-Ring Dual-Face LEDs; lightly scuff clear domes with 800-grit sandpaper for maximum 360° rim light-pipe and dual-face scatter)
* **3× SS12D00** mini slide switches (`4 mm` lever; `9.0 × 4.0 × 3.8 mm` body)
* **1× M3×8** button or socket head screw + **1× M3 hex nut** (`5.5 mm` AF — central `"Never Lose a Screw"` hub clamp)
* **3× M2×6** self-tapping pan-head screws (hidden underside clamps in `30° / 150° / 270°` valleys)
* **Copper foil tape** (`3× ~10 × 10 mm` squares for CR2032 `−` floor pads)
* **30 AWG insulated wire** (`~38 cm` total across all 3 pods: Red `+` bus, Blue `−` return, Orange GND jumper)
* **2× ~80–90 cm** slick `1.2–1.5 mm` smooth satin or micro-braided nylon cord (**chest-width span!**)
* **Handles:** Drop-in compatible with [orbit-handles-twin-rings](../orbit-handles-twin-rings/README.md) (recommended zero-clench upgrade)

---

## 3. Printing on a Bambu Lab A1 (PETG)

### Essential PETG Preparation (High Temp Smooth PEI Plate)
1. **Dry PETG (`65 °C` for `6–8 h`)** before printing so the `3.40 mm` Clear Translucent halo prints crystal-bright and the `Ø1.7 mm` M2 pilots, `Ø3.2 mm` cord holes, and `0.80 mm` jewel diffusers stay clean and string-free.
2. **Apply a thin layer of glue stick or Bambu Liquid Glue** on the **High Temp Plate (Smooth PEI)** *(mandatory release agent for PETG on Smooth PEI)*, and **cool the bed below `40 °C`** before removing parts so both `Ø143.25 mm` halos stay dead-flat.
3. **Keep Ironing OFF** (ironing PETG causes nozzle blobs), use **Gyroid infill** for symmetric rotational mass, and keep part cooling modest (`20–40%`).
4. **100% Solid Light-Pipe Rim + Featherweight Hub:** Set **Wall loops = 5** (`0.4 mm` nozzle) and **15% Gyroid infill** — this prints the entire `3.40 mm` outer perimeter halo as **100% solid concentric Clear PETG** with zero infill voids while keeping total printed plastic down to **`44.14 g`**.
5. **Fit Tuning:** Print `shell_bottom_halo143.stl` first and test-fit a CR2032, 6 mm LED, `SS12D00` switch, and M3 hex nut. If PETG die-swell makes pockets snug, set **Quality › X-Y hole compensation = `0.1 mm`** in Bambu Studio.

### Pre-Sliced Bambu Lab A1 Plates (`High Temp Plate` · **Supports OFF**)

| Plate | Pre-Sliced `.gcode.3mf` (Raw `.gcode`) | Qty | Process Preset | Filament (Nozzle / Bed) | Walls / Infill | Est. Time / Filament |
|---|---|---:|---|---|---|---|
| **1** | `shell_bottom_halo143_A1_PETG.gcode.3mf` (`.gcode`) | 1 | `0.16mm Optimal @BBL A1` | `Bambu PETG Translucent` (`250/245 °C` / `70 °C`) | **5** / **15% Gyroid** | **`1h 18m`** · `21.42 g` (`7.12 m`) |
| **2** | `shell_top_halo143_A1_PETG.gcode.3mf` (`.gcode`) | 1 | `0.16mm Optimal @BBL A1` | `Bambu PETG Translucent` (`250/245 °C` / `70 °C`) | **5** / **15% Gyroid** | **`1h 21m`** · `22.72 g` (`7.56 m`) |

*(Both plates use `seam=back`, `ironing=OFF`, `support=OFF`, `brim=OFF`, and `curr_bed_type=High Temp Plate`. Combined PETG is `44.14 g` / `2h 39m`. Re-slice anytime via `tools/make_bambu_3mf.py` with `--set "curr_bed_type=High Temp Plate"`.)*

---

## 4. Dual-Ring Optics, Wiring & Visual Verification

![Exploded Assembly & Optics Diagram](assembly_wiring_diagram.png)

![3-Pod Parallel Circuit & Chest-Width Rigging Map](circuit_wiring_map.png)

### Visual Comparison vs. Ø143.25 mm Ion Orbit Baseline

![Visual Comparison vs Ion Orbit](visual_comparison.png)

### Independent Dual-Ring Pod Circuit (Repeat ×3 at `90°`, `210°`, `330°`)
```text
               ┌─── Red 30 AWG (+) Bus (clamped flat by Top X-Clip) ───┬───────────────────┐
               │                                                       ▼                   ▼
        [CR2032 (+ UP)]                                       [Mid LED · Ø96]     [Rim LED · Ø143]
          (r = 23.2 mm)                                       (50/50 Both Faces)  (Front Equator!)
               │                                                       │                   │
               └── Orange GND ◄── [SS12D00 Pin 3 | Pin 2] ◄── Blue (-) ┴───────────────────┘
                  to copper pad      (30°/150°/270° slot)     parallel return down spoke
```
*(No external resistors required: a CR2032's ~15–20 ohm internal resistance naturally self-limits two parallel 3.0 V slow-flashing RGB LEDs.)*

### 5-Step Assembly Instructions
1. **Install Central M3 Hardware:** Press `1× M3 hex nut` into the flush center hex pocket on the underside of `shell_bottom_halo143.stl`. Thread `1× M3×8` screw once through the `0.80 mm` captive PETG collar in `shell_top_halo143.stl` so it stays retained during battery swaps.
2. **Copper Tape `−` Pads:** Stick `3×` `10 × 10 mm` conductive copper foil tape squares flat onto the floor (`Z = 1.25 mm`) of all three CR2032 pockets.
3. **Wire Each Independent Spoke Pod (×3):** For each pod, wire `1×` Mid-Ring LED (`u = 41.8..49.5 mm`) and `1×` Outer Equator Rim LED (`u = 61.2..69.0 mm`) in parallel using `30 AWG` **Red (`+`)** and **Blue (`−`)** wires tucked cleanly inside the `2.4 × 3.2 mm` spoke conduit. Trim `SS12D00` pins to `~1.5 mm`; solder the **Blue (`−`)** return to **Pin 2 (center)** and a `15 mm` **Orange GND** jumper from **Pin 3 (outer)** through the hub channel to the pod's copper foil floor pad.
4. **Seat Cells & Stagger-Test:** Lay the stripped tip of each pod's **Red (`+`)** bus across the center of the CR2032 pocket, drop `3× CR2032` cells **`+` side UP** underneath each `+` wire, and flip the 3 switches `~1 s` apart to confirm blazing tri-color dual-ring glow on **both faces and the outer equator**.
5. **Close the 50/50 Clamshell:** Align the `3×` conical pins (`30°/150°/270°`) and `3×` outer rim castellated lock tabs, press `shell_top_halo143.stl` straight down (its `+` X-Clip ribs clamp all three Red `+` buses flat onto the CR2032 cells), tighten the center **M3×8** screw, and snug the **`3×` underside M2×6** screws until flush.

---

## 5. Shoulder-Friendly Chest-Width Cord Rigging
1. **Left Leash (Blue):** From the **Top Face**, pass one end down through **`45°`**, bridge flat under the hub, and pass back up through **`225°`**. Equalize both tails (`~40–45 cm`).
2. **Right Leash (Orange):** From the **Bottom Face**, pass one end down through **`135°`**, bridge flat over the hub, and pass back up through **`315°`**. Match the exact length of the Blue leash (**`80–90 cm` total handle-to-handle span**).
3. **Attach Handles:** Rig onto [orbit-handles-twin-rings](../orbit-handles-twin-rings/README.md). Keep your **elbows resting comfortably near your ribs**, move both hands as a coupled pair, and enjoy full `14.3 cm` dual-ring neon trails with zero straight-arm shoulder strain.

---

## 6. Parametric Tuning
All key geometry constants sit at the top of [build_shell_bottom.py](build_shell_bottom.py) and [build_shell_top.py](build_shell_top.py):
* `DISC_OD` (`143.25 mm`), `RIM_W` (`3.40 mm`), `HALF_H` (`5.00 mm`) — outer trail diameter, solid light-pipe rim width, and total thickness (`10.00 mm`)
* `CELL_U` (`23.20 mm`), `CORD_R` (`8.40 mm`) — center-loaded battery radius and `16.8 mm` cord torque arm
* `MID_CHAMBER_U` (`48.00 mm`), `MID_JEWEL_DEPTH` (`0.80 mm`), `MID_CHAMBER_FLOOR_Z` (`1.60 mm`) — `Ø96.0 mm` inner ring radius and symmetric `0.80 mm` frosted Top & Bottom diffuser window thickness
* `NOTCH_U_START` (`65.20 mm`), `NOTCH_HALF_W` (`3.60 mm`) — open-equator front LED aperture and rim light-pipe coupling gap
