import math
from build123d import *

# Option 1: Uniform 4-Quadrant Peek-Through / Frosted Vortex Windows
DISC_OD = 118.0
RIM_W = 26.5
RIM_ID = DISC_OD - 2 * RIM_W  # 65.0 mm (r_in = 32.5)
COVER_H = 3.4
LIP_H = 0.8
LIP_W = 1.4
LIP_CLEAR = 0.15

MOD_ANGLES = (0.0, 90.0, 180.0, 270.0)
TOP_LEDS = ((0.0, 41.0), (180.0, 51.0))

CELL_R = 46.5
LED_OFFSET_DEG = 20.0
LED_HOLE_D = 6.3
LED_CRATER_D = 9.4
LED_CRATER_H = 1.1

SW_ANGLE = 45.0
SW_BODY = (9.2, 4.2, 1.2)
SW_SLOT_L = 5.0
SW_SLOT_W = 2.2

SCREW_R = 37.5
SCREW_OFF_DEG = -15.0
SCREW_PILOT_D = 1.7
SCREW_PILOT_DEPTH = 2.4

WINDOW_FLOOR_H = 0.6         # 0.6 mm frosted diffuser floor

rim_r_in = RIM_ID / 2.0
rim_r_out = DISC_OD / 2.0
lip_r_in = rim_r_in + 1.4
lip_r_out = lip_r_in + LIP_W
grv_r_in = lip_r_in - LIP_CLEAR
grv_r_out = lip_r_out + LIP_CLEAR
grv_top_z = LIP_H + 0.15
top_z = COVER_H

def z_step_window_pts(ang_start_deg, ang_end_deg, r_inner=42.5, r_outer=50.5, half_w=2.8, n_pts=32):
    """Uniform bold Z-stepped Vortex Window matching Option 1."""
    left_pts, right_pts = [], []
    for i in range(n_pts):
        t = i / (n_pts - 1)
        ang = math.radians(ang_start_deg + (ang_end_deg - ang_start_deg) * t)
        if t < 0.34:
            s = 0.0
        elif t > 0.66:
            s = 1.0
        else:
            u = (t - 0.34) / 0.32
            s = u * u * (3.0 - 2.0 * u)
        r_mid = r_inner + (r_outer - r_inner) * s
        end_taper = min(1.0, math.sin(math.pi * t) * 3.0)
        hw = max(0.6, half_w * (0.4 + 0.6 * end_taper))
        rx, ry = math.cos(ang), math.sin(ang)
        left_pts.append(((r_mid + hw) * rx, (r_mid + hw) * ry))
        right_pts.append(((r_mid - hw) * rx, (r_mid - hw) * ry))
    return left_pts + list(reversed(right_pts))

with BuildPart() as cover_bp:
    with BuildSketch(Plane.XZ):
        with BuildLine():
            Polyline(
                (rim_r_in + 0.25, 0.0),
                (grv_r_in, 0.0),
                (grv_r_in, grv_top_z),
                (grv_r_out, grv_top_z),
                (grv_r_out, 0.0),
                (rim_r_out - 0.4, 0.0),
                (rim_r_out, 0.4),
                (rim_r_out, top_z - 2.0),
            )
            ThreePointArc(
                (rim_r_out, top_z - 2.0),
                (rim_r_out - 2.0 * (1.0 - math.sqrt(0.5)), top_z - 2.0 * (1.0 - math.sqrt(0.5))),
                (rim_r_out - 2.0, top_z),
            )
            Line((rim_r_out - 2.0, top_z), (rim_r_in + 1.0, top_z))
            ThreePointArc(
                (rim_r_in + 1.0, top_z),
                (rim_r_in + 1.0 * (1.0 - math.sqrt(0.5)), top_z - 1.0 * (1.0 - math.sqrt(0.5))),
                (rim_r_in, top_z - 1.0),
            )
            Polyline(
                (rim_r_in, top_z - 1.0),
                (rim_r_in, 0.25),
                (rim_r_in + 0.25, 0.0),
            )
        make_face()
    revolve(axis=Axis.Z)

    # 4 uniform Z-stepped Vortex Windows in the 4 quadrants (54° each, 1 shortened to 40° to clear 45° switch)
    windows = (
        (55.0, 96.0, 42.5, 50.5, 2.8),
        (124.0, 178.0, 42.5, 50.5, 2.8),
        (214.0, 268.0, 42.5, 50.5, 2.8),
        (304.0, 358.0, 42.5, 50.5, 2.8),
    )
    for a_start, a_end, r_in, r_out, hw in windows:
        with BuildSketch(Plane.XY.offset(WINDOW_FLOOR_H)):
            Polygon(*z_step_window_pts(a_start, a_end, r_in, r_out, hw))
        extrude(amount=top_z - WINDOW_FLOOR_H + 0.2, mode=Mode.SUBTRACT)
        with BuildSketch(Plane.XY.offset(top_z - 0.55)):
            Polygon(*z_step_window_pts(a_start - 1.0, a_end + 1.0, r_in, r_out, hw + 0.55))
        extrude(amount=0.8, mode=Mode.SUBTRACT)

    # Clean circular LED craters
    for ang_deg, lr in TOP_LEDS:
        la = math.radians(ang_deg + LED_OFFSET_DEG)
        lx, ly = lr * math.cos(la), lr * math.sin(la)
        with Locations((lx, ly, 0.0)):
            Cylinder(radius=LED_HOLE_D / 2.0, height=top_z + 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        with Locations((lx, ly, top_z - LED_CRATER_H)):
            Cone(
                bottom_radius=LED_HOLE_D / 2.0,
                top_radius=LED_CRATER_D / 2.0,
                height=LED_CRATER_H + 0.1,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )

    # Switch pocket recess underneath (45 deg)
    ar = math.radians(SW_ANGLE)
    sx, sy = CELL_R * math.cos(ar), CELL_R * math.sin(ar)
    with Locations(Pos(sx, sy, 0.0) * Rot(0, 0, SW_ANGLE + 90.0)):
        Box(SW_BODY[0], SW_BODY[1], SW_BODY[2], align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

    # Stadium switch lever slot + chamfered bezel
    with BuildSketch(Plane.XY.offset(-0.2)):
        with Locations(Pos(sx, sy) * Rot(0, 0, SW_ANGLE + 90.0)):
            SlotOverall(SW_SLOT_L, SW_SLOT_W)
    extrude(amount=top_z + 0.5, mode=Mode.SUBTRACT)

    with BuildSketch(Plane.XY.offset(top_z - 0.5)):
        with Locations(Pos(sx, sy) * Rot(0, 0, SW_ANGLE + 90.0)):
            SlotOverall(SW_SLOT_L + 0.8, SW_SLOT_W + 0.8)
    extrude(amount=0.6, taper=-45.0, mode=Mode.SUBTRACT)

    # Four M2 screw pilot holes from underneath
    for ang_deg in MOD_ANGLES:
        sa = math.radians(ang_deg + SCREW_OFF_DEG)
        px, py = SCREW_R * math.cos(sa), SCREW_R * math.sin(sa)
        with Locations((px, py, 0.0)):
            Cylinder(radius=SCREW_PILOT_D / 2.0, height=SCREW_PILOT_DEPTH, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

part = cover_bp.part
part.label = "Spinner_Cover_Option1_Vortex"
part.color = Color(0.95, 0.93, 0.88)
