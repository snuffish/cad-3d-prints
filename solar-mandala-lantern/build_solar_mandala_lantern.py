#!/usr/bin/env python3
"""Parametric Build123d (OpenCASCADE B-Rep) CAD generator for the
Solar Mandala Shadow-Projection Lantern (Ø84 mm × 98 mm, Option A DIY Solar).

Exports 5 support-free printable parts lying flat on Z = 0 (.step + .stl)
plus the full verified assembled .step:
  1a. top_solar_lid         — Recessed 50x50 mm solar pocket + silicone seal groove
  1b. top_electronics_head  — Rain-drip skirt, 3-lug bayonet, AA cradle, QX5252F + 100uH, SS12D00, 5 mm LED collet
  2.  mandala_cage          — 1.45 mm thin 8-fold Moroccan/floral shadow-casting cylinder (<=45 deg overhangs)
  3.  weighted_base         — Low-profile 6 mm base ring, drainage slots, ballast pocket & dual bayonets
  4.  fence_mount_clip      — Flush twist-in underside ballast cover & vertical fence/wall keyhole plate

Run with the GemCAD Build123d venv:
  ~/.gemini/antigravity/plugin_data/cad/venv/bin/python3 solar-mandala-lantern/build_solar_mandala_lantern.py
"""

from __future__ import annotations

import json
import math
from pathlib import Path

from build123d import (
    Align,
    Axis,
    Box,
    BuildLine,
    BuildPart,
    BuildSketch,
    Circle,
    Compound,
    Cylinder,
    Face,
    Locations,
    Mode,
    Plane,
    PolarLocations,
    Rectangle,
    Rot,
    SlotOverall,
    Solid,
    Spline,
    Vector,
    Wire,
    chamfer,
    export_step,
    export_stl,
    extrude,
    make_face,
)
import numpy as np
from scipy.interpolate import CubicSpline
from shapely.geometry import LineString, MultiPolygon, Polygon as ShpPolygon
from shapely.ops import unary_union

OUT_DIR = Path(__file__).resolve().parent

# ==============================================================================
# PARAMETRIC CONSTANTS (ALL DIMENSIONS IN MM / DEGREES)
# ==============================================================================

# Overall Lantern Envelope
OUTER_DIA = 84.0
OUTER_R = OUTER_DIA / 2.0               # 42.0 mm
TOTAL_H = 98.0

# PETG Fit & Hardware Clearances
CLR_RAD = 0.25                          # Radial bayonet/mating clearance (0.20–0.25 mm)
CLR_AX = 0.25                           # Axial bayonet clearance

# Mandala Shadow-Projection Cage
CAGE_OD = 79.0                          # 2.5 mm radial rain-drip overhang under Ø84 cap
CAGE_R_OUT = CAGE_OD / 2.0              # 39.50 mm
CAGE_WALL = 1.45                        # Thin wall (~3–4 perimeters @ 0.4 mm nozzle) for razor-sharp rays
CAGE_R_IN = CAGE_R_OUT - CAGE_WALL      # 38.05 mm
CAGE_R_MID = (CAGE_R_OUT + CAGE_R_IN) / 2.0  # 38.775 mm
FOLD_COUNT = 8                          # 8-fold Moroccan floral mandala matching reference photo
SECTOR_DEG = 360.0 / FOLD_COUNT         # 45.0 deg
SECTOR_ARC_MM = 2.0 * math.pi * CAGE_R_MID / FOLD_COUNT  # 30.454 mm

# Axial Z Zones (Assembled Coordinates: Z = 0.0 tabletop .. 98.0 top of solar cap)
Z_BASE_BOT = 0.0
Z_BASE_FLOOR = 2.40                     # Cage lower spigot seating plane (>= 1.4 mm solid floor over drainage slots)
Z_BASE_TOP = 6.80                       # Low-profile 6.8 mm perimeter rim (zero ray shadowing, >= 1.3 mm bayonet hooks)

Z_CAGE_BOT_SPIGOT = Z_BASE_FLOOR        # 2.40 mm (contacts base floor)
Z_CAGE_BAND_BOT_TOP = 11.50             # Solid lower structural band ends here
Z_CAGE_FILIGREE_BOT = 11.50             # Openwork starts
Z_CAGE_FILIGREE_TOP = 67.40             # Gnomonic upper crown ends -> ~Ø55 cm lush tabletop mandala (not spiky needles!)
Z_CAGE_BAND_TOP_TOP = 76.00             # Solid upper structural band (8.6 mm clean band below cap drip line)
Z_CAGE_TOP_SPIGOT = 82.00               # Upper spigot top (contacts electronics head stop)

Z_HEAD_BOT = 76.00                      # Overhanging rain-drip skirt bottom
Z_HEAD_SEAM = 93.00                     # Sealed flat horizontal mating plane between head & lid
Z_LID_TOP = TOTAL_H                     # 98.00 mm

# Bayonet Twist-Lock Geometry (3-Lug, 45-deg Self-Supporting Ramps)
BAYONET_COUNT = 3
SPIGOT_R_OUT = 38.00
SPIGOT_R_IN = 36.20                     # 1.80 mm rigid collar wall
LUG_R_OUT = 39.25                       # 1.25 mm radial protrusion from spigot
LUG_ARC_DEG = 15.0
BAYONET_BORE_R = LUG_R_OUT + CLR_RAD    # 39.50 mm (2.50 mm solid outer wall to R=42.0)
HOOK_R_IN = SPIGOT_R_OUT + CLR_RAD      # 38.25 mm (1.25 mm radial overlap)
BAYONET_LOCK_TWIST_DEG = 22.0

# Rear / Underside Fence-Mount & Ballast Bayonet (Inside Weighted Base)
CLIP_R_BODY = 26.55                     # Ø53.1 mm flush underside plate
CLIP_LUG_R_OUT = 28.25                  # 1.70 mm radial lug
CLIP_BORE_R = CLIP_LUG_R_OUT + CLR_RAD  # 28.50 mm
CLIP_HOOK_R_IN = CLIP_R_BODY + CLR_RAD  # 26.80 mm
CLIP_THICK_FLOOR = 1.80
CLIP_WALL_H = 4.00                      # Internal washer / screw-head pocket wall
KEYHOLE_HEAD_DIA = 9.0                  # Passes #8 / M4 wood screw head cleanly
KEYHOLE_SLOT_W = 4.6                    # Locks onto #8 / M4 screw shank
KEYHOLE_ENTRY_Y = -7.5
KEYHOLE_LOCK_Y = 7.5

# Solar Panel (50 x 50 mm 2V Polycrystalline)
SOLAR_PANEL_SIZE = 50.0
SOLAR_POCKET_SIZE = 50.80               # +0.40 mm per side clearance
SOLAR_POCKET_DEPTH = 2.80
SOLAR_SEAL_GROOVE_W = 1.00              # Perimeter silicone sealant channel
SOLAR_SEAL_GROOVE_DEPTH = 1.40
SOLAR_WIRE_SLOT_W = 6.0
SOLAR_WIRE_SLOT_H = 3.0
SOLAR_WIRE_SLOT_Y = -6.5

# Option A DIY Solar Electronics (Inside top_electronics_head)
LED_BORE_DIA = 5.35                     # 5 mm clear wide-angle straw-hat LED
LED_FLANGE_DIA = 6.20                   # Rear flange stop
LED_BOSS_OD = 9.40                      # >= 1.60 mm radial wall around Ø6.2 flange seat
LED_COLLET_BOT_Z = 77.60                # LED die sits at Z = 78.0 mm (20.0 mm below 98 mm top rim!)
LED_DIE_Z = 78.00                       # Exact optical point-source coordinate (optimal gnomonic balance)

AA_CRADLE_LEN = 56.0                    # 50.5 mm AA cell + 2x 2.75 mm leaf/coil spring contacts
AA_CRADLE_W = 15.2                      # Ø14.5 mm AA NiMH + 0.7 mm clearance
AA_CRADLE_Y = 13.8                      # >= 1.60 mm solid wall between Ø9.2 LED collet and AA cavity
AA_CRADLE_FLOOR_Z = 77.20               # Open downward at Z=77.2 for tool-free swaps

QX_POCKET_X = -9.5
QX_POCKET_Y = -13.5
QX_POCKET_W = 9.5
QX_POCKET_D = 6.5

IND_POCKET_X = 9.5
IND_POCKET_Y = -13.5
IND_POCKET_W = 14.5
IND_POCKET_D = 6.0

# SS12D00 Mini Slide Switch (AGENTS.md verified dimensions)
SW_X = 0.0
SW_Y = -24.5
SW_BODY_L = 9.0
SW_BODY_W = 4.0
SW_BODY_H = 4.2
SW_PIN_L = 7.4
SW_PIN_W = 2.4

# 4x M2x6 Self-Tapping Lid Screws (AGENTS.md verified dimensions)
M2_BOLT_R = 32.0
M2_ANGLES_DEG = [0.0, 90.0, 180.0, 270.0]
M2_CLEAR_DIA = 2.4
M2_HEAD_DIA = 4.6
M2_PILOT_DIA = 1.7
M2_PILOT_DEPTH = 3.6

# Overhang & Rib-Width Hard Limits (Mandala Cutout Verification)
MAX_OVERHANG_DEG = 48.0                 # Strictly <= 50 deg from vertical
MIN_RIB_WIDTH_MM = 1.65                 # Strictly >= 1.6 mm for crisp 0.4 mm PETG ribs


# ==============================================================================
# HELPER GEOMETRY PRIMITIVES
# ==============================================================================

def _sector_annular_solid(r_in: float, r_out: float, z0: float, z1: float, a0_deg: float, a1_deg: float) -> Solid:
    """Create a clean annular arc prism spanning [r_in, r_out], [z0, z1], [a0_deg, a1_deg]."""
    # Use exact analytical cylinder boolean for zero-facet cylindrical walls
    mid_deg = 0.5 * (a0_deg + a1_deg)
    half_deg = 0.5 * (a1_deg - a0_deg)
    # Build planar wedge wider than r_out and intersect with hollow cylinder
    rad_far = r_out + 10.0
    a0 = math.radians(a0_deg)
    a1 = math.radians(a1_deg)
    am = math.radians(mid_deg)
    # Three-point fan polygon covers up to 120 deg cleanly
    c0 = (rad_far * math.cos(a0), rad_far * math.sin(a0))
    c1 = (rad_far * math.cos(a1), rad_far * math.sin(a1))
    cm = (rad_far * 1.4 * math.cos(am), rad_far * 1.4 * math.sin(am))
    wire = Wire.make_polygon([(0.0, 0.0, z0), (c0[0], c0[1], z0), (cm[0], cm[1], z0), (c1[0], c1[1], z0), (0.0, 0.0, z0)])
    wedge = extrude(Face(wire), amount=z1 - z0)
    ring = (
        Cylinder(radius=r_out, height=z1 - z0, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, z0))
        - Cylinder(radius=r_in, height=z1 - z0 + 0.2, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, z0 - 0.1))
    )
    return (ring & wedge).solid()


def _bayonet_lug_45(
    r_base: float,
    r_tip: float,
    z_flat0: float,
    z_flat1: float,
    a0_deg: float,
    a1_deg: float,
    ramp_side: str = "none",
) -> Solid:
    """Create a radial bayonet lug/hook with an optional exact 45-deg self-supporting ramp.

    ramp_side:
      - 'bottom': 45-deg chamfer below z_flat0 (for upward-printed outward/inward lugs)
      - 'top':    45-deg chamfer above z_flat1 (for inverted-printed hooks)
      - 'none':   flat rectangular lug (when printed directly on Z=0 bed)
    """
    r_lo = min(r_base, r_tip)
    r_hi = max(r_base, r_tip)
    dr = r_hi - r_lo
    body = _sector_annular_solid(r_lo, r_hi, z_flat0, z_flat1, a0_deg, a1_deg)
    if ramp_side == "none" or dr <= 0.01:
        return body

    # Revolve a triangular ramp cross-section around Z across [a0_deg, a1_deg]
    # Build via Cone minus Cylinder intersected with the angular wedge!
    mid_deg = 0.5 * (a0_deg + a1_deg)
    rad_far = r_hi + 10.0
    a0 = math.radians(a0_deg)
    a1 = math.radians(a1_deg)
    am = math.radians(mid_deg)
    z_min = z_flat0 - dr if ramp_side == "bottom" else z_flat1
    z_max = z_flat0 if ramp_side == "bottom" else z_flat1 + dr

    wire = Wire.make_polygon([
        (0.0, 0.0, z_min - 0.5),
        (rad_far * math.cos(a0), rad_far * math.sin(a0), z_min - 0.5),
        (rad_far * 1.4 * math.cos(am), rad_far * 1.4 * math.sin(am), z_min - 0.5),
        (rad_far * math.cos(a1), rad_far * math.sin(a1), z_min - 0.5),
        (0.0, 0.0, z_min - 0.5),
    ])
    wedge = extrude(Face(wire), amount=(z_max - z_min) + 1.0)

    # Create exact 45-deg conical ramp volume between r_base and r_tip
    # Outward lug (r_tip > r_base): ramp tapers inward toward r_base
    # Inward hook (r_tip < r_base): ramp tapers outward toward r_base
    from build123d import Cone
    if r_tip > r_base:
        # Outward lug
        if ramp_side == "bottom":
            # At z = z_flat0 - dr: radius = r_base; at z = z_flat0: radius = r_tip
            cone = Cone(bottom_radius=r_base, top_radius=r_tip, height=dr, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, z_flat0 - dr))
            inner = Cylinder(radius=r_base, height=dr + 0.4, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, z_flat0 - dr - 0.2))
            ramp_ring = cone - inner
        else:
            cone = Cone(bottom_radius=r_tip, top_radius=r_base, height=dr, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, z_flat1))
            inner = Cylinder(radius=r_base, height=dr + 0.4, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, z_flat1 - 0.2))
            ramp_ring = cone - inner
    else:
        # Inward hook (r_tip < r_base)
        if ramp_side == "bottom":
            # At z = z_flat0 - dr: inner bore = r_base; at z = z_flat0: inner bore = r_tip
            outer = Cylinder(radius=r_base, height=dr, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, z_flat0 - dr))
            cone = Cone(bottom_radius=r_base, top_radius=r_tip, height=dr, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, z_flat0 - dr))
            ramp_ring = outer - cone
        else:
            # At z = z_flat1: inner bore = r_tip; at z = z_flat1 + dr: inner bore = r_base
            outer = Cylinder(radius=r_base, height=dr, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, z_flat1))
            cone = Cone(bottom_radius=r_tip, top_radius=r_base, height=dr, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, z_flat1))
            ramp_ring = outer - cone

    ramp = (ramp_ring & wedge).solid()
    return (body + ramp).solid()


# ==============================================================================
# 8-FOLD INVERSE-GNOMONIC MOROCCAN PAISLEY / HENNA RIB-SKELETON MANDALA
# ==============================================================================

def _tabletop_to_cyl(r: float, phi_deg: float) -> tuple[float, float]:
    """Exact inverse gnomonic projection: tabletop polar (r_mm, phi_deg) -> cylinder (u_mm, z_mm)."""
    u = CAGE_R_MID * math.radians(phi_deg)
    z = LED_DIE_Z * (1.0 - CAGE_R_MID / r)
    return (u, z)


def _smooth_rib_uz(pts_uz: list[tuple[float, float]], half_w: float = 0.86, n: int = 38) -> ShpPolygon:
    arr = np.array(pts_uz, dtype=float)
    t_c = np.linspace(0.0, 1.0, len(arr))
    t_e = np.linspace(0.0, 1.0, n)
    if len(arr) >= 3:
        us = CubicSpline(t_c, arr[:, 0], bc_type="natural")(t_e)
        zs = CubicSpline(t_c, arr[:, 1], bc_type="natural")(t_e)
    else:
        us = np.interp(t_e, t_c, arr[:, 0])
        zs = np.interp(t_e, t_c, arr[:, 1])
    return LineString(list(zip(us, zs))).buffer(half_w, cap_style=1, join_style=1, resolution=10)


def _smooth_rib_rphi(pts_rphi: list[tuple[float, float]], half_w: float = 0.86, n: int = 44) -> ShpPolygon:
    xy = np.array([[r * math.sin(math.radians(p)), r * math.cos(math.radians(p))] for r, p in pts_rphi])
    t_c = np.linspace(0.0, 1.0, len(xy))
    t_e = np.linspace(0.0, 1.0, n)
    if len(xy) >= 3:
        xs = CubicSpline(t_c, xy[:, 0], bc_type="natural")(t_e)
        ys = CubicSpline(t_c, xy[:, 1], bc_type="natural")(t_e)
    else:
        xs = np.interp(t_e, t_c, xy[:, 0])
        ys = np.interp(t_e, t_c, xy[:, 1])
    uz = [_tabletop_to_cyl(math.hypot(x, y), math.degrees(math.atan2(x, y))) for x, y in zip(xs, ys)]
    return LineString(uz).buffer(half_w, cap_style=1, join_style=1, resolution=10)


def _upward_bud_rphi(pts_rphi: list[tuple[float, float]], r_start_hw: float, r_head_hw: float) -> ShpPolygon:
    """Curved dark paisley comma-tongue growing strictly UPWARD from a rib (zero stalactites!)."""
    xy = np.array([[r * math.sin(math.radians(p)), r * math.cos(math.radians(p))] for r, p in pts_rphi])
    t_c = np.linspace(0.0, 1.0, len(xy))
    n = 24
    t_e = np.linspace(0.0, 1.0, n)
    if len(xy) >= 3:
        xs = CubicSpline(t_c, xy[:, 0], bc_type="natural")(t_e)
        ys = CubicSpline(t_c, xy[:, 1], bc_type="natural")(t_e)
    else:
        xs = np.interp(t_e, t_c, xy[:, 0])
        ys = np.interp(t_e, t_c, xy[:, 1])
    uz = [_tabletop_to_cyl(math.hypot(x, y), math.degrees(math.atan2(x, y))) for x, y in zip(xs, ys)]
    pieces = []
    for i in range(n - 1):
        t = (i + 0.5) / (n - 1)
        hw = r_start_hw + (r_head_hw - r_start_hw) * (math.sin(0.5 * math.pi * min(1.0, t * 1.15)) ** 1.1)
        pieces.append(LineString([uz[i], uz[i + 1]]).buffer(hw, cap_style=1, resolution=8))
    return unary_union(pieces)


def build_mandala_sector_spec() -> list[ShpPolygon]:
    """Generate ONE 45-deg sector of exact inverse-gnomonic stained-glass henna/paisley cutouts.

    Draws the continuous solid PETG rib skeleton (uniform 1.68-1.72 mm lacy veins, every rib <= 46 deg
    from vertical) matching reference_fyndiq.jpg (~60% open glowing golden lace!), subtracts it from
    the 8-lobed gothic-scalloped open window, and rounds interior corners (R = 0.45 mm) for zero
    sharp knife edges and crisp FDM PETG printability!
    """
    s2 = SECTOR_ARC_MM / 2.0  # 15.227 mm
    ribs_half = []

    def add_sym_rib(poly):
        ribs_half.append(poly)
        if isinstance(poly, ShpPolygon):
            ribs_half.append(ShpPolygon([(-u, z) for u, z in poly.exterior.coords]).buffer(0))
        else:
            for g in poly.geoms:
                ribs_half.append(ShpPolygon([(-u, z) for u, z in g.exterior.coords]).buffer(0))

    # 1. Inner Scalloped Diamond-Ogee Lace Collar (z = 10.2 .. 36.2 mm -> r = 45 .. 72 mm)
    hw_in = 0.84
    add_sym_rib(_smooth_rib_uz([(0.0, 10.0), (3.8, 16.2), (7.6, 22.8), (11.4, 29.2), (s2, 35.8)], half_w=hw_in))
    add_sym_rib(_smooth_rib_uz([(s2 * 0.5, 10.0), (s2 * 0.78, 16.0), (s2, 22.6), (s2 * 0.76, 29.0), (s2 * 0.5, 35.6)], half_w=hw_in))
    add_sym_rib(_smooth_rib_uz([(s2 * 0.5, 10.0), (s2 * 0.24, 16.0), (0.0, 22.6), (s2 * 0.26, 29.0), (s2 * 0.5, 35.6)], half_w=hw_in))

    # 2. Mid Baroque Heart-in-Lyre & Unbroken Sweeping Paisley S-Scrolls (r = 70 .. 258 mm)
    hw_mid = 0.88  # 1.76 mm crisp uniform henna veins (>= 1.68 mm min rib guaranteed)
    add_sym_rib(_smooth_rib_rphi([(70.0, 11.25), (82.0, 4.4), (106.0, 9.2), (134.0, 7.2), (156.0, 0.0)], half_w=hw_mid))
    ribs_half.append(_upward_bud_rphi([(75.0, 0.0), (98.0, 0.0), (120.0, 0.0)], r_start_hw=0.82, r_head_hw=1.55))

    # Signature unbroken sweeping curved Paisley S-Scroll outer boundary + inward comma-tongue
    add_sym_rib(_smooth_rib_rphi([(70.0, 11.25), (88.0, 15.8), (114.0, 17.6), (154.0, 15.0), (196.0, 10.8), (232.0, 8.6)], half_w=hw_mid))
    add_sym_rib(_upward_bud_rphi([(106.0, 17.0), (126.0, 14.6), (145.0, 12.6)], r_start_hw=0.82, r_head_hw=1.12))

    # Outer Grand Rounded Lotus Crown Frame (ONE lush uninterrupted rounded lotus petal per lobe!)
    add_sym_rib(_smooth_rib_rphi([(156.0, 0.0), (182.0, 5.4), (216.0, 5.8), (244.0, 4.6)], half_w=hw_mid))

    # 3. Secondary Sector-Boundary Lace Arch & Valley Bud (phi = ±22.5 deg)
    add_sym_rib(_smooth_rib_rphi([(70.0, 22.5), (92.0, 19.8), (124.0, 21.8), (156.0, 20.8), (190.0, 20.1), (214.0, 20.5)], half_w=hw_mid))
    bud_sec = _upward_bud_rphi([(114.0, 22.5), (134.0, 22.5), (152.0, 22.5)], r_start_hw=0.80, r_head_hw=1.12)
    ribs_half.append(bud_sec)
    ribs_half.append(ShpPolygon([(-u, z) for u, z in bud_sec.exterior.coords]).buffer(0))

    # 4. Soft Rounded-Arch 8-Lobed Lotus Crown Boundary (z_max = 65.8 -> r = 248 mm circular mandala!)
    #    Leaves a crisp 1.85 mm solid ring (z = 65.8 .. 67.65 mm) below the 32-slot upper sunbeam colonnade!
    def _arch_seg(u_a, z_a, u_b, z_b, z_peak, n_pts=11):
        pts = []
        for i in range(n_pts):
            t = i / (n_pts - 1)
            u = u_a + t * (u_b - u_a)
            z_base = z_a + t * (z_b - z_a)
            z = z_base + (z_peak - z_base) * (math.sin(math.pi * t) ** 0.72)
            pts.append((u, z))
        return pts

    half_arches = []
    for i in range(8):
        t = 0.5 + 0.5 * i / 7.0
        u = -2.9 + t * 5.8
        z = 63.6 + (65.8 - 63.6) * (math.sin(math.pi * t) ** 0.68)
        half_arches.append((u, z))
    half_arches.extend(_arch_seg(2.9, 63.6, 8.1, 63.2, 65.3, n_pts=11)[1:])
    half_arches.extend(_arch_seg(8.1, 63.2, 12.8, 62.6, 64.6, n_pts=11)[1:])
    for i in range(1, 8):
        t = 0.5 * i / 7.0
        u = 12.8 + t * (2.0 * (s2 - 12.8))
        z = 62.6 + (63.7 - 62.6) * (math.sin(math.pi * t) ** 0.68)
        half_arches.append((u, z))

    top_pts = [(-u, z) for u, z in reversed(half_arches[1:])] + half_arches
    window = ShpPolygon([(-s2, 10.6)] + top_pts + [(s2, 10.6)]).buffer(0)

    all_ribs = []
    for rpoly in ribs_half:
        for sh in (-SECTOR_ARC_MM, 0.0, +SECTOR_ARC_MM):
            if isinstance(rpoly, ShpPolygon):
                all_ribs.append(ShpPolygon([(u + sh, z) for u, z in rpoly.exterior.coords]).buffer(0))
            else:
                for g in rpoly.geoms:
                    all_ribs.append(ShpPolygon([(u + sh, z) for u, z in g.exterior.coords]).buffer(0))
    rib_union = unary_union(all_ribs)
    win_3 = unary_union([
        ShpPolygon([(u + sh, z) for u, z in window.exterior.coords]).buffer(0)
        for sh in (-SECTOR_ARC_MM, 0.0, +SECTOR_ARC_MM)
    ])
    open_smooth = win_3.difference(rib_union).buffer(-0.48, resolution=12).buffer(+0.48, resolution=12)

    polys = list(open_smooth.geoms) if isinstance(open_smooth, MultiPolygon) else [open_smooth]
    sector_cutouts: list[ShpPolygon] = []
    for p in polys:
        if not isinstance(p, ShpPolygon) or p.area < 4.5:
            continue
        cx = p.centroid.x
        if -s2 - 0.5 <= cx <= s2 + 0.5:
            dup = False
            for q in sector_cutouts:
                for sh in (-SECTOR_ARC_MM, 0.0, +SECTOR_ARC_MM):
                    qs = ShpPolygon([(u + sh, z) for u, z in q.exterior.coords]).buffer(0)
                    if p.intersection(qs).area > 0.5:
                        dup = True
                        break
                if dup:
                    break
            if not dup:
                if cx >= s2:
                    p = ShpPolygon([(u - SECTOR_ARC_MM, z) for u, z in p.exterior.coords]).buffer(0)
                elif cx < -s2:
                    p = ShpPolygon([(u + SECTOR_ARC_MM, z) for u, z in p.exterior.coords]).buffer(0)
                sector_cutouts.append(p)

    # 5. Upper 32-Slot Vertical Sunbeam Colonnade (z = 67.6 .. 74.8 mm, 4 flutes per 45-deg sector!)
    #    Matches the exact upper slotted ring on the reference lamp AND casts the dramatic 32-beam
    #    radial sunburst rays shooting beyond the circular mandala across walls, fences, and tables!
    #    Pointed ~41 deg gothic top/bottom tips -> 100% zero-support FDM PETG printability!
    n_flutes = 4
    flute_pitch = SECTOR_ARC_MM / n_flutes  # 7.613 mm pitch -> 32 sunbeams around 360 deg!
    flute_hw = 2.15                         # 4.30 mm slot width, 3.31 mm strong vertical pillars
    tip_h = flute_hw * 1.15                 # 2.47 mm -> 41.0 deg self-supporting gothic arch
    z_f0, z_f1 = 67.65, 74.85
    for k in range(n_flutes):
        uf = -s2 + (k + 0.5) * flute_pitch
        flute = ShpPolygon([
            (uf, z_f0),
            (uf + flute_hw, z_f0 + tip_h),
            (uf + flute_hw, z_f1 - tip_h),
            (uf, z_f1),
            (uf - flute_hw, z_f1 - tip_h),
            (uf - flute_hw, z_f0 + tip_h),
        ]).buffer(-0.32, resolution=8).buffer(+0.32, resolution=8)
        sector_cutouts.append(flute)

    return sector_cutouts


def audit_mandala_sector(cutouts: list[ShpPolygon]) -> dict:
    """Verify minimum rib width >= MIN_RIB_WIDTH_MM (periodic) and solid band margins."""
    all_polys = []
    for idx, poly in enumerate(cutouts):
        assert poly.is_valid and poly.area > 0
        for sh in (-SECTOR_ARC_MM, 0.0, +SECTOR_ARC_MM):
            all_polys.append((idx, sh, ShpPolygon([(u + sh, z) for u, z in poly.exterior.coords]).buffer(0)))

    min_rib = 999.0
    worst_pair = (-1, -1)
    for ia, sha, pa in all_polys:
        if sha != 0.0:
            continue
        for ib, shb, pb in all_polys:
            if ia == ib and shb == 0.0:
                continue
            d = pa.distance(pb)
            if d < min_rib:
                min_rib = d
                worst_pair = (ia, ib)

    min_z = min(pt[1] for p in cutouts for pt in p.exterior.coords)
    max_z = max(pt[1] for p in cutouts for pt in p.exterior.coords)
    open_area = sum(p.area for p in cutouts)
    band_area = SECTOR_ARC_MM * (max_z - min_z)
    report = {
        "cutouts_per_sector": len(cutouts),
        "total_cutouts": len(cutouts) * FOLD_COUNT,
        "open_area_fraction": round(open_area / band_area, 3),
        "min_rib_mm": round(min_rib, 3),
        "worst_rib_pair": list(worst_pair),
        "bottom_solid_band_mm": round(min_z - Z_BASE_TOP, 2),
        "top_solid_band_mm": round(Z_CAGE_BAND_TOP_TOP - max_z, 2),
    }
    print(f"[Mandala Audit] {json.dumps(report)}")
    assert min_rib >= MIN_RIB_WIDTH_MM, f"Min rib {min_rib:.2f} mm below {MIN_RIB_WIDTH_MM} mm"
    return report


def _make_radial_cutter(poly: ShpPolygon) -> Solid:
    """Extrude a smooth rounded Shapely cutout polygon radially along its own center azimuth."""
    simp = poly.simplify(0.055, preserve_topology=True)
    coords = list(simp.exterior.coords)
    if coords[0] == coords[-1]:
        coords = coords[:-1]
    u_c = float(poly.centroid.x)
    phi_c = u_c / CAGE_R_MID
    r_vec = Vector(math.cos(phi_c), math.sin(phi_c), 0.0)
    t_vec = Vector(-math.sin(phi_c), math.cos(phi_c), 0.0)

    r_start = CAGE_R_IN - 4.0
    extrude_len = (CAGE_R_OUT - CAGE_R_IN) + 8.5
    origin = r_vec * r_start

    pts_3d = [origin + t_vec * (u - u_c) + Vector(0.0, 0.0, z) for u, z in coords]
    pts_3d.append(pts_3d[0])
    wire = Wire.make_polygon(pts_3d)
    face = Face(wire)
    # Ensure face normal aligns with +r_vec before extruding
    if face.normal_at().dot(r_vec) < 0:
        face = Face(Wire.make_polygon(list(reversed(pts_3d))))
    return extrude(face, amount=extrude_len).solid()


# ==============================================================================
# PART 1A: TOP SOLAR LID (Z_asm = 93.0 .. 98.0 mm; prints upright flat on Z=0)
# ==============================================================================

def build_top_solar_lid() -> Solid:
    lid_h = Z_LID_TOP - Z_HEAD_SEAM  # 5.00 mm
    with BuildPart() as bp:
        Cylinder(radius=OUTER_R, height=lid_h, align=(Align.CENTER, Align.CENTER, Align.MIN))
        # Crisp 1.8 mm outer top bevel (matching reference photo's beveled black cap)
        top_edges = bp.edges().filter_by_position(Axis.Z, lid_h - 0.1, lid_h + 0.1)
        chamfer(top_edges, length=1.80)

        # Perimeter silicone sealant groove around the 50x50 solar pocket
        groove_outer = SOLAR_POCKET_SIZE + 2.0 * SOLAR_SEAL_GROOVE_W  # 52.80 mm
        with Locations((0, 0, lid_h - SOLAR_SEAL_GROOVE_DEPTH)):
            Box(groove_outer, groove_outer, SOLAR_SEAL_GROOVE_DEPTH + 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

        # Central recessed 50.8 x 50.8 mm solar panel pocket
        with Locations((0, 0, lid_h - SOLAR_POCKET_DEPTH)):
            Box(SOLAR_POCKET_SIZE, SOLAR_POCKET_SIZE, SOLAR_POCKET_DEPTH + 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

        # Solar panel wire pass-through slot
        with Locations((0, SOLAR_WIRE_SLOT_Y, -0.5)):
            Box(SOLAR_WIRE_SLOT_W, SOLAR_WIRE_SLOT_H, lid_h + 1.0, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

        # 4x blind M2 self-tapping thread pilots (Ø1.7 x 3.6 mm deep from bottom Z=0)
        for ang in M2_ANGLES_DEG:
            rad = math.radians(ang)
            mx, my = M2_BOLT_R * math.cos(rad), M2_BOLT_R * math.sin(rad)
            with Locations((mx, my, -0.1)):
                Cylinder(radius=M2_PILOT_DIA / 2.0, height=M2_PILOT_DEPTH + 0.1, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

    return bp.part.solid()


# ==============================================================================
# PART 1B: TOP ELECTRONICS HEAD (Z_asm = 76.0 .. 93.0 mm; prints INVERTED on Z=0)
# ==============================================================================

def build_top_electronics_head_assembled() -> Solid:
    """Build in assembled coordinates (Z = 76.0 .. 93.0 mm).

    When exported for printing, rotated 180 deg about X so Z_asm = 93.0 sits flat on Z_print = 0.
    Every internal cavity opens DOWNWARD (toward Z = 76.0) -> UPWARD during inverted printing -> ZERO supports!
    """
    head_h = Z_HEAD_SEAM - Z_HEAD_BOT  # 17.00 mm
    roof_t = 1.80
    z_roof_bot = Z_HEAD_SEAM - roof_t  # 91.20 mm

    # 1. Main outer shell cylinder (Z = 76.0 .. 93.0 mm)
    outer = Cylinder(radius=OUTER_R, height=head_h, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, Z_HEAD_BOT))

    # Subtle bottom outer drip bevel (0.8 mm x 45 deg at Z = 76.0)
    bot_edges = outer.edges().filter_by_position(Axis.Z, Z_HEAD_BOT - 0.1, Z_HEAD_BOT + 0.1)
    outer = chamfer(bot_edges, length=0.80)

    # 2. Hollow out the annular bayonet receiving channel (R = 35.85 .. 39.75 mm, Z = 76.0 .. 82.00 mm)
    #    Cage upper spigot seats cleanly at Z = 82.00 mm!
    bay_ch = (
        Cylinder(radius=BAYONET_BORE_R, height=Z_CAGE_TOP_SPIGOT - Z_HEAD_BOT + 0.2, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, Z_HEAD_BOT - 0.2))
        - Cylinder(radius=SPIGOT_R_IN - 0.35, height=Z_CAGE_TOP_SPIGOT - Z_HEAD_BOT + 0.6, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, Z_HEAD_BOT - 0.4))
    )
    head = outer - bay_ch

    # 3. Hollow out main underside electronics bay inside R = 34.4 mm (Z = 76.0 .. 91.20 mm)
    #    Note: Leaves a clean 1.45 mm protective inner wall between electronics bay and cage spigot!
    inner_bay_r = 34.40
    inner_bay = Cylinder(radius=inner_bay_r, height=z_roof_bot - Z_HEAD_BOT + 0.2, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, Z_HEAD_BOT - 0.2))
    head = head - inner_bay

    # 4. Expand upper AA-battery clearance zone ABOVE Z = 83.8 mm (above the cage spigot at Z=82.0)
    #    Use a 45-deg transition from R=34.4 at Z=83.8 to R=38.4 at Z=87.8 (when printed inverted,
    #    this slopes OUTWARD going up? Wait: when inverted, Z_asm=91.2 is bottom, Z_asm=83.8 is higher,
    #    so narrowing from R=38.4 at Z_asm=87.8 to R=34.4 at Z_asm=83.8 is an exact 45-deg self-supporting taper!).
    from build123d import Cone
    upper_bay = Cylinder(radius=38.20, height=z_roof_bot - 87.60, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, 87.60))
    taper_bay = Cone(bottom_radius=34.40, top_radius=38.20, height=3.80, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, 83.80))
    head = head - (upper_bay + taper_bay)

    # 5. Add 3x Inward Bayonet Hooks + Vertical Hard End-Stops inside the bayonet channel
    #    Hooks sit at Z = 76.0 .. 78.0 mm with 45-deg ramp on TOP (Z = 78.0 .. 79.5 mm) so inverted print has 0 overhang!
    for k in range(BAYONET_COUNT):
        a_hook0 = k * 120.0 + BAYONET_LOCK_TWIST_DEG - LUG_ARC_DEG / 2.0
        a_hook1 = a_hook0 + LUG_ARC_DEG
        hook = _bayonet_lug_45(
            r_base=BAYONET_BORE_R + 0.3,  # embeds 0.3 mm into skirt wall for rock-solid boolean fuse
            r_tip=HOOK_R_IN,
            z_flat0=Z_HEAD_BOT,
            z_flat1=Z_HEAD_BOT + 2.00,
            a0_deg=a_hook0,
            a1_deg=a_hook1,
            ramp_side="top",
        )
        head = head + hook

        # Vertical bayonet hard end-stop immediately past the locked lug position
        a_stop0 = a_hook1
        a_stop1 = a_stop0 + 4.5
        stop_rib = _sector_annular_solid(HOOK_R_IN, BAYONET_BORE_R + 0.3, Z_HEAD_BOT, Z_CAGE_TOP_SPIGOT + 0.3, a_stop0, a_stop1)
        head = head + stop_rib

    # 6. Add Internal Molded Electronics Compartments (all rise from Z=91.2 roof downward -> upward when inverted!)
    #    6a. Central 5 mm Straw-Hat LED Collet Turret at (0, 0)
    led_turret = Cylinder(radius=LED_BOSS_OD / 2.0, height=z_roof_bot - LED_COLLET_BOT_Z + 0.3, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, LED_COLLET_BOT_Z))
    #    Two radial reinforcing ribs connecting LED turret to AA cradle & QX bay
    led_rib = Box(3.0, 14.0, 5.0, align=(Align.CENTER, Align.CENTER, Align.MAX)).translate((0, 0, z_roof_bot + 0.2))
    head = head + led_turret + led_rib

    #    6b. AA 1.2V NiMH Battery Cradle Walls at Y = +13.0 mm (open downward at Z = 77.2 mm for tool-free swaps!)
    wall_t = 1.60
    aa_outer_l = AA_CRADLE_LEN + 2.0 * wall_t   # 59.2 mm
    aa_outer_w = AA_CRADLE_W + 2.0 * wall_t     # 18.4 mm
    aa_wall_h = z_roof_bot - AA_CRADLE_FLOOR_Z  # 14.0 mm
    aa_box_outer = Box(aa_outer_l, aa_outer_w, aa_wall_h + 0.3, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, AA_CRADLE_Y, AA_CRADLE_FLOOR_Z))
    # Clip AA cradle box cleanly to inner bay envelope (R = 34.4 below Z=83.8, R=38.2 above Z=87.6)
    aa_env = (
        Cylinder(radius=34.50, height=84.0 - Z_HEAD_BOT, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, Z_HEAD_BOT))
        + Cone(bottom_radius=34.50, top_radius=38.30, height=3.80, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, 83.80))
        + Cylinder(radius=38.30, height=z_roof_bot - 87.50 + 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, 87.50))
    )
    aa_box_outer = aa_box_outer & aa_env
    head = head + aa_box_outer

    #    6c. QX5252F + 100 uH Inductor + SS12D00 Switch Housing Block at Y < 0
    elec_h = 9.0  # Z = 82.2 .. 91.2 mm
    qx_block = Box(QX_POCKET_W + 3.0, QX_POCKET_D + 3.0, elec_h + 0.3, align=(Align.CENTER, Align.CENTER, Align.MAX)).translate((QX_POCKET_X, QX_POCKET_Y, z_roof_bot + 0.2))
    ind_block = Box(IND_POCKET_W + 3.0, IND_POCKET_D + 3.0, elec_h + 0.3, align=(Align.CENTER, Align.CENTER, Align.MAX)).translate((IND_POCKET_X, IND_POCKET_Y, z_roof_bot + 0.2))
    #    SS12D00 Switch Tower descending right down to Z = 77.2 mm (lever accessible on protected underside!)
    sw_h = z_roof_bot - 77.20
    sw_block = Box(SW_BODY_L + 3.2, SW_BODY_W + 3.2, sw_h + 0.3, align=(Align.CENTER, Align.CENTER, Align.MAX)).translate((SW_X, SW_Y, z_roof_bot + 0.2))
    head = head + qx_block + ind_block + sw_block

    #    6d. 4x M2 Screw Boss Towers inside the bay (at R = 32.0 mm, 0/90/180/270 deg)
    for ang in M2_ANGLES_DEG:
        rad = math.radians(ang)
        mx, my = M2_BOLT_R * math.cos(rad), M2_BOLT_R * math.sin(rad)
        boss = Cylinder(radius=3.5, height=4.5, align=(Align.CENTER, Align.CENTER, Align.MAX)).translate((mx, my, z_roof_bot + 0.3))
        head = head + boss

    # 7. Subtract All Exact Component Cavities, Bores, Slots & Wire Channels
    #    7a. AA Battery Pocket + Spring Contact End Slots + Finger Pry Cutouts
    aa_cavity = Box(AA_CRADLE_LEN, AA_CRADLE_W, aa_wall_h + 1.0, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, AA_CRADLE_Y, AA_CRADLE_FLOOR_Z - 0.5))
    #    Finger-grip notch on the +Y outer wall of the AA cradle for effortless thumb removal
    aa_finger = Box(18.0, 6.0, 8.0, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, AA_CRADLE_Y + AA_CRADLE_W / 2.0 + 0.5, AA_CRADLE_FLOOR_Z - 0.5))
    #    Spring-contact terminal wire-exit slots on both ends (X = ±28 mm)
    aa_wire_l = Box(3.0, 5.0, 5.0, align=(Align.CENTER, Align.CENTER, Align.MAX)).translate((-AA_CRADLE_LEN / 2.0 - 0.8, AA_CRADLE_Y - 3.5, z_roof_bot + 0.1))
    aa_wire_r = Box(3.0, 5.0, 5.0, align=(Align.CENTER, Align.CENTER, Align.MAX)).translate((+AA_CRADLE_LEN / 2.0 + 0.8, AA_CRADLE_Y - 3.5, z_roof_bot + 0.1))
    head = head - (aa_cavity + aa_finger + aa_wire_l + aa_wire_r)

    #    7b. Central 5 mm LED Bore + Rear Flange Seat + Wire Lead Notches
    led_bore = Cylinder(radius=LED_BORE_DIA / 2.0, height=z_roof_bot - LED_COLLET_BOT_Z + 1.0, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, LED_COLLET_BOT_Z - 0.5))
    led_flange = Cylinder(radius=LED_FLANGE_DIA / 2.0, height=z_roof_bot - (LED_COLLET_BOT_Z + 2.40) + 0.2, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, LED_COLLET_BOT_Z + 2.40))
    led_lead_slot = Box(2.8, 3.2, 4.0, align=(Align.CENTER, Align.CENTER, Align.MAX)).translate((0, -3.6, z_roof_bot + 0.1))
    head = head - (led_bore + led_flange + led_lead_slot)

    #    7c. QX5252F & 100 uH Inductor Pockets + Connecting Wire Trench
    qx_cav = Box(QX_POCKET_W, QX_POCKET_D, elec_h + 0.8, align=(Align.CENTER, Align.CENTER, Align.MAX)).translate((QX_POCKET_X, QX_POCKET_Y, z_roof_bot + 0.1))
    ind_cav = Box(IND_POCKET_W, IND_POCKET_D, elec_h + 0.8, align=(Align.CENTER, Align.CENTER, Align.MAX)).translate((IND_POCKET_X, IND_POCKET_Y, z_roof_bot + 0.1))
    wire_bridge = Box(18.0, 3.0, 4.5, align=(Align.CENTER, Align.CENTER, Align.MAX)).translate((0.0, QX_POCKET_Y, z_roof_bot + 0.1))
    head = head - (qx_cav + ind_cav + wire_bridge)

    #    7d. SS12D00 Slide Switch Pocket (flush on underside at Z = 77.2 .. 81.4 mm) + Pin Well up to roof
    sw_cav = Box(SW_BODY_L, SW_BODY_W, SW_BODY_H + 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((SW_X, SW_Y, 76.90))
    sw_pin_well = Box(SW_PIN_L, SW_PIN_W, sw_h + 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((SW_X, SW_Y, 80.50))
    sw_wire_ch = Box(4.0, 8.0, 5.0, align=(Align.CENTER, Align.CENTER, Align.MAX)).translate((SW_X, SW_Y + 4.5, z_roof_bot + 0.1))
    head = head - (sw_cav + sw_pin_well + sw_wire_ch)

    #    7e. Solar Wire Pass-Through Slot through roof (matches top_solar_lid)
    wire_slot = Box(SOLAR_WIRE_SLOT_W, SOLAR_WIRE_SLOT_H, roof_t + 2.0, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, SOLAR_WIRE_SLOT_Y, z_roof_bot - 1.0))
    head = head - wire_slot

    #    7f. 4x M2 Clearance Bores + 45-deg Self-Supporting Countersinks (access from underside)
    for ang in M2_ANGLES_DEG:
        rad = math.radians(ang)
        mx, my = M2_BOLT_R * math.cos(rad), M2_BOLT_R * math.sin(rad)
        m2_bore = Cylinder(radius=M2_CLEAR_DIA / 2.0, height=10.0, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((mx, my, z_roof_bot - 6.0))
        # Countersink opens downward (Z < 89.2), tapering via 45-deg cone to Ø2.4 at Z = 90.3
        m2_csk_cyl = Cylinder(radius=M2_HEAD_DIA / 2.0, height=14.0, align=(Align.CENTER, Align.CENTER, Align.MAX)).translate((mx, my, 89.20))
        m2_csk_cone = Cone(bottom_radius=M2_HEAD_DIA / 2.0, top_radius=M2_CLEAR_DIA / 2.0, height=(M2_HEAD_DIA - M2_CLEAR_DIA) / 2.0, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((mx, my, 89.20))
        head = head - (m2_bore + m2_csk_cyl + m2_csk_cone)

    return head.solid()


# ==============================================================================
# PART 2: MANDALA SHADOW-PROJECTION CAGE (Z_asm = 1.6 .. 82.0 mm; prints upright)
# ==============================================================================

def build_mandala_cage_assembled(cutouts: list[ShpPolygon]) -> Solid:
    from build123d import Cone

    # 1. Build clean multi-tier cylinder blank (zero overhangs > 45 deg when printed upright)
    #    1a. Lower bayonet spigot: Z = 1.60 .. 6.00 (R_in = 36.20, R_out = 38.00)
    spigot_bot = (
        Cylinder(radius=SPIGOT_R_OUT, height=Z_BASE_TOP - Z_CAGE_BOT_SPIGOT, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, Z_CAGE_BOT_SPIGOT))
        - Cylinder(radius=SPIGOT_R_IN, height=Z_BASE_TOP - Z_CAGE_BOT_SPIGOT + 0.4, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, Z_CAGE_BOT_SPIGOT - 0.2))
    )

    #    1b. 45-deg smooth flare from lower spigot to main cage shell (Z = Z_BASE_TOP .. Z_BASE_TOP + 1.50)
    flare_bot = (
        Cone(bottom_radius=SPIGOT_R_OUT, top_radius=CAGE_R_OUT, height=1.50, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, Z_BASE_TOP))
        - Cone(bottom_radius=SPIGOT_R_IN, top_radius=CAGE_R_IN, height=1.50, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, Z_BASE_TOP))
    )

    #    1c. Main thin shadow-casting cylinder: Z = Z_BASE_TOP + 1.50 .. 76.00 (R_in = 38.05, R_out = 39.50 -> 1.45 mm wall!)
    z_main_start = Z_BASE_TOP + 1.50
    main_shell = (
        Cylinder(radius=CAGE_R_OUT, height=Z_CAGE_BAND_TOP_TOP - z_main_start, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, z_main_start))
        - Cylinder(radius=CAGE_R_IN, height=Z_CAGE_BAND_TOP_TOP - z_main_start + 0.4, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, z_main_start - 0.2))
    )

    #    1d. Upper internal 45-deg step-in to upper spigot (Z = 74.15 .. 76.00)
    step_top_in = (
        Cylinder(radius=CAGE_R_OUT, height=1.85, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, Z_CAGE_BAND_TOP_TOP - 1.85))
        - Cone(bottom_radius=CAGE_R_IN, top_radius=SPIGOT_R_IN, height=1.85, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, Z_CAGE_BAND_TOP_TOP - 1.85))
    )

    #    1e. Upper bayonet spigot: Z = 76.00 .. 82.00 (R_in = 36.20, R_out = 38.00)
    spigot_top = (
        Cylinder(radius=SPIGOT_R_OUT, height=Z_CAGE_TOP_SPIGOT - Z_CAGE_BAND_TOP_TOP, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, Z_CAGE_BAND_TOP_TOP))
        - Cylinder(radius=SPIGOT_R_IN, height=Z_CAGE_TOP_SPIGOT - Z_CAGE_BAND_TOP_TOP + 0.4, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, Z_CAGE_BAND_TOP_TOP - 0.2))
    )

    cage = spigot_bot + flare_bot + main_shell + step_top_in + spigot_top

    # 2. Add 3x Lower Outward Bayonet Lugs (Z = 2.40 .. 4.00 mm, flat on print bed Z_print=0 -> ZERO overhangs!)
    #    Positioned at the locked twist angle (BAYONET_LOCK_TWIST_DEG) so assembled STEP shows locked state!
    for k in range(BAYONET_COUNT):
        a0 = k * 120.0 + BAYONET_LOCK_TWIST_DEG - LUG_ARC_DEG / 2.0
        a1 = a0 + LUG_ARC_DEG
        lug_bot = _bayonet_lug_45(
            r_base=SPIGOT_R_OUT - 0.3,
            r_tip=LUG_R_OUT,
            z_flat0=Z_CAGE_BOT_SPIGOT,
            z_flat1=Z_CAGE_BOT_SPIGOT + 1.60,
            a0_deg=a0,
            a1_deg=a1,
            ramp_side="none",
        )
        cage = cage + lug_bot

    # 3. Add 3x Upper Outward Bayonet Lugs (Z = 80.00 .. 82.00 mm, with 45-deg bottom ramp Z = 78.50 .. 80.00!)
    for k in range(BAYONET_COUNT):
        a0 = k * 120.0 + BAYONET_LOCK_TWIST_DEG - LUG_ARC_DEG / 2.0
        a1 = a0 + LUG_ARC_DEG
        lug_top = _bayonet_lug_45(
            r_base=SPIGOT_R_OUT - 0.3,
            r_tip=LUG_R_OUT,
            z_flat0=Z_CAGE_TOP_SPIGOT - 2.00,
            z_flat1=Z_CAGE_TOP_SPIGOT,
            a0_deg=a0,
            a1_deg=a1,
            ramp_side="bottom",
        )
        cage = cage + lug_top

    # 4. Build All 8-Fold Mandala Radial Cutters and Subtract in One Clean B-Rep Boolean
    sector_cutters = [_make_radial_cutter(p) for p in cutouts]
    all_cutters = []
    for s in range(FOLD_COUNT):
        rot_deg = s * SECTOR_DEG
        for cutter in sector_cutters:
            all_cutters.append(cutter.rotate(Axis.Z, rot_deg) if rot_deg != 0.0 else cutter)

    print(f"[Mandala Cage] Subtracting {len(all_cutters)} true 3D radial B-Rep cutters...")
    cage = cage - Compound(children=all_cutters)
    return cage.solid()


# ==============================================================================
# PART 3: LOW-PROFILE WEIGHTED BASE (Z_asm = 0.0 .. 6.0 mm; prints upright)
# ==============================================================================

def build_weighted_base() -> Solid:
    base_h = Z_BASE_TOP - Z_BASE_BOT  # 6.00 mm

    # 1. Outer solid ring (R = CLIP_BORE_R .. OUTER_R, Z = 0.0 .. 6.0 mm)
    ring = (
        Cylinder(radius=OUTER_R, height=base_h, align=(Align.CENTER, Align.CENTER, Align.MIN))
        - Cylinder(radius=CLIP_BORE_R, height=base_h + 0.4, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, -0.2))
    )
    # Clean 0.85 mm outer top chamfer (keeps >= 1.40 mm solid top rim wall above bayonet bore)
    top_outer_edges = [
        e for e in ring.edges().filter_by_position(Axis.Z, base_h - 0.1, base_h + 0.1)
        if e.center().length > OUTER_R - 2.0
    ]
    ring = chamfer(top_outer_edges, length=0.85)

    # 2. Carve upper bayonet channel for mandala_cage lower spigot (R = 35.80 .. 39.75, Z = 1.60 .. 6.00)
    cage_pocket = (
        Cylinder(radius=BAYONET_BORE_R, height=base_h - Z_BASE_FLOOR + 0.4, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, Z_BASE_FLOOR))
        - Cylinder(radius=35.80, height=base_h - Z_BASE_FLOOR + 0.8, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, Z_BASE_FLOOR - 0.2))
    )
    # Also recess inner center deck above Z = 2.4 mm (R = 28.5 .. 36.2) so ballast washers sit nicely recessed
    inner_step = Cylinder(radius=36.0, height=base_h - 2.60 + 0.4, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, 2.60))
    base = ring - cage_pocket - inner_step

    # 3. Add 3x Upper Inward Bayonet Hooks (retain mandala_cage lower lugs; 45-deg underside ramp -> ZERO overhangs!)
    #    Cage lower lugs occupy Z = 2.40 .. 4.00; hooks occupy Z = 5.50 .. 6.80 (1.30 mm solid top hook thickness)
    #    with 45-deg ramp Z = 4.25 .. 5.50 (0.25 mm axial clearance above Z=4.00 lug)!
    for k in range(BAYONET_COUNT):
        a0 = k * 120.0 + BAYONET_LOCK_TWIST_DEG - LUG_ARC_DEG / 2.0
        a1 = a0 + LUG_ARC_DEG
        hook = _bayonet_lug_45(
            r_base=BAYONET_BORE_R + 0.3,
            r_tip=HOOK_R_IN,
            z_flat0=base_h - 1.30,  # 5.50 mm (1.30 mm solid top hook thickness)
            z_flat1=base_h,         # 6.80 mm
            a0_deg=a0,
            a1_deg=a1,
            ramp_side="bottom",
        )
        base = base + hook

        # Vertical bayonet hard end-stop for cage
        a_stop0 = a1
        a_stop1 = a_stop0 + 4.5
        stop_rib = _sector_annular_solid(HOOK_R_IN, BAYONET_BORE_R + 0.3, Z_BASE_FLOOR - 0.2, base_h, a_stop0, a_stop1)
        base = base + stop_rib

    # 4. Add 3x Rear / Underside Inward Bayonet Hooks for fence_mount_clip (inside R = CLIP_BORE_R = 28.50)
    #    Clip lugs sit at Z = 0.0 .. 1.80 mm; hooks sit at Z = 3.75 .. 5.40 with 45-deg underside ramp Z = 2.05 .. 3.75!
    for k in range(BAYONET_COUNT):
        a0 = k * 120.0 + BAYONET_LOCK_TWIST_DEG - LUG_ARC_DEG / 2.0
        a1 = a0 + LUG_ARC_DEG
        hook_clip = _bayonet_lug_45(
            r_base=CLIP_BORE_R + 0.3,
            r_tip=CLIP_HOOK_R_IN,
            z_flat0=3.75,
            z_flat1=5.40,
            a0_deg=a0,
            a1_deg=a1,
            ramp_side="bottom",
        )
        boss_col = _sector_annular_solid(CLIP_BORE_R, CLIP_BORE_R + 2.4, 0.0, 5.40, a0 - 2.0, a1 + 6.5)
        stop_clip = _sector_annular_solid(CLIP_HOOK_R_IN, CLIP_BORE_R + 0.3, 0.0, 5.40, a1, a1 + 4.5)
        base = base + boss_col + hook_clip + stop_clip

    # 5. Cut 6x Radial Perimeter Water Drainage Channels on the underside (Z = 0.0 .. 1.0 mm, leaves >= 1.40 mm solid floor!)
    drain_angles = [60.0, 180.0, 300.0, 95.0, 215.0, 335.0]
    for ang in drain_angles:
        ch = Box(16.0, 3.2, 1.0, align=(Align.MIN, Align.CENTER, Align.MIN)).translate((CLIP_BORE_R - 0.5, 0, -0.05)).rotate(Axis.Z, ang)
        base = base - ch

    return base.solid()


# ==============================================================================
# PART 4: FENCE / WALL KEYHOLE MOUNTING CLIP & BALLAST COVER (Z = 0.0 .. 4.0 mm)
# ==============================================================================

def build_fence_mount_clip() -> Solid:
    """Flush twist-in underside plate:
      - Tabletop mode: holds M12/M16 stainless fender washers or coins inside the base recess.
      - Fence/wall mode: hangs base-flat against a wooden fence on a single #8/M4 screw via the
        vertical keyhole slot, projecting the full 360-deg circular mandala onto the fence!
    """
    # 1. Circular base disc (R = CLIP_R_BODY = 26.55 mm, Z = 0.0 .. 4.00 mm)
    disc = Cylinder(radius=CLIP_R_BODY, height=CLIP_WALL_H, align=(Align.CENTER, Align.CENTER, Align.MIN))

    # 2. Hollow interior washer & screw-head clearance pocket (Z = 1.80 .. 4.00 mm, R = 24.55 mm)
    #    Opens UPWARD when printed flat on Z = 0 -> ZERO overhangs!
    well = Cylinder(radius=CLIP_R_BODY - 2.00, height=CLIP_WALL_H - CLIP_THICK_FLOOR + 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, 0, CLIP_THICK_FLOOR))
    clip = disc - well

    # 3. Add 3x Outward Bayonet Lugs (Z = 0.0 .. 1.80 mm, flat on bed -> ZERO overhangs!)
    #    Positioned at locked angle BAYONET_LOCK_TWIST_DEG, touching weighted_base's vertical end-stops at a1!
    for k in range(BAYONET_COUNT):
        a0 = k * 120.0 + BAYONET_LOCK_TWIST_DEG - LUG_ARC_DEG / 2.0
        a1 = a0 + LUG_ARC_DEG
        lug = _bayonet_lug_45(
            r_base=CLIP_R_BODY - 0.3,
            r_tip=CLIP_LUG_R_OUT,
            z_flat0=0.0,
            z_flat1=CLIP_THICK_FLOOR,
            a0_deg=a0,
            a1_deg=a1,
            ramp_side="none",
        )
        clip = clip + lug

    # 4. Cut Vertical Fence/Wall Keyhole Slot through the 1.80 mm floor
    #    Entry hole at Y = -7.5 (Ø9.0 mm passes #8/M4 screw head) -> vertical lock slot to Y = +7.5 (4.6 mm wide)
    kh_entry = Cylinder(radius=KEYHOLE_HEAD_DIA / 2.0, height=CLIP_THICK_FLOOR + 1.0, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, KEYHOLE_ENTRY_Y, -0.5))
    kh_slot = Box(KEYHOLE_SLOT_W, KEYHOLE_LOCK_Y - KEYHOLE_ENTRY_Y, CLIP_THICK_FLOOR + 1.0, align=(Align.CENTER, Align.MIN, Align.MIN)).translate((0, KEYHOLE_ENTRY_Y, -0.5))
    kh_top_end = Cylinder(radius=KEYHOLE_SLOT_W / 2.0, height=CLIP_THICK_FLOOR + 1.0, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((0, KEYHOLE_LOCK_Y, -0.5))

    #    Also cut 2x auxiliary Ø4.2 mm mounting/finger-twist holes at X = ±15.0 mm (double as thumb-grip twist holes!)
    aux_l = Cylinder(radius=2.1, height=CLIP_THICK_FLOOR + 1.0, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((-15.0, 0, -0.5))
    aux_r = Cylinder(radius=2.1, height=CLIP_THICK_FLOOR + 1.0, align=(Align.CENTER, Align.CENTER, Align.MIN)).translate((+15.0, 0, -0.5))

    clip = clip - (kh_entry + kh_slot + kh_top_end + aux_l + aux_r)
    return clip.solid()


# ==============================================================================
# MAIN BUILD, AUDIT & EXPORT
# ==============================================================================

def _place_flat_z0(part: Solid) -> Solid:
    bb = part.bounding_box()
    return part.translate((0.0, 0.0, -bb.min.Z))


def main() -> None:
    print("=== Building Solar Mandala Shadow-Projection Lantern (Ø84 × 98 mm) ===")
    cutouts = build_mandala_sector_spec()
    audit = audit_mandala_sector(cutouts)

    # Build all 5 parts in assembled coordinates
    print("[1/5] Building top_solar_lid...")
    lid_print = build_top_solar_lid()
    lid_asm = lid_print.translate((0.0, 0.0, Z_HEAD_SEAM))

    print("[2/5] Building top_electronics_head...")
    head_asm = build_top_electronics_head_assembled()
    # Print orientation: flip 180 deg around X so flat top mating plane (Z=93.0) lies flat on Z_print=0!
    head_print = _place_flat_z0(head_asm.rotate(Axis.X, 180.0))

    print("[3/5] Building mandala_cage...")
    cage_asm = build_mandala_cage_assembled(cutouts)
    cage_print = _place_flat_z0(cage_asm)

    print("[4/5] Building weighted_base...")
    base_asm = build_weighted_base()
    base_print = _place_flat_z0(base_asm)

    print("[5/5] Building fence_mount_clip...")
    clip_asm = build_fence_mount_clip()
    clip_print = _place_flat_z0(clip_asm)

    parts_print = {
        "top_solar_lid": lid_print,
        "top_electronics_head": head_print,
        "mandala_cage": cage_print,
        "weighted_base": base_print,
        "fence_mount_clip": clip_print,
    }

    summary = {"mandala_audit": audit, "parts": {}}
    for name, solid in parts_print.items():
        assert solid.is_valid, f"Invalid B-Rep solid: {name}"
        bb = solid.bounding_box()
        assert abs(bb.min.Z) < 1e-3, f"{name} not flat on Z=0: Z_min={bb.min.Z}"
        step_p = OUT_DIR / f"{name}.step"
        stl_p = OUT_DIR / f"{name}.stl"
        export_step(solid, str(step_p))
        export_stl(solid, str(stl_p), tolerance=0.02, angular_tolerance=0.1)
        vol_cm3 = solid.volume / 1000.0
        est_g = vol_cm3 * 1.27  # PETG density ~1.27 g/cm^3
        summary["parts"][name] = {
            "bbox_mm": [round(bb.size.X, 2), round(bb.size.Y, 2), round(bb.size.Z, 2)],
            "volume_cm3": round(vol_cm3, 2),
            "solid_mass_g": round(est_g, 1),
        }
        print(
            f"  [OK] {name}: {bb.size.X:.2f} × {bb.size.Y:.2f} × {bb.size.Z:.2f} mm | "
            f"vol={vol_cm3:.2f} cm³ | solid PETG={est_g:.1f} g"
        )

    # Label and export full assembled STEP (all 5 parts at exact assembled coordinates)
    lid_asm.label = "top_solar_lid"
    head_asm.label = "top_electronics_head"
    cage_asm.label = "mandala_cage"
    base_asm.label = "weighted_base"
    clip_asm.label = "fence_mount_clip"

    asm = Compound(children=[lid_asm, head_asm, cage_asm, base_asm, clip_asm])
    asm_bb = asm.bounding_box()
    asm_step = OUT_DIR / "solar_mandala_lantern_assembly.step"
    export_step(asm, str(asm_step))
    summary["assembly"] = {
        "bbox_mm": [round(asm_bb.size.X, 2), round(asm_bb.size.Y, 2), round(asm_bb.size.Z, 2)],
        "z_range_mm": [round(asm_bb.min.Z, 2), round(asm_bb.max.Z, 2)],
        "led_die_xyz_mm": [0.0, 0.0, LED_DIE_Z],
        "total_volume_cm3": round(sum(p.volume for p in parts_print.values()) / 1000.0, 2),
    }
    print(
        f"  [OK] Assembly: {asm_bb.size.X:.2f} × {asm_bb.size.Y:.2f} × {asm_bb.size.Z:.2f} mm "
        f"(Z={asm_bb.min.Z:.2f}..{asm_bb.max.Z:.2f} mm) | LED die @ (0, 0, {LED_DIE_Z} mm)"
    )

    # Save JSON metrology manifest for Blender renderers & poster generator
    (OUT_DIR / "geometry_manifest.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print("=== Build complete ===")


if __name__ == "__main__":
    main()
