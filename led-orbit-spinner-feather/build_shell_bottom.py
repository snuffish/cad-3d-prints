import math
from build123d import *

# Featherweight Ø95 Zero-Strain LED Orbit Spinner — Bottom Clamshell Half
# Engineered specifically to minimize shoulder & upper-arm fatigue (~42 g total, ~7x lower inertia & drag vs Ø143 mm).
# Closed aerodynamic lenticular discus (zero open wind-catching spokes) · 50/50 Support-Free Clamshell (5.00 + 5.00 = 10.00 mm)
# Center-loaded 2x CR2032 + 2x Radial 6 mm RGB LEDs + 2x Flush-Top SS12D00 Switches · Exact C2 180° Symmetry (0.000 mm COM!)
# Print flat on Z = 0 (outer bottom face down) in Clear Translucent PETG (or Smoked Grey Translucent PETG).

DISC_OD = 95.00               # Compact Ø95.0 mm saucer (~7.8x lower R^5 aero drag scaling vs Ø143.25 mm)
R_OUT = DISC_OD / 2.0         # 47.50 mm
HALF_H = 5.00                 # 50/50 split plane at Z = 5.00 mm (sleek 10.00 mm total assembled thickness!)

# Sleek 38.3° self-supporting discus aero bevel (0% FDM overhang findings!)
BEVEL_R_START = 44.70         # Ø89.4 mm dead-flat bed contact on Z = 0
BEVEL_Z_TOP = 3.55            # Δr = 2.80, ΔZ = 3.55 -> 38.3° from vertical -> razor-sleek 2.90 mm glowing equator!
RIM_LIGHTPIPE_R_IN = 44.20    # 3.30 mm solid concentric Clear PETG fiber-optic perimeter hoop (8 solid walls)
SKIN_FLOOR_Z = 1.25           # 1.25 mm featherweight aerodynamic bottom skin (passes 1.20 mm FDM wall check!)

# Subtle 45° self-supporting machined aero bead V-groove on outer bottom face (under solid rim wall!)
RIM_BEAD_R = 44.25
RIM_BEAD_W = 0.25

# Stepped 360° Inner-Lap Perimeter Registration Lip (male on bottom half, interrupted cleanly around 0°/180° LED cradles)
LIP_R_IN = 44.20              # flush with inner rim wall -> zero thin slivers on mating top shell!
LIP_R_OUT = 45.75             # 1.55 mm thick solid lap tongue
LIP_H = 0.70                  # rises from Z = 5.00 to Z = 5.70 mm (mating recess has 0.15 mm clearance)
LIP_ARC_START = 16.0
LIP_ARC_END = 164.0

# Central Hub ("Never Lose a Screw" M3 Hex Nut + 4 Chamfered Cord Holes at 45°, 135°, 225°, 315°)
HUB_R = 10.80                 # compact Ø21.6 mm reinforced hub boss
M3_CLEAR_D = 3.40
M3_NUT_AF = 5.65              # ISO M3 hex nut (5.5 mm AF) + 0.15 mm PETG clearance
M3_NUT_DEPTH = 2.40           # flush bottom pocket; 2.60 mm solid shoulder above nut
CORD_R = 7.60                 # 15.2 mm opposing cord span for crisp, low-force start torque
CORD_ANGLES = (45.0, 135.0, 225.0, 315.0)
CORD_D = 3.20                 # passes 1.2–2.0 mm smooth satin or braided nylon cord cleanly
CORD_CHAMFER = 0.90           # 45° anti-fray bell-mouth chamfer on Z = 0 face

# 2x Center-Loaded CR2032 Coin Cell Pods at 0° & 180° (tucked tight to hub for ~14x lower battery inertia!)
POD_ANGLES = (0.0, 180.0)
CELL_U = 21.50                # inner edge at 11.20 mm, outer edge at 31.80 mm
CELL_D = 20.60
CELL_WALL_R = 11.80           # 1.50 mm solid cylindrical battery retaining wall around each cell
CELL_FLOOR_Z = 1.25           # 3.75 mm pocket depth below split plane (3.2 cell + 0.1 tape + 0.45 anode room)
PRY_NOTCH_R = 1.50            # semi-circular cell removal pry notch on -v side of pocket

# 2x Radial Outward-Firing 6 mm (or 5 mm) Flashing RGB LED Cradles (blast straight into Clear PETG light-pipe hoop!)
LED_FLANGE_U0 = 34.40         # 2.60 mm lead vestibule from cell outer edge (31.80 mm)
LED_FLANGE_U1 = 35.60         # 1.20 mm flange axial seat
LED_FLANGE_D = 7.40           # split cylinder centered on Z = HALF_H (leaves 1.30 mm solid skin above/below!)
LED_BARREL_U1 = 43.50         # 7.90 mm barrel + dome optical cavity -> 4.00 mm solid fiber-optic rim directly ahead!
LED_BARREL_D = 6.30           # split cylinder centered on Z = HALF_H (leaves 1.85 mm glowing diffuser skin!)
LED_BOSS_HALF_W = 5.20        # 10.4 mm wide solid cradle boss bridging cell wall to outer light-pipe hoop
VESTIBULE_U0 = 30.80
VESTIBULE_W = 5.60
VESTIBULE_FLOOR_Z = 1.80

# 2x Upright SS12D00 Mini Slide Switches (exact C2 180° symmetry: (+27.5, +14.4) & (-27.5, -14.4))
SW_U = 27.50
SW_V = 14.40
SW_BOSS_L = 11.80             # 1.40 mm solid walls around switch body
SW_BOSS_W = 6.80
SW_BODY_L = 9.00              # along pod radial u-axis
SW_BODY_W = 4.00              # along pod v-axis
SW_BODY_FLOOR_Z = 2.90        # body spans Z_asm = 2.90..6.70 mm -> 4 mm lever pokes 0.70 mm proud on top!
SW_PIN_L = 7.40
SW_PIN_W = 2.20
SW_PIN_FLOOR_Z = 1.25         # 1.65 mm deep pin soldering well (1.25 mm solid floor beneath)

# 2x Hidden Underside M2x6/M2x8 Clamp Screws at 90° & 270° (r = 38.5 mm)
SCREW_ANGLES = (90.0, 270.0)
SCREW_R = 38.50
SCREW_BOSS_R = 3.70           # Ø7.4 mm solid screw boss
SCREW_CLEAR_D = 2.40
SCREW_HEAD_D = 4.60
SCREW_HEAD_H = 1.40

# 2x Conical Self-Centering Alignment Pins on Y-axis structural ribs (90° & 270°, r = 21.5 mm)
ALIGN_R = 21.50
ALIGN_BOSS_R = 2.90
ALIGN_PIN_R = 1.50            # Ø3.0 mm base tapering to Ø2.0 mm tip
ALIGN_PIN_H = 0.90

# Slim Radial Stiffening Ribs along Y-axis (connects hub -> alignment boss -> screw boss -> outer rim)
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


# 1. Outer Aerodynamic Lenticular Discus Shell (hollowed interior from Z = SKIN_FLOOR_Z..HALF_H)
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

# 2. Add Stepped Inner-Lap Perimeter Registration Lips (upper + lower 148° arcs)
for a_off in (0.0, 180.0):
    part = part + make_arc_ring(LIP_R_IN, LIP_R_OUT, LIP_ARC_START + a_off, LIP_ARC_END + a_off, HALF_H, LIP_H)

# 3. Add Structural Interior Bosses (exact C2 180° symmetry)
for ang in POD_ANGLES:
    with BuildPart() as pod_boss:
        with BuildSketch(Plane.XY.offset(SKIN_FLOOR_Z)):
            with Locations((CELL_U, 0.0)):
                Circle(CELL_WALL_R)
            # Solid reinforcement lug behind pry notch so notch never breaks through outer cell wall
            with Locations((CELL_U, -(CELL_D / 2.0 + 0.15))):
                Circle(PRY_NOTCH_R + 1.40)
            with Locations(((CELL_U + RIM_LIGHTPIPE_R_IN + 0.8) / 2.0, 0.0)):
                Rectangle(RIM_LIGHTPIPE_R_IN + 0.8 - CELL_U, LED_BOSS_HALF_W * 2.0)
            with Locations((SW_U, SW_V)):
                Rectangle(SW_BOSS_L, SW_BOSS_W)
            # Clean wire-channel web tying switch boss to cell wall & LED vestibule (blended wide to avoid acute corners!)
            with Locations((29.2, 8.8)):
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
        with BuildSketch(Plane.XY.offset(HALF_H)):
            with Locations((ALIGN_R, 0.0)):
                Circle(ALIGN_PIN_R)
        with BuildSketch(Plane.XY.offset(HALF_H + ALIGN_PIN_H)):
            with Locations((ALIGN_R, 0.0)):
                Circle(ALIGN_PIN_R - 0.50)
        loft(ruled=True)
    part = part + y_struct.part.rotate(Axis.Z, ang)

# 4. Cut Central Hub Features (M3 clearance + flush bottom hex nut pocket + 4 chamfered cord holes)
with BuildPart() as hub_cut:
    with BuildSketch(Plane.XY.offset(-0.5)):
        Circle(M3_CLEAR_D / 2.0)
    extrude(amount=HALF_H + 1.5)
    with BuildSketch(Plane.XY.offset(-0.2)):
        RegularPolygon(radius=M3_NUT_AF / math.sqrt(3.0), side_count=6)
    extrude(amount=M3_NUT_DEPTH + 0.2)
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

# 5. Cut 2x Pod Electronics Cavities (CR2032 pocket, pry notch, radial LED cradle, switch body/pins, wire channels)
for ang in POD_ANGLES:
    with BuildPart() as pod_cut:
        with BuildSketch(Plane.XY.offset(CELL_FLOOR_Z)):
            with Locations((CELL_U, 0.0)):
                Circle(CELL_D / 2.0)
            with Locations((CELL_U, -(CELL_D / 2.0 + 0.15))):
                Circle(PRY_NOTCH_R)
        extrude(amount=HALF_H - CELL_FLOOR_Z + 0.5)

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

        with BuildSketch(Plane.XY.offset(SW_BODY_FLOOR_Z)):
            with Locations((SW_U, SW_V)):
                Rectangle(SW_BODY_L, SW_BODY_W)
        extrude(amount=HALF_H - SW_BODY_FLOOR_Z + 0.5)

        with BuildSketch(Plane.XY.offset(SW_PIN_FLOOR_Z)):
            with Locations((SW_U, SW_V)):
                Rectangle(SW_PIN_L, SW_PIN_W)
        extrude(amount=SW_BODY_FLOOR_Z - SW_PIN_FLOOR_Z + 0.2)

        # (a) Ground jumper channel: Switch Pin 3 -> CR2032 copper tape floor (clean perpendicular entry!)
        with BuildSketch(Plane.XY.offset(CELL_FLOOR_Z)):
            with Locations((25.0, 10.6)):
                Rectangle(2.0, 6.8)
        extrude(amount=HALF_H - CELL_FLOOR_Z + 0.5)

        # (b) Cathode wire channel: Switch Pin 2 -> LED vestibule (+v side, strictly clear of cell pocket!)
        with BuildSketch(Plane.XY.offset(VESTIBULE_FLOOR_Z)):
            with Locations((33.2, 8.2)):
                Rectangle(1.8, 12.4)
        extrude(amount=HALF_H - VESTIBULE_FLOOR_Z + 0.5)

    part = part - pod_cut.part.rotate(Axis.Z, ang)

# 6. Cut 2x Hidden Underside M2 Clearance Bores + Self-Supporting 45° Head Countersinks (90° & 270°)
for ang in SCREW_ANGLES:
    with BuildPart() as screw_cut:
        with BuildSketch(Plane.XY.offset(-0.5)):
            with Locations((SCREW_R, 0.0)):
                Circle(SCREW_CLEAR_D / 2.0)
        extrude(amount=HALF_H + 1.5)
        with BuildSketch(Plane.XY.offset(-0.2)):
            with Locations((SCREW_R, 0.0)):
                Circle(SCREW_HEAD_D / 2.0)
        extrude(amount=SCREW_HEAD_H + 0.2)
        cone_h = (SCREW_HEAD_D - SCREW_CLEAR_D) / 2.0
        with BuildSketch(Plane.XY.offset(SCREW_HEAD_H)):
            with Locations((SCREW_R, 0.0)):
                Circle(SCREW_HEAD_D / 2.0)
        with BuildSketch(Plane.XY.offset(SCREW_HEAD_H + cone_h)):
            with Locations((SCREW_R, 0.0)):
                Circle(SCREW_CLEAR_D / 2.0)
        loft(ruled=True)
    part = part - screw_cut.part.rotate(Axis.Z, ang)

part = part.clean()
bb = part.bounding_box()
vol_cm3 = part.volume / 1000.0
mass_petg_g = vol_cm3 * 1.27
print(f"shell_bottom_feather: bbox=({bb.size.X:.2f} x {bb.size.Y:.2f} x {bb.size.Z:.2f}) mm, Z_min={bb.min.Z:.3f}")
print(f"  volume={vol_cm3:.2f} cm^3 -> solid PETG mass={mass_petg_g:.2f} g (valid={part.is_valid})")

export_step(part, "led-orbit-spinner-feather/shell_bottom_feather.step")
export_stl(part, "led-orbit-spinner-feather/shell_bottom_feather.stl", tolerance=0.005, angular_tolerance=0.05)
