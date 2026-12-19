import math
from build123d import *

# GloFX 3-LED Ion Orbit (Scaled Ø143.25 mm) — Top Clamshell Half
# Exact circumference match (450.03 mm) · 50/50 Support-Free Clamshell (5.80 + 5.80 = 11.60 mm)
# Print flat on Z = 0 (outer top face down) in Clear Translucent PETG.
# Assembles onto Bottom Shell via Pos(0, 0, 11.60) * Rot(0, 180, 0) (mirrors local +v -> assembly -v).

DISC_OD = 143.25
R_OUT = DISC_OD / 2.0         # 71.625 mm
RIM_W = 6.425
R_IN_RING = R_OUT - RIM_W     # 65.20 mm
HALF_H = 5.80
RING_BEVEL = 1.00
OUTER_BEVEL = 1.60

POD_ANGLES = (90.0, 210.0, 330.0)
POD_NECK_U, POD_NECK_V = 14.5, 9.2
POD_SHOULDER_U, POD_SHOULDER_V = 41.5, 24.4
POD_TIP_U, POD_TIP_V = 68.5, 9.4

# Matching Female Castellated Rim Lock Recesses (0.15 mm PETG clearance on all mating faces)
LOCK_ANGLES = (30.0, 150.0, 270.0)
LOCK_ARC_DEG = 42.6           # +0.3 deg (~0.35 mm) clearance on each end
LOCK_R_IN = 68.25             # 0.15 mm radial clearance vs 68.40 mm male tongue
LOCK_RECESS_DEPTH = 1.55      # 0.15 mm axial clearance vs 1.40 mm male tongue (leaves 4.25 mm solid wall!)

# Central Hub: Captive M3x10 Screw Bore ("Never Lose a Screw") + 4x Chamfered Cord Holes
HUB_R = 17.20
M3_HEAD_D = 6.20              # flush counterbore for M3 button or socket head
M3_HEAD_DEPTH = 2.60
M3_CLEAR_D = 3.40
M3_CAPTIVE_D = 2.95           # 0.8 mm PETG retention collar near split plane keeps M3 screw captive when open
M3_CAPTIVE_H = 0.80
CORD_R = 9.50
CORD_D = 3.20
CORD_CHAMFER = 1.20

# 3 Self-Centering Alignment Sockets at Pod Necks (u = 22.8 mm, +0.15 mm clearance)
ALIGN_U = 22.8
ALIGN_SOCK_R = 1.95
ALIGN_SOCK_DEPTH = 1.25

# 3x CR2032 Ceiling Cavities + Integrated "X-Clip" Pressure Ribs (clamps LED + leg onto CR2032 top!)
CELL_U = 37.50
CELL_D = 20.60
TOP_CELL_FLOOR_Z = 2.00       # 2.0 mm solid top crystal shell above battery bay
XCLIP_ARM_LEN = 14.40         # well inside Ø20.6 mm cell pocket (3.1 mm radial margin -> 0 collision!)
XCLIP_ARM_W = 2.60
XCLIP_TOP_Z = 6.20            # protrudes 0.40 mm past Z=5.80 into open cell bay -> seats at Z_asm=5.40 onto + leg!

# 3x Radial Outward-Firing 6 mm LED Upper Cradles + Rim U-Notches
NOTCH_U_START = 63.00
NOTCH_HALF_W = 3.80
LED_FLANGE_U0 = 61.80
LED_FLANGE_U1 = 63.00
LED_FLANGE_D = 7.40
LED_BARREL_U1 = 66.20
LED_BARREL_D = 6.30
VESTIBULE_U0 = 47.00
VESTIBULE_W = 7.60
VESTIBULE_FLOOR_Z = 3.00

# 3x Side-Recessed SS12D00 Upper Switch Pockets (MIRRORED to -v cheek so Rot(0,180,0) aligns with Bottom +v!)
CHEEK_FRAC = 0.37
CHEEK_MID_U = POD_SHOULDER_U + CHEEK_FRAC * (POD_TIP_U - POD_SHOULDER_U)
CHEEK_MID_V = -(POD_SHOULDER_V + CHEEK_FRAC * (POD_TIP_V - POD_SHOULDER_V))
CHEEK_ANG_DEG = -math.degrees(math.atan2(POD_TIP_V - POD_SHOULDER_V, POD_TIP_U - POD_SHOULDER_U))
SW_RECESS = 2.20
SW_BODY_L = 9.00
SW_BODY_D = 4.00
SW_BODY_H = 4.00
SW_PIN_D = 2.80
SW_PIN_L = 7.60
SW_SLOT_L = 5.40
SW_SLOT_H = 2.40

# 3x Blind M2 Self-Tapping Pilots (MIRRORED to +v flank so Rot(0,180,0) aligns with Bottom -v screws!)
SCREW_U = 50.50
SCREW_V = 11.20
SCREW_PILOT_D = 1.70          # proven PETG M2 self-tapping pilot
SCREW_PILOT_DEPTH = 4.20      # stops 1.60 mm safely below smooth top outer face!

MEDALLION_R = 11.60
MEDALLION_HALF_W = 0.60


def make_pod_solid(ang_deg: float) -> Solid:
    def pts(inset: float):
        return [
            (POD_NECK_U, POD_NECK_V - inset * 0.85),
            (POD_SHOULDER_U, POD_SHOULDER_V - inset * 1.15),
            (POD_TIP_U, POD_TIP_V - inset * 1.05),
            (POD_TIP_U, -(POD_TIP_V - inset * 1.05)),
            (POD_SHOULDER_U, -(POD_SHOULDER_V - inset * 1.15)),
            (POD_NECK_U, -(POD_NECK_V - inset * 0.85)),
        ]

    with BuildPart() as p:
        with BuildSketch(Plane.XY):
            Polygon(*pts(OUTER_BEVEL), align=None)
        with BuildSketch(Plane.XY.offset(OUTER_BEVEL)):
            Polygon(*pts(0.0), align=None)
        loft(ruled=True)
        with BuildSketch(Plane.XY.offset(OUTER_BEVEL)):
            Polygon(*pts(0.0), align=None)
        extrude(amount=HALF_H - OUTER_BEVEL)
    return p.part.rotate(Axis.Z, ang_deg)


def make_arc_ring_solid(r_in: float, r_out: float, a_start_deg: float, a_end_deg: float, z0: float, height: float) -> Solid:
    a0 = math.radians(a_start_deg)
    a1 = math.radians(a_end_deg)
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
        extrude(amount=height)
    return p.part


def make_vgroove_ring(r_center: float, half_w: float) -> Solid:
    with BuildPart() as p:
        with BuildSketch(Plane.XZ):
            Polygon(
                (r_center - half_w - 0.05, -0.05),
                (r_center + half_w + 0.05, -0.05),
                (r_center, half_w),
                align=None,
            )
        revolve(axis=Axis.Z)
    return p.part


def make_flare_cutter(ang_deg: float) -> Solid:
    flare_pts = [
        (R_OUT - 1.8, NOTCH_HALF_W),
        (R_OUT + 1.0, NOTCH_HALF_W + 1.4),
        (R_OUT + 1.0, -(NOTCH_HALF_W + 1.4)),
        (R_OUT - 1.8, -NOTCH_HALF_W),
    ]
    with BuildPart() as p:
        with BuildSketch(Plane.XY.offset(-0.2)):
            Polygon(*flare_pts, align=None)
        extrude(amount=HALF_H + 1.0)
    return p.part.rotate(Axis.Z, ang_deg)


pod_solids = [make_pod_solid(ang) for ang in POD_ANGLES]
lock_recesses = [
    make_arc_ring_solid(
        LOCK_R_IN,
        R_OUT + 0.8,
        la - LOCK_ARC_DEG / 2.0,
        la + LOCK_ARC_DEG / 2.0,
        HALF_H - LOCK_RECESS_DEPTH,
        LOCK_RECESS_DEPTH + 0.5,
    )
    for la in LOCK_ANGLES
]
flare_cutters = [make_flare_cutter(ang) for ang in POD_ANGLES]
vgroove_unit = make_vgroove_ring(MEDALLION_R, MEDALLION_HALF_W)

with BuildPart() as bp:
    # 1. Outer Light-Pipe Hoop (analytic revolve with 1.0 mm x 45° outer-face bevels on Z = 0)
    with BuildSketch(Plane.XZ):
        Polygon(
            (R_IN_RING + RING_BEVEL, 0.0),
            (R_OUT - RING_BEVEL, 0.0),
            (R_OUT, RING_BEVEL),
            (R_OUT, HALF_H),
            (R_IN_RING, HALF_H),
            (R_IN_RING, RING_BEVEL),
            align=None,
        )
    revolve(axis=Axis.Z)

    # 2. Central Hub Boss
    with BuildSketch(Plane.XZ):
        Polygon(
            (0.0, 0.0),
            (HUB_R - RING_BEVEL, 0.0),
            (HUB_R, RING_BEVEL),
            (HUB_R, HALF_H),
            (0.0, HALF_H),
            align=None,
        )
    revolve(axis=Axis.Z)

    # 3. 3 Faceted Diamond Pods
    for ps in pod_solids:
        add(ps)

    # 4. Trim cleanly to exact Ø143.25 mm outer cylinder
    with BuildSketch(Plane.XY.offset(-0.5)):
        Circle(R_OUT + 10.0)
        Circle(R_OUT, mode=Mode.SUBTRACT)
    extrude(amount=HALF_H + 2.0, mode=Mode.SUBTRACT)

    # 5. Female Castellated Interlocking Rim Recesses (open downward from split plane Z = 5.80 -> 0 overhangs!)
    for rec in lock_recesses:
        add(rec, mode=Mode.SUBTRACT)

    # 6. Central Hub: Captive M3 Counterbore (with 45° self-supporting cone & 0.8 mm retention collar) + 4x Cord Holes
    with Locations((0.0, 0.0, -0.1)):
        Cylinder(radius=M3_HEAD_D / 2.0, height=M3_HEAD_DEPTH + 0.1, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
    cone_h = (M3_HEAD_D - M3_CLEAR_D) / 2.0   # 1.40 mm -> 45-deg self-supporting!
    with Locations((0.0, 0.0, M3_HEAD_DEPTH)):
        Cone(
            bottom_radius=M3_HEAD_D / 2.0,
            top_radius=M3_CLEAR_D / 2.0,
            height=cone_h,
            align=(Align.CENTER, Align.CENTER, Align.MIN),
            mode=Mode.SUBTRACT,
        )
    with Locations((0.0, 0.0, M3_HEAD_DEPTH + cone_h - 0.1)):
        Cylinder(
            radius=M3_CLEAR_D / 2.0,
            height=HALF_H - M3_CAPTIVE_H - (M3_HEAD_DEPTH + cone_h) + 0.1,
            align=(Align.CENTER, Align.CENTER, Align.MIN),
            mode=Mode.SUBTRACT,
        )
    with Locations((0.0, 0.0, HALF_H - M3_CAPTIVE_H - 0.1)):
        Cylinder(
            radius=M3_CAPTIVE_D / 2.0,
            height=M3_CAPTIVE_H + 0.4,
            align=(Align.CENTER, Align.CENTER, Align.MIN),
            mode=Mode.SUBTRACT,
        )

    for hang in (0.0, 90.0, 180.0, 270.0):
        hrad = math.radians(hang)
        hx, hy = CORD_R * math.cos(hrad), CORD_R * math.sin(hrad)
        with Locations((hx, hy, -0.2)):
            Cylinder(radius=CORD_D / 2.0, height=HALF_H + 0.6, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        with Locations((hx, hy, -0.05)):
            Cone(
                bottom_radius=CORD_D / 2.0 + CORD_CHAMFER,
                top_radius=CORD_D / 2.0,
                height=CORD_CHAMFER + 0.05,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )

    # 7. Per-Pod Features (3x 120° symmetric)
    for idx, ang in enumerate(POD_ANGLES):
        pod_loc = Rot(0, 0, ang)

        # 7a. Alignment Socket at Pod Neck
        with Locations(pod_loc * Pos(ALIGN_U, 0.0, HALF_H - ALIGN_SOCK_DEPTH)):
            Cylinder(
                radius=ALIGN_SOCK_R,
                height=ALIGN_SOCK_DEPTH + 0.4,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )

        # 7b. Radial Emitter U-Notch + 45-deg optical entrance flare
        with Locations(pod_loc * Pos(NOTCH_U_START, 0.0, -0.2)):
            Box(
                R_OUT - NOTCH_U_START + 2.0,
                NOTCH_HALF_W * 2.0,
                HALF_H + 1.0,
                align=(Align.MIN, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )
        add(flare_cutters[idx], mode=Mode.SUBTRACT)

        # 7c. Split Radial 6 mm LED Upper Cradle
        with Locations(pod_loc * Pos(LED_FLANGE_U0, 0.0, HALF_H) * Rot(0, 90, 0)):
            Cylinder(
                radius=LED_FLANGE_D / 2.0,
                height=LED_FLANGE_U1 - LED_FLANGE_U0,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )
        with Locations(pod_loc * Pos(LED_FLANGE_U1 - 0.1, 0.0, HALF_H) * Rot(0, 90, 0)):
            Cylinder(
                radius=LED_BARREL_D / 2.0,
                height=LED_BARREL_U1 - LED_FLANGE_U1 + 0.2,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )

        # 7d. Upper Wiring Vestibule Relief
        with Locations(pod_loc * Pos(VESTIBULE_U0, 0.0, VESTIBULE_FLOOR_Z)):
            Box(
                LED_FLANGE_U0 - VESTIBULE_U0 + 0.1,
                VESTIBULE_W,
                HALF_H - VESTIBULE_FLOOR_Z + 0.5,
                align=(Align.MIN, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )

        # 7e. Battery Ceiling Recess + Integrated "X-Clip" Pressure Boss (prints straight up, 0 overhangs!)
        with Locations(pod_loc * Pos(CELL_U, 0.0, TOP_CELL_FLOOR_Z)):
            Cylinder(
                radius=CELL_D / 2.0,
                height=HALF_H - TOP_CELL_FLOOR_Z + 0.5,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )
        for xang in (45.0, -45.0):
            with Locations(pod_loc * Pos(CELL_U, 0.0, TOP_CELL_FLOOR_Z - 0.2) * Rot(0, 0, xang)):
                Box(
                    XCLIP_ARM_LEN,
                    XCLIP_ARM_W,
                    XCLIP_TOP_Z - TOP_CELL_FLOOR_Z + 0.2,
                    align=(Align.CENTER, Align.CENTER, Align.MIN),
                )

        # 7f. Side-Recessed SS12D00 Upper Switch Pocket (mirrored on -v cheek -> aligns with Bottom +v!)
        sw_loc = pod_loc * Pos(CHEEK_MID_U, CHEEK_MID_V, 0.0) * Rot(0, 0, CHEEK_ANG_DEG)
        with Locations(sw_loc * Pos(0.0, SW_RECESS + SW_BODY_D / 2.0, HALF_H - SW_BODY_H / 2.0)):
            Box(
                SW_BODY_L,
                SW_BODY_D,
                SW_BODY_H / 2.0 + 0.5,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )
        with Locations(sw_loc * Pos(0.0, SW_RECESS + SW_BODY_D + SW_PIN_D / 2.0 - 0.2, HALF_H - SW_BODY_H / 2.0)):
            Box(
                SW_PIN_L,
                SW_PIN_D + 0.4,
                SW_BODY_H / 2.0 + 0.5,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )
        with Locations(sw_loc * Pos(0.0, SW_RECESS / 2.0 - 0.4, HALF_H - SW_SLOT_H / 2.0)):
            Box(
                SW_SLOT_L,
                SW_RECESS + 1.6,
                SW_SLOT_H / 2.0 + 0.5,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )
        with Locations(pod_loc * Pos(51.8, -5.8, HALF_H - 2.0) * Rot(0, 0, -52.0)):
            Box(8.5, 2.4, 2.5, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

        # 7g. Blind M2 Self-Tapping Screw Pilot (mirrored to +v -> aligns with Bottom -v screw!)
        with Locations(pod_loc * Pos(SCREW_U, SCREW_V, HALF_H - SCREW_PILOT_DEPTH)):
            Cylinder(
                radius=SCREW_PILOT_D / 2.0,
                height=SCREW_PILOT_DEPTH + 0.4,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )

        # 7h. Subtle 45-deg Self-Supporting Circular Medallion V-Groove on Outer Face (use .moved() — non-mutating!)
        add(vgroove_unit.moved(pod_loc * Pos(CELL_U, 0.0, 0.0)), mode=Mode.SUBTRACT)

part = bp.part
part.label = "IonOrbit_Shell_Top_143mm"
part.color = Color(0.90, 0.95, 0.99)
