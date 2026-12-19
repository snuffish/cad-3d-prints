import math
from build123d import *

# Monocoque Aero-Tri (Thunderbolt-Inspired) LED Orbit Spinner — Disc (Bottom Half) · Option 2 (Smoked Translucent)
# Ø143.25 mm · Seamless flush 0.60 mm frosted diffusers built directly into BOTH halves (0 separate lenses, 0 supports)

DISC_OD = 143.25
RIM_W = 23.625                # sleek deep-carbon rim (r_in = 48.0 mm -> 0.67 inner/outer ratio, open D-windows)
RIM_ID = DISC_OD - 2 * RIM_W  # 96.0 mm (r_in = 48.0 mm)
RIM_H = 7.4
COVER_H = 4.2                 # assembled total height = 11.6 mm

# 6 self-centering conical alignment bosses hidden inside the 3 solid blades (zero wall conflict with cells/LEDs)
ALIGN_RADII = (22.0, 42.0)
ALIGN_PIN_R = 2.0             # Ø4.0 mm base tapered to Ø3.2 mm tip (45-deg self-centering lead-in)
ALIGN_PIN_H = 1.0

HOLE_D = 3.0
HOLE_OFF = 3.8
HUB_RECESS_R = 9.4            # subtle Ø18.8 x 0.45 mm machined hub dish echoing the Thunderbolt axle boss
HUB_RECESS_D = 0.45

# 3 bold straight-flanked Thunderbolt blades at 60°, 180°, 300° (100% symmetric CW <-> CCW)
SPOKE_ANGLES = (60.0, 180.0, 300.0)
WINDOW_ANGLES = (0.0, 120.0, 240.0)
SPOKE_W = 17.6                # bold 17.6 mm aero chord (~12.3% of Ø143.25 mm — exact Thunderbolt ratio)
WINDOW_FILLET_RIM = 8.5       # sweeping concave rim-to-blade fillets forming open rounded D-sector windows
WINDOW_FILLET_HUB = 11.0      # smooth concave hub-crotch sweep blending blades seamlessly into core
BLADE_CHAMFER = 3.0           # dramatic 3.0 mm x 45° sculpted lower aero bevel on blades & inner rim

# 0° & 180° point UP (seamless 0.60 mm cover diffusers); 90° & 270° point DOWN (seamless 0.60 mm disc diffusers)
MOD_ANGLES = (0.0, 90.0, 180.0, 270.0)
LED_DIR = ("UP", "DOWN", "UP", "DOWN")
LED_RADII = (56.2, 56.2, 63.4, 63.4)

CELL_R = 59.8                 # 1.50 mm solid inner wall to r_in=48.0; 1.525 mm solid outer wall to r_out=71.625
CELL_D = 20.6
CELL_H = 3.8
PRY_NOTCH_R = 1.4

LED_OFFSET_DEG = 18.0
LED_HOLE_D = 6.3
LED_FLANGE_D = 7.4
LED_UP_SHELF_Z = 1.8          # 9.2 mm headroom to flush 0.60 mm cover diffuser -> 0.6 mm air gap on 8.6 mm LEDs
LED_UP_WELL_Z = 1.2           # 1.20 mm solid floor passes default FDM wall rule
LED_LEG_WELL_D = 5.4

# Seamless flush 0.60 mm bottom diffuser pockets for DOWN LEDs (108° & 288°) with built-in 0.6–0.9 mm air-gap seat
DIFFUSER_FLOOR_H = 0.60       # flush translucent bottom skin (zero exterior holes; soft Ø14–16 mm lateral halo!)
DOWN_GAP_POCKET_D = 4.4       # seats 6 mm LED dome at Z=1.54 mm (0.94 mm air gap) & 5 mm dome at Z=1.19 mm (0.59 mm gap)
DOWN_GAP_TOP_Z = 2.50         # 45° self-supporting upward flare from Ø4.4 to Ø6.3 (Z = 2.50..3.45)
DOWN_FLANGE_TOP_Z = 6.20      # 45° self-supporting flare Ø6.3 -> Ø7.4 (Z = 5.65..6.20) for shorter straw-hat LEDs

LEG_CH_W = 2.4
CATHODE_CH_W = 1.4
BUS_W = 3.0                   # crisp circular wire channel (Bus A = Blue, Bus B = Orange)
BUS_DEPTH = 1.2

SW_ANGLE = 45.0
SW_BODY = (9.0, 4.0, 3.8)
SW_RAISE = 1.6                # aligns 4.0 mm SS12D00 lever 1.4 mm proud above 4.2 mm flush monocoque cover
SW_PIN_FLOOR = 1.4
SW_PIN_WELL = (7.4, 2.2)

SCREW_R = 54.8                # 1.60+ mm wall to bus ring & 1.50+ mm wall at Z=0 lower bevel
SCREW_OFF_DEG = -15.0
SCREW_CLEAR_D = 2.4
SCREW_HEAD_D = 4.6
SCREW_HEAD_H = 1.6

RIM_BEAD_R = 68.9             # crisp 0.35 mm V-groove with >= 1.00 mm land outside outer lens aperture
RIM_BEAD_W = 0.35

rim_r_in = RIM_ID / 2.0
rim_r_out = DISC_OD / 2.0


def build_window_sketch(z_plane: Plane, expand_mm: float = 0.0) -> Face:
    """Clean 3-vertex Thunderbolt D-sector cutout centered on +X (0°) between blades at +60° and -60°."""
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


# 1. Base Solid Monocoque Disc with Wide 2.4 mm Outer Aero Bevel + Crisp Outer Rim Bead Groove
with BuildPart() as base_bp:
    with BuildSketch(Plane.XZ):
        with BuildLine():
            Polyline(
                (0.0, HUB_RECESS_D),
                (HUB_RECESS_R - HUB_RECESS_D, HUB_RECESS_D),
                (HUB_RECESS_R, 0.0),
                (RIM_BEAD_R - RIM_BEAD_W, 0.0),
                (RIM_BEAD_R, RIM_BEAD_W),
                (RIM_BEAD_R + RIM_BEAD_W, 0.0),
                (rim_r_out - 1.8, 0.0),
                (rim_r_out, 1.8),
                (rim_r_out, RIM_H - 0.3),
                (rim_r_out - 0.3, RIM_H),
                (0.0, RIM_H),
                (0.0, HUB_RECESS_D),
            )
        make_face()
    revolve(axis=Axis.Z)

# 2. Single 3D D-Sector Window Cutter with Exact 45° Lower Aero Bevel (Z=0..BLADE_CHAMFER)
win_bot = build_window_sketch(Plane.XY.offset(-0.1), expand_mm=BLADE_CHAMFER + 0.1)
win_mid = build_window_sketch(Plane.XY.offset(BLADE_CHAMFER), expand_mm=0.0)
win_top = build_window_sketch(Plane.XY.offset(RIM_H + 1.0), expand_mm=0.0)

with BuildPart() as win_bp:
    loft([win_bot, win_mid], ruled=True)
    loft([win_mid, win_top], ruled=True)
base_window_cutter = win_bp.part

# 3. Assemble Monocoque Disc + 6 Blade Alignment Bosses & Cut Windows, Electronics, Cord Holes, Screws
with BuildPart() as disc_bp:
    add(base_bp.part)

    # 3a. Six tapered self-centering alignment bosses inside the 3 broad blades (r=22 & r=42 mm)
    for sp_deg in SPOKE_ANGLES:
        sr = math.radians(sp_deg)
        for ar in ALIGN_RADII:
            px, py = ar * math.cos(sr), ar * math.sin(sr)
            with Locations((px, py, RIM_H)):
                Cone(
                    bottom_radius=ALIGN_PIN_R,
                    top_radius=ALIGN_PIN_R - 0.45,
                    height=ALIGN_PIN_H,
                    align=(Align.CENTER, Align.CENTER, Align.MIN),
                )

    # 3b. Cut 3 Thunderbolt D-sector windows with sculpted 3.0 mm x 45° lower aero bevels
    for w_ang in WINDOW_ANGLES:
        add(base_window_cutter.rotate(Axis.Z, w_ang), mode=Mode.SUBTRACT)

    # 3c. Four bell-mouthed cord holes inside the recessed hub boss
    for sx in (-1, 1):
        for sy in (-1, 1):
            hx, hy = sx * HOLE_OFF, sy * HOLE_OFF
            with Locations((hx, hy, -0.2)):
                Cylinder(radius=HOLE_D / 2.0, height=RIM_H + 1.0, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
            with Locations((hx, hy, HUB_RECESS_D - 0.1)):
                Cone(bottom_radius=HOLE_D / 2.0 + 1.3, top_radius=HOLE_D / 2.0, height=1.4, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

    # 3d. Circular bus ring channel (Bus A = Blue, Bus B = Orange)
    bus_floor_z = RIM_H - CELL_H - BUS_DEPTH  # 2.4 mm
    with BuildSketch(Plane.XZ):
        with Locations((CELL_R, bus_floor_z + (CELL_H + BUS_DEPTH + 0.5) / 2.0)):
            Rectangle(BUS_W, CELL_H + BUS_DEPTH + 0.5)
    revolve(axis=Axis.Z, mode=Mode.SUBTRACT)

    # 3e. Four CR2032 cell pockets + pry notches + 2-Up / 2-Down 6 mm RGB LED seats
    for idx, ang_deg in enumerate(MOD_ANGLES):
        ang_rad = math.radians(ang_deg)
        cx, cy = CELL_R * math.cos(ang_rad), CELL_R * math.sin(ang_rad)
        cell_floor_z = RIM_H - CELL_H  # 3.6 mm
        with Locations((cx, cy, cell_floor_z)):
            Cylinder(radius=CELL_D / 2.0, height=CELL_H + 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        nx, ny = (CELL_R + CELL_D / 2.0 - 0.5) * math.cos(ang_rad), (CELL_R + CELL_D / 2.0 - 0.5) * math.sin(ang_rad)
        with Locations((nx, ny, cell_floor_z)):
            Cylinder(radius=PRY_NOTCH_R, height=CELL_H + 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

        led_deg = ang_deg + LED_OFFSET_DEG
        led_ang_rad = math.radians(led_deg)
        lr = LED_RADII[idx]
        lx, ly = lr * math.cos(led_ang_rad), lr * math.sin(led_ang_rad)

        if LED_DIR[idx] == "UP":
            with Locations((lx, ly, LED_UP_SHELF_Z)):
                Cylinder(radius=LED_FLANGE_D / 2.0, height=RIM_H - LED_UP_SHELF_Z + 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
            with Locations((lx, ly, LED_UP_WELL_Z)):
                Cylinder(radius=LED_LEG_WELL_D / 2.0, height=LED_UP_SHELF_Z - LED_UP_WELL_Z + 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
            dir_ang = math.atan2(cy - ly, cx - lx)
            rx = lx + (LED_FLANGE_D / 2.0 - 0.3) * math.cos(dir_ang)
            ry = ly + (LED_FLANGE_D / 2.0 - 0.3) * math.sin(dir_ang)
            with Locations((rx, ry, LED_UP_WELL_Z)):
                Cylinder(radius=1.2, height=RIM_H - LED_UP_WELL_Z + 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        else:
            # Seamless flush 0.60 mm bottom translucent diffuser pocket with built-in air-gap dome seat (zero supports)
            flare1_h = (LED_HOLE_D - DOWN_GAP_POCKET_D) / 2.0  # 0.95 mm -> exact 45° self-supporting upward flare
            flare2_h = (LED_FLANGE_D - LED_HOLE_D) / 2.0       # 0.55 mm -> exact 45° self-supporting upward flare
            with Locations((lx, ly, DIFFUSER_FLOOR_H)):
                Cylinder(
                    radius=DOWN_GAP_POCKET_D / 2.0,
                    height=DOWN_GAP_TOP_Z - DIFFUSER_FLOOR_H + 0.05,
                    align=(Align.CENTER, Align.CENTER, Align.MIN),
                    mode=Mode.SUBTRACT,
                )
            with Locations((lx, ly, DOWN_GAP_TOP_Z)):
                Cone(
                    bottom_radius=DOWN_GAP_POCKET_D / 2.0,
                    top_radius=LED_HOLE_D / 2.0,
                    height=flare1_h,
                    align=(Align.CENTER, Align.CENTER, Align.MIN),
                    mode=Mode.SUBTRACT,
                )
            with Locations((lx, ly, DOWN_GAP_TOP_Z + flare1_h - 0.05)):
                Cylinder(
                    radius=LED_HOLE_D / 2.0,
                    height=(DOWN_FLANGE_TOP_Z - flare2_h) - (DOWN_GAP_TOP_Z + flare1_h) + 0.10,
                    align=(Align.CENTER, Align.CENTER, Align.MIN),
                    mode=Mode.SUBTRACT,
                )
            with Locations((lx, ly, DOWN_FLANGE_TOP_Z - flare2_h)):
                Cone(
                    bottom_radius=LED_HOLE_D / 2.0,
                    top_radius=LED_FLANGE_D / 2.0,
                    height=flare2_h,
                    align=(Align.CENTER, Align.CENTER, Align.MIN),
                    mode=Mode.SUBTRACT,
                )
            with Locations((lx, ly, DOWN_FLANGE_TOP_Z - 0.05)):
                Cylinder(
                    radius=LED_FLANGE_D / 2.0,
                    height=RIM_H - DOWN_FLANGE_TOP_Z + 0.55,
                    align=(Align.CENTER, Align.CENTER, Align.MIN),
                    mode=Mode.SUBTRACT,
                )

        # Shallow top anode (+) routing groove from LED riser onto CR2032 cell (+) face
        mid_x, mid_y = 0.5 * (cx + lx), 0.5 * (cy + ly)
        ch_len = math.hypot(lx - cx, ly - cy) + 2.0
        ch_ang = math.degrees(math.atan2(ly - cy, lx - cx))
        with Locations(Pos(mid_x, mid_y, RIM_H - 1.4) * Rot(0, 0, ch_ang)):
            Box(ch_len, LEG_CH_W, 1.9, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

        # Radial cathode (-) slot from LED into circular Bus A channel
        bx, by = CELL_R * math.cos(led_ang_rad), CELL_R * math.sin(led_ang_rad)
        bmid_x, bmid_y = 0.5 * (bx + lx), 0.5 * (by + ly)
        bch_len = math.hypot(lx - bx, ly - by) + 2.0
        bch_ang = math.degrees(math.atan2(ly - by, lx - bx))
        with Locations(Pos(bmid_x, bmid_y, bus_floor_z) * Rot(0, 0, bch_ang)):
            Box(bch_len, CATHODE_CH_W, RIM_H - bus_floor_z + 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

    # 3f. Switch pocket (45°) + Balance counterweight pocket (225°)
    for sw_a in (SW_ANGLE, SW_ANGLE + 180.0):
        ar = math.radians(sw_a)
        sx, sy = CELL_R * math.cos(ar), CELL_R * math.sin(ar)
        body_z = RIM_H + SW_RAISE - SW_BODY[2]  # 5.2 mm
        with Locations(Pos(sx, sy, body_z) * Rot(0, 0, sw_a + 90.0)):
            Box(SW_BODY[0], SW_BODY[1], SW_BODY[2] + 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        with Locations(Pos(sx, sy, SW_PIN_FLOOR) * Rot(0, 0, sw_a + 90.0)):
            Box(SW_PIN_WELL[0], SW_PIN_WELL[1], body_z - SW_PIN_FLOOR + 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

    # 3g. Four M2x8 screw bores from underneath with 45-deg self-supporting cone
    for ang_deg in MOD_ANGLES:
        sa = math.radians(ang_deg + SCREW_OFF_DEG)
        sx, sy = SCREW_R * math.cos(sa), SCREW_R * math.sin(sa)
        with Locations((sx, sy, 0.0)):
            Cylinder(radius=SCREW_CLEAR_D / 2.0, height=RIM_H + 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
            Cylinder(radius=SCREW_HEAD_D / 2.0, height=SCREW_HEAD_H, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        with Locations((sx, sy, SCREW_HEAD_H)):
            Cone(bottom_radius=SCREW_HEAD_D / 2.0, top_radius=SCREW_CLEAR_D / 2.0, height=1.1, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

part = disc_bp.part
part.label = "AeroTri_Disc_143mm"
part.color = Color(0.24, 0.27, 0.32)
