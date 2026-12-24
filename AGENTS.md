# CAD & 3D-Printing Project Rules (`cad-3d-prints`)

## 1. Printer & Material Defaults
- **Printer:** Bambu Lab A1 (0.4 mm nozzle, **High Temp Plate (Smooth PEI)** — user's Textured PEI Plate broke — `256 × 256 mm` bed).
- **Default Filament:** **PETG** (Bambu PETG HF for structural parts; **Bambu PETG Translucent** or **White PETG HF** for thin light-diffuser windows).
- **PETG Print Guidance (include in every project README):**
  - Dry PETG (`65 °C` for `6–8 h`) before printing to keep small pilots and cord holes string-free.
  - Apply a thin layer of glue stick or Bambu Liquid Glue on the **High Temp Plate (Smooth PEI)** *(mandatory release agent for PETG on Smooth PEI)*, and cool the bed **below `40 °C`** before removing parts.
  - Keep **Ironing OFF** (ironing PETG causes nozzle blobs), use **Gyroid infill** for balanced rotational parts, and keep part cooling modest (`20–40%`).
  - Note `Quality › X-Y hole compensation = 0.1 mm` in Bambu Studio if PETG die-swell makes press/clearance holes snug.

## 2. CAD & Export Standard
- **Kernel:** Use **Build123d (OpenCASCADE B-Rep)** in `build_*.py` scripts—not polygon-mesh booleans—for functional mechanical parts.
- **Units & Orientation:** All dimensions in **mm** at the top of each `build_*.py` script; export both `.step` and `.stl` with printable parts lying flat on `Z = 0`.
- **Project Layout:** Keep each project self-contained under `<project-name>/`:
  - `build_*.py` (parametric source scripts)
  - `*.step` / `*.stl` (verified exports + assembled `.step`)
  - `*_A1_PETG.gcode.3mf` (pre-sliced Bambu Lab A1 plates via `tools/make_bambu_3mf.py` with `--set "curr_bed_type=High Temp Plate"`; on Arch Linux, `make_bambu_3mf.py` invokes `/opt/bambustudio-bin/AppRun` directly without `/usr/bin/bambu-studio`'s `GALLIUM_DRIVER=zink` wrapper so headless CLI slicing runs natively on this PC with zero segfaults)
  - `preview_*.png` (Blender Cycles renders: `hero`, `top`, `bottom`, `exploded`)
  - `visual_comparison.png` (**mandatory** side-by-side reference vs. final renders sheet)
  - `assembly_wiring_diagram.png` (**mandatory** high-res exploded assembly & wiring poster for every multi-part or electronics project: transparent Blender Cycles exploded render + exact 3D-to-2D projected vector callouts + cross-section/rigging inset(s))
  - `circuit_wiring_map.png` / cord rigging or pinout diagrams
  - `README.md` (BOM, Bambu A1 PETG settings, assembly, parametric tuning)
  - `*_Manual.pdf` (generated from `README.md` via `tools/md_to_pdf.py`)
  - Add a row for every new project to the root `README.md` table.

## 3. Mandatory Verification Gates (Hard Completion Criteria)
Never declare a geometry, redesign, or visual task complete until **all three gates** pass after the **final** CAD edit:
1. **DFM & B-Rep Gate:**
   - Run `gemcad_check_step(process="fdm")` on every exported `.step` (pass `min_wall_mm` explicitly only when thin diffuser floors are intentional).
   - Verify `0` colliding pairs, `mechanically_connected == True`, and valid B-Rep on the assembled `.step`.
   - Run `tools/check_stls.py` on every exported `.stl`.
2. **Mandatory Visual Comparison Gate (Unskippable):**
   - Render `hero`, `top`, `bottom` (flipped upright so overhead studio lights illuminate it—never shoot through the floor), and `exploded` views via `blender_studio_render` on the final assembled `.step`, and inspect **every** PNG with `read_file`.
   - Whenever modeling from a reference photo, product URL, sketch, or prior variant, generate an orientation-matched side-by-side comparison sheet saved inside the project as **`<project>/visual_comparison.png`** (reference image(s) alongside your `top`, `hero`, and `exploded`/`bottom` renders) and inspect it with `read_file`.
   - Before approving geometry, explicitly audit all four visual checks against `visual_comparison.png`:
     1. **Silhouette & Proportions:** Outer contour, rim/window ratios, and spoke/pod geometry match the reference.
     2. **Symmetry Across Repeated Features:** Every repeated spoke, pod, medallion, notch, switch slot, and screw hole matches identically (catches in-place `.move()` bugs).
     3. **Cleanliness & Orientation:** Zero stray boolean nicks, zero blank/black renders, and outer bevels/seams align cleanly.
     4. **Iterate Until Exact:** If any discrepancy is visible, fix the CAD, re-export, re-run Gate 1, re-render, and regenerate + re-inspect `<project>/visual_comparison.png` before proceeding.
   - **Mandatory Exploded Assembly & Wiring Poster (`<project>/assembly_wiring_diagram.png`):** For every multi-part or electronics project, produce a high-resolution studio-white exploded assembly & wiring poster (matching `led-orbit-spinner-ion/assembly_wiring_diagram.png`), embed it in `README.md` & `*_Manual.pdf`, and inspect it with `read_file` to verify zero crossed leader lines, zero missing glyphs, zero text-over-render overlap, and bullseye anchor alignment on every part/wire.
   - Inspect every generated wiring/assembly diagram and every page of `*_Manual.pdf` with `read_file`.
3. **Automated Project Gate Script:**
   - Run `python3 tools/verify_project.py <project-name>` and require **exit 0 (`ALL MANDATORY GATES PASSED`)** before declaring work complete. This verifies that `visual_comparison.png`, `assembly_wiring_diagram.png` (embedded in `README.md`, high-res, non-blank, fresher than `.step`), Blender renders, STLs, pre-sliced `*.gcode.3mf` plates (non-empty `Metadata/plate_1.gcode`, fresher than `.stl`), and `*_Manual.pdf` all exist, are non-blank, and are fresher than the latest `.step` and `README.md` edits.

## 4. Diagrams & Documentation
- **Exploded Assembly & Wiring Posters (`assembly_wiring_diagram.png`):** Never use `image-generator` for labeled technical assembly diagrams (it garbles fonts and fabricates geometry/wires). Instead, use the two-stage CAD pipeline:
  1. Render the real exported `.stl`/`.step` parts plus exact-coordinate 3D electronics, wires, and fasteners in headless **Blender Cycles** (`film_transparent=True`, calm dark-neutral world + sculpted 3-point lighting, generous vertical tier spacing so projected top/bottom shell silhouettes never overlap). **Never render Clear/White PETG near-white on a white poster canvas** — use distinct contrasting frosted cool-silver (top shell) vs. glacier steel-blue (bottom shell) shaders with Cycles Ambient Occlusion so every pocket, wire conduit, and bevel reads sharply (enforced automatically by `verify_project.py`), and export normalized `[0..1]` 2D anchors via `bpy_extras.object_utils.world_to_camera_view`.
  2. Composite onto a `2000 × 2550` pure-white poster using **`tools/assembly_diagram_kit.py`** (crisp `NotoSans` typography, haloed non-crossing leader lines, dashed center explosion axis + vertical drop-guides, and matching bottom stack-up / rigging insets).
- **Exact Mechanical / Threading / Pinout Diagrams:** Use **programmatic vector scripts** (Python Pillow / SVG) so numbered steps, pointer lines, and strand/pin counts are exact.
- **Conceptual Mood Boards Only:** Reserve `image-generator` strictly for early conceptual mood boards or non-labeled visual ideation, and verify every output visually with `read_file`.
- **PDF Manual Generation:** Run `python3 tools/md_to_pdf.py <project>/README.md <project>/<Name>_Manual.pdf` (uses Chrome headless `--print-to-pdf` with A4 print styling and `7.0pt` monospace blocks so ASCII schematics do not clip).

## 5. Verified Hardware & PETG Clearances
Reuse these proven dimensions (mm) across future builds unless a part datasheet differs:
- **CR2032 Coin Cell (`20.0 × 3.2`):** Pocket `Ø20.6 × 3.8` (`+` copper tape + anode leg clearance), pry notch `R1.4`.
- **6 mm Flashing RGB LED:** Bore `Ø6.3`, flange seat `Ø7.4 × 1.2`, crater `Ø9.0–9.4 × 1.0`.
- **SS12D00 Mini Slide Switch (4 mm lever):** Body pocket `9.0 × 4.0 × 3.8`, pin well `7.4 × 2.2`, cover slot `5.0 × 2.2`.
- **M2 Self-Tapping Screw:** Clearance bore `Ø2.4`, head recess `Ø4.6 × 1.6` (with 45° self-supporting cone), thread pilot `Ø1.7`.
- **PETG Fit & Diffusers:** Snap/registration lip clearance `0.15`, frosted light-diffuser floor `0.6`, cord holes `Ø3.0` (hub) / `Ø4.2` (handle, passes cord twice).


## 6. Working in a Claude Cloud Session
Sessions started from the Claude project run in a fresh Linux container, not on the user's PC.
- **Setup:** Run `tools/setup_env.sh` once per session (needs `uv`), then use `.venv/bin/python` for every script. Run build scripts from the repo root, because some use root-relative paths.
- **Exports:** The build scripts in `led-orbit-spinner`, `led-orbit-spinner-aero-tri` and `led-orbit-spinner-ion` only define `part`; they do not write files. New build scripts must call `export_step` / `export_stl` themselves, with paths relative to `__file__`.
- **Renders:** `blender_studio_render` is not available. Render with Blender Cycles through the `bpy` module.
- **B-Rep gate:** `gemcad_check_step` is not available. Check validity and part-to-part collisions with Build123d (`is_valid`, volume of pairwise intersections), and state that the full DFM check still has to run on the user's PC.
- **Slicing:** Bambu Studio is not available, so `*.gcode.3mf` plates must be sliced on the user's PC with `tools/make_bambu_3mf.py`. Never commit new geometry alongside old plates without saying that they are stale.
- **`verify_project.py`:** Freshness checks compare file times, which `git clone` resets. A pass on a fresh clone does not prove that renders or plates match the current geometry.
