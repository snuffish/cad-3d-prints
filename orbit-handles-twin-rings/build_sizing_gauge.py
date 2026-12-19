import os
from build123d import *

# =============================================================================
# 9-Minute PETG Finger-Sizing Gauge Strip for Canted Twin Finger-Rings
# Parametric Build123d (OpenCASCADE B-Rep) — All dimensions in mm.
#
# Prints flat on Z = 0 (~4.5 g PETG, ~10 min on Bambu Lab A1) so you can test
# exact knuckle slip + double-strand Ø4.2 mm cord fit on your actual PETG roll
# before printing the full sculpted Twin Finger-Rings!
# =============================================================================

GAUGE_SIZES = [
    ("XS", 18.5),
    ("S",  19.5),
    ("M",  21.0),
    ("L",  22.5),
    ("XL", 24.0),
]
OVAL_EXTRA_Y = 1.8       # Matches exact Twin Ring oval aspect ratio (Y = X + 1.8 mm)
WALL_BETWEEN = 4.5       # Solid web between adjacent test apertures
MARGIN_Y = 5.5           # Top/bottom frame margin around largest oval (25.8 mm)
MARGIN_X = 6.0           # End margins
CARD_H = 4.2             # Rigid 4.2 mm gauge thickness
BOTTOM_CHAMFER = 0.9     # 45-deg smooth finger-entry chamfer on Z = 0
TOP_FILLET = 1.0         # Rounded top aperture edge matching full ring feel
CORD_TEST_D = 4.2        # Bonus double-cord fit test bore
TEXT_DEPTH = 0.50        # Crisp debossed top size labels


def build_sizing_gauge() -> Part:
    # Compute aperture center X coordinates sequentially from left to right
    centers_x = []
    cur_x = MARGIN_X
    for _, bx in GAUGE_SIZES:
        cx = cur_x + bx / 2.0
        centers_x.append(cx)
        cur_x += bx + WALL_BETWEEN
    # Extra tab on right end for Ø4.2 mm cord-fit test hole
    cord_x = cur_x + 4.0
    total_w = cord_x + 7.5
    max_by = max(bx + OVAL_EXTRA_Y for _, bx in GAUGE_SIZES)
    total_d = max_by + 2.0 * MARGIN_Y + 4.0   # Extra 4 mm strip at top (+Y) for size labels

    # Shift everything to center around (0, 0)
    x_offset = -total_w / 2.0
    hole_y = -2.0   # Shift ovals slightly toward -Y so labels sit cleanly above (+Y)

    with BuildPart() as bp:
        # 1. Rounded rectangular gauge body
        with BuildSketch(Plane.XY):
            RectangleRounded(total_w, total_d, radius=8.0)
        extrude(amount=CARD_H)

        # 2. Cut 5 progressive oval finger-sizing apertures + Ø4.2 mm cord test bore
        with BuildSketch(Plane.XY):
            for cx, (_, bx) in zip(centers_x, GAUGE_SIZES):
                by = bx + OVAL_EXTRA_Y
                with Locations((cx + x_offset, hole_y)):
                    Ellipse(bx / 2.0, by / 2.0)
            with Locations((cord_x + x_offset, hole_y)):
                Circle(CORD_TEST_D / 2.0)
        extrude(amount=CARD_H, mode=Mode.SUBTRACT)

        # 3. Comfort chamfers (Z=0) & fillets (Z=CARD_H) on all perimeter + aperture edges
        bot_edges = bp.edges().filter_by(lambda e: abs(e.center().Z) < 0.05)
        chamfer(bot_edges, length=BOTTOM_CHAMFER)

        top_edges = bp.edges().filter_by(lambda e: abs(e.center().Z - CARD_H) < 0.05)
        fillet(top_edges, radius=TOP_FILLET)

        # 4. Crisp debossed size labels above each oval on top face
        label_y = hole_y + max_by / 2.0 + 3.6
        with BuildSketch(Plane.XY.offset(CARD_H)):
            for cx, (lbl, bx) in zip(centers_x, GAUGE_SIZES):
                with Locations((cx + x_offset, label_y)):
                    Text(f"{lbl} {bx:g}", font_size=4.2, font_style=FontStyle.BOLD, align=(Align.CENTER, Align.CENTER))
            with Locations((cord_x + x_offset, label_y)):
                Text("4.2", font_size=3.8, font_style=FontStyle.BOLD, align=(Align.CENTER, Align.CENTER))
        extrude(amount=-TEXT_DEPTH, mode=Mode.SUBTRACT)

    result = bp.part
    result.label = "TwinRings_Sizing_Gauge_XS_XL"
    result.color = Color(0.86, 0.56, 0.18)
    return result


part = build_sizing_gauge()

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    export_step(part, os.path.join(here, "sizing_gauge_twin_rings.step"))
    export_stl(part, os.path.join(here, "sizing_gauge_twin_rings.stl"), tolerance=0.01, angular_tolerance=0.1)
    bb = part.bounding_box()
    print(f"Exported Sizing Gauge ({bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f} mm, vol={part.volume:.1f} mm^3).")
