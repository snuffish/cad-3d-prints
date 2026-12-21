import math
from build123d import *

# Featherweight Ø143.25 Dual-Ring Halo LED Orbit Spinner — Top Clamshell Half
# Exact 50/50 mirror-mate to shell_bottom_halo143.step via Pos(0, 0, 10.00) * Rot(0, 180, 0).
#   - Identical 3.40 mm Clear PETG fiber-optic halo + 3x slim hollow aero spokes
#   - Identical symmetric 0.80 mm Mid-Radius Jewel Diffuser Windows (50/50 BOTH-SIDES glow!)
#   - Identical Open-Equator Rim LED U-Notches (direct front-edge equator glow + 360° light pipe!)
#   - 3x Integrated "+" X-Clip Battery Pressure Ribs (clamps LED (+) bus flat onto CR2032 with zero rattle!)
#   - 3x Flush Chamfered Stadium Switch Slots (SS12D00 4 mm lever pokes 0.70 mm proud)
#   - Captive "Never Lose a Screw" M3 Hub Collar + 3x Blind M2 Thread Pilots + 3x Rim Interlock Recesses
# Print flat on Z = 0 (outer top face down) in Clear Translucent PETG.

DISC_OD = 143.25
R_OUT = DISC_OD / 2.0         # 71.625 mm
RIM_W = 3.40
R_IN_RING = R_OUT - RIM_W     # 68.225 mm
HALF_H = 5.00
BEVEL = 0.90

POD_ANGLES = (90.0, 210.0, 330.0)
VALLEY_ANGLES = (30.0, 150.0, 270.0)

# Female Rim Castellated Interlock Recesses (+0.15 mm PETG clearance)
LOCK_ARC_DEG = 24.4
LOCK_R_IN = R_OUT - RIM_W / 2.0 - 0.15  # 69.775 mm
LOCK_RECESS_DEPTH = 1.05                # 0.90 mm tab + 0.15 mm Z clearance

# Central Hub ("Never Lose a Screw" Captive M3 Collar + 4x Chamfered Cord Holes)
HUB_CORE_R = 23.80
M3_HEAD_D = 6.00
M3_HEAD_DEPTH = 2.60                    # flush/recessed M3x8 button/socket head
M3_CAPTIVE_D = 2.75                     # 0.80 mm captive PETG lip retains M3 screw during battery swaps
M3_CAPTIVE_H = 0.80
M3_CLEAR_D = 3.40
CORD_R = 8.40
CORD_ANGLES = (45.0, 135.0, 225.0, 315.0)
CORD_D = 3.20
CORD_CHAMFER = 0.90

# 3x CR2032 Lobes + Integrated "+" X-Clip Battery Pressure Ribs
CELL_U = 23.20
CELL_LOBE_R = 12.20
CELL_D = 20.60
TOP_CELL_ROOF_Z = 2.40                  # lightens hub while leaving 2.40 mm stiff roof over battery!
XCLIP_ARM_L = 13.00                     # 13 mm cross rib clamps (+) wire flat on CR2032 center
XCLIP_ARM_W = 2.00
XCLIP_STOP_Z = 4.65                     # leaves 0.35 mm above split plane -> gently pins 30 AWG wire onto 3.2 mm cell

# 3x Valley Switch Pockets (upper half of SS12D00 body + flush chamfered stadium lever slot!)
SW_R = 25.80
SW_BOSS_TANG = 12.40
SW_BOSS_RAD_OUT = 29.80
SW_BODY_L = 9.00
SW_BODY_W = 4.00
SW_UPPER_FLOOR_Z = 3.30                 # Z_asm = 5.00..6.70 mm (top of 3.8 mm body at 6.70 mm -> Z_top = 3.30 mm!)
SW_SLOT_L = 5.20                        # 5.2 x 2.2 mm flush stadium lever slot
SW_SLOT_W = 2.20
SW_SLOT_CHAMFER = 0.70                  # smooth thumb-friendly 45° outer recess

# 3x Blind M2 Thread Pilots (stops 1.30 mm safely below smooth top outer face!)
SCREW_R = 17.50
SCREW_PILOT_D = 1.70
SCREW_PILOT_FLOOR_Z = 1.30

# 3x Conical Alignment Sockets (+0.15 mm radial & Z clearance)
ALIGN_R = 31.20
ALIGN_LUG_R = 2.80
ALIGN_SOCK_R = 1.65
ALIGN_SOCK_H = 1.05

# 3x Slim Hollow Aero Spokes
SPOKE_U0 = 32.00
SPOKE_U1 = 69.80
SPOKE_HALF_W = 3.20
WIRE_CH_W = 2.40
WIRE_CH_FLOOR_Z = 3.40

# Ring 2 — 3x Mid-Radius BOTH-SIDES Optical Jewel Pods (identical symmetric 0.80 mm diffuser window!)
MID_POD_U0, MID_POD_U1 = 38.00, 54.50
MID_POD_FLAT_U0, MID_POD_FLAT_U1 = 41.20, 50.60
MID_POD_HALF_W = 5.60
MID_VEST_U0 = 39.20
MID_VEST_W = 4.20
MID_VEST_FLOOR_Z = 2.40
MID_FLANGE_U0, MID_FLANGE_U1 = 41.80, 43.00
MID_FLANGE_D = 7.40
MID_BARREL_U1 = 45.40
MID_BARREL_D = 6.30
MID_CHAMBER_U = 48.00
MID_CHAMBER_D = 7.40
MID_CHAMBER_FLOOR_Z = 1.60
MID_JEWEL_OUTER_D = 8.20
MID_JEWEL_INNER_D = 6.60
MID_JEWEL_DEPTH = 0.80

# Ring 1 — 3x Outer Rim Equator LED Pods
RIM_POD_U0, RIM_POD_FLAT_U0, RIM_POD_FLAT_U1 = 58.20, 60.80, 69.20
RIM_POD_HALF_W = 5.40
RIM_VEST_U0 = 58.80
RIM_VEST_W = 4.20
RIM_VEST_FLOOR_Z = 2.40
RIM_FLANGE_U0, RIM_FLANGE_U1 = 61.20, 62.40
RIM_FLANGE_D = 7.40
RIM_BARREL_U1 = 65.20
RIM_BARREL_D = 6.30
NOTCH_U_START = 65.20
NOTCH_HALF_W = 3.60


def make_beveled_polygon(pts_fn, z_h: float, bevel: float, ang_deg: float) -> Solid:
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


# 1. Outer Slim Fiber-Optic Clear PETG Halo Ring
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

# 2. Compact Tri-Lobe Central Hub + 3x Spokes + 3x Mid Pods + 3x Rim Pods + 3x Valley Bosses
part = part + make_beveled_cyl(HUB_CORE_R, HALF_H, BEVEL)

for ang in POD_ANGLES:
    rad = math.radians(ang)
    cx, cy = CELL_U * math.cos(rad), CELL_U * math.sin(rad)
    part = part + make_beveled_cyl(CELL_LOBE_R, HALF_H, BEVEL, cx, cy)

    def spoke_pts(ins: float):
        hw = SPOKE_HALF_W - ins
        return [(SPOKE_U0, hw), (SPOKE_U1, hw), (SPOKE_U1, -hw), (SPOKE_U0, -hw)]
    part = part + make_beveled_polygon(spoke_pts, HALF_H, BEVEL, ang)

    def mid_pod_pts(ins: float):
        sw = SPOKE_HALF_W - ins
        mw = MID_POD_HALF_W - ins
        return [
            (MID_POD_U0, sw), (MID_POD_FLAT_U0, mw), (MID_POD_FLAT_U1, mw), (MID_POD_U1, sw),
            (MID_POD_U1, -sw), (MID_POD_FLAT_U1, -mw), (MID_POD_FLAT_U0, -mw), (MID_POD_U0, -sw),
        ]
    part = part + make_beveled_polygon(mid_pod_pts, HALF_H, BEVEL, ang)

    def rim_pod_pts(ins: float):
        sw = SPOKE_HALF_W - ins
        rw = RIM_POD_HALF_W - ins
        return [
            (RIM_POD_U0, sw), (RIM_POD_FLAT_U0, rw), (RIM_POD_FLAT_U1, rw),
            (RIM_POD_FLAT_U1, -rw), (RIM_POD_FLAT_U0, -rw), (RIM_POD_U0, -sw),
        ]
    part = part + make_beveled_polygon(rim_pod_pts, HALF_H, BEVEL, ang)

for ang in VALLEY_ANGLES:
    def sw_boss_pts(ins: float):
        hw = SW_BOSS_TANG / 2.0 - ins
        ro = SW_BOSS_RAD_OUT - ins
        return [(15.0, hw), (ro, hw), (ro, -hw), (15.0, -hw)]
    part = part + make_beveled_polygon(sw_boss_pts, HALF_H, BEVEL, ang)

    rad = math.radians(ang)
    ax, ay = ALIGN_R * math.cos(rad), ALIGN_R * math.sin(rad)
    part = part + make_beveled_cyl(ALIGN_LUG_R, HALF_H, BEVEL, ax, ay)

# =============================================================================
# SUBTRACTIVE CAVITIES & OPTICAL FEATURES
# =============================================================================
with BuildPart() as cuts:
    # A. Central Captive "Never Lose a Screw" M3 Hub Counterbore
    with Locations((0, 0, 0)):
        Cylinder(M3_HEAD_D / 2.0, M3_HEAD_DEPTH, align=(Align.CENTER, Align.CENTER, Align.MIN))
    with Locations((0, 0, M3_HEAD_DEPTH)):
        Cone(
            bottom_radius=M3_HEAD_D / 2.0,
            top_radius=M3_CAPTIVE_D / 2.0,
            height=(M3_HEAD_D - M3_CAPTIVE_D) / 2.0,
            align=(Align.CENTER, Align.CENTER, Align.MIN),
        )
    with Locations((0, 0, 0)):
        Cylinder(M3_CAPTIVE_D / 2.0, HALF_H + 2.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
    with Locations((0, 0, M3_HEAD_DEPTH + M3_CAPTIVE_H)):
        Cylinder(M3_CLEAR_D / 2.0, HALF_H - (M3_HEAD_DEPTH + M3_CAPTIVE_H) + 2.0, align=(Align.CENTER, Align.CENTER, Align.MIN))

    # B. 4x Chamfered Cord Holes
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

    # C. 3x Pod Cavities (Lightened CR2032 Roof Relief, Spoke Conduit, Mid Jewel LED, Rim Equator LED)
    for ang in POD_ANGLES:
        rad = math.radians(ang)
        pl = Plane.XY.rotated((0, 0, ang))
        cx, cy = CELL_U * math.cos(rad), CELL_U * math.sin(rad)

        # Lightening relief over CR2032 (we re-add the "+" X-Clip pressure rib cleanly after!)
        with Locations((cx, cy, TOP_CELL_ROOF_Z)):
            Cylinder(CELL_D / 2.0 - 0.6, HALF_H - TOP_CELL_ROOF_Z + 1.0, align=(Align.CENTER, Align.CENTER, Align.MIN))

        # Spoke wire conduit
        ch_len = RIM_VEST_U0 - (CELL_U + CELL_D / 2.0 - 1.2)
        ch_mid = (CELL_U + CELL_D / 2.0 - 1.2) + ch_len / 2.0
        with Locations(pl * Pos(ch_mid, 0, WIRE_CH_FLOOR_Z)):
            Box(ch_len, WIRE_CH_W, HALF_H - WIRE_CH_FLOOR_Z + 1.0, align=(Align.CENTER, Align.CENTER, Align.MIN))

        # Ring 2: Mid-Radius BOTH-SIDES Optical Jewel LED Cradle + 0.80 mm Diffuser Window
        with Locations(pl * Pos((MID_VEST_U0 + MID_FLANGE_U0) / 2.0, 0, MID_VEST_FLOOR_Z)):
            Box(
                MID_FLANGE_U0 - MID_VEST_U0 + 0.4,
                MID_VEST_W,
                HALF_H - MID_VEST_FLOOR_Z + 1.0,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
            )
        with Locations(pl * Pos((MID_FLANGE_U0 + MID_FLANGE_U1) / 2.0, 0, HALF_H) * Rot(0, 90, 0)):
            Cylinder(MID_FLANGE_D / 2.0, MID_FLANGE_U1 - MID_FLANGE_U0 + 0.05)
        with Locations(pl * Pos((MID_FLANGE_U1 + MID_BARREL_U1) / 2.0, 0, HALF_H) * Rot(0, 90, 0)):
            Cylinder(MID_BARREL_D / 2.0, MID_BARREL_U1 - MID_FLANGE_U1 + 0.4)
        with Locations(pl * Pos(MID_CHAMBER_U, 0, MID_CHAMBER_FLOOR_Z)):
            Cylinder(MID_CHAMBER_D / 2.0, HALF_H - MID_CHAMBER_FLOOR_Z + 1.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
        with Locations(pl * Pos(MID_CHAMBER_U, 0, 0)):
            Cone(
                bottom_radius=MID_JEWEL_OUTER_D / 2.0,
                top_radius=MID_JEWEL_INNER_D / 2.0,
                height=MID_JEWEL_DEPTH,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
            )

        # Ring 1: Outer Rim Equator LED Cradle + Open-Equator U-Notch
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
        with Locations(pl * Pos(NOTCH_U_START + 5.0, 0, -0.5)):
            Box(10.0, NOTCH_HALF_W * 2.0, HALF_H + 3.0, align=(Align.CENTER, Align.CENTER, Align.MIN))

    # D. 3x Valley Switch Upper Pockets + Flush Chamfered Stadium Slots + Blind M2 Pilots + Alignment Sockets + Rim Recesses
    for ang in VALLEY_ANGLES:
        pl = Plane.XY.rotated((0, 0, ang))
        # Upper half of SS12D00 switch body
        with Locations(pl * Pos(SW_R, 0, SW_UPPER_FLOOR_Z)):
            Box(SW_BODY_W, SW_BODY_L, HALF_H - SW_UPPER_FLOOR_Z + 1.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
        # Flush stadium switch lever slot (through Z = 0..SW_UPPER_FLOOR_Z) + 45° outer thumb chamfer
        with BuildSketch(Plane.XY.rotated((0, 0, ang))):
            with Locations((SW_R, 0)):
                SlotOverall(SW_SLOT_L, SW_SLOT_W, rotation=90)
        extrude(amount=SW_UPPER_FLOOR_Z + 0.5)
        with BuildPart() as sw_ch:
            with BuildSketch(Plane.XY.rotated((0, 0, ang))):
                with Locations((SW_R, 0)):
                    SlotOverall(SW_SLOT_L + 2 * SW_SLOT_CHAMFER, SW_SLOT_W + 2 * SW_SLOT_CHAMFER, rotation=90)
            with BuildSketch(Plane.XY.offset(SW_SLOT_CHAMFER).rotated((0, 0, ang))):
                with Locations((SW_R, 0)):
                    SlotOverall(SW_SLOT_L, SW_SLOT_W, rotation=90)
            loft(ruled=True)
        add(sw_ch.part)

        # Blind M2 thread pilot
        rad = math.radians(ang)
        mx, my = SCREW_R * math.cos(rad), SCREW_R * math.sin(rad)
        with Locations((mx, my, SCREW_PILOT_FLOOR_Z)):
            Cylinder(SCREW_PILOT_D / 2.0, HALF_H - SCREW_PILOT_FLOOR_Z + 1.0, align=(Align.CENTER, Align.CENTER, Align.MIN))

        # Conical alignment socket
        ax, ay = ALIGN_R * math.cos(rad), ALIGN_R * math.sin(rad)
        with Locations((ax, ay, HALF_H - ALIGN_SOCK_H)):
            Cone(
                bottom_radius=ALIGN_SOCK_R - 0.50,
                top_radius=ALIGN_SOCK_R,
                height=ALIGN_SOCK_H + 0.1,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
            )

        # Female rim castellated interlock recess
        add(
            make_arc_ring(
                LOCK_R_IN,
                R_OUT + 1.0,
                ang - LOCK_ARC_DEG / 2.0,
                ang + LOCK_ARC_DEG / 2.0,
                HALF_H - LOCK_RECESS_DEPTH,
                LOCK_RECESS_DEPTH + 1.0,
            )
        )

part = part - cuts.part

# Re-add 3x Integrated "+" X-Clip Battery Pressure Ribs cleanly inside each lightened CR2032 pocket!
with BuildPart() as xclips:
    for ang in POD_ANGLES:
        pl = Plane.XY.rotated((0, 0, ang))
        h_rib = XCLIP_STOP_Z - TOP_CELL_ROOF_Z
        with Locations(pl * Pos(CELL_U, 0, TOP_CELL_ROOF_Z - 0.1)):
            Box(XCLIP_ARM_L, XCLIP_ARM_W, h_rib + 0.1, align=(Align.CENTER, Align.CENTER, Align.MIN))
            Box(XCLIP_ARM_W, XCLIP_ARM_L, h_rib + 0.1, align=(Align.CENTER, Align.CENTER, Align.MIN))

part = part + xclips.part

# Export STEP & STL flat on Z = 0
export_step(part, "led-orbit-spinner-halo-143/shell_top_halo143.step")
export_stl(part, "led-orbit-spinner-halo-143/shell_top_halo143.stl", tolerance=0.01, angular_tolerance=0.08)

bb = part.bounding_box()
vol_cm3 = part.volume / 1000.0
com = part.center(CenterOf.MASS)
print(
    f"shell_top_halo143: valid={part.is_valid}, vol={vol_cm3:.2f} cm^3 (~{vol_cm3*1.27:.2f} g solid PETG), "
    f"bbox=({bb.size.X:.2f} x {bb.size.Y:.2f} x {bb.size.Z:.2f}) mm, "
    f"Z=[{bb.min.Z:.3f}, {bb.max.Z:.3f}], COM=({com.X:.4f}, {com.Y:.4f}, {com.Z:.4f})"
)
