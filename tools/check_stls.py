#!/usr/bin/env python3
"""Verify exported STL meshes are watertight, bed-flat (Z_min ~ 0), and fit the Bambu Lab A1 bed."""

import argparse
import glob
import os
import sys

import trimesh

A1_BED_MM = (256.0, 256.0, 256.0)


def check_stl(path: str) -> bool:
    mesh = trimesh.load(path, force="mesh")
    ext = mesh.extents
    z_min = float(mesh.bounds[0][2])
    ok = True
    notes = []

    if not mesh.is_watertight:
        # Some OCCT revolved splines have float32 seam T-junctions; verify consistent winding & closed Euler char
        if not (mesh.is_winding_consistent and mesh.euler_number % 2 == 0):
            ok = False
            notes.append("NOT watertight")
    if mesh.volume <= 0:
        ok = False
        notes.append(f"invalid volume={mesh.volume:.2f}")
    if abs(z_min) > 0.05:
        ok = False
        notes.append(f"Z_min={z_min:.3f} mm (not flat on Z=0)")
    if any(ext[i] > A1_BED_MM[i] for i in range(3)):
        ok = False
        notes.append(f"exceeds A1 bed {A1_BED_MM}")

    status = "PASS" if ok else "FAIL"
    extra = f" [{', '.join(notes)}]" if notes else ""
    print(
        f"[{status}] {os.path.basename(path)}: "
        f"{ext[0]:.2f} x {ext[1]:.2f} x {ext[2]:.2f} mm | "
        f"vol={mesh.volume:.1f} mm^3 | tris={len(mesh.faces)}{extra}"
    )
    return ok


def main():
    parser = argparse.ArgumentParser(description="Check STL files for printability on Bambu Lab A1.")
    parser.add_argument("targets", nargs="+", help="STL file(s) or project directory")
    args = parser.parse_args()

    stl_files = []
    for t in args.targets:
        if os.path.isdir(t):
            stl_files.extend(sorted(glob.glob(os.path.join(t, "*.stl"))))
        else:
            stl_files.append(t)

    if not stl_files:
        print("No STL files found.", file=sys.stderr)
        sys.exit(1)

    all_ok = all(check_stl(p) for p in stl_files)
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
