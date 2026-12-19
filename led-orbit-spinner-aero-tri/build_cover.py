import math
from build123d import *

# Monocoque Aero-Tri (Thunderbolt-Inspired) LED Orbit Spinner — Full Monocoque Flush Cover · Option 2 (Smoked Translucent)
# Dramatic 3.0 mm x 45° sculpted blade bevels, outer rim bead groove, recessed hub boss, and seamless internal 0.60 mm LED diffusers.
# Prints flat on Z = 0 in Bambu PETG Translucent (Smoked Grey / Clear) with zero supports & zero separate lens parts.

DISC_OD = 143.25
RIM_W = 23.625
RIM_ID = DISC_OD - 2 * RIM_W  # 96.0 mm (r_in = 48.0 mm)
COVER_H = 4.2

ALIGN_RADII = (22.0, 42.0)
ALIGN_SOCK_R = 2.15           # 0.15 mm radial clearance over disc's Ø4.0 mm tapered blade bosses
ALIGN_SOCK_H = 1.25

HOLE_D = 3.0
HOLE_OFF = 3.8
HUB_RECESS_R = 9.4            # subtle Ø18.8 x 0.45 mm machined hub dish echoing the Thunderbolt axle boss
HUB_RECESS_D = 0.45
RIM_BEAD_R = 68.9             # crisp 0.35 mm V-groove cleanly outside LED 3 lens aperture (>= 1.00 mm land)
RIM_BEAD_W = 0.35

SPOKE_ANGLES = (60.0, 180.0, 300.0)
WINDOW_ANGLES = (0.0, 120.0, 240.0)
SPOKE_W = 17.6
WINDOW_FILLET_RIM = 8.5
WINDOW_FILLET_HUB = 11.0
BLADE_CHAMFER = 3.0           # dramatic 3.0 mm x 45° upper aero bevel mirroring the disc's lower bevel!

MOD_ANGLES = (0.0, 90.0, 180.0, 270.0)
LED_OFFSET_DEG = 18.0
TOP_LEDS = ((0.0, 56.2), (180.0, 63.4))
BOTTOM_LEDS = ((90.0, 56.2), (270.0, 63.4))

# Seamless internal 0.60 mm frosted translucent diffusers over UP LED 1 (18°) & UP LED 3 (198°) — zero exterior cutouts
DIFFUSER_FLOOR_H = 0.60       # uniform 0.60 mm top skin (5 clean layers @ 0.12 mm) -> soft Ø14–16 mm lateral neon halo
DIFFUSER_MOUTH_D = 9.4        # wide internal light-expansion chamber pumping lateral scatter into smoked translucent rim
DIFFUSER_ROOF_D = 7.2         # 7.2 mm support-free PETG bridge over 6.0 mm LED dome
DIFFUSER_STRAIGHT_H = 2.5     # Z=0..2.5 straight cavity, exact 45° self-supporting cone Z=2.5..3.6

# Underside relief pockets + anode lead slots above DOWN LEDs (108° & 288°)
DOWN_RELIEF_D = 8.0
DOWN_RELIEF_H = 3.0           # clears full 8.6 mm DOWN LED flange (Z=10.14 mm) while keeping 1.20 mm solid cover roof
DOWN_LEAD_SLOT_W = 2.4
DOWN_LEAD_SLOT_H = 1.8

CELL_R = 59.8
SW_ANGLE = 45.0
SW_BODY = (9.2, 4.2, 1.8)
SW_SLOT_L = 5.0
SW_SLOT_W = 2.2

SCREW_R = 54.8
SCREW_OFF_DEG = -15.0
SCREW_PILOT_D = 1.7
SCREW_PILOT_DEPTH = 2.8       # M2x8 penetrates 2.2 mm -> 0.6 mm margin, 1.4 mm safely below flush top

rim_r_in = RIM_ID / 2.0
rim_r_out = DISC_OD / 2.0
top_z = COVER_H


def build_window_sketch(z_plane: Plane, expand_mm: float = 0.0) -> Face:
    """Identical 3-vertex Thunderbolt D-sector window profile to build_disc.py."""
    r_arc = rim_r_in + expand_mm
    half_sp = SPOKE_W / 2.0 - expand_mm

    ang_sp = math.radians(60.0)
    alpha_out = ang_sp - math.asin(half_sp / r_arc)

    p_hub = (half_sp / math.sin(ang_sp), 0.0)
    p_out_top = (r_arc * math.cos(alpha_out), r_arc * math.sin(alpha_out))
    p_out_mid = (r_arc, 0.0)
    p_out_bot = (r_arc * math.cos(alpha_out), -r_arc * math.sin(alpha_out))

    with BuildSketch(z_plane) as sk:
        with BuildLine():
            Line(p_hub, p_out_top)
            ThreePointArc(p_out_top, p_out_mid, p_out_bot)
            Line(p_out_bot, p_hub)
        make_face()
        rim_verts = sk.vertices().filter_by(lambda v: v.X > r_arc * 0.5)
        hub_verts = sk.vertices().filter_by(lambda v: v.X <= r_arc * 0.5)
        fillet(rim_verts, radius=WINDOW_FILLET_RIM + expand_mm)
        fillet(hub_verts, radius=WINDOW_FILLET_HUB + expand_mm)
    return sk.sketch.faces()[0]


# 1. Base Solid Monocoque Top Shell with Wide 2.4 mm Outer Aero Fillet + Outer Bead Groove + Hub Dish
with BuildPart() as base_bp:
    with BuildSketch(Plane.XZ):
        with BuildLine():
            Polyline(
                (0.0, 0.0),
                (rim_r_out - 0.3, 0.0),
                (rim_r_out, 0.3),
                (rim_r_out, top_z - 1.8),
            )
            ThreePointArc(
                (rim_r_out, top_z - 1.8),
                (rim_r_out - 1.8 * (1.0 - math.sqrt(0.5)), top_z - 1.8 * (1.0 - math.sqrt(0.5))),
                (rim_r_out - 1.8, top_z),
            )
            Polyline(
                (rim_r_out - 1.8, top_z),
                (RIM_BEAD_R + RIM_BEAD_W, top_z),
                (RIM_BEAD_R, top_z - RIM_BEAD_W),
                (RIM_BEAD_R - RIM_BEAD_W, top_z),
                (HUB_RECESS_R, top_z),
                (HUB_RECESS_R - HUB_RECESS_D, top_z - HUB_RECESS_D),
                (0.0, top_z - HUB_RECESS_D),
                (0.0, 0.0),
            )
        make_face()
    revolve(axis=Axis.Z)

# 2. Single 3D D-Sector Window Cutter with Dramatic 3.0 mm x 45° Upper Aero Bevel
win_bot = build_window_sketch(Plane.XY.offset(-0.2), expand_mm=0.0)
win_mid = build_window_sketch(Plane.XY.offset(top_z - BLADE_CHAMFER), expand_mm=0.0)
win_top = build_window_sketch(Plane.XY.offset(top_z + 0.1), expand_mm=BLADE_CHAMFER + 0.1)

with BuildPart() as win_bp:
    loft([win_bot, win_mid], ruled=True)
    loft([win_mid, win_top], ruled=True)
base_window_cutter = win_bp.part

with BuildPart() as cover_bp:
    add(base_bp.part)

    # 3. Cut 3 Thunderbolt D-sector windows with sculpted 3.0 mm x 45° upper aero bevels
    for w_ang in WINDOW_ANGLES:
        add(base_window_cutter.rotate(Axis.Z, w_ang), mode=Mode.SUBTRACT)

    # 4. Six matching alignment sockets inside the 3 broad blades (r=22 & r=42 mm)
    for sp_deg in SPOKE_ANGLES:
        sr = math.radians(sp_deg)
        for ar in ALIGN_RADII:
            px, py = ar * math.cos(sr), ar * math.sin(sr)
            with Locations((px, py, -0.1)):
                Cylinder(
                    radius=ALIGN_SOCK_R,
                    height=ALIGN_SOCK_H + 0.1,
                    align=(Align.CENTER, Align.CENTER, Align.MIN),
                    mode=Mode.SUBTRACT,
                )

    # 5. Aligned 4 bell-mouthed cord holes inside top recessed hub boss
    for sx in (-1, 1):
        for sy in (-1, 1):
            hx, hy = sx * HOLE_OFF, sy * HOLE_OFF
            with Locations((hx, hy, -0.2)):
                Cylinder(radius=HOLE_D / 2.0, height=top_z + 0.6, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
            with Locations((hx, hy, top_z - HUB_RECESS_D - 1.2)):
                Cone(bottom_radius=HOLE_D / 2.0, top_radius=HOLE_D / 2.0 + 1.3, height=1.4, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

    # 6. Seamless internal 0.60 mm frosted translucent diffusers over UP LED 1 (18°) & UP LED 3 (198°) — zero supports
    diff_roof_z = top_z - DIFFUSER_FLOOR_H       # 3.60 mm
    taper_h = diff_roof_z - DIFFUSER_STRAIGHT_H  # 1.10 mm -> exact 45° self-supporting cone
    for ang_deg, lr in TOP_LEDS:
        la = math.radians(ang_deg + LED_OFFSET_DEG)
        lx, ly = lr * math.cos(la), lr * math.sin(la)
        with Locations((lx, ly, -0.1)):
            Cylinder(
                radius=DIFFUSER_MOUTH_D / 2.0,
                height=DIFFUSER_STRAIGHT_H + 0.1,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )
        with Locations((lx, ly, DIFFUSER_STRAIGHT_H)):
            Cone(
                bottom_radius=DIFFUSER_MOUTH_D / 2.0,
                top_radius=DIFFUSER_ROOF_D / 2.0,
                height=taper_h,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )

    # 7. Underside flange & bent anode lead relief pockets above DOWN LEDs (108° & 288°)
    for ang_deg, lr in BOTTOM_LEDS:
        la = math.radians(ang_deg + LED_OFFSET_DEG)
        lx, ly = lr * math.cos(la), lr * math.sin(la)
        ca = math.radians(ang_deg)
        cx, cy = CELL_R * math.cos(ca), CELL_R * math.sin(ca)
        with Locations((lx, ly, -0.1)):
            Cylinder(
                radius=DOWN_RELIEF_D / 2.0,
                height=DOWN_RELIEF_H - 0.9,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )
        with Locations((lx, ly, DOWN_RELIEF_H - 1.0)):
            Cone(
                bottom_radius=DOWN_RELIEF_D / 2.0,
                top_radius=DOWN_RELIEF_D / 2.0 - 1.0,
                height=1.0,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )
        # Smooth underside lead slot toward adjacent CR2032 cell so bent (+) leg never pinches
        slot_ang = math.degrees(math.atan2(cy - ly, cx - lx))
        slot_len = 9.0
        sx = lx + (slot_len / 2.0) * math.cos(math.radians(slot_ang))
        sy = ly + (slot_len / 2.0) * math.sin(math.radians(slot_ang))
        with Locations(Pos(sx, sy, -0.1) * Rot(0, 0, slot_ang)):
            Box(slot_len, DOWN_LEAD_SLOT_W, DOWN_LEAD_SLOT_H + 0.1, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

    # 8. Raised SS12D00 switch body pocket + chamfered 45° stadium lever slot
    ar = math.radians(SW_ANGLE)
    sx, sy = CELL_R * math.cos(ar), CELL_R * math.sin(ar)
    with Locations(Pos(sx, sy, -0.1) * Rot(0, 0, SW_ANGLE + 90.0)):
        Box(SW_BODY[0], SW_BODY[1], SW_BODY[2] + 0.1, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

    with BuildSketch(Plane.XY.offset(-0.2)):
        with Locations(Pos(sx, sy) * Rot(0, 0, SW_ANGLE + 90.0)):
            SlotOverall(SW_SLOT_L, SW_SLOT_W)
    extrude(amount=top_z + 0.5, mode=Mode.SUBTRACT)

    with BuildSketch(Plane.XY.offset(top_z - 0.5)):
        with Locations(Pos(sx, sy) * Rot(0, 0, SW_ANGLE + 90.0)):
            SlotOverall(SW_SLOT_L + 0.8, SW_SLOT_W + 0.8)
    extrude(amount=0.6, taper=-45.0, mode=Mode.SUBTRACT)

    # 9. Four blind M2 screw pilot holes (stop 1.4 mm safely below flush top)
    for ang_deg in MOD_ANGLES:
        sa = math.radians(ang_deg + SCREW_OFF_DEG)
        px, py = SCREW_R * math.cos(sa), SCREW_R * math.sin(sa)
        with Locations((px, py, -0.1)):
            Cylinder(radius=SCREW_PILOT_D / 2.0, height=SCREW_PILOT_DEPTH + 0.1, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

part = cover_bp.part
part.label = "AeroTri_Cover_Monocoque_143mm"
part.color = Color(0.32, 0.36, 0.42)
