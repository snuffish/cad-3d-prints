import math
from build123d import *

# GloFX 3-LED Ion Orbit (Scaled Ø143.25 mm) — Bottom Clamshell Half
# Exact circumference match (450.03 mm) · 50/50 Support-Free Clamshell (5.80 + 5.80 = 11.60 mm)
# Ground-Up Wire-Free 3-Pod Architecture · Print flat on Z = 0 (outer bottom face down) in Clear Translucent PETG.

DISC_OD = 143.25              # Exact match to led-orbit-spinner & led-orbit-spinner-aero-tri (C = 450.03 mm)
R_OUT = DISC_OD / 2.0         # 71.625 mm
RIM_W = 6.425                 # Sleek 6.4 mm solid light-pipe outer hoop (4.5% of OD — exact Ion Orbit ratio)
R_IN_RING = R_OUT - RIM_W     # 65.20 mm
HALF_H = 5.80                 # 50/50 split plane at Z = 5.80 mm (total assembled height = 11.60 mm)
RING_BEVEL = 1.00             # 45-deg outer-face bevel on hoop & hub (0 overhangs)
OUTER_BEVEL = 1.60            # 45-deg faceted crystal outer-face bevel on the 3 diamond pods

# 3 Iconic Straight-Sided Faceted Diamond / Kite Pods at 90°, 210°, 330° (exact GloFX crystal geometry)
POD_ANGLES = (90.0, 210.0, 330.0)
POD_NECK_U, POD_NECK_V = 14.5, 9.2
POD_SHOULDER_U, POD_SHOULDER_V = 41.5, 24.4   # 48.8 mm widest crisp diamond shoulder
POD_TIP_U, POD_TIP_V = 68.5, 9.4              # straight crystal taper cleanly into outer light-pipe hoop

# Outer Rim Castellated Lap-Joint Interlock Tabs (male on bottom half at 30°, 150°, 270°)
LOCK_ANGLES = (30.0, 150.0, 270.0)
LOCK_ARC_DEG = 42.0           # central 42° stepped tongue on outer half of ring thickness
LOCK_R_IN = 68.40             # outer 3.225 mm radial half steps up cleanly
LOCK_TAB_H = 1.40             # rises from Z = 5.80 to Z = 7.20 mm (mating recess has 0.15 mm PETG clearance)

# Central Hub ("Never Lose a Screw" M3 Hex Nut + 4 Chamfered Cord Holes)
HUB_R = 17.20                 # Ø34.4 mm central hub (24.0% of OD — exact GloFX proportion)
M3_CLEAR_D = 3.40
M3_NUT_AF = 5.65              # ISO M3 hex nut (5.5 mm AF) + 0.15 mm PETG clearance
M3_NUT_DEPTH = 2.60           # flush bottom pocket; tightening from top pulls nut into 3.2 mm solid shoulder
CORD_R = 9.50                 # 4 cord holes around central M3 (19 mm torque arm for explosive pull response)
CORD_D = 3.20                 # passes 1.5–2.0 mm satin or braided cord cleanly
CORD_CHAMFER = 1.20           # 45-deg bell-mouth anti-fray chamfer on outer face

# 3 Self-Centering Conical Alignment Pins at Pod Necks (u = 22.8 mm)
ALIGN_U = 22.8
ALIGN_PIN_R = 1.80            # Ø3.6 mm base tapered to Ø2.6 mm tip
ALIGN_PIN_H = 1.00

# 3x CR2032 Coin Cell Pockets (centered in each diamond pod, 0.000 mm COM!)
CELL_U = 37.50
CELL_D = 20.60
CELL_FLOOR_Z = 1.60           # 4.20 mm pocket depth (3.2 mm cell + 0.1 mm copper tape + 0.9 mm wire room)
PRY_NOTCH_R = 1.60

# 3x Radial Outward-Firing 6 mm (or 5 mm) LED Cradles + Rim U-Notches
NOTCH_U_START = 63.00         # outer rim completely open for LED dome + light-pipe side coupling
NOTCH_HALF_W = 3.80           # 7.6 mm U-notch (0.8 mm gap from Ø6.0 mm LED to translucent ring end-faces!)
LED_FLANGE_U0 = 61.80         # 1.2 mm wide flange seat (u = 61.8..63.0 -> dome tip at r = 70.6 mm, 1.0 mm inset!)
LED_FLANGE_U1 = 63.00
LED_FLANGE_D = 7.40           # split cylinder centered on Z = HALF_H (leaves 2.10 mm solid wall!)
LED_BARREL_U1 = 66.20
LED_BARREL_D = 6.30           # split cylinder centered on Z = HALF_H (leaves 2.65 mm solid wall!)
VESTIBULE_U0 = 47.00
VESTIBULE_W = 7.60
VESTIBULE_FLOOR_Z = 2.40      # generous wiring bay behind LED flange

# 3x Side-Recessed SS12D00 Slide Switches (mounted sideways along straight +v crystal cheek, centered on Z = HALF_H)
CHEEK_FRAC = 0.37                                     # centers switch cleanly at u = 51.5 mm between cell & rim
CHEEK_MID_U = POD_SHOULDER_U + CHEEK_FRAC * (POD_TIP_U - POD_SHOULDER_U)   # 51.49 mm
CHEEK_MID_V = POD_SHOULDER_V + CHEEK_FRAC * (POD_TIP_V - POD_SHOULDER_V)   # 18.85 mm
CHEEK_ANG_DEG = math.degrees(math.atan2(POD_TIP_V - POD_SHOULDER_V, POD_TIP_U - POD_SHOULDER_U))
SW_RECESS = 2.20              # switch outer wall sits 2.2 mm inward from cheek (lever projects 1.8 mm into window)
SW_BODY_L = 9.00              # length along cheek
SW_BODY_D = 4.00              # depth inward from cheek
SW_BODY_H = 4.00              # Z thickness (2.0 mm in each half -> 3.8 mm solid wall above & below!)
SW_PIN_D = 2.80               # pin well inward behind switch body
SW_PIN_L = 7.60
SW_SLOT_L = 5.40              # lever travel slot through 2.2 mm cheek wall
SW_SLOT_H = 2.40              # 1.2 mm in each half

# 3x Hidden Underside M2x8 Clamp Screws (on -v flank opposite switch)
SCREW_U = 50.50
SCREW_V = -11.20
SCREW_CLEAR_D = 2.40
SCREW_HEAD_D = 4.60
SCREW_HEAD_H = 1.60

# Subtle 45-deg Self-Supporting Circular Medallion V-Groove on Outer Pod Face (echoing GloFX motif)
MEDALLION_R = 11.60
MEDALLION_HALF_W = 0.60       # 1.2 mm wide x 0.6 mm deep 45-deg V-groove (0 flat overhang!)


def make_pod_solid(ang_deg: float) -> Solid:
    """Single crisp straight-flanked diamond pod with 45-deg crystal bevel on Z = 0..OUTER_BEVEL."""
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
    """Self-supporting 45-deg triangular V-groove cutter starting at Z = -0.05 up to Z = half_w."""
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


# Pre-build reusable solids outside main BuildPart so no temporary sketches leak into bp
pod_solids = [make_pod_solid(ang) for ang in POD_ANGLES]
lock_tabs = [
    make_arc_ring_solid(LOCK_R_IN, R_OUT, la - LOCK_ARC_DEG / 2.0, la + LOCK_ARC_DEG / 2.0, HALF_H, LOCK_TAB_H)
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

    # 2. Central Hub Boss (analytic revolve with 1.0 mm x 45° outer-face bevel)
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

    # 3. Add 3 Faceted Diamond Pods
    for ps in pod_solids:
        add(ps)

    # 4. Trim any pod tip protrusion cleanly to exact Ø143.25 mm outer cylinder
    with BuildSketch(Plane.XY.offset(-0.5)):
        Circle(R_OUT + 10.0)
        Circle(R_OUT, mode=Mode.SUBTRACT)
    extrude(amount=HALF_H + 2.0, mode=Mode.SUBTRACT)

    # 5. Castellated Interlocking Rim Tongues (3x stepped tabs at 30°, 150°, 270°)
    for tab in lock_tabs:
        add(tab)

    # 6. 3x Self-Centering Conical Alignment Pins at Pod Necks
    for ang in POD_ANGLES:
        rad = math.radians(ang)
        px, py = ALIGN_U * math.cos(rad), ALIGN_U * math.sin(rad)
        with Locations((px, py, HALF_H)):
            Cone(
                bottom_radius=ALIGN_PIN_R,
                top_radius=ALIGN_PIN_R - 0.50,
                height=ALIGN_PIN_H,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
            )

    # 7. Central Hub: M3 Through-Bore + Bottom Flush M3 Hex Nut Pocket + 4x Chamfered Cord Holes
    with Locations((0.0, 0.0, -0.2)):
        Cylinder(radius=M3_CLEAR_D / 2.0, height=HALF_H + 0.6, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
    with BuildSketch(Plane.XY.offset(-0.1)):
        RegularPolygon(radius=M3_NUT_AF / 2.0, side_count=6, major_radius=False)
    extrude(amount=M3_NUT_DEPTH + 0.1, mode=Mode.SUBTRACT)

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

    # 8. Per-Pod Features (3x 120° identical -> exact 0.000 mm COM!)
    for idx, ang in enumerate(POD_ANGLES):
        pod_loc = Rot(0, 0, ang)

        # 8a. Radial Emitter U-Notch breaking outer rim + optical entrance flare
        with Locations(pod_loc * Pos(NOTCH_U_START, 0.0, -0.2)):
            Box(
                R_OUT - NOTCH_U_START + 2.0,
                NOTCH_HALF_W * 2.0,
                HALF_H + 1.0,
                align=(Align.MIN, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )
        add(flare_cutters[idx], mode=Mode.SUBTRACT)

        # 8b. Split Radial 6 mm LED Cradle (centered horizontally on Z = HALF_H, zero overhangs!)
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

        # 8c. LED Wiring Vestibule (u = 47.0 .. 61.85, open to split plane)
        with Locations(pod_loc * Pos(VESTIBULE_U0, 0.0, VESTIBULE_FLOOR_Z)):
            Box(
                LED_FLANGE_U0 - VESTIBULE_U0 + 0.1,
                VESTIBULE_W,
                HALF_H - VESTIBULE_FLOOR_Z + 0.5,
                align=(Align.MIN, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )

        # 8d. CR2032 Coin Cell Bay (u = 37.5, Ø20.6 x 4.2 mm deep) + Inner Fingernail Pry Notch
        with Locations(pod_loc * Pos(CELL_U, 0.0, CELL_FLOOR_Z)):
            Cylinder(
                radius=CELL_D / 2.0,
                height=HALF_H - CELL_FLOOR_Z + 0.5,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )
        with Locations(pod_loc * Pos(CELL_U - CELL_D / 2.0 - 0.2, 0.0, CELL_FLOOR_Z)):
            Cylinder(
                radius=PRY_NOTCH_R,
                height=HALF_H - CELL_FLOOR_Z + 0.5,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )

        # 8e. Side-Recessed SS12D00 Slide Switch on +v Cheek (centered on Z = HALF_H -> 0 overhangs!)
        sw_loc = pod_loc * Pos(CHEEK_MID_U, CHEEK_MID_V, 0.0) * Rot(0, 0, CHEEK_ANG_DEG)
        with Locations(sw_loc * Pos(0.0, -(SW_RECESS + SW_BODY_D / 2.0), HALF_H - SW_BODY_H / 2.0)):
            Box(
                SW_BODY_L,
                SW_BODY_D,
                SW_BODY_H / 2.0 + 0.5,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )
        with Locations(sw_loc * Pos(0.0, -(SW_RECESS + SW_BODY_D + SW_PIN_D / 2.0 - 0.2), HALF_H - SW_BODY_H / 2.0)):
            Box(
                SW_PIN_L,
                SW_PIN_D + 0.4,
                SW_BODY_H / 2.0 + 0.5,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )
        with Locations(sw_loc * Pos(0.0, -SW_RECESS / 2.0 + 0.4, HALF_H - SW_SLOT_H / 2.0)):
            Box(
                SW_SLOT_L,
                SW_RECESS + 1.6,
                SW_SLOT_H / 2.0 + 0.5,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )
        # Short cathode channel from LED vestibule to switch pin well
        with Locations(pod_loc * Pos(51.8, 5.8, HALF_H - 2.0) * Rot(0, 0, 52.0)):
            Box(8.5, 2.4, 2.5, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        # Return (-) 30 AWG wire groove aimed radially into CR2032 center (perpendicular entry -> zero slivers!)
        with Locations(pod_loc * Pos(44.2, 8.8, CELL_FLOOR_Z) * Rot(0, 0, 53.0)):
            Box(8.6, 2.2, HALF_H - CELL_FLOOR_Z + 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

        # 8f. Hidden Underside M2x8 Clamp Screw (on -v flank, 45-deg self-supporting counterbore cone)
        with Locations(pod_loc * Pos(SCREW_U, SCREW_V, -0.2)):
            Cylinder(
                radius=SCREW_CLEAR_D / 2.0,
                height=HALF_H + 0.6,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )
            Cylinder(
                radius=SCREW_HEAD_D / 2.0,
                height=SCREW_HEAD_H + 0.2,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )
        with Locations(pod_loc * Pos(SCREW_U, SCREW_V, SCREW_HEAD_H)):
            Cone(
                bottom_radius=SCREW_HEAD_D / 2.0,
                top_radius=SCREW_CLEAR_D / 2.0,
                height=(SCREW_HEAD_D - SCREW_CLEAR_D) / 2.0,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )

        # 8g. Subtle 45-deg Self-Supporting Circular Medallion V-Groove on Outer Face (use .moved() — non-mutating!)
        add(vgroove_unit.moved(pod_loc * Pos(CELL_U, 0.0, 0.0)), mode=Mode.SUBTRACT)

part = bp.part
part.label = "IonOrbit_Shell_Bottom_143mm"
part.color = Color(0.84, 0.91, 0.96)
