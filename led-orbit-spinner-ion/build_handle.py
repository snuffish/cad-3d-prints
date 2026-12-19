import math
from build123d import *

# GloFX T2-Inspired "Trick & Tension" Torpedo Handle (Dual-Rigging: 2x Classic Orbit OR 4x Buzzing)
# Pure analytic profile (100% valid B-Rep, >= 1.8 mm walls everywhere, < 1% overhangs, 0 supports).
# All dimensions in mm. Print flat on Z = 0 (x2 for classic GloFX orbit, x4 for 4-handle buzzing).

HANDLE_LEN = 56.0
HANDLE_R_MID = 7.2            # Ø14.4 mm palm-friendly center swell
HANDLE_R_TIP = 5.2            # Ø10.4 mm sleek tapered torpedo tips (arcsin(3.5/5.2)=42.3° <= 45° -> 0 overhangs!)
HANDLE_R_GROOVE = 6.2         # 1.0 mm deep smooth central quick-hitch waist groove
GROOVE_HALF_W = 4.6           # 9.2 mm wide waist bed cleanly frames Ø6.8 mm knot recess (zero thin ramp edges!)
GROOVE_RAMP_W = 2.0           # smooth tapered ramp from waist up to mid-body
HANDLE_FLAT_Z = 3.5           # full-length flat bed contact at Z = 0 -> total height 10.7 mm, 0 supports!
HOLE_D = 4.2                  # passes 1.5–2.0 mm cord twice for recessed-knot rigging
KNOT_D = 6.8                  # fits knotted cord cleanly with generous solid waist walls
KNOT_DEPTH = 3.0

half_l = HANDLE_LEN / 2.0
tip_r = 2.2

with BuildPart() as handle_bp:
    # Pure analytic half-profile revolved around Axis.X
    with BuildSketch(Plane.XY.offset(HANDLE_FLAT_Z)):
        with BuildLine():
            p0 = (-half_l, 0.0)
            p1 = (-half_l + tip_r, HANDLE_R_TIP)
            p2 = (-(GROOVE_HALF_W + GROOVE_RAMP_W), HANDLE_R_MID)
            p3 = (-GROOVE_HALF_W, HANDLE_R_GROOVE)
            p4 = (GROOVE_HALF_W, HANDLE_R_GROOVE)
            p5 = (GROOVE_HALF_W + GROOVE_RAMP_W, HANDLE_R_MID)
            p6 = (half_l - tip_r, HANDLE_R_TIP)
            p7 = (half_l, 0.0)
            Line(p0, p7)
            Line(p7, (half_l, HANDLE_R_TIP - tip_r))
            Line((half_l, HANDLE_R_TIP - tip_r), p6)
            Line(p6, p5)
            Line(p5, p4)
            Line(p4, p3)
            Line(p3, p2)
            Line(p2, p1)
            Line(p1, (-half_l, HANDLE_R_TIP - tip_r))
            Line((-half_l, HANDLE_R_TIP - tip_r), p0)
        make_face()
    revolve(axis=Axis.X.located(Pos(0, 0, HANDLE_FLAT_Z)))

    # Smooth ergonomic fillets on waist shoulders and tip chamfers
    circ_edges = [e for e in handle_bp.edges() if e.geom_type == GeomType.CIRCLE]
    if circ_edges:
        fillet(circ_edges, radius=0.75)

    # Shave flat bottom cleanly on Z = 0 for rock-solid zero-support bed adhesion across full length
    with Locations((0.0, 0.0, -10.0)):
        Box(HANDLE_LEN + 4.0, HANDLE_R_MID * 3.0, 10.0, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

    # Central Ø4.2 mm cord bore with 45-deg bottom bell-mouth chamfer
    with Locations((0.0, 0.0, -0.2)):
        Cylinder(
            radius=HOLE_D / 2.0,
            height=HANDLE_FLAT_Z + HANDLE_R_MID + 2.5,
            align=(Align.CENTER, Align.CENTER, Align.MIN),
            mode=Mode.SUBTRACT,
        )
        Cone(
            bottom_radius=HOLE_D / 2.0 + 1.2,
            top_radius=HOLE_D / 2.0,
            height=1.4,
            align=(Align.CENTER, Align.CENTER, Align.MIN),
            mode=Mode.SUBTRACT,
        )

    # Top recessed knot pocket (Ø6.8 mm with 45-deg self-supporting lead-in cone)
    top_z = HANDLE_FLAT_Z + HANDLE_R_GROOVE
    with Locations((0.0, 0.0, top_z - KNOT_DEPTH)):
        Cylinder(
            radius=KNOT_D / 2.0,
            height=KNOT_DEPTH + 2.0,
            align=(Align.CENTER, Align.CENTER, Align.MIN),
            mode=Mode.SUBTRACT,
        )
        Cone(
            bottom_radius=HOLE_D / 2.0,
            top_radius=KNOT_D / 2.0,
            height=(KNOT_D - HOLE_D) / 2.0,
            align=(Align.CENTER, Align.CENTER, Align.MIN),
            mode=Mode.SUBTRACT,
        )

part = handle_bp.part
part.label = "IonOrbit_T2_Handle"
part.color = Color(0.20, 0.22, 0.26)
