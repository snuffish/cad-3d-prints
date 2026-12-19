import math
from build123d import *

# Featherweight Ø95 Zero-Strain LED Orbit Spinner — Top Clamshell Half
# 50/50 Support-Free Clamshell (5.00 + 5.00 = 10.00 mm) · Print flat on Z = 0 (outer top face down) in Clear Translucent PETG.
# Assembles onto Bottom Shell via Pos(0, 0, 10.00) * Rot(0, 180, 0) (local (x, y, z) -> assembly (-x, +y, 10.00 - z)).

DISC_OD = 95.00
R_OUT = DISC_OD / 2.0         # 47.50 mm
HALF_H = 5.00                 # 50/50 split plane at Z = 5.00 mm (sleek 10.00 mm total assembled thickness!)

BEVEL_R_START = 44.70
BEVEL_Z_TOP = 3.55
RIM_LIGHTPIPE_R_IN = 44.20
SKIN_FLOOR_Z = 1.25

RIM_BEAD_R = 44.25
RIM_BEAD_W = 0.25

# Matching Female Inner-Lap Perimeter Registration Step (open to interior -> ZERO thin sliver! Leaves 1.60 mm outer wall!)
LIP_RECESS_R_IN = 43.80       # opens cleanly into hollow interior (r_in=44.20)
LIP_RECESS_R_OUT = 45.90      # +0.15 mm radial clearance vs 45.75 mm male lip -> 1.60 mm solid outer rim!
LIP_RECESS_DEPTH = 0.85       # +0.15 mm axial clearance vs 0.70 mm male lip
LIP_ARC_START = 15.4
LIP_ARC_END = 164.6

# Central Hub: Captive M3x8 Screw ("Never Lose a Screw") + 4 Chamfered Cord Holes (45°, 135°, 225°, 315°)
HUB_R = 10.80
M3_HEAD_D = 6.20
M3_HEAD_DEPTH = 1.90          # + self-supporting 45° ceiling cone to Ø3.4 mm -> M3x8 engages full 2.4 mm M3 nut!
M3_CLEAR_D = 3.40
M3_CAPTIVE_D = 2.95           # 0.80 mm PETG retention collar near split plane keeps M3x8 captive when open
M3_CAPTIVE_H = 0.80
CORD_R = 7.60
CORD_ANGLES = (45.0, 135.0, 225.0, 315.0)
CORD_D = 3.20
CORD_CHAMFER = 0.90

# 2x CR2032 Ceiling Cavities + Integrated "+" X-Clip Battery Pressure Ribs (0° & 180°)
POD_ANGLES = (0.0, 180.0)
CELL_U = 21.50
CELL_D = 20.60
CELL_WALL_R = 11.80
TOP_CELL_FLOOR_Z = 1.30       # 1.30 mm solid translucent top skin over each CR2032 bay
XCLIP_ARM_LEN = 14.00         # 3.30 mm radial clearance inside Ø20.6 mm pocket (0 collision!)
XCLIP_ARM_W = 2.20
XCLIP_TOP_Z = 5.30            # protrudes 0.30 mm past Z=5.00 -> clamps LED (+) anode onto CR2032 at Z_asm=4.70!

# 2x Radial 6 mm LED Upper Cradles (0° & 180°)
LED_FLANGE_U0 = 34.40
LED_FLANGE_U1 = 35.60
LED_FLANGE_D = 7.40
LED_BARREL_U1 = 43.50
LED_BARREL_D = 6.30
LED_BOSS_HALF_W = 5.20
VESTIBULE_U0 = 30.80
VESTIBULE_W = 5.60
VESTIBULE_FLOOR_Z = 2.20

# 2x Flush-Top SS12D00 Switch Upper Pockets & Chamfered Stadium Lever Slots
# Mirrored to SW_V_TOP = -14.40 so Pos(0,0,10.00)*Rot(0,180,0) aligns identically with Bottom (+27.5,+14.4) & (-27.5,-14.4)!
SW_U = 27.50
SW_V_TOP = -14.40
SW_BOSS_L = 11.80
SW_BOSS_W = 6.80
SW_BODY_L = 9.00
SW_BODY_W = 4.00
SW_BODY_TOP_Z_LOC = 3.30      # recess spans z_loc=3.30..5.00 -> Z_asm=5.00..6.70 (completes 3.80 mm body!)
SW_SLOT_L = 5.40              # stadium lever slot through top skin (z_loc=0..3.30)
SW_SLOT_W = 2.40
SW_SLOT_CHAMFER = 0.85        # 45° tactile finger-flick chamfer on Z = 0 top face (zero drag!)

# 2x Blind M2x6/M2x8 Self-Tapping Thread Pilots (90° & 270°, r = 38.5 mm)
SCREW_ANGLES = (90.0, 270.0)
SCREW_R = 38.50
SCREW_BOSS_R = 3.70
SCREW_PILOT_D = 1.70
SCREW_PILOT_DEPTH = 3.75      # stops 1.25 mm safely below smooth outer top face!

# 2x Self-Centering Alignment Sockets (90° & 270°, r = 21.5 mm, +0.15 mm clearance)
ALIGN_R = 21.50
ALIGN_BOSS_R = 2.90
ALIGN_SOCK_R = 1.65
ALIGN_SOCK_DEPTH = 1.10

RIB_W = 1.80


def make_arc_ring(r_in: float, r_out: float, a0_deg: float, a1_deg: float, z0: float, h: float) -> Solid:
    a0 = math.radians(a0_deg)
    a1 = math.radians(a1_deg)
    am = 0.5 * (a0 + a1)
    with BuildPart() as p:
        with BuildSketch(Plane.XY.offset(z0)):
            with BuildLine():
                Line((r_in * math.cos(a0), r_in * math.sin(a0)), (r_out * math.cos(a0), r_out * math.sin(a0)))
                ThreePointArc(
                    (r_out * math.cos(a0), r_out * math.sin(a0)),
                    (r_out * math.cos(am), r_out * math.sin(am)),
                    (r_out * math.cos(a1), r_out * math.sin(a1)),
                )
                Line((r_out * math.cos(a1), r_out * math.sin(a1)), (r_in * math.cos(a1), r_in * math.sin(a1)))
                ThreePointArc(
                    (r_in * math.cos(a1), r_in * math.sin(a1)),
                    (r_in * math.cos(am), r_in * math.sin(am)),
                    (r_in * math.cos(a0), r_in * math.sin(a0)),
                )
            make_face()
        extrude(amount=h)
    return p.part


# 1. Outer Aerodynamic Lenticular Discus Shell
with BuildPart() as outer_bp:
    with BuildSketch(Plane.XZ):
        with BuildLine():
            Polyline(
                (0.0, 0.0),
                (RIM_BEAD_R - RIM_BEAD_W, 0.0),
                (RIM_BEAD_R, RIM_BEAD_W),
                (RIM_BEAD_R + RIM_BEAD_W, 0.0),
                (BEVEL_R_START, 0.0),
                (R_OUT, BEVEL_Z_TOP),
                (R_OUT, HALF_H),
                (RIM_LIGHTPIPE_R_IN, HALF_H),
                (RIM_LIGHTPIPE_R_IN, SKIN_FLOOR_Z),
                (HUB_R, SKIN_FLOOR_Z),
                (HUB_R, HALF_H),
                (0.0, HALF_H),
                (0.0, 0.0),
            )
        make_face()
    revolve(axis=Axis.Z)

part = outer_bp.part

# 2. Add Structural Interior Bosses
for ang in POD_ANGLES:
    with BuildPart() as pod_boss:
        with BuildSketch(Plane.XY.offset(SKIN_FLOOR_Z)):
            with Locations((CELL_U, 0.0)):
                Circle(CELL_WALL_R)
            with Locations(((CELL_U + RIM_LIGHTPIPE_R_IN + 0.8) / 2.0, 0.0)):
                Rectangle(RIM_LIGHTPIPE_R_IN + 0.8 - CELL_U, LED_BOSS_HALF_W * 2.0)
            with Locations((SW_U, SW_V_TOP)):
                Rectangle(SW_BOSS_L, SW_BOSS_W)
            with Locations((29.2, -8.8)):
                Rectangle(12.8, 8.0)
        extrude(amount=HALF_H - SKIN_FLOOR_Z)
    part = part + pod_boss.part.rotate(Axis.Z, ang)

for ang in SCREW_ANGLES:
    with BuildPart() as y_struct:
        with BuildSketch(Plane.XY.offset(SKIN_FLOOR_Z)):
            with Locations(((HUB_R - 0.5 + RIM_LIGHTPIPE_R_IN + 0.5) / 2.0, 0.0)):
                Rectangle(RIM_LIGHTPIPE_R_IN - HUB_R + 1.0, RIB_W)
            with Locations((SCREW_R, 0.0)):
                Circle(SCREW_BOSS_R)
            with Locations((ALIGN_R, 0.0)):
                Circle(ALIGN_BOSS_R)
        extrude(amount=HALF_H - SKIN_FLOOR_Z)
    part = part + y_struct.part.rotate(Axis.Z, ang)

# 3. Cut Female Inner-Lap Perimeter Registration Step (open inward -> ZERO thin foil slivers!)
for a_off in (0.0, 180.0):
    part = part - make_arc_ring(
        LIP_RECESS_R_IN, LIP_RECESS_R_OUT, LIP_ARC_START + a_off, LIP_ARC_END + a_off,
        HALF_H - LIP_RECESS_DEPTH, LIP_RECESS_DEPTH + 0.4,
    )

# 4. Cut Central Hub Features (Captive M3x8 counterbore + 45° self-supporting cone + 0.80 mm collar + 4 cord holes)
with BuildPart() as hub_cut:
    with BuildSketch(Plane.XY.offset(-0.5)):
        Circle(M3_CAPTIVE_D / 2.0)
    extrude(amount=HALF_H + 1.5)
    with BuildSketch(Plane.XY.offset(-0.5)):
        Circle(M3_CLEAR_D / 2.0)
    extrude(amount=HALF_H - M3_CAPTIVE_H + 0.5)
    with BuildSketch(Plane.XY.offset(-0.2)):
        Circle(M3_HEAD_D / 2.0)
    extrude(amount=M3_HEAD_DEPTH + 0.2)
    m3_cone_h = (M3_HEAD_D - M3_CLEAR_D) / 2.0
    with BuildSketch(Plane.XY.offset(M3_HEAD_DEPTH)):
        Circle(M3_HEAD_D / 2.0)
    with BuildSketch(Plane.XY.offset(M3_HEAD_DEPTH + m3_cone_h)):
        Circle(M3_CLEAR_D / 2.0)
    loft(ruled=True)

    for c_ang in CORD_ANGLES:
        cx = CORD_R * math.cos(math.radians(c_ang))
        cy = CORD_R * math.sin(math.radians(c_ang))
        with BuildSketch(Plane.XY.offset(-0.5)):
            with Locations((cx, cy)):
                Circle(CORD_D / 2.0)
        extrude(amount=HALF_H + 1.5)
        with BuildSketch(Plane.XY):
            with Locations((cx, cy)):
                Circle(CORD_D / 2.0 + CORD_CHAMFER)
        with BuildSketch(Plane.XY.offset(CORD_CHAMFER)):
            with Locations((cx, cy)):
                Circle(CORD_D / 2.0)
        loft(ruled=True)

part = part - hub_cut.part

# 5. Cut 2x Pod Upper Cavities + Add Integrated "+" X-Clip Pressure Ribs
for ang in POD_ANGLES:
    with BuildPart() as pod_cut:
        with BuildSketch(Plane.XY.offset(TOP_CELL_FLOOR_Z)):
            with Locations((CELL_U, 0.0)):
                Circle(CELL_D / 2.0)
        extrude(amount=HALF_H - TOP_CELL_FLOOR_Z + 0.5)

        with BuildSketch(Plane.XY.offset(VESTIBULE_FLOOR_Z)):
            with Locations(((VESTIBULE_U0 + LED_FLANGE_U0 + 0.5) / 2.0, 0.0)):
                Rectangle(LED_FLANGE_U0 + 0.5 - VESTIBULE_U0, VESTIBULE_W)
        extrude(amount=HALF_H - VESTIBULE_FLOOR_Z + 0.5)

        with BuildSketch(Plane.YZ.offset(LED_FLANGE_U0)):
            with Locations((0.0, HALF_H)):
                Circle(LED_FLANGE_D / 2.0)
        extrude(amount=LED_FLANGE_U1 - LED_FLANGE_U0 + 0.05)

        with BuildSketch(Plane.YZ.offset(LED_FLANGE_U1 - 0.05)):
            with Locations((0.0, HALF_H)):
                Circle(LED_BARREL_D / 2.0)
        extrude(amount=LED_BARREL_U1 - LED_FLANGE_U1 + 0.05)

        with BuildSketch(Plane.XY.offset(SW_BODY_TOP_Z_LOC)):
            with Locations((SW_U, SW_V_TOP)):
                Rectangle(SW_BODY_L, SW_BODY_W)
        extrude(amount=HALF_H - SW_BODY_TOP_Z_LOC + 0.5)

        with BuildSketch(Plane.XY.offset(-0.5)):
            with Locations((SW_U, SW_V_TOP)):
                SlotOverall(SW_SLOT_L, SW_SLOT_W)
        extrude(amount=SW_BODY_TOP_Z_LOC + 0.8)

        with BuildSketch(Plane.XY):
            with Locations((SW_U, SW_V_TOP)):
                SlotOverall(SW_SLOT_L + 2.0 * SW_SLOT_CHAMFER, SW_SLOT_W + 2.0 * SW_SLOT_CHAMFER)
        with BuildSketch(Plane.XY.offset(SW_SLOT_CHAMFER)):
            with Locations((SW_U, SW_V_TOP)):
                SlotOverall(SW_SLOT_L, SW_SLOT_W)
        loft(ruled=True)

    part = part - pod_cut.part.rotate(Axis.Z, ang)

    with BuildPart() as xclip:
        with BuildSketch(Plane.XY.offset(TOP_CELL_FLOOR_Z - 0.1)):
            with Locations((CELL_U, 0.0)):
                Rectangle(XCLIP_ARM_LEN, XCLIP_ARM_W)
                Rectangle(XCLIP_ARM_W, XCLIP_ARM_LEN)
        extrude(amount=XCLIP_TOP_Z - (TOP_CELL_FLOOR_Z - 0.1))
    part = part + xclip.part.rotate(Axis.Z, ang)

# 6. Cut 2x Blind M2 Pilots & 2x Alignment Sockets (90° & 270°)
for ang in SCREW_ANGLES:
    with BuildPart() as y_cut:
        with BuildSketch(Plane.XY.offset(HALF_H - SCREW_PILOT_DEPTH)):
            with Locations((SCREW_R, 0.0)):
                Circle(SCREW_PILOT_D / 2.0)
        extrude(amount=SCREW_PILOT_DEPTH + 0.5)

        with BuildSketch(Plane.XY.offset(HALF_H - ALIGN_SOCK_DEPTH)):
            with Locations((ALIGN_R, 0.0)):
                Circle(ALIGN_SOCK_R)
        extrude(amount=ALIGN_SOCK_DEPTH + 0.5)
    part = part - y_cut.part.rotate(Axis.Z, ang)

part = part.clean()
bb = part.bounding_box()
vol_cm3 = part.volume / 1000.0
mass_petg_g = vol_cm3 * 1.27
print(f"shell_top_feather: bbox=({bb.size.X:.2f} x {bb.size.Y:.2f} x {bb.size.Z:.2f}) mm, Z_min={bb.min.Z:.3f}")
print(f"  volume={vol_cm3:.2f} cm^3 -> solid PETG mass={mass_petg_g:.2f} g (valid={part.is_valid})")

export_step(part, "led-orbit-spinner-feather/shell_top_feather.step")
export_stl(part, "led-orbit-spinner-feather/shell_top_feather.stl", tolerance=0.005, angular_tolerance=0.05)
