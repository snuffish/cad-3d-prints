# CAD & 3D-Printing Project Rules (`cad-3d-prints`)

## 1. Printer & Material Defaults
- **Printer:** Bambu Lab A1 (0.4 mm nozzle, Textured PEI Plate, `256 × 256 mm` bed).
- **Default Filament:** **PETG** (Bambu PETG HF for structural parts; **Bambu PETG Translucent** or **White PETG HF** for thin light-diffuser windows).
- **PETG Print Guidance (include in every project README):**
  - Dry PETG (`65 °C` for `6–8 h`) before printing to keep small pilots and cord holes string-free.
  - Apply a thin layer of glue stick on the Textured PEI Plate as a release agent, and cool the bed **below `40 °C`** before removing parts.
  - Keep **Ironing OFF** (ironing PETG causes nozzle blobs), use **Gyroid infill** for balanced rotational parts, and keep part cooling modest (`20–40%`).
  - Note `Quality › X-Y hole compensation = 0.1 mm` in Bambu Studio if PETG die-swell makes press/clearance holes snug.

## 2. CAD & Export Standard
- **Kernel:** Use **Build123d (OpenCASCADE B-Rep)** in `build_*.py` scripts—not polygon-mesh booleans—for functional mechanical parts.
- **Units & Orientation:** All dimensions in **mm** at the top of each `build_*.py` script; export both `.step` and `.stl` with printable parts lying flat on `Z = 0`.
- **Project Layout:** Keep each project self-contained under `<project-name>/`:
  - `build_*.py` (parametric source scripts)
  - `*.step` / `*.stl` (verified exports + assembled `.step`)
  - `preview_*.png` and assembly/wiring diagrams
  - `README.md` (BOM, Bambu A1 PETG settings, assembly, parametric tuning)
  - `*_Manual.pdf` (generated from `README.md` via `tools/md_to_pdf.py`)
  - Add a row for every new project to the root `README.md` table.

## 3. Mandatory Verification Gates
Never declare a geometry or visual change complete without running both gates:
1. **DFM & B-Rep Gate:**
   - Run `gemcad_check_step(process="fdm")` on every exported `.step` (pass `min_wall_mm` explicitly when thin diffuser floors are intentional).
   - Verify `0` colliding pairs and valid B-Rep on the assembled `.step`.
2. **Visual Verification Gate:**
   - Render `hero` and `top` views via `blender_studio_render` on the assembled `.step` and inspect both PNGs with `read_file` to verify geometry, symmetry, and proportions.
   - Inspect every generated diagram or PDF with `read_file` before committing.

## 4. Diagrams & Documentation
- **Exact Mechanical / Threading / Pinout Diagrams:** Use **programmatic vector scripts** (Python Pillow / SVG) so numbered steps, pointer lines, and strand/pin counts are exact.
- **Exploded / Conceptual Illustrations:** Use `image-generator` only for conceptual mood boards or high-level exploded illustrations, and verify every detail visually with `read_file`.
- **PDF Manual Generation:** Run `python3 tools/md_to_pdf.py <project>/README.md <project>/<Name>_Manual.pdf` (uses Chrome headless `--print-to-pdf` with A4 print styling and `7.0pt` monospace blocks so ASCII schematics do not clip).

## 5. Verified Hardware & PETG Clearances
Reuse these proven dimensions (mm) across future builds unless a part datasheet differs:
- **CR2032 Coin Cell (`20.0 × 3.2`):** Pocket `Ø20.6 × 3.8` (`+` copper tape + anode leg clearance), pry notch `R1.4`.
- **6 mm Flashing RGB LED:** Bore `Ø6.3`, flange seat `Ø7.4 × 1.2`, crater `Ø9.0–9.4 × 1.0`.
- **SS12D00 Mini Slide Switch (4 mm lever):** Body pocket `9.0 × 4.0 × 3.8`, pin well `7.4 × 2.2`, cover slot `5.0 × 2.2`.
- **M2 Self-Tapping Screw:** Clearance bore `Ø2.4`, head recess `Ø4.6 × 1.6` (with 45° self-supporting cone), thread pilot `Ø1.7`.
- **PETG Fit & Diffusers:** Snap/registration lip clearance `0.15`, frosted light-diffuser floor `0.6`, cord holes `Ø3.0` (hub) / `Ø4.2` (handle, passes cord twice).

