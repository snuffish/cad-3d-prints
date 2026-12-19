import math
import os
from build123d import *

# =============================================================================
# Option 2A: Canted Twin Finger-Rings ("Orbit Loops") — Dual-Mode Bridge
# Parametric Build123d (OpenCASCADE B-Rep) — All dimensions in mm.
#
# Key Ergonomic & Print Features:
#   - Anatomically staggered ovals (+8 deg / -8 deg cant, +2.5 mm middle Y-stagger)
#   - 4.2 mm solid concentric hoop walls (5-6 wall loops = 100% solid PETG rings)
#   - 1.6 mm 45-deg bottom inner & outer chamfers + R2.2 mm top comfort fillets
#   - Dual-Mode Central Bridge (13.5 mm clear span between finger bores):
#       * Method 1 (Flush Knot): Self-supporting 45-deg teardrop Ø4.2 mm bore +
#         45-deg palm bell-mouth flare + Ø6.6 mm dorsal teardrop knot bay
#       * Method 2 (Quick-Swap): 0.8 mm recessed top girth-hitch saddle groove
#   - Flat on Z = 0, 0.0% unsupported overhangs (>45 deg), zero supports.
#   - Exports mirrored Right & Left hands + combined matched pair plate STL.
# =============================================================================

# --- Finger Sizing (Medium Default: US 9-10 + 1.8 mm radial slip clearance) ---
# Edit INDEX_BORE_X / MIDDLE_BORE_X after testing with sizing_gauge_twin_rings.stl:
#   XS: 18.5 / 19.5 | S: 19.5 / 20.5 | M: 21.0 / 22.0 | L: 22.5 / 23.5 | XL: 24.0 / 25.0
INDEX_BORE_X = 21.0
INDEX_BORE_Y = INDEX_BORE_X + 1.8      # 22.8 mm natural finger oval depth
MIDDLE_BORE_X = 22.0
MIDDLE_BORE_Y = MIDDLE_BORE_X + 1.8    # 23.8 mm natural finger oval depth

# --- Ergonomic Geometry & Hoop Strength ---
WALL_THICKNESS = 4.4                   # 5-6 solid concentric walls on 0.4 mm nozzle (cleanly clears 2x R2.0 fillets!)
BRIDGE_CLEAR_W = 13.5                  # Solid PETG width between inner finger bores
BRIDGE_DEPTH_Y = 20.6                  # Y-span of central bridge (-10.3 palm .. +10.3 dorsal)
JUNCTION_FILLET_R = 5.0                # 2D outer concave blend between rings and bridge
CANT_DEG = 8.0                         # Anatomical knuckle cant angle (deg)
STAGGER_Y = 2.5                        # Middle ring shifted +2.5 mm along +Y (MCP stagger)
BAND_H = 12.6                          # Total ring height (Z = 0..12.6 mm)
BOTTOM_CHAMFER_X = 1.35                # 38.5-deg bottom comfort chamfer horizontal run (0% overhangs!)
BOTTOM_CHAMFER_Z = 1.70                # 38.5-deg bottom comfort chamfer vertical rise
TOP_FILLET = 2.0                       # Rounded top knuckle comfort fillet (leaves 0.4 mm clean top crown)

# --- Dual-Mode Cord Bridge (Self-Supporting 42-deg Teardrops, 0 Supports) ---
BORE_D = 4.2                           # Passes two 1.5-2.0 mm orbit cords cleanly
BORE_Z = 4.9                           # Bore center height (bottom=2.8, peak=8.04 mm)
TEARDROP_DEG = 42.0                    # 42-deg overhang angle (<45 deg -> 0.0% unsupported!)
KNOT_D = 6.6                           # Dorsal knot bay width (bottom=1.60, peak=9.83 mm)
KNOT_DEPTH = 6.6                       # Depth from dorsal face (+Y) into bridge
PALM_FLARE_D = 1.4                     # 45-deg palm exit bell-mouth length
HITCH_GROOVE_W = 6.4                   # Top girth-hitch seating channel width (X)
HITCH_GROOVE_DEPTH = 0.80              # Leaves 1.97 mm solid roof over knot bay peak!

PAIR_GAP_Y = 14.0                      # Bed spacing between Right & Left on pair plate


def _rotated_ellipse_half_x(rx: float, ry: float, deg: float) -> float:
    rad = math.radians(deg)
    return math.sqrt((rx * math.cos(rad)) ** 2 + (ry * math.sin(rad)) ** 2)


def _draw_teardrop_xz(radius: float, z_center: float, angle_deg: float = TEARDROP_DEG):
    """Draw a self-supporting teardrop face (<=42 deg from vertical) on Plane.XZ."""
    rad = math.radians(angle_deg)
    tx = radius * math.cos(rad)
    tz = z_center + radius * math.sin(rad)
    apex_z = z_center + radius / math.sin(rad)
    with Locations((0.0, z_center)):
        Circle(radius)
    Polygon(
        (0.0, z_center),
        (tx, tz),
        (0.0, apex_z),
        (-tx, tz),
        align=None,
    )


def build_twin_ring(hand: str = "right") -> Part:
    """Build one anatomically staggered Twin Finger-Ring ('right' or 'left').

    Coordinate convention (Right hand, palm facing -Y toward orbit, dorsal +Y):
      - Index finger bore at -X, -STAGGER_Y/2, canted -CANT_DEG
      - Middle finger bore at +X, +STAGGER_Y/2, canted +CANT_DEG
      - Left hand is the exact Y-Z mirror of Right hand.
    """
    idx_rx, idx_ry = INDEX_BORE_X / 2.0, INDEX_BORE_Y / 2.0
    mid_rx, mid_ry = MIDDLE_BORE_X / 2.0, MIDDLE_BORE_Y / 2.0

    idx_hx = _rotated_ellipse_half_x(idx_rx, idx_ry, CANT_DEG)
    mid_hx = _rotated_ellipse_half_x(mid_rx, mid_ry, CANT_DEG)

    # Place rings so exact inner-bore clear span equals BRIDGE_CLEAR_W
    x_idx = -(BRIDGE_CLEAR_W / 2.0 + idx_hx)
    x_mid = +(BRIDGE_CLEAR_W / 2.0 + mid_hx)
    y_idx = -STAGGER_Y / 2.0
    y_mid = +STAGGER_Y / 2.0

    # Shift overall assembly slightly in X so X=0 lies centered on the bridge
    bridge_rect_w = (x_mid - x_idx)
    y_palm = -BRIDGE_DEPTH_Y / 2.0
    y_dorsal = +BRIDGE_DEPTH_Y / 2.0

    with BuildPart() as bp:
        # 1. Outer 2D footprint with smooth 2D junction fillets (zero 3D fillet singularities)
        with BuildSketch(Plane.XY) as sk_outer:
            with Locations((x_idx, y_idx)):
                Ellipse(idx_rx + WALL_THICKNESS, idx_ry + WALL_THICKNESS, rotation=-CANT_DEG)
            with Locations((x_mid, y_mid)):
                Ellipse(mid_rx + WALL_THICKNESS, mid_ry + WALL_THICKNESS, rotation=+CANT_DEG)
            with Locations(((x_idx + x_mid) / 2.0, 0.0)):
                Rectangle(bridge_rect_w, BRIDGE_DEPTH_Y)
            # Fillet the 4 concave waist junctions between outer ovals and central bridge
            outer_verts = [
                v for v in sk_outer.vertices()
                if abs(v.X) < max(abs(x_idx), abs(x_mid)) and abs(v.Y) > 1.0
            ]
            if outer_verts:
                fillet(outer_verts, radius=JUNCTION_FILLET_R)
        extrude(amount=BAND_H)

        # 2. Subtract inner finger oval bores (through-Z)
        with BuildSketch(Plane.XY) as sk_bores:
            with Locations((x_idx, y_idx)):
                Ellipse(idx_rx, idx_ry, rotation=-CANT_DEG)
            with Locations((x_mid, y_mid)):
                Ellipse(mid_rx, mid_ry, rotation=+CANT_DEG)
        extrude(amount=BAND_H, mode=Mode.SUBTRACT)

        # 3. Comfort edge treatments on full ring body BEFORE cutting cord bridge features
        #    Bottom Z=0: 38.5-deg asymmetric flat chamfer (silky skin entry, 0.0% overhang!)
        #    Top Z=BAND_H: generous R2.0 mm circular fillet (plush knuckle cushion)
        bot_face = bp.faces().sort_by(Axis.Z)[0]
        bot_edges = bp.edges().filter_by(lambda e: abs(e.center().Z) < 0.05)
        chamfer(bot_edges, length=BOTTOM_CHAMFER_X, length2=BOTTOM_CHAMFER_Z, reference=bot_face)

        top_edges = bp.edges().filter_by(lambda e: abs(e.center().Z - BAND_H) < 0.05)
        fillet(top_edges, radius=TOP_FILLET)

    result = bp.part

    # 4. Dual-Mode Central Cord Bridge Cutouts (all self-supporting <= 45 deg, built as clean 3D Parts!)
    # Note: Plane.XZ has local X = +X, local Y = +Z, normal = -Y.
    # Therefore Plane.XZ.offset(-y) sits at world Y = +y, and positive extrude goes along -Y (dorsal -> palm).

    # 4a. Horizontal Ø4.2 mm 45-deg teardrop through-bore (dorsal +4 -> palm -4)
    with BuildPart() as bore_bp:
        with BuildSketch(Plane.XZ.offset(-(y_dorsal + 4.0))):
            _draw_teardrop_xz(BORE_D / 2.0, BORE_Z)
        extrude(amount=BRIDGE_DEPTH_Y + 8.0)

    # 4b. Palm-side 45-deg bell-mouth flare (prevents cord fraying at any pull angle)
    with BuildPart() as flare_bp:
        with BuildSketch(Plane.XZ.offset(-(y_palm - 0.5))):
            _draw_teardrop_xz(BORE_D / 2.0 + PALM_FLARE_D, BORE_Z)
        with BuildSketch(Plane.XZ.offset(-(y_palm + PALM_FLARE_D))):
            _draw_teardrop_xz(BORE_D / 2.0, BORE_Z)
        loft(ruled=True)

    # 4c. Dorsal recessed Ø6.6 mm 45-deg teardrop knot bay + 45-deg internal taper seat
    y_knot_inner = y_dorsal - KNOT_DEPTH
    taper_len = (KNOT_D - BORE_D) / 2.0   # 1.2 mm -> exact 45-deg internal knot seat!
    with BuildPart() as knot_bp:
        with BuildSketch(Plane.XZ.offset(-(y_dorsal + 4.0))):
            _draw_teardrop_xz(KNOT_D / 2.0, BORE_Z)
        extrude(amount=KNOT_DEPTH + 4.0)

    with BuildPart() as taper_bp:
        with BuildSketch(Plane.XZ.offset(-y_knot_inner)):
            _draw_teardrop_xz(KNOT_D / 2.0, BORE_Z)
        with BuildSketch(Plane.XZ.offset(-(y_knot_inner - taper_len))):
            _draw_teardrop_xz(BORE_D / 2.0, BORE_Z)
        loft(ruled=True)

    # 4d. Top girth-hitch waist channel (0.8 mm deep, 45-deg ramped shoulders across bridge)
    hw = HITCH_GROOVE_W / 2.0
    gd = HITCH_GROOVE_DEPTH
    with BuildPart() as groove_bp:
        with BuildSketch(Plane.XZ.offset(-(y_dorsal + 3.0))):
            with BuildLine():
                Line((-hw - gd, BAND_H + 0.6), (hw + gd, BAND_H + 0.6))
                Line((hw + gd, BAND_H + 0.6), (hw + gd, BAND_H))
                Line((hw + gd, BAND_H), (hw, BAND_H - gd))
                Line((hw, BAND_H - gd), (-hw, BAND_H - gd))
                Line((-hw, BAND_H - gd), (-hw - gd, BAND_H))
                Line((-hw - gd, BAND_H), (-hw - gd, BAND_H + 0.6))
            make_face()
        extrude(amount=BRIDGE_DEPTH_Y + 6.0)

    result = result - bore_bp.part - flare_bp.part - knot_bp.part - taper_bp.part - groove_bp.part

    if hand.lower() == "left":
        result = mirror(result, about=Plane.YZ)

    # 5. Subtle 0.45 mm recessed 'R' / 'L' tactile ID debossed on the flat Z=0 underside of bridge
    #    Prints razor-sharp on Smooth PEI, zero supports, zero finger contact!
    mark_char = "L" if hand.lower() == "left" else "R"
    with BuildPart() as mark_bp:
        with BuildSketch(Plane.XY):
            Text(mark_char, font_size=4.6, font_style=FontStyle.BOLD, align=(Align.CENTER, Align.CENTER))
        extrude(amount=0.50)
    mark_solid = mirror(mark_bp.part, about=Plane.YZ).move(Pos(0.0, -3.5, -0.05))
    result = result - mark_solid

    result.label = f"TwinRing_{hand.capitalize()}_M"
    result.color = Color(0.16, 0.44, 0.62) if hand.lower() == "right" else Color(0.20, 0.52, 0.68)
    return result


# Default single-part export when executed via cadquery_or_build123d_execute
right_ring = build_twin_ring("right")
left_ring = build_twin_ring("left")
part = right_ring

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    export_step(right_ring, os.path.join(here, "handle_twin_rings_right.step"))
    export_stl(right_ring, os.path.join(here, "handle_twin_rings_right.stl"), tolerance=0.01, angular_tolerance=0.1)

    export_step(left_ring, os.path.join(here, "handle_twin_rings_left.step"))
    export_stl(left_ring, os.path.join(here, "handle_twin_rings_left.stl"), tolerance=0.01, angular_tolerance=0.1)

    # Combined matched pair arranged flat on Z=0 for single-plate Bambu Studio slicing
    bb = right_ring.bounding_box()
    y_shift = (bb.size.Y + PAIR_GAP_Y) / 2.0
    pair_compound = Compound(children=[
        right_ring.moved(Pos(0.0, -y_shift, 0.0)),
        left_ring.moved(Pos(0.0, +y_shift, 0.0)),
    ])
    export_stl(pair_compound, os.path.join(here, "handles_pair_twin_rings.stl"), tolerance=0.01, angular_tolerance=0.1)
    print(f"Exported Right ({right_ring.volume:.1f} mm^3), Left ({left_ring.volume:.1f} mm^3), and matched pair STL.")
