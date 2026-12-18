import math
from build123d import *

HANDLE_LEN = 52.0
HANDLE_R_END = 7.0
HANDLE_R_WAIST = 6.2
HANDLE_FLAT_Z = 4.6      # wider flat print-bed base so underside is <= 45 deg overhang
HOLE_D = 4.2
KNOT_D = 7.4
KNOT_DEPTH = 3.8

half_l = HANDLE_LEN / 2.0
domed_l = half_l - 7.0

with BuildPart() as handle_bp:
    with BuildSketch(Plane.XY.offset(HANDLE_FLAT_Z)):
        with BuildLine():
            Line((-half_l, 0.0), (half_l, 0.0))
            ThreePointArc(
                (half_l, 0.0),
                (domed_l + 5.0, HANDLE_R_END * 0.72),
                (domed_l, HANDLE_R_END),
            )
            Spline(
                (domed_l, HANDLE_R_END),
                (domed_l * 0.5, HANDLE_R_WAIST + 0.35),
                (0.0, HANDLE_R_WAIST),
                (-domed_l * 0.5, HANDLE_R_WAIST + 0.35),
                (-domed_l, HANDLE_R_END),
            )
            ThreePointArc(
                (-domed_l, HANDLE_R_END),
                (-domed_l - 5.0, HANDLE_R_END * 0.72),
                (-half_l, 0.0),
            )
        make_face()
    revolve(axis=Axis.X.located(Pos(0, 0, HANDLE_FLAT_Z)))

    with Locations((0.0, 0.0, -10.0)):
        Box(HANDLE_LEN + 4.0, HANDLE_R_END * 3.0, 10.0, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

    with Locations((0.0, 0.0, 0.0)):
        Cylinder(radius=HOLE_D / 2.0, height=HANDLE_FLAT_Z + HANDLE_R_END + 2.0, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        Cone(bottom_radius=HOLE_D / 2.0 + 1.2, top_radius=HOLE_D / 2.0, height=1.3, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

    top_z = HANDLE_FLAT_Z + HANDLE_R_WAIST
    with Locations((0.0, 0.0, top_z - KNOT_DEPTH)):
        Cylinder(radius=KNOT_D / 2.0, height=KNOT_DEPTH + 1.0, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        Cone(bottom_radius=HOLE_D / 2.0, top_radius=KNOT_D / 2.0, height=1.6, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

part = handle_bp.part
part.label = "Spinner_Handle_Remake"
part.color = Color(0.55, 0.35, 0.20)
