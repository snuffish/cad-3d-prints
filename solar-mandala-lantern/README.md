# Solar Mandala Shadow-Projection Lantern (`Ø84 × 98 mm`)

A weather-resistant, **zero-support 3D-printable** outdoor patio and fence lantern modeled in **Build123d (OpenCASCADE B-Rep)** and optically engineered via **inverse-gnomonic projection** to cast a razor-sharp, wide-spanning golden baroque henna mandala ringed by **32 radial sunbeam rays** across patio tables, brick walls, and wooden fences.

Designed for **Bambu Lab A1** (`0.4 mm` nozzle, **High Temp Plate / Smooth PEI**) in **100% opaque Matte Black or Dark Charcoal PETG HF**, powered by **Option A (Full DIY Solar)** — a recessed `50 × 50 mm` 2V solar panel, tool-free `1× AA 1.2V NiMH` cell, `QX5252F` auto dusk-to-dawn boost driver (`100 µH` inductor), protected underside `SS12D00` switch, and a bare `5 mm` clear warm-white (`2700K–3000K`) wide-angle straw-hat LED.

---

## Visual & Optical Preview

### Dark-Room Cycles Optical Shadow Simulation (Tabletop & Fence Modes)

Raytraced in headless **Blender Cycles** using the real exported `.stl` meshes in opaque Matte Black PETG and a physical `Ø0.8 mm` warm `2700K` point-source emitter at exact LED die coordinates `(0, 0, 78.0 mm)`:

![Dark-Room Optical Shadow Projection Simulation](preview_shadow_projection.png)

### Side-by-Side Reference vs. Simulation & Studio Audit

![Visual Comparison Audit](visual_comparison.png)

### Studio CAD Renders (Hero · Underside Base & Flush Keyhole Clip)

![Studio Hero Render — Ø84 × 98 mm Matte Charcoal PETG](preview_lantern_hero.png)

![Studio Bottom Render — Underside Base & Flush Keyhole Clip](preview_lantern_bottom.png)

---

## Exploded Assembly & Wiring Poster

![Exploded Assembly & Wiring Diagram](assembly_wiring_diagram.png)

---

## Optical & Inverse-Gnomonic Shadow Design

Standard decorative cylinders distort drastically when projected from a point source near the top cap: circular holes near the upper rim stretch into long spikes across a patio table. To match the lush, unbroken baroque paisley mandala and outer sunburst rays of the reference lantern, the cage geometry is derived mathematically from the target tabletop shadow:

1. **Exact Point-Source Geometry (`Z_LED = 78.0 mm`):** The bare clear `5 mm` wide-angle (`120°–160°`) straw-hat LED sits on the central vertical axis `(0, 0)`, **`20.0 mm` below the `98.0 mm` top rim**, shining straight down into an unobstructed black cavity with **no inner diffuser**.
2. **Thin Shadow-Casting Wall (`1.45 mm`):** At `1.45 mm` (4 solid PETG perimeters), steep grazing rays (`15°–75°` below horizontal) exit cleanly without deep wall-tunnel vignetting or penumbra blur.
3. **Inverse-Gnomonic Rib-Skeleton Mapping (152 Henna Cutouts):** Every tabletop coordinate `(r, φ)` maps onto the cylinder wall (`R_mid = 38.775 mm`) via `u = R_mid × phi` and `z = Z_LED × (1 - R_mid / r)`. An 8-fold continuous negative-space rib skeleton (`1.68 mm` verified minimum rib width, `84.0°` minimum wedge angle, `53.1%` open area fraction) places finer scalloped diamond lace in the lower zone (`z = 10.6–28 mm`, projecting crisp inner collars near the base) and sweeping paisley S-scrolls crowned by rounded lotus petals in the mid-to-upper zone (`z = 28–65.8 mm`, projecting the `Ø56 cm` ornate golden mandala).
4. **32-Slot Upper Vertical Sunbeam Colonnade (`z = 67.65–74.85 mm`):** Directly beneath the black overhanging rain-drip cap, 32 gothic-arched vertical slots (`41°` self-supporting crown tips) cast the dramatic 32 outer radial sunbeam rays extending out to `Ø1–2 m` on both tabletops and vertical walls/fences.
5. **Dual Mounting Optics:** In **Tabletop Mode**, the lantern sits upright at `Z = 0` on the low-profile `6.8 mm` beveled base (zero downward ray obstruction) with optional stainless fender washers sealed inside the flush underside clip to resist patio wind gusts. In **Fence / Wall Mode**, ballast washers are removed and the lantern hangs **base-flat** against a vertical fence picket or brick wall via the flush rear `#8 / M4` keyhole slot (lantern axis horizontal, solar panel facing outward into daylight), projecting a full **360° circular henna mandala + 32 sunbeams**.

---

## Project Files

All 5 printable parts are exported lying flat on `Z = 0` for **zero-support** printing and pre-sliced for **Bambu Lab A1** (`Bambu PETG HF`, `High Temp Plate` / Smooth PEI, Ironing OFF, Gyroid infill):

| File | Description | Dimensions (mm) | Pre-Sliced A1 Plate (`*_A1_PETG.gcode.3mf`) |
| --- | --- | :---: | --- |
| `mandala_cage.stl` / `.step` | 8-fold `1.45 mm` shadow cylinder (152 henna + 32 sunbeam cutouts) + upper/lower 3-lug bayonets | `79.0 × 79.0 × 79.6` | `mandala_cage_A1_PETG.gcode.3mf` (`1h 43m` · `18.90 g`) |
| `top_electronics_head.stl` / `.step` | Rain-drip cap (`2.5 mm` overhang), AA cradle, QX5252F/100 µH/SS12D00 pockets, LED collet & bayonet *(prints inverted)* | `84.0 × 84.0 × 17.0` | `top_electronics_head_A1_PETG.gcode.3mf` (`1h 08m` · `37.93 g`) |
| `top_solar_lid.stl` / `.step` | Recessed `50.8 × 50.8 mm` solar pocket, `1.0 × 1.4 mm` silicone seal groove, wire slot & `4×` M2 pilots | `84.0 × 84.0 × 5.0` | `top_solar_lid_A1_PETG.gcode.3mf` (`36m` · `18.76 g`) |
| `weighted_base.stl` / `.step` | Low-profile beveled base ring, upper cage bayonet, `6×` underside drainage slots & rear clip bayonet | `84.0 × 84.0 × 6.8` | `weighted_base_A1_PETG.gcode.3mf` (`25m` · `11.82 g`) |
| `fence_mount_clip.stl` / `.step` | Flush twist-in underside plate (washer ballast retainer & `#8/M4` vertical fence keyhole hanger) | `53.9 × 54.8 × 4.0` | `fence_mount_clip_A1_PETG.gcode.3mf` (`11m` · `5.50 g`) |
| `solar_mandala_lantern_assembly.step` | Complete 5-part verified B-Rep assembly (`0` collisions, `mechanically_connected = True`) | `84.0 × 84.0 × 98.0` | **Combined Total: `4h 03m` · `92.91 g` (`30.18 m`) PETG HF** |
| `build_solar_mandala_lantern.py` | Parametric Build123d CAD source script (all dimensions & clearances at top) | — | Regenerates all `.step`, `.stl`, and `geometry_manifest.json` |
| `assembly_wiring_diagram.png` | High-resolution `2000 × 2550` exploded assembly, callouts & circuit poster | — | Embedded above & in PDF manual |
| `circuit_wiring_map.png` | `1920 × 1140` underside electronics bay layout & `QX5252F` schematic | — | Embedded below & in PDF manual |
| `preview_shadow_projection.png` | Blender Cycles dark-room optical projection test (Tabletop + Fence) | — | Embedded above |
| `visual_comparison.png` | Side-by-side reference photos vs. Cycles simulation & studio renders | — | Embedded above |
| `Solar_Mandala_Lantern_Manual.pdf` | Printable A4 manual generated from this README via `tools/md_to_pdf.py` | — | Complete offline build & print manual |

---

## Bill of Materials (Option A — Full DIY Solar)

| Qty | Component | Exact Specification / Critical Notes |
| :---: | --- | --- |
| 1 | **Solar Panel** | `50 × 50 mm` (up to `2.8 mm` thick) **2.0V polycrystalline** solar cell (`120–160 mA`), resin-encapsulated |
| 1 | **Rechargeable Battery** | **`1× AA 1.2V NiMH`** (`1000–2000 mAh` low self-discharge, e.g. Eneloop / IKEA LADDA). **NEVER use 1.5V non-rechargeable alkaline cells!** |
| 1 pair | **AA Battery Contacts** | Standard AA spring (`-`) + flat/button (`+`) battery holder leaf contacts (`~12 × 12 mm` plates, glued/epoxied into the `56.0 × 15.2 mm` cradle ends) |
| 1 | **Solar Driver IC** | **`QX5252F`** (TO-94 4-pin solar LED boost & automatic dusk-to-dawn controller; `ANA618` / `YX8018` pin-compatible with pinout check) |
| 1 | **Axial Inductor** | **`100 µH`** radial/axial `0410` or `0307` inductor (`~18 mA` LED drive, `8–10 h` runtime). Optional tuning: `47 µH` (`~32 mA`, brighter) or `220 µH` (`~9 mA`, `16 h`) |
| 1 | **Power Slide Switch** | **`SS12D00`** mini SPDT slide switch (`4 mm` actuator lever, body `8.6 × 3.8 × 3.5 mm`, protected underside recess) |
| 1 | **Point-Source LED** | **`5 mm` CLEAR (water-clear, non-diffused) wide-angle (`120°–160°`) warm-white `2700K–3000K` straw-hat or flat-top LED**. *Do NOT use frosted/diffused or narrow-beam `20°` LEDs!* |
| 4 | **Lid Fasteners** | **`M2 × 6 mm`** stainless steel (A2/304) pan-head self-tapping screws (thread cleanly into the `4×` blind `Ø1.7 mm` pilots in `top_solar_lid`) |
| ~2 mL | **Weatherproofing Sealant** | **Clear neutral-cure (oxime/alkoxy) RTV silicone** — avoid acidic acetic-cure bathroom silicone near bare copper solder joints |
| ~20 cm | **Hookup Wire** | `26–28 AWG` flexible silicone wire (red, orange, green, blue/black) + small heat-shrink tubing |
| 1–2 | **Optional Tabletop Ballast** | Stainless steel **M12 or M16 fender washers** (up to `Ø46 mm`, stack height `≤ 2.2 mm`) or heavy coins for wind resistance |
| 1 | **Optional Fence Screw** | `#8` or `M4` exterior wood screw (head `≤ Ø8.5 mm`, shank `≤ Ø4.2 mm`) for horizontal wall/fence mounting |

**Option B Note (Drop-In Commercial Solar Lid):** Prefer zero soldering? Commercial `Ø70 mm` or `Ø80 mm` drop-in round replacement solar lantern lids can be adapted by editing `OUTER_DIA`, `CAGE_OD`, and the upper collar geometry in `build_solar_mandala_lantern.py` to add a simple circular retaining bezel (`Ø70.5 mm` or `Ø80.5 mm` bore) in place of `top_solar_lid` + `top_electronics_head`.

---

## Bambu Lab A1 Print Settings & PETG Prep

### Critical Filament & Opacity Requirement

- Print **all 5 parts** in **100% opaque Matte Black or Dark Charcoal PETG HF** (e.g., Bambu PETG HF Black or Dark Grey). Avoid translucent, natural, or light-colored filaments — even slight light bleed through the `1.45 mm` cage ribs lowers contrast on the projected golden mandala.

### Mandatory High Temp Plate (Smooth PEI) & PETG Guidelines

1. **Dry PETG First:** Dry filament at **`65 °C` for `6–8 h`** before printing. Moisture causes micro-stringing across the 184 filigree cutouts and tightens the `Ø1.7 mm` M2 pilot holes.
2. **Smooth PEI Release Agent (Mandatory):** Apply a thin, even coat of **glue stick or Bambu Liquid Glue** onto the **High Temp Plate (Smooth PEI)** before every print. Bare Smooth PEI bonds too aggressively to PETG and can tear the PEI film on removal.
3. **Cool Before Removal:** Let the build plate cool **below `40 °C`** before flexing or removing parts so the `1.45 mm` filigree cage releases cleanly without warping.
4. **Ironing OFF:** Keep **Ironing disabled** on all plates (ironing PETG causes nozzle blobs and scarred top surfaces).
5. **Infill & Cooling:** Use **Gyroid infill (`20–30%`)** and keep part cooling modest (**`20–40%`**) for strong layer adhesion across the thin filigree ribs and `45°` bayonet hooks.
6. **Slicing Parameters (Pre-Configured in All `.gcode.3mf` Plates):** `0.4 mm` nozzle, **`0.16 mm` Optimal** layer height, **`4` wall loops** (making the `1.45 mm` shadow wall 100% solid perimeters with zero gap-fill jitter), **Supports OFF (`0` supports everywhere)**, Seam Position `Back`. All bayonet clearances are modeled at **`0.25 mm`** radial/axial — if PETG die-swell makes twist-lock bayonets or the `Ø5.35 mm` LED collet snug on your spool, enable `Quality › X-Y hole compensation = 0.1 mm` in Bambu Studio.

---

## Option A Wiring Guide (`QX5252F` Auto Dusk-to-Dawn Driver)

![Option A DIY Solar Circuit & Underside Bay Layout](circuit_wiring_map.png)

### Circuit Schematic (Flat Face of `QX5252F` Facing You: Pins 1–4 Left to Right)

```text
  50x50 mm 2.0V Solar Panel         QX5252F (TO-94)           100 uH Axial Inductor
  +-----------------------+      +-------------------+      +-----------------------+
  | (+) Red  -------------+----->| 1: SB   (Solar +) |      |   ~18 mA (8-10 h)     |
  |                       |      |                   |  +---+--[ L1: 100 uH ]---+   |
  | (-) Blk  --+          |  +-->| 2: BAT  (+1.2V)   |--+                       |   |
  +------------|----------+  |   |                   |                          |   |
               |             |   | 3: GND  (Common-) |--+                       |   |
  1x AA 1.2V   |  SS12D00    |   |                   |  |                       +---+--> (+) Anode
  NiMH Cell    |  Switch     |   | 4: LX   (Boost)   |--+-----------------------+        5 mm CLEAR
  +---------+  |  +-------+  |   +-------------------+  |                                2700K LED
  | (+) ----+--+->| ON/OFF|--+                          |                                (120-160 deg)
  | (-) ----+--+  +-------+                             |                        +------ (-) Cathode
  +---------+  |                                        |                        |
               +----------------------------------------+------------------------+
                                    COMMON GND BUS (0V)
```

### Bench Verification Before Sealing

- **Daylight Test (Panel Lit):** With a charged `1.2V NiMH` cell snapped in and `SS12D00` switched **ON**, shine a desk lamp on the solar panel — the LED stays **OFF** and the panel charges the AA cell (`~1.3–1.45V` across battery terminals).
- **Dusk Test (Panel Covered):** Cover the solar panel completely with your palm — the `QX5252F` immediately starts boosting and lights the warm-white LED brightly.
- **Polarity Warning:** Never insert a `1.5V` alkaline AA cell (the solar panel attempts to charge it in sun, causing leakage), and never reverse the AA cell polarity.

---

## 5-Step Weatherproof Assembly & Dual Mounting

### Step 1 — Mount & Seal the Solar Panel (`top_solar_lid`)
- Route the two solar panel leads through the central `6 × 3 mm` pass-through slot in `top_solar_lid`.
- Run a continuous bead of **clear neutral-cure silicone** around the `1.0 × 1.4 mm` perimeter seal groove and around the wire slot, then press the `50 × 50 mm` solar panel flush into its `50.8 × 50.8 mm` pocket. Wipe excess silicone flat so rainwater sheds cleanly off the `1.8 mm` outer lid bevel.

### Step 2 — Populate the Electronics Head (`top_electronics_head`)
- Epoxy the AA spring (`-`, left) and button (`+`, right) contacts into the ends of the `56.0 × 15.2 mm` underside battery cradle.
- Solder the `QX5252F`, `100 µH` axial inductor, `SS12D00` slide switch, and `5 mm` clear wide-angle LED according to the schematic above, keeping leads short inside the molded pockets (`QX5252F` at `(-9.5, -13.5)`, `100 µH` at `(+9.5, -13.5)`, `SS12D00` at `(0, -24.5)`).
- Seat the `5 mm` clear LED straight down into the central `(0, 0)` collet until its flange hits the internal stop (`Z_LED = 78.0 mm`, pointing straight downward along `-Z`). Keep the dome spotless and completely unobstructed.

### Step 3 — Seal & Fasten Lid to Head
- Apply a thin bead of neutral-cure silicone around the flat `Z = 93.0 mm` mating rim of `top_electronics_head` (and a small dab inside the wire slot to seal the solar leads).
- Align `top_solar_lid` onto `top_electronics_head` and drive **`4× M2 × 6 mm`** stainless self-tapping screws upward through the `45°` underside countersinks into the `4×` blind lid pilots. Do not overtighten.

### Step 4 — Install NiMH Cell & Twist-Lock onto Cage
- Snap a charged `1× AA 1.2V NiMH` cell into the underside cradle and flip `SS12D00` to **ON** (future battery swaps take 5 seconds with zero tools: twist the cap `22°` counterclockwise off the cage and pop out the AA cell).
- Align the 3 bayonet lugs of `mandala_cage` with `top_electronics_head` and twist **`22°`** clockwise until the mechanical hard stops engage. Repeat with `weighted_base` on the bottom of the cage.

### Step 5 — Configure Tabletop vs. Fence / Wall Mode (`fence_mount_clip`)
- **Tabletop Mode (Patio Sunburst):** Drop `1–2×` stainless M12/M16 fender washers (or heavy coins) into the underside pocket of `weighted_base`, then twist-lock `fence_mount_clip` flush at `Z = 0` (`22°` turn) to trap the ballast cleanly. Rain drains through the `6×` underside radial drainage slots.
- **Fence / Wall Mode (Full 360° Circular Mandala):** Remove any ballast washers, twist-lock `fence_mount_clip` into `weighted_base` with the keyhole narrow neck pointing **up**, drive a single `#8 / M4` wood screw into a sunny wooden fence picket or wall plug leaving `~3.5 mm` proud under the head, hook the flush `Ø9.0 mm` keyhole entry over the screw head, and slide down `15 mm` to lock flat against the fence.

---

## Parametric Tuning (`build_solar_mandala_lantern.py`)

Edit the named constants at the top of `build_solar_mandala_lantern.py` and re-run with the Build123d Python environment to customize the lantern:

| Constant | Default | Purpose / Tuning Effect |
| --- | :---: | --- |
| `OUTER_DIA` / `TOTAL_H` | `84.0` / `98.0` mm | Overall lantern diameter & height |
| `CAGE_WALL` | `1.45` mm | Shadow-casting wall thickness (`1.4–1.6 mm` keeps grazing rays sharp) |
| `FOLD_COUNT` | `8` | Rotational symmetry order (8-fold baroque henna mandala) |
| `LED_DIE_Z` | `78.00` mm | Point-source LED height (`20.0 mm` below top rim; lowering widens outer petals, raising tightens them) |
| `Z_CAGE_FILIGREE_BOT` / `TOP` | `11.50` / `67.40` mm | Axial height band of inverse-gnomonic henna openwork |
| `CLR_RAD` / `CLR_AX` | `0.25` / `0.25` mm | PETG radial & axial bayonet mating clearance (`0.20–0.25 mm`) |
| `SOLAR_POCKET_SIZE` | `50.80` mm | Recessed pocket for `50 × 50 mm` solar panel (`+0.40 mm`/side) |
| `KEYHOLE_HEAD_DIA` / `SLOT_W` | `9.0` / `4.6` mm | Flush rear fence/wall screw keyhole dimensions (`#8 / M4`) |

---

## Verification Summary (DFM, B-Rep, Optical & Print Gates)

- **B-Rep & Assembly Integrity (`gemcad_check_step`):** `5/5` valid OpenCASCADE solids, exact `84.0 × 84.0 × 98.0 mm` envelope, **`0` collisions**, **`mechanically_connected = True`**, `4` nominal contact pairs, `0` unintended gaps.
- **Zero-Support FDM DFM (`process="fdm"`, `max_overhang_deg=50°`):** `top_solar_lid`, `top_electronics_head`, and `fence_mount_clip` pass with `0` findings; `weighted_base` passes overhangs & slivers (`86.08°` min wedge); `mandala_cage` passes overhangs (`1.54%` vs `5%` threshold) & sharp slivers (`0` knife edges, `84.0°` min wedge, `1.68 mm` verified planar min rib, `1.45 mm` nominal wall).
- **STL Mesh Audit (`tools/check_stls.py`):** All 5 STLs watertight (`is_volume = True`), resting flat on `Z = 0.000`, well inside the `256 × 256 mm` Bambu Lab A1 bed.
- **Slicing Verification (`tools/make_bambu_3mf.py`):** All 5 `*_A1_PETG.gcode.3mf` plates sliced natively via Bambu Studio CLI (`High Temp Plate`, `Bambu PETG HF`, `0.16 mm`, `4` walls, Ironing OFF, `0` supports) totaling **`4h 03m` · `92.91 g`**.
- **Optical Shadow Verification (Blender Cycles):** Confirmed crisp 8-fold baroque henna paisley mandala (`~Ø56 cm`) plus 32 outer radial sunbeam rays in both tabletop and horizontal fence/wall mounting orientations.
