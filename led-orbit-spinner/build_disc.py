import math
from build123d import *

# Option 2 + Option A (Bidirectional 2-Up, 2-Down): Bare CR2032 + 6 mm RGB LEDs
DISC_OD = 118.0
RIM_W = 26.5
RIM_ID = DISC_OD - 2 * RIM_W  # 65.0 mm (r_in = 32.5)
RIM_H = 7.4
COVER_H = 3.4
LIP_H = 0.8
LIP_W = 1.4

HUB_D = 24.0
HUB_DOME_H = 7.2
HOLE_D = 3.0
HOLE_OFF = 3.8

SPOKE_N = 6
SPOKE_H = 4.4
SPOKE_W_END = 4.4
SPOKE_W_MID = 2.8
SPOKE_SWEEP_DEG = 95.0

# 0° & 180° point UP (41.0 & 51.0 mm); 90° & 270° point DOWN (41.0 & 51.0 mm)
MOD_ANGLES = (0.0, 90.0, 180.0, 270.0)
LED_DIR = ("UP", "DOWN", "UP", "DOWN")
LED_RADII = (41.0, 41.0, 51.0, 51.0)

CELL_R = 46.5
CELL_D = 20.6
CELL_H = 3.8
PRY_NOTCH_R = 1.4
LED_OFFSET_DEG = 20.0
LED_HOLE_D = 6.3
LED_FLANGE_D = 7.4
LED_FLANGE_H = 1.2
LED_CRATER_D = 9.0
LED_CRATER_H = 1.0
LED_LEG_WELL_D = 5.4
LEG_CH_W = 2.4
CATHODE_CH_W = 1.4
BUS_W = 3.0
BUS_DEPTH = 1.2

SW_ANGLE = 45.0
SW_BODY = (9.0, 4.0, 3.8)
SW_RAISE = 1.0
SW_PIN_FLOOR = 1.2
SW_PIN_WELL = (7.4, 2.2)

# Screws placed at 345°, 75°, 165°, 255° at r=37.5 mm (clear of cells, LEDs, and windows)
SCREW_R = 37.5
SCREW_OFF_DEG = -15.0
SCREW_CLEAR_D = 2.4
SCREW_HEAD_D = 4.6
SCREW_HEAD_H = 1.6

rim_r_in = RIM_ID / 2.0
rim_r_out = DISC_OD / 2.0
lip_r_in = rim_r_in + 1.4
lip_r_out = lip_r_in + LIP_W
hub_r = HUB_D / 2.0

# 1. Base Rim
with BuildPart() as rim_bp:
    with BuildSketch(Plane.XZ):
        with BuildLine():
            Polyline(
                (rim_r_in + 0.6, 0.0),
                (rim_r_out - 0.8, 0.0),
                (rim_r_out, 0.8),
                (rim_r_out, RIM_H - 0.4),
                (rim_r_out - 0.4, RIM_H),
                (lip_r_out, RIM_H),
                (lip_r_out, RIM_H + LIP_H),
                (lip_r_in, RIM_H + LIP_H),
                (lip_r_in, RIM_H),
                (rim_r_in, RIM_H),
                (rim_r_in, 0.6),
                (rim_r_in + 0.6, 0.0),
            )
        make_face()
    revolve(axis=Axis.Z)

# 2. Ergonomic Button Hub
with BuildPart() as hub_bp:
    with BuildSketch(Plane.XZ):
        with BuildLine():
            Polyline(
                (0.0, 0.0),
                (hub_r - 0.6, 0.0),
                (hub_r, 0.6),
                (hub_r, HUB_DOME_H),
                (0.0, HUB_DOME_H),
                (0.0, 0.0),
            )
        make_face()
    revolve(axis=Axis.Z)
    top_hub_edge = hub_bp.edges().filter_by(lambda e: abs(e.center().Z - HUB_DOME_H) < 0.05)
    fillet(top_hub_edge, radius=1.8)

# 3. Vortex Spokes
def spoke_pts():
    r_start = hub_r - 3.0
    r_end = rim_r_in + 3.0
    n_pts = 36
    left_pts, right_pts = [], []
    for i in range(n_pts):
        t = i / (n_pts - 1)
        s = t * t * (3.0 - 2.0 * t)
        ang = math.radians(SPOKE_SWEEP_DEG * s)
        r = r_start + (r_end - r_start) * t

        ds_dt = 6.0 * t * (1.0 - t)
        dr_dt = r_end - r_start
        da_dt = math.radians(SPOKE_SWEEP_DEG) * ds_dt
        tx = dr_dt * math.cos(ang) - r * math.sin(ang) * da_dt
        ty = dr_dt * math.sin(ang) + r * math.cos(ang) * da_dt
        t_len = math.hypot(tx, ty)
        tx /= t_len
        ty /= t_len
        nx, ny = -ty, tx

        flare = 1.4 * (math.exp(-t / 0.14) + math.exp(-(1.0 - t) / 0.14))
        hw = 0.5 * (SPOKE_W_MID + (SPOKE_W_END - SPOKE_W_MID) * ((2.0 * t - 1.0) ** 2) + flare)
        cx, cy = r * math.cos(ang), r * math.sin(ang)
        left_pts.append((cx + hw * nx, cy + hw * ny))
        right_pts.append((cx - hw * nx, cy - hw * ny))
    return left_pts + list(reversed(right_pts))

with BuildPart() as sp_bp:
    with BuildSketch(Plane.XY):
        Polygon(*spoke_pts())
    extrude(amount=SPOKE_H)
base_spoke = sp_bp.part

with BuildPart() as disc_bp:
    add(rim_bp.part)
    add(hub_bp.part)
    for k in range(SPOKE_N):
        add(base_spoke.rotate(Axis.Z, k * (360.0 / SPOKE_N)))

    # 4. Cord holes with bell-mouth cones
    for sx in (-1, 1):
        for sy in (-1, 1):
            hx, hy = sx * HOLE_OFF, sy * HOLE_OFF
            with Locations((hx, hy, -0.2)):
                Cylinder(radius=HOLE_D / 2.0, height=HUB_DOME_H + 1.0, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
                Cone(bottom_radius=HOLE_D / 2.0 + 1.2, top_radius=HOLE_D / 2.0, height=1.3, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
            with Locations((hx, hy, HUB_DOME_H - 1.1)):
                Cone(bottom_radius=HOLE_D / 2.0, top_radius=HOLE_D / 2.0 + 1.2, height=1.3, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

    # 5. Bus ring channel
    bus_floor_z = RIM_H - CELL_H - BUS_DEPTH
    with BuildSketch(Plane.XZ):
        with Locations((CELL_R, bus_floor_z + (CELL_H + BUS_DEPTH + 0.5) / 2.0)):
            Rectangle(BUS_W, CELL_H + BUS_DEPTH + 0.5)
    revolve(axis=Axis.Z, mode=Mode.SUBTRACT)

    # 6. Four CR2032 cell pockets + pry notches + 2-Up / 2-Down 6 mm LED seats
    for idx, ang_deg in enumerate(MOD_ANGLES):
        ang_rad = math.radians(ang_deg)
        cx, cy = CELL_R * math.cos(ang_rad), CELL_R * math.sin(ang_rad)
        cell_floor_z = RIM_H - CELL_H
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
            with Locations((lx, ly, RIM_H - LED_FLANGE_H)):
                Cylinder(radius=LED_FLANGE_D / 2.0, height=LED_FLANGE_H + 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
            with Locations((lx, ly, RIM_H - CELL_H)):
                Cylinder(radius=LED_LEG_WELL_D / 2.0, height=CELL_H + 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        else:
            with Locations((lx, ly, 2.2)):
                Cylinder(radius=LED_FLANGE_D / 2.0, height=RIM_H - 2.2 + 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
            with Locations((lx, ly, -0.1)):
                Cylinder(radius=LED_HOLE_D / 2.0, height=2.5, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
                Cone(bottom_radius=LED_CRATER_D / 2.0, top_radius=LED_HOLE_D / 2.0, height=LED_CRATER_H + 0.1, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

        mid_x, mid_y = 0.5 * (cx + lx), 0.5 * (cy + ly)
        ch_len = math.hypot(lx - cx, ly - cy) + 2.0
        ch_ang = math.degrees(math.atan2(ly - cy, lx - cx))
        with Locations(Pos(mid_x, mid_y, RIM_H - 1.2) * Rot(0, 0, ch_ang)):
            Box(ch_len, LEG_CH_W, 1.6, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

        bx, by = CELL_R * math.cos(led_ang_rad), CELL_R * math.sin(led_ang_rad)
        bmid_x, bmid_y = 0.5 * (bx + lx), 0.5 * (by + ly)
        bch_len = math.hypot(lx - bx, ly - by) + 2.0
        bch_ang = math.degrees(math.atan2(ly - by, lx - bx))
        with Locations(Pos(bmid_x, bmid_y, bus_floor_z) * Rot(0, 0, bch_ang)):
            Box(bch_len, CATHODE_CH_W, CELL_H + BUS_DEPTH + 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

    # 7. Switch pocket (45 deg) + Balance counterweight pocket (225 deg)
    for sw_a in (SW_ANGLE, SW_ANGLE + 180.0):
        ar = math.radians(sw_a)
        sx, sy = CELL_R * math.cos(ar), CELL_R * math.sin(ar)
        body_z = RIM_H + SW_RAISE - SW_BODY[2]
        with Locations(Pos(sx, sy, body_z) * Rot(0, 0, sw_a + 90.0)):
            Box(SW_BODY[0], SW_BODY[1], SW_BODY[2] + 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        with Locations(Pos(sx, sy, SW_PIN_FLOOR) * Rot(0, 0, sw_a + 90.0)):
            Box(SW_PIN_WELL[0], SW_PIN_WELL[1], body_z - SW_PIN_FLOOR + 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

    # 8. Four M2x8 screw holes from underneath with 45-deg cone
    for ang_deg in MOD_ANGLES:
        sa = math.radians(ang_deg + SCREW_OFF_DEG)
        sx, sy = SCREW_R * math.cos(sa), SCREW_R * math.sin(sa)
        with Locations((sx, sy, 0.0)):
            Cylinder(radius=SCREW_CLEAR_D / 2.0, height=RIM_H + 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
            Cylinder(radius=SCREW_HEAD_D / 2.0, height=SCREW_HEAD_H, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        with Locations((sx, sy, SCREW_HEAD_H)):
            Cone(bottom_radius=SCREW_HEAD_D / 2.0, top_radius=SCREW_CLEAR_D / 2.0, height=1.1, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

part = disc_bp.part
part.label = "Spinner_Disc_Bidirectional"
part.color = Color(0.75, 0.14, 0.16)
