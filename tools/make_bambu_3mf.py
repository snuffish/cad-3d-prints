#!/usr/bin/env python3
"""Generate pre-configured, pre-sliced Bambu Lab .3mf files via Bambu Studio CLI.

Resolves the full Bambu Studio BBL profile inheritance chain (machine, process,
filament) so all inherited settings—such as PETG temperatures, filament_type,
and Textured PEI Plate offsets—are preserved in the exported .3mf.

Usage:
    python3 tools/make_bambu_3mf.py \
        --input led-orbit-spinner/disc_remake.stl \
        --output led-orbit-spinner/disc_remake_A1_PETG.gcode.3mf \
        --process "0.20mm Strength @BBL A1" \
        --filament "Bambu PETG HF @BBL A1" \
        --set wall_loops=6 \
        --set sparse_infill_density=40% \
        --set sparse_infill_pattern=gyroid \
        --set seam_position=back
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path


def _detect_bambu_paths() -> tuple[Path, Path]:
    mac_bin = Path("/Applications/BambuStudio.app/Contents/MacOS/BambuStudio")
    mac_prof = Path("/Applications/BambuStudio.app/Contents/Resources/profiles/BBL")
    if mac_bin.is_file() and mac_prof.is_dir():
        return mac_bin, mac_prof
    # On Arch Linux (bambustudio-bin AUR), /usr/bin/bambu-studio wraps AppRun with
    # GALLIUM_DRIVER=zink / MESA_LOADER_DRIVER_OVERRIDE=zink which causes SIGSEGV (-11)
    # during headless CLI slicing; invoke AppRun directly with clean OpenGL env instead.
    arch_apprun = Path("/opt/bambustudio-bin/AppRun")
    if arch_apprun.is_file():
        linux_bin = arch_apprun
    else:
        linux_bin = Path(shutil.which("bambu-studio") or "/usr/bin/bambu-studio")
    linux_prof = Path.home() / ".config/BambuStudio/system/BBL"
    if not linux_prof.is_dir():
        opt_prof = Path("/opt/bambustudio-bin/resources/profiles/BBL")
        if opt_prof.is_dir():
            linux_prof = opt_prof
    return linux_bin, linux_prof


BAMBU_STUDIO_BIN, BBL_PROFILES_DIR = _detect_bambu_paths()

DEFAULT_MACHINE = "Bambu Lab A1 0.4 nozzle"
DEFAULT_OVERRIDES = {
    "curr_bed_type": "Textured PEI Plate",
    "ironing_type": "no ironing",
    "enable_support": "0",
    "brim_type": "no_brim",
    "seam_position": "back",
}


def resolve_profile(category: str, name: str, seen: set[str] | None = None) -> dict:
    """Recursively flatten a BBL profile JSON by walking its `inherits` chain."""
    seen = seen or set()
    if name in seen:
        raise ValueError(f"Circular profile inheritance detected: {name}")
    seen.add(name)

    path = BBL_PROFILES_DIR / category / f"{name}.json"
    if not path.is_file():
        raise FileNotFoundError(f"Profile not found: {path}")

    data = json.loads(path.read_text(encoding="utf-8"))
    parent_name = data.get("inherits")
    if parent_name:
        merged = resolve_profile(category, parent_name, seen)
        merged.update(data)
        return merged
    return dict(data)


def apply_overrides(profile: dict, overrides: dict[str, str], is_filament: bool) -> dict:
    """Apply key=value overrides, preserving list format for array-typed keys."""
    for key, val in overrides.items():
        if key in profile and isinstance(profile[key], list):
            profile[key] = [val]
        elif is_filament and key in {"filament_colour", "nozzle_temperature", "textured_plate_temp"}:
            profile[key] = [val]
        else:
            profile[key] = val
    return profile


def format_duration(seconds_str: str) -> str:
    """Format Bambu slice_info prediction seconds into `Xh Ym`."""
    try:
        total = int(float(seconds_str))
    except (ValueError, TypeError):
        return "?"
    hours, rem = divmod(total, 3600)
    minutes = rem // 60
    return f"{hours}h {minutes:02d}m" if hours else f"{minutes}m"


def verify_3mf(path: Path) -> None:
    """Verify the exported .3mf contains G-code and print a summary."""
    with zipfile.ZipFile(path, "r") as zf:
        names = set(zf.namelist())
        if "Metadata/plate_1.gcode" not in names:
            raise RuntimeError(f"Missing Metadata/plate_1.gcode in {path}")
        gcode_info = zf.getinfo("Metadata/plate_1.gcode")
        if gcode_info.file_size == 0:
            raise RuntimeError(f"Empty Metadata/plate_1.gcode in {path}")

        proj = json.loads(zf.read("Metadata/project_settings.config").decode("utf-8"))
        slice_xml = ET.fromstring(zf.read("Metadata/slice_info.config"))

    plate = slice_xml.find("plate")
    meta = {m.attrib["key"]: m.attrib["value"] for m in plate.findall("metadata")}
    objects = [o.attrib.get("name", "?") for o in plate.findall("object")]
    filaments = [f.attrib for f in plate.findall("filament")]

    ftype = filaments[0].get("type", "?") if filaments else "?"
    used_g = filaments[0].get("used_g", "?") if filaments else "?"
    used_m = filaments[0].get("used_m", "?") if filaments else "?"

    bed_temp_key = (
        "hot_plate_temp"
        if proj.get("curr_bed_type") == "High Temp Plate"
        else "textured_plate_temp"
    )
    print(
        f"[OK] {path.name} ({path.stat().st_size / (1024 * 1024):.1f} MB)\n"
        f"     Printer:  {proj.get('printer_model')} | Bed: {proj.get('curr_bed_type')}\n"
        f"     Process:  {proj.get('print_settings_id')} | Layer: {proj.get('layer_height')}mm | "
        f"Walls: {proj.get('wall_loops')} | Infill: {proj.get('sparse_infill_density')} {proj.get('sparse_infill_pattern')}\n"
        f"     Filament: {proj.get('filament_settings_id', ['?'])[0]} (type={ftype}, "
        f"nozzle={proj.get('nozzle_temperature_initial_layer', ['?'])[0]}/{proj.get('nozzle_temperature', ['?'])[0]}°C, "
        f"bed={proj.get(bed_temp_key, ['?'])[0]}°C)\n"
        f"     Flags:    seam={proj.get('seam_position')} | ironing={proj.get('ironing_type')} | "
        f"support={proj.get('enable_support')} | brim={proj.get('brim_type')}\n"
        f"     Slice:    {len(objects)} object(s) | est={format_duration(meta.get('prediction', ''))} | "
        f"used={used_m}m ({used_g}g)"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Build & slice a Bambu Lab .3mf file.")
    parser.add_argument("--input", required=True, type=Path, help="Input STL/STEP/3MF path")
    parser.add_argument("--output", required=True, type=Path, help="Output .3mf path")
    parser.add_argument("--machine", default=DEFAULT_MACHINE, help="BBL machine profile name")
    parser.add_argument("--process", required=True, help="BBL process profile name")
    parser.add_argument("--filament", required=True, help="BBL filament profile name")
    parser.add_argument("--copies", type=int, default=1, help="Number of copies on the plate")
    parser.add_argument(
        "--set",
        dest="sets",
        action="append",
        default=[],
        help="Override setting as key=value (can be repeated)",
    )
    args = parser.parse_args()

    if not BAMBU_STUDIO_BIN.is_file():
        raise FileNotFoundError(f"BambuStudio binary not found at {BAMBU_STUDIO_BIN}")

    overrides = dict(DEFAULT_OVERRIDES)
    for item in args.sets:
        if "=" not in item:
            raise ValueError(f"Invalid --set argument (expected key=value): {item}")
        k, v = item.split("=", 1)
        overrides[k.strip()] = v.strip()

    # Separate filament-level overrides from process-level overrides
    filament_keys = {k for k in overrides if k.startswith("filament_")}
    filament_overrides = {k: overrides.pop(k) for k in filament_keys}

    machine_prof = resolve_profile("machine", args.machine)
    process_prof = resolve_profile("process", args.process)
    filament_prof = resolve_profile("filament", args.filament)

    # Keep user-friendly preset names and compatibility
    process_prof.pop("inherits", None)
    process_prof["from"] = "User"
    process_prof["instantiation"] = "true"
    process_prof["compatible_printers"] = [args.machine]
    apply_overrides(process_prof, overrides, is_filament=False)
    if "sparse_infill_density" in overrides:
        process_prof["skeleton_infill_density"] = overrides["sparse_infill_density"]
        process_prof["skin_infill_density"] = overrides["sparse_infill_density"]

    filament_prof.pop("inherits", None)
    filament_prof["from"] = "User"
    filament_prof["instantiation"] = "true"
    filament_prof["compatible_printers"] = [args.machine]
    apply_overrides(filament_prof, filament_overrides, is_filament=True)

    args.output.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="bambu_3mf_") as tmpdir:
        tmp = Path(tmpdir)
        m_path = tmp / "machine.json"
        p_path = tmp / "process.json"
        f_path = tmp / "filament.json"
        m_path.write_text(json.dumps(machine_prof, indent=2), encoding="utf-8")
        p_path.write_text(json.dumps(process_prof, indent=2), encoding="utf-8")
        f_path.write_text(json.dumps(filament_prof, indent=2), encoding="utf-8")

        cmd = [
            str(BAMBU_STUDIO_BIN),
            "--load-settings",
            f"{m_path};{p_path}",
            "--load-filaments",
            str(f_path),
            "--arrange",
            "1",
            "--slice",
            "0",
            "--export-3mf",
            str(args.output.resolve()),
        ]
        if args.copies > 1:
            cmd.extend(["--clone-objects", str(args.copies)])
        cmd.append(str(args.input.resolve()))

        clean_env = dict(os.environ)
        for bad_var in (
            "MESA_LOADER_DRIVER_OVERRIDE",
            "GALLIUM_DRIVER",
            "__EGL_VENDOR_LIBRARY_FILENAMES",
        ):
            clean_env.pop(bad_var, None)
        res = subprocess.run(cmd, capture_output=True, text=True, env=clean_env)
        if res.returncode != 0:
            raise RuntimeError(
                f"BambuStudio failed (exit {res.returncode}):\n{res.stdout}\n{res.stderr}"
            )

    verify_3mf(args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
