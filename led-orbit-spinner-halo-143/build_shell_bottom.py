import math
from build123d import *

# Featherweight Ø143.25 Dual-Ring Halo LED Orbit Spinner — Bottom Clamshell Half
# Engineered for FULL Ø143.25 mm sweeping visual trails at <50% the mass & ~2.5x lower inertia vs Ø143 Ion Orbit!
#   - Open-Spoke Featherweight Halo: 3.40 mm solid concentric Clear PETG fiber-optic perimeter ring
#   - Dual-Ring Multi-Side Optics (6x 6mm/5mm RGB LEDs):
#       * Ring 1 (Outer Equator, Ø143.25 mm): 3x outward-firing radial LEDs in open-equator U-notches
#         -> blazes straight out the "front" equator edge AND pipes 360° light into both sides of the clear hoop
#       * Ring 2 (Mid-Radius, Ø96.0 mm): 3x horizontal LEDs inside symmetric 0.80 mm dual-face jewel diffusers
#         -> illuminates BOTH Top & Bottom flat faces identically 50/50 during swirls!
#   - Center-Loaded 3x CR2032 Hub (r = 23.2 mm -> 2.6x lower battery inertia vs Ion r = 37.5 mm)
#   - 3x Independent Stagger-Switchable Pods (3x SS12D00, zero wires crossing central M3/cord hub)
#   - 50/50 Support-Free Clamshell (5.00 + 5.00 = 10.00 mm) · Print flat on Z = 0 in Clear Translucent PETG.

DISC_OD = 143.25              # Exact match to Ion & Classic Ø143.25 mm (450.03 mm circumference)
R_OUT = DISC_OD / 2.0         # 71.625 mm
RIM_W = 3.40                  # Razor-slim 3.40 mm solid concentric Clear PETG light-pipe halo (5 walls = 100% solid!)
R_IN_RING = R_OUT - RIM_W     # 68.225 mm
HALF_H = 5.00                 # 50/50 split plane at Z = 5.00 mm (sleek 10.00 mm total assembled height)
BEVEL = 0.90                  # 45° self-supporting outer-face crystal bevel (0% overhangs, 1.60 mm rim bed contact)

# 3-Way Exact C3 Symmetry (maps onto itself cleanly under Rot(0, 180, 0) clamshell flip!)
POD_ANGLES = (90.0, 210.0, 330.0)       # 3x CR2032 lobes + 3x slim aero spokes + 6x Dual-Ring LEDs
VALLEY_ANGLES = (30.0, 150.0, 270.0)    # 3x switches, 3x M2 screws, 3x alignment pins, 3x rim interlock tabs

# Outer Rim Castellated Lap-Joint Interlock Tabs (male on bottom half at 30°, 150°, 270°)
LOCK_ARC_DEG = 24.0
LOCK_R_IN = R_OUT - RIM_W / 2.0         # 69.925 mm (outer 1.70 mm radial half steps up cleanly)
LOCK_TAB_H = 0.90                       # Z = 5.00..5.90 mm (mating top recess has 0.15 mm PETG clearance)

# Compact Center-Loaded Tri-Lobe Hub (all heavy parts packed inside r < 35 mm!)
HUB_CORE_R = 23.80                      # encloses central M3 + 4 cord holes + 3x M2 clamp screws
M3_CLEAR_D = 3.40
M3_NUT_AF = 5.65                        # ISO M3 hex nut (5.5 mm AF) + 0.15 mm PETG clearance
M3_NUT_DEPTH = 2.40                     # flush underside pocket; 2.60 mm solid shoulder above nut
CORD_R = 8.40                           # 4x cord holes (16.8 mm torque arm for snappy zero-strain spin-up)
CORD_ANGLES = (45.0, 135.0, 225.0, 315.0)
CORD_D = 3.20                           # passes 1.2–2.0 mm smooth satin or braided cord cleanly
CORD_CHAMFER = 0.90                     # 45° anti-fray bell-mouth chamfer on Z = 0 face

# 3x Center-Loaded CR2032 Coin Cell Lobes (90°, 210°, 330° at r = 23.2 mm)
CELL_U = 23.20                          # inner edge 12.90 mm (2.9 mm wall to cord holes!), outer edge 33.50 mm
CELL_LOBE_R = 12.20                     # 1.90 mm solid cylindrical PETG retaining wall around Ø20.6 mm pocket
CELL_D = 20.60
CELL_FLOOR_Z = 1.25                     # 3.75 mm pocket depth below split plane (3.2 cell + 0.1 tape + 0.45 anode)
PRY_NOTCH_R = 1.50                      # semi-circular cell removal pry notch on -v side of pocket

# 3x Valley Switch & Screw Bosses (30°, 150°, 270°)
SW_R = 25.80                            # upright SS12D00 centered tangentially at r = 25.8 mm
SW_BOSS_TANG = 12.40                    # 1.70 mm solid walls around 9.0 mm switch body
SW_BOSS_RAD_OUT = 29.80                 # 2.00 mm solid outer wall beyond switch outer face (27.80 mm)
SW_BODY_L = 9.00                        # tangential length
SW_BODY_W = 4.00                        # radial depth
SW_BODY_FLOOR_Z = 2.90                  # body spans Z_asm = 2.90..6.70 mm -> 4 mm lever pokes 0.70 mm proud on top!
SW_PIN_L = 7.40
SW_PIN_W = 2.20
SW_PIN_FLOOR_Z = 1.25                   # 1.65 mm deep soldering pin well (1.25 mm solid floor beneath)

# 3x Hidden Underside M2x6 Clamp Screws (30°, 150°, 270° at r = 17.5 mm)
SCREW_R = 17.50
SCREW_CLEAR_D = 2.40
SCREW_HEAD_D = 4.60
SCREW_HEAD_H = 1.40                     # self-supporting 45° cone above countersink

# 3x Conical Self-Centering Alignment Pins (outboard valley lugs at 30°, 150°, 270°, r = 31.2 mm)
ALIGN_R = 31.20
ALIGN_LUG_R = 2.80                      # Ø5.6 mm lug cleanly fused to switch boss outer wall (29.8 mm)
ALIGN_PIN_R = 1.50                      # Ø3.0 mm base tapering to Ø2.0 mm tip
ALIGN_PIN_H = 0.90

# 3x Slim Hollow Aero Spokes (90°, 210°, 330° bridging center battery lobes to Ø143.25 mm outer halo)
SPOKE_U0 = 32.00
SPOKE_U1 = 69.80
SPOKE_HALF_W = 3.20                     # 6.40 mm slim aero spoke (2.00 mm solid side walls around 2.40 mm wire trough)
WIRE_CH_W = 2.40                        # internal 30 AWG wire conduit (2.4 x 3.2 mm assembled)
WIRE_CH_FLOOR_Z = 3.40                  # 1.60 mm deep in each half -> 3.40 mm solid spoke skin!

# Ring 2 — 3x Mid-Radius BOTH-SIDES Optical Jewel Pods (centered at u = 48.0 mm -> Ø96.0 mm inner glow ring!)
MID_POD_U0, MID_POD_U1 = 38.00, 54.50
MID_POD_FLAT_U0, MID_POD_FLAT_U1 = 41.20, 50.60
MID_POD_HALF_W = 5.60                   # 11.20 mm wide faceted aero pod (1.90 mm side walls around Ø7.4 mm flange!)
MID_VEST_U0 = 39.20
MID_VEST_W = 4.20
MID_VEST_FLOOR_Z = 2.40
MID_FLANGE_U0, MID_FLANGE_U1 = 41.80, 43.00
MID_FLANGE_D = 7.40                     # centered on Z = HALF_H -> 1.30 mm solid Clear PETG top & bottom!
MID_BARREL_U1 = 45.40
MID_BARREL_D = 6.30                     # centered on Z = HALF_H -> 1.85 mm solid Clear PETG top & bottom!
MID_CHAMBER_U = 48.00                   # optical diffuser chamber centered right over glowing 6 mm LED dome!
MID_CHAMBER_D = 7.40
MID_CHAMBER_FLOOR_Z = 1.60              # 0.80 mm frosted diffuser above 0.80 mm outer 45° jewel crater!
MID_JEWEL_OUTER_D = 8.20                # 45° faceted optical jewel crater on BOTH Top & Bottom outer faces!
MID_JEWEL_INNER_D = 6.60                # Δr = 0.80, ΔZ = 0.80 -> exact 45° self-supporting bevel, 0 supports!
MID_JEWEL_DEPTH = 0.80                  # leaves 1.60 - 0.80 = 0.80 mm luminous Clear PETG window on BOTH sides!

# Ring 1 — 3x Outer Rim Equator ("Front" Edge) LED Pods (blazes out Ø143.25 mm edge + pipes 360° halo!)
RIM_POD_U0, RIM_POD_FLAT_U0, RIM_POD_FLAT_U1 = 58.20, 60.80, 69.20
RIM_POD_HALF_W = 5.40                   # 10.80 mm wide rim micro-boss (1.70 mm side walls around Ø7.4 mm flange!)
RIM_VEST_U0 = 58.80
RIM_VEST_W = 4.20
RIM_VEST_FLOOR_Z = 2.40
RIM_FLANGE_U0, RIM_FLANGE_U1 = 61.20, 62.40
RIM_FLANGE_D = 7.40                     # 1.30 mm solid Clear PETG above & below!
RIM_BARREL_U1 = 65.20
RIM_BARREL_D = 6.30                     # 1.85 mm solid Clear PETG above & below!
NOTCH_U_START = 65.20                   # completely open equator U-notch so LED dome blazes straight out "front" edge!
NOTCH_HALF_W = 3.60                     # 7.20 mm opening (0.60 mm optical gap to both cut ends of Clear PETG halo ring!)


def make_beveled_polygon(pts_fn, z_h: float, bevel: float, ang_deg: float) -> Solid:
    """Create a 45°-beveled prism on Z = 0..z_h rotated around Z by ang_deg."""
    with BuildPart() as p:
        with BuildSketch(Plane.XY):
            Polygon(*pts_fn(bevel), align=None)
        with BuildSketch(Plane.XY.offset(bevel)):
            Polygon(*pts_fn(0.0), align=None)
        loft(ruled=True)
        with BuildSketch(Plane.XY.offset(bevel)):
            Polygon(*pts_fn(0.0), align=None)
        extrude(amount=z_h - bevel)
    return p.part.rotate(Axis.Z, ang_deg)


def make_beveled_cyl(r: float, z_h: float, bevel: float, x: float = 0.0, y: float = 0.0) -> Solid:
    """Cylinder with exact 45° bottom bevel on Z = 0..bevel."""
    with BuildPart() as p:
        with BuildSketch(Plane.XY):
            with Locations((x, y)):
                Circle(r - bevel)
        with BuildSketch(Plane.XY.offset(bevel)):
            with Locations((x, y)):
                Circle(r)
        loft(ruled=True)
        with BuildSketch(Plane.XY.offset(bevel)):
            with Locations((x, y)):
                Circle(r)
        extrude(amount=z_h - bevel)
    return p.part


def make_arc_ring(r_in: float, r_out: float, a0_deg: float, a1_deg: float, z0: float, h: float) -> Solid:
    a0, a1 = math.radians(a0_deg), math.radians(a1_deg)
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


# 1. Outer Slim Fiber-Optic Clear PETG Halo Ring (3.40 mm wide x 5.00 mm half-height, 45° inner/outer bevels)
with BuildPart() as ring_bp:
    with BuildSketch(Plane.XZ):
        with BuildLine():
            Polyline(
                (R_IN_RING + BEVEL, 0.0),
                (R_OUT - BEVEL, 0.0),
                (R_OUT, BEVEL),
                (R_OUT, HALF_H),
                (R_IN_RING, HALF_H),
                (R_IN_RING, BEVEL),
                close=True,
            )
        make_face()
    revolve(axis=Axis.Z)

part = ring_bp.part

# 2. Compact Center-Loaded Tri-Lobe Hub (Center core + 3x CR2032 lobes + 3x valley switch bosses + 3x alignment lugs)
part = part + make_beveled_cyl(HUB_CORE_R, HALF_H, BEVEL)

for ang in POD_ANGLES:
    rad = math.radians(ang)
    cx, cy = CELL_U * math.cos(rad), CELL_U * math.sin(rad)
    part = part + make_beveled_cyl(CELL_LOBE_R, HALF_H, BEVEL, cx, cy)

    # Slim hollow aero spoke
    def spoke_pts(ins: float):
        hw = SPOKE_HALF_W - ins
        return [
            (SPOKE_U0, hw),
            (SPOKE_U1, hw),
            (SPOKE_U1, -hw),
            (SPOKE_U0, -hw),
        ]
    part = part + make_beveled_polygon(spoke_pts, HALF_H, BEVEL, ang)

    # Mid-Radius BOTH-SIDES Optical Jewel Pod (faceted aero lozenge)
    def mid_pod_pts(ins: float):
        sw = SPOKE_HALF_W - ins
        mw = MID_POD_HALF_W - ins
        return [
            (MID_POD_U0, sw),
            (MID_POD_FLAT_U0, mw),
            (MID_POD_FLAT_U1, mw),
            (MID_POD_U1, sw),
            (MID_POD_U1, -sw),
            (MID_POD_FLAT_U1, -mw),
            (MID_POD_FLAT_U0, -mw),
            (MID_POD_U0, -sw),
        ]
    part = part + make_beveled_polygon(mid_pod_pts, HALF_H, BEVEL, ang)

    # Outer Rim Equator LED Micro-Boss
    def rim_pod_pts(ins: float):
        sw = SPOKE_HALF_W - ins
        rw = RIM_POD_HALF_W - ins
        return [
            (RIM_POD_U0, sw),
            (RIM_POD_FLAT_U0, rw),
            (RIM_POD_FLAT_U1, rw),
            (RIM_POD_FLAT_U1, -rw),
            (RIM_POD_FLAT_U0, -rw),
            (RIM_POD_U0, -sw),
        ]
    part = part + make_beveled_polygon(rim_pod_pts, HALF_H, BEVEL, ang)

# 3x Valley Switch Bosses + Outboard Conical Alignment Lugs + Rim Interlock Tabs (30°, 150°, 270°)
for ang in VALLEY_ANGLES:
    def sw_boss_pts(ins: float):
        hw = SW_BOSS_TANG / 2.0 - ins
        ro = SW_BOSS_RAD_OUT - ins
        return [
            (15.0, hw),
            (ro, hw),
            (ro, -hw),
            (15.0, -hw),
        ]
    part = part + make_beveled_polygon(sw_boss_pts, HALF_H, BEVEL, ang)

    rad = math.radians(ang)
    ax, ay = ALIGN_R * math.cos(rad), ALIGN_R * math.sin(rad)
    part = part + make_beveled_cyl(ALIGN_LUG_R, HALF_H, BEVEL, ax, ay)

    # Conical self-centering alignment pin on split plane
    with BuildPart() as pin_bp:
        with Locations((ax, ay, HALF_H)):
            Cone(
                bottom_radius=ALIGN_PIN_R,
                top_radius=ALIGN_PIN_R - 0.50,
                height=ALIGN_PIN_H,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
            )
    part = part + pin_bp.part

    # Outer Rim Castellated Lap-Joint Tab (male on bottom shell)
    part = part + make_arc_ring(
        LOCK_R_IN, R_OUT, ang - LOCK_ARC_DEG / 2.0, ang + LOCK_ARC_DEG / 2.0, HALF_H, LOCK_TAB_H
    )

# =============================================================================
# SUBTRACTIVE CAVITIES & OPTICAL FEATURES
# =============================================================================
with BuildPart() as cuts:
    # A. Central M3 Clear Bore + Flush Underside Hex Nut Pocket
    with Locations((0, 0, 0)):
        Cylinder(M3_CLEAR_D / 2.0, HALF_H + 4.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
    with BuildSketch(Plane.XY):
        RegularPolygon(radius=M3_NUT_AF / 2.0, side_count=6, major_radius=False)
    extrude(amount=M3_NUT_DEPTH)

    # B. 4x Chamfered Cord Holes at 45°, 135°, 225°, 315°
    for ang in CORD_ANGLES:
        rad = math.radians(ang)
        cx, cy = CORD_R * math.cos(rad), CORD_R * math.sin(rad)
        with Locations((cx, cy, 0)):
            Cylinder(CORD_D / 2.0, HALF_H + 4.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
            Cone(
                bottom_radius=CORD_D / 2.0 + CORD_CHAMFER,
                top_radius=CORD_D / 2.0,
                height=CORD_CHAMFER,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
            )

    # C. 3x Pod Cavities (CR2032, Spoke Wire Conduit, Mid-Ring Jewel LED, Outer Rim Equator LED)
    for ang in POD_ANGLES:
        rad = math.radians(ang)
        pl = Plane.XY.rotated((0, 0, ang))

        # 1) CR2032 Coin Cell Pocket + Pry Notch
        cx, cy = CELL_U * math.cos(rad), CELL_U * math.sin(rad)
        with Locations((cx, cy, CELL_FLOOR_Z)):
            Cylinder(CELL_D / 2.0, HALF_H - CELL_FLOOR_Z + 2.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
        with Locations(pl * Pos(CELL_U, -(CELL_D / 2.0 + 0.30), CELL_FLOOR_Z)):
            Cylinder(PRY_NOTCH_R, HALF_H - CELL_FLOOR_Z + 2.0, align=(Align.CENTER, Align.CENTER, Align.MIN))

        # 2) Internal Spoke 30 AWG Wire Conduit (battery -> mid LED -> rim LED)
        ch_len = RIM_VEST_U0 - (CELL_U + CELL_D / 2.0 - 1.2)
        ch_mid = (CELL_U + CELL_D / 2.0 - 1.2) + ch_len / 2.0
        with Locations(pl * Pos(ch_mid, 0, WIRE_CH_FLOOR_Z)):
            Box(ch_len, WIRE_CH_W, HALF_H - WIRE_CH_FLOOR_Z + 1.0, align=(Align.CENTER, Align.CENTER, Align.MIN))

        # 3) Internal Hub Wire Channel connecting this CR2032 pod to its clockwise SS12D00 switch (ang - 60°)
        sw_ang_rad = math.radians(ang - 60.0)
        sx, sy = SW_R * math.cos(sw_ang_rad), SW_R * math.sin(sw_ang_rad)
        dx, dy = sx - cx, sy - cy
        seg_len = math.hypot(dx, dy)
        seg_ang = math.degrees(math.atan2(dy, dx))
        seg_mx, seg_my = (cx + sx) / 2.0, (cy + sy) / 2.0
        seg_pl = Plane.XY.rotated((0, 0, seg_ang))
        with Locations(Pos(seg_mx, seg_my, 2.00) * Rot(0, 0, seg_ang)):
            Box(seg_len, WIRE_CH_W, HALF_H - 2.00 + 1.0, align=(Align.CENTER, Align.CENTER, Align.MIN))

        # 4) Ring 2: Mid-Radius BOTH-SIDES Optical Jewel LED Cradle + 0.80 mm Diffuser Window
        with Locations(pl * Pos((MID_VEST_U0 + MID_FLANGE_U0) / 2.0, 0, MID_VEST_FLOOR_Z)):
            Box(
                MID_FLANGE_U0 - MID_VEST_U0 + 0.4,
                MID_VEST_W,
                HALF_H - MID_VEST_FLOOR_Z + 1.0,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
            )
        # Flange seat (Ø7.4 mm centered on Z = HALF_H)
        with Locations(pl * Pos((MID_FLANGE_U0 + MID_FLANGE_U1) / 2.0, 0, HALF_H) * Rot(0, 90, 0)):
            Cylinder(MID_FLANGE_D / 2.0, MID_FLANGE_U1 - MID_FLANGE_U0 + 0.05)
        # Barrel cradle (Ø6.3 mm centered on Z = HALF_H)
        with Locations(pl * Pos((MID_FLANGE_U1 + MID_BARREL_U1) / 2.0, 0, HALF_H) * Rot(0, 90, 0)):
            Cylinder(MID_BARREL_D / 2.0, MID_BARREL_U1 - MID_FLANGE_U1 + 0.4)
        # Inner optical dome scatter cavity (leaves 0.80 mm frosted diffuser floor above outer jewel crater!)
        with Locations(pl * Pos(MID_CHAMBER_U, 0, MID_CHAMBER_FLOOR_Z)):
            Cylinder(MID_CHAMBER_D / 2.0, HALF_H - MID_CHAMBER_FLOOR_Z + 1.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
        # Outer 45° faceted jewel lens crater on Z = 0 face (matched identically on Top shell!)
        with Locations(pl * Pos(MID_CHAMBER_U, 0, 0)):
            Cone(
                bottom_radius=MID_JEWEL_OUTER_D / 2.0,
                top_radius=MID_JEWEL_INNER_D / 2.0,
                height=MID_JEWEL_DEPTH,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
            )

        # 5) Ring 1: Outer Rim Equator ("Front" Edge) Radial LED Cradle + Open-Equator U-Notch
        with Locations(pl * Pos((RIM_VEST_U0 + RIM_FLANGE_U0) / 2.0, 0, RIM_VEST_FLOOR_Z)):
            Box(
                RIM_FLANGE_U0 - RIM_VEST_U0 + 0.4,
                RIM_VEST_W,
                HALF_H - RIM_VEST_FLOOR_Z + 1.0,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
            )
        with Locations(pl * Pos((RIM_FLANGE_U0 + RIM_FLANGE_U1) / 2.0, 0, HALF_H) * Rot(0, 90, 0)):
            Cylinder(RIM_FLANGE_D / 2.0, RIM_FLANGE_U1 - RIM_FLANGE_U0 + 0.05)
        with Locations(pl * Pos((RIM_FLANGE_U1 + RIM_BARREL_U1) / 2.0, 0, HALF_H) * Rot(0, 90, 0)):
            Cylinder(RIM_BARREL_D / 2.0, RIM_BARREL_U1 - RIM_FLANGE_U1 + 0.6)
        # Open-Equator U-Notch through outer Ø143.25 mm rim (blazes out front edge + side-couples into clear halo!)
        with Locations(pl * Pos(NOTCH_U_START + 5.0, 0, -0.5)):
            Box(10.0, NOTCH_HALF_W * 2.0, HALF_H + 3.0, align=(Align.CENTER, Align.CENTER, Align.MIN))

    # D. 3x Valley Upright SS12D00 Switch Pockets + 3x Hidden Underside M2x6 Screw Countersinks
    for ang in VALLEY_ANGLES:
        pl = Plane.XY.rotated((0, 0, ang))
        # Upright SS12D00 switch body pocket (9.0 tangential x 4.0 radial) + pin well
        with Locations(pl * Pos(SW_R, 0, SW_BODY_FLOOR_Z)):
            Box(SW_BODY_W, SW_BODY_L, HALF_H - SW_BODY_FLOOR_Z + 1.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
        with Locations(pl * Pos(SW_R, 0, SW_PIN_FLOOR_Z)):
            Box(SW_PIN_W, SW_PIN_L, SW_BODY_FLOOR_Z - SW_PIN_FLOOR_Z + 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN))

        # Hidden underside M2x6 clamp screw clearance bore + countersink + 45° self-supporting roof cone
        rad = math.radians(ang)
        mx, my = SCREW_R * math.cos(rad), SCREW_R * math.sin(rad)
        with Locations((mx, my, 0)):
            Cylinder(SCREW_CLEAR_D / 2.0, HALF_H + 2.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
            Cylinder(SCREW_HEAD_D / 2.0, SCREW_HEAD_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
            Cone(
                bottom_radius=SCREW_HEAD_D / 2.0,
                top_radius=SCREW_CLEAR_D / 2.0,
                height=(SCREW_HEAD_D - SCREW_CLEAR_D) / 2.0,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
            ).moved(Pos(0, 0, SCREW_HEAD_H))

part = part - cuts.part

# Export STEP & STL flat on Z = 0
export_step(part, "led-orbit-spinner-halo-143/shell_bottom_halo143.step")
export_stl(part, "led-orbit-spinner-halo-143/shell_bottom_halo143.stl", tolerance=0.01, angular_tolerance=0.08)

bb = part.bounding_box()
vol_cm3 = part.volume / 1000.0
com = part.center(CenterOf.MASS)
print(
    f"shell_bottom_halo143: valid={part.is_valid}, vol={vol_cm3:.2f} cm^3 (~{vol_cm3*1.27:.2f} g solid PETG), "
    f"bbox=({bb.size.X:.2f} x {bb.size.Y:.2f} x {bb.size.Z:.2f}) mm, "
    f"Z=[{bb.min.Z:.3f}, {bb.max.Z:.3f}], COM=({com.X:.4f}, {com.Y:.4f}, {com.Z:.4f})"
)
