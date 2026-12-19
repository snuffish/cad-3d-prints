import os
from build123d import *

# =============================================================================
# Combined 2-Part B-Rep Assembly: Canted Twin Finger-Ring (Right, M) +
# Seated Dual-Strand Orbit Leash & Dorsal Stopper Knot
#
# Demonstrates exact Method 1 (Flush Recessed Knot) mechanical seating:
#   - Twin Ø1.9 mm braided leash strands pass coaxially through Ø4.2 mm bore
#     with 0.17 mm radial clearance (zero collision).
#   - 45-deg tapered stopper knot seats flush on the internal knot-bay cone
#     (Y = +2.50..+3.70 mm, Z = 5.0 mm) tucked completely inside the dorsal bay.
# =============================================================================

HERE = os.path.dirname(os.path.abspath(__file__))

BORE_Z = 4.9
Y_DORSAL = 10.3
KNOT_DEPTH = 6.6
Y_KNOT_INNER = Y_DORSAL - KNOT_DEPTH   # +3.70 mm
TAPER_LEN = 1.2                        # +2.50..+3.70 mm (R=2.1 -> R=3.3 mm)
STRAND_R = 0.92                        # Ø1.84 mm braided satin orbit cord (x2)
STRAND_X = 0.98                        # Twin strands side-by-side inside Ø4.2 mm bore

ring = import_step(os.path.join(HERE, "handle_twin_rings_right.step"))
ring.label = "TwinRing_Right_M"
ring.color = Color(0.16, 0.44, 0.62)

# Model realistic seated stopper knot + twin parallel 2 mm leash strands (1 unified solid)
with BuildPart() as cord_bp:
    # 1. Stopper knot body seated flush against the 45-deg internal cone (Y = 2.50..3.68)
    #    Revolved around Axis.Y at (0, 0, BORE_Z) using Plane.XY at Z = BORE_Z
    with BuildSketch(Plane.XY.offset(BORE_Z)):
        with BuildLine():
            Line((0.0, Y_KNOT_INNER - TAPER_LEN), (0.0, Y_KNOT_INNER + 4.8))
            ThreePointArc(
                (0.0, Y_KNOT_INNER + 4.8),
                (2.45, Y_KNOT_INNER + 4.1),
                (3.15, Y_KNOT_INNER + 2.3),
            )
            Line((3.15, Y_KNOT_INNER + 2.3), (3.15, Y_KNOT_INNER - 0.15))
            # Exact 45-deg seating cone matching internal taper (r=2.1 at y=2.50 -> r=3.15 at y=3.55)
            Line((3.15, Y_KNOT_INNER - 0.15), (2.10, Y_KNOT_INNER - TAPER_LEN))
            Line((2.10, Y_KNOT_INNER - TAPER_LEN), (0.0, Y_KNOT_INNER - TAPER_LEN))
        make_face()
    revolve(axis=Axis((0.0, 0.0, BORE_Z), (0.0, 1.0, 0.0)))

    # 2. Twin braided orbit cord strands exiting cleanly through Ø4.2 bore out to palm (-Y)
    #    Plane.XZ normal is -Y, so Plane.XZ.offset(-y_start) extrudes along -Y
    for sx in (-STRAND_X, +STRAND_X):
        with BuildSketch(Plane.XZ.offset(-(Y_KNOT_INNER - 0.3))):
            with Locations((sx, BORE_Z)):
                Circle(STRAND_R)
        extrude(amount=38.0)

cord = cord_bp.part
cord.label = "OrbitLeash_DualStrand_Knot"
cord.color = Color(0.92, 0.42, 0.12)

part = Compound(children=[ring, cord])

if __name__ == "__main__":
    export_step(part, os.path.join(HERE, "twin_rings_assembly.step"))
    print("Exported twin_rings_assembly.step")
