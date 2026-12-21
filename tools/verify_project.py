#!/usr/bin/env python3
"""Automated mandatory verification gate for cad-3d-prints projects.

Enforces non-skippable completion criteria from AGENTS.md:
  1. Parametric build_*.py scripts, STEP/STL exports, and assembled STEP exist.
  2. Exported STLs are watertight, bed-flat (Z_min ~ 0), and fit Bambu Lab A1.
  3. Blender renders (hero + top, plus non-blank check) exist and are newer than STEPs.
  4. Side-by-side <project>/visual_comparison.png exists, is landscape & non-blank,
     and is newer than the final STEPs (mandatory visual comparison gate!).
  5. High-res exploded assembly & wiring poster (<project>/assembly_wiring_diagram.png/.jpg)
     exists, is non-blank, high-res (>=800x900), fresher than STEPs, and embedded in README.md.
  6. Pre-sliced *.gcode.3mf plates exist, contain non-empty Metadata/plate_1.gcode,
     and are newer than the exported STLs.
  7. Documentation (README.md, *_Manual.pdf newer than README.md, root README row) is present.
"""

import argparse
import glob
import os
import subprocess
import sys
import zipfile
from pathlib import Path

from PIL import Image, ImageStat


def is_image_non_blank(img_path: Path) -> tuple[bool, tuple[int, int], float]:
    with Image.open(img_path) as im:
        rgb = im.convert("RGB")
        size = rgb.size
        stat = ImageStat.Stat(rgb)
        # Average per-channel stddev catches solid black (under-floor camera) or blank white renders
        avg_std = sum(stat.stddev) / 3.0
        return avg_std > 4.0, size, avg_std


def check_poster_render_contrast(img_path: Path) -> tuple[bool, float, float]:
    """Catch washed-out light/clear PETG 3D renders on white poster backgrounds.

    Inspects non-white pixels (lum < 250) in the central 3D exploded-render zone
    (x=26%..74%, y=10%..64%) so header/callout text and bottom insets don't mask
    a ghostly, unreadable 3D render.
    """
    with Image.open(img_path) as im:
        rgb = im.convert("RGB")
        w, h = rgb.size
        crop = rgb.crop((int(w * 0.26), int(h * 0.10), int(w * 0.74), int(h * 0.64)))
        gray = crop.convert("L")
        hist = gray.histogram()  # 256 bins
        non_white = sum(hist[:250])
        if non_white == 0:
            return False, 255.0, 0.0
        dark_count = sum(hist[:205])
        frac_dark = dark_count / non_white
        # Compute median luminance of non-white pixels
        half = non_white / 2.0
        acc = 0
        med = 255.0
        for lvl in range(250):
            acc += hist[lvl]
            if acc >= half:
                med = float(lvl)
                break
        return (med <= 220.0 and frac_dark >= 0.25), med, frac_dark


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Enforce mandatory CAD, DFM-artifact, visual-comparison, and doc gates."
    )
    parser.add_argument("project_dir", help="Path to a project directory (e.g. led-orbit-spinner-ion)")
    parser.add_argument(
        "--no-reference",
        action="store_true",
        help="Skip visual_comparison.png ONLY for 100%% original designs with no reference photo/URL/variant.",
    )
    parser.add_argument(
        "--no-gcode",
        action="store_true",
        help="Skip pre-sliced *.gcode.3mf check (only when the user explicitly opts out of slicing).",
    )
    parser.add_argument(
        "--no-assembly-diagram",
        action="store_true",
        help="Skip assembly_wiring_diagram.png check ONLY for single-part prints with zero assembly/electronics.",
    )
    args = parser.parse_args()

    proj = Path(args.project_dir).resolve()
    repo_root = proj.parent
    failures: list[str] = []
    notes: list[str] = []

    if not proj.is_dir():
        print(f"[FAIL] Project directory not found: {proj}", file=sys.stderr)
        return 1

    # 1. CAD sources & exports
    build_scripts = sorted(proj.glob("build_*.py"))
    step_files = sorted(proj.glob("*.step"))
    stl_files = sorted(proj.glob("*.stl"))
    asm_steps = [p for p in step_files if "assembly" in p.name.lower()]

    if not build_scripts:
        failures.append("Missing parametric build_*.py script(s).")
    if not step_files:
        failures.append("Missing exported .step file(s).")
    if not stl_files:
        failures.append("Missing exported .stl file(s).")
    if not asm_steps:
        failures.append("Missing assembled *assembly*.step file.")

    newest_step_mtime = max((p.stat().st_mtime for p in step_files), default=0.0)
    newest_stl_mtime = max((p.stat().st_mtime for p in stl_files), default=0.0)
    notes.append(
        f"CAD files: {len(build_scripts)} build_*.py, {len(step_files)} .step, {len(stl_files)} .stl"
    )

    # 2. STL integrity via tools/check_stls.py (if trimesh is available in current interpreter)
    check_stls = repo_root / "tools" / "check_stls.py"
    if check_stls.exists() and stl_files:
        proc = subprocess.run(
            [sys.executable, str(check_stls), *[str(p) for p in stl_files]],
            capture_output=True,
            text=True,
        )
        if proc.returncode == 0:
            notes.append("STL check: PASS (watertight, Z=0 flat, A1 bed bounds)")
        elif "No module named 'trimesh'" in proc.stderr:
            # Retry automatically with GemCAD venv python if installed
            gemcad_py = Path.home() / ".gemini/antigravity/plugin_data/cad/venv/bin/python3"
            if gemcad_py.exists():
                proc2 = subprocess.run(
                    [str(gemcad_py), str(check_stls), *[str(p) for p in stl_files]],
                    capture_output=True,
                    text=True,
                )
                if proc2.returncode == 0:
                    notes.append("STL check (GemCAD venv): PASS (watertight, Z=0 flat, A1 bed bounds)")
                else:
                    failures.append(f"STL check failed:\n{proc2.stdout}{proc2.stderr}")
            else:
                notes.append("STL check skipped (trimesh not found in current python).")
        else:
            failures.append(f"STL check failed:\n{proc.stdout}{proc.stderr}")

    # 3. Required Blender Studio Renders (hero + top, non-blank, newer than STEPs)
    hero_pngs = sorted(proj.glob("preview_*hero*.png"))
    top_pngs = sorted(proj.glob("preview_*top*.png"))
    if not hero_pngs:
        failures.append("Missing required Blender hero render (preview_*hero*.png).")
    if not top_pngs:
        failures.append("Missing required Blender top render (preview_*top*.png).")

    for png in sorted(proj.glob("preview_*.png")):
        ok_img, (w, h), std = is_image_non_blank(png)
        if not ok_img:
            failures.append(
                f"Blank or under-floor render detected: {png.name} ({w}x{h}, stddev={std:.2f})"
            )
        if newest_step_mtime and png.stat().st_mtime + 2.0 < newest_step_mtime:
            failures.append(
                f"Stale render (older than newest .step): {png.name} — re-render after final CAD edit."
            )

    # 4. MANDATORY VISUAL COMPARISON GATE (<project>/visual_comparison.png)
    if not args.no_reference:
        comp_png = proj / "visual_comparison.png"
        if not comp_png.exists():
            failures.append(
                "MANDATORY VISUAL COMPARISON MISSING: Expected "
                f"{comp_png.name} (side-by-side reference photo/URL vs top + hero renders). "
                "Generate and inspect it with read_file before declaring work complete."
            )
        else:
            ok_img, (w, h), std = is_image_non_blank(comp_png)
            if not ok_img:
                failures.append(
                    f"visual_comparison.png appears blank ({w}x{h}, stddev={std:.2f})."
                )
            elif w < h * 1.25:
                failures.append(
                    f"visual_comparison.png is not a side-by-side comparison ({w}x{h}; expected width >= 1.25*height)."
                )
            if newest_step_mtime and comp_png.stat().st_mtime + 2.0 < newest_step_mtime:
                failures.append(
                    "STALE visual_comparison.png (older than newest .step) — "
                    "regenerate and re-inspect with read_file after your latest geometry change."
                )
            else:
                notes.append(f"Visual comparison gate: PASS ({comp_png.name}, {w}x{h}, fresh vs .step)")

    # 5. MANDATORY EXPLODED ASSEMBLY & WIRING POSTER (<project>/assembly_wiring_diagram.png or .jpg)
    if not args.no_assembly_diagram:
        asm_diagrams = [
            p for p in (proj / "assembly_wiring_diagram.png", proj / "assembly_wiring_diagram.jpg")
            if p.exists()
        ]
        if not asm_diagrams:
            failures.append(
                "MANDATORY ASSEMBLY DIAGRAM MISSING: Expected "
                "assembly_wiring_diagram.png (high-res exploded Blender Cycles render + "
                "tools/assembly_diagram_kit.py vector callouts & insets). "
                "Generate, embed in README.md, and inspect with read_file."
            )
        else:
            asm_img = asm_diagrams[0]
            ok_img, (w, h), std = is_image_non_blank(asm_img)
            ok_contrast, med_lum, frac_dark = check_poster_render_contrast(asm_img)
            if not ok_img:
                failures.append(
                    f"{asm_img.name} appears blank ({w}x{h}, stddev={std:.2f})."
                )
            elif w < 800 or h < 900:
                failures.append(
                    f"{asm_img.name} resolution too low ({w}x{h}; expected at least 800x900)."
                )
            elif not ok_contrast:
                failures.append(
                    f"{asm_img.name} 3D render is washed out on white background "
                    f"(central non-white median lum={med_lum:.1f}, frac<205={frac_dark:.2%}; "
                    f"expected median<=220 and frac<205>=25%). Use contrasting silver/steel-blue "
                    f"AO shell shaders and lower exposure."
                )
            if newest_step_mtime and asm_img.stat().st_mtime + 2.0 < newest_step_mtime:
                failures.append(
                    f"STALE {asm_img.name} (older than newest .step) — "
                    "re-render and re-composite after your latest geometry change."
                )
            readme_file = proj / "README.md"
            if readme_file.exists() and asm_img.name not in readme_file.read_text(encoding="utf-8"):
                failures.append(
                    f"{asm_img.name} is not referenced in README.md — embed it and rebuild *_Manual.pdf."
                )
            else:
                notes.append(f"Assembly diagram gate: PASS ({asm_img.name}, {w}x{h}, fresh vs .step, in README)")

    # 6. Pre-sliced Bambu Lab .gcode.3mf plates
    if not args.no_gcode:
        gcode_files = sorted(proj.glob("*.gcode.3mf"))
        if not gcode_files:
            failures.append(
                "Missing pre-sliced Bambu Lab *.gcode.3mf plate(s) — slice with tools/make_bambu_3mf.py "
                "(via /on-snuffish-mac on Linux due to bambu-studio CLI glfwInit crash)."
            )
        else:
            valid_plates = 0
            for g3mf in gcode_files:
                try:
                    with zipfile.ZipFile(g3mf, "r") as zf:
                        if "Metadata/plate_1.gcode" not in zf.namelist():
                            failures.append(f"Missing Metadata/plate_1.gcode inside {g3mf.name}.")
                            continue
                        if zf.getinfo("Metadata/plate_1.gcode").file_size == 0:
                            failures.append(f"Empty Metadata/plate_1.gcode inside {g3mf.name}.")
                            continue
                except zipfile.BadZipFile:
                    failures.append(f"Corrupt .gcode.3mf archive: {g3mf.name}.")
                    continue
                if newest_stl_mtime and g3mf.stat().st_mtime + 2.0 < newest_stl_mtime:
                    failures.append(
                        f"Stale .gcode.3mf (older than newest .stl): {g3mf.name} — re-slice after final CAD edit."
                    )
                else:
                    valid_plates += 1
            if valid_plates == len(gcode_files):
                notes.append(f"Bambu G-code plates: PASS ({valid_plates} valid .gcode.3mf, fresh vs .stl)")

    # 7. Documentation & Root README index
    readme = proj / "README.md"
    pdfs = sorted(proj.glob("*_Manual.pdf"))
    if not readme.exists():
        failures.append("Missing project README.md.")
    if not pdfs:
        failures.append("Missing generated *_Manual.pdf (run tools/md_to_pdf.py).")
    elif readme.exists() and pdfs[0].stat().st_mtime + 2.0 < readme.stat().st_mtime:
        failures.append(f"Stale PDF manual ({pdfs[0].name} is older than README.md) — regenerate with tools/md_to_pdf.py.")

    root_readme = repo_root / "README.md"
    if root_readme.exists() and proj.name not in root_readme.read_text(encoding="utf-8"):
        failures.append(f"Root README.md is missing a table row referencing '{proj.name}'.")

    # Summary
    print(f"=== Verify Project Gate: {proj.name} ===")
    for n in notes:
        print(f"  [OK] {n}")
    if failures:
        for f in failures:
            print(f"  [FAIL] {f}", file=sys.stderr)
        print(f"RESULT: FAILED ({len(failures)} blocking issue(s))", file=sys.stderr)
        return 1

    print("RESULT: ALL MANDATORY GATES PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
