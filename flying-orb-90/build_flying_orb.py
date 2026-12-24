#!/usr/bin/env python3
"""Flying Orb 90: a Ø90 mm single-propeller flying ball for the Bambu Lab A1 (PETG).

Every cage part is a flat strip or ring, so the filament runs along each member
and nothing needs support. All dimensions are mm. Flight frame: Z up, origin at
the centre of the ball.

Run from anywhere:  python build_flying_orb.py
"""

import json
import math
from pathlib import Path

from build123d import (
    Align, Axis, Box, Color, Compound, Cylinder, Face, Location, Plane, Pos, Rot,
    Wire, export_step, export_stl, extrude, make_face, Polyline, Vector,
)

HERE = Path(__file__).resolve().parent

# ---------------------------------------------------------------- parameters
PETG_DENSITY = 1.27e-3      # g/mm^3

R_OUT = 45.0                # cage outer radius
N_RIBS = 16
RIB_T = 1.0                 # rib thickness (print height, 5 layers of 0.2)
RIB_D = 1.8                 # rib radial depth
SLOT = 1.15                 # slot width for a RIB_T rib

HUB_R0, HUB_R1 = 6.0, 10.0  # rib tab span inside the pole hubs
HUB_BORE = 4.0
TAB_Z0, TAB_Z1 = 42.0, 44.0
HUB_SKIN = 0.8

RING_LATS = (-56.0, -29.0, 0.0, 29.0, 56.0)
RING_H = 1.2
RING_LIP = 1.05             # ring material left outside each slot
RING_IN = 0.9               # ring depth inside the lap line
LAP_GAP = 0.05

# Core (motor mount, battery tunnel, controller seat)
Z_MOTOR = -7.0              # motor base plane
PLATE_T = 1.6
ARM_H, ARM_W = 3.0, 1.6
ARM_ANGLES = (33.75, 146.25, 213.75, 326.25)  # must land on ribs
PRONG_W = 1.2
BUMP_IN, BUMP_H = 1.2, 1.5
MOTOR_SCREW_R = (3.3, 3.5)  # 6.6 mm (1102/1103) to 7.0 mm bolt circles
MOTOR_SCREW_D = 1.6
LED_R, LED_D = 15.5, 3.2
BATT = (50.0, 6.6, 11.0)    # 1S 300 mAh LiHV, on edge
TUN_W, TUN_H = 7.2, 11.4
SCREW_HEAD_GAP = 1.4
HOOP_X = (7.0, 11.0)
HOOP_WALL = 1.0
XIAO = (17.8, 21.0, 1.2)

# Bought parts, grams. Listed weights: motor, ESC, propeller, battery.
# XIAO, height sensor, LEDs, wiring, glue and tape are estimates: weigh yours.
PARTS_G = {"motor": 3.8, "propeller": 0.43, "esc": 0.83, "battery": 7.0,
           "xiao": 3.0, "tof": 1.2, "leds": 0.6, "wiring_glue_tape": 2.0}

RIB_ANGLES = [360.0 / N_RIBS * (i + 0.5) for i in range(N_RIBS)]


def box(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)


def cyl(r, z0, z1, x=0.0, y=0.0):
    return Pos(x, y, (z0 + z1) / 2) * Cylinder(r, z1 - z0)


def one(shape):
    """Return the single solid of a boolean result, or fail loudly."""
    solids = shape.solids()
    if len(solids) != 1:
        raise ValueError(f"expected 1 solid, got {len(solids)}")
    return solids[0]


def lap(lat):
    """(z of ring centre, lap-line radius) for a latitude."""
    z = R_OUT * math.sin(math.radians(lat))
    outer = math.sqrt(R_OUT**2 - z**2)
    inner = math.sqrt((R_OUT - RIB_D) ** 2 - z**2)
    return z, (outer + inner) / 2


# --------------------------------------------------------------------- parts
def make_rib():
    """Rib in the XZ plane at angle 0, thickness centred on Y=0."""
    ro, ri = R_OUT, R_OUT - RIB_D
    a_o, a_i = math.acos((HUB_R1 - 0.5) / ro), math.acos((HUB_R1 - 0.5) / ri)
    n = 72
    pts = [(ro * math.cos(-a_o + 2 * a_o * i / n), ro * math.sin(-a_o + 2 * a_o * i / n)) for i in range(n + 1)]
    pts += [(ri * math.cos(a_i - 2 * a_i * i / n), ri * math.sin(a_i - 2 * a_i * i / n)) for i in range(n + 1)]
    face = Plane.XZ * make_face(Polyline(*pts, close=True))
    rib = extrude(face, RIB_T / 2, both=True)
    t = RIB_T / 2
    for s in (1, -1):
        z0, z1 = sorted((s * TAB_Z0, s * TAB_Z1))
        rib += box(HUB_R0 + 0.1, HUB_R1, -t, t, z0, z1)
    # stops above and below the core arm
    r_in = math.sqrt(ri**2 - Z_MOTOR**2)
    for z0 in (Z_MOTOR + 0.1, Z_MOTOR - ARM_H - 0.1 - BUMP_H):
        rib += box(r_in - BUMP_IN, r_in + 0.8, -t, t, z0, z0 + BUMP_H)
    for lat in RING_LATS:
        z, rl = lap(lat)
        h = RING_H / 2 + LAP_GAP
        rib -= box(rl, rl + 6, -t - 1, t + 1, z - h, z + h)
    return one(rib)


def make_ring(lat):
    z, rl = lap(lat)
    ring = cyl(rl + RING_LIP, z - RING_H / 2, z + RING_H / 2) - cyl(rl - RING_IN, z - 2, z + 2)
    for a in RIB_ANGLES:
        ring -= Rot(0, 0, a) * box(rl - 4, rl + LAP_GAP, -SLOT / 2, SLOT / 2, z - 2, z + 2)
    return one(ring)


def make_hub():
    """Top hub in the flight frame (skin outward)."""
    top = TAB_Z1 + 0.1
    hub = cyl(HUB_R1, TAB_Z0, top + HUB_SKIN) - cyl(HUB_BORE, 0, 60)
    for a in RIB_ANGLES:
        hub -= Rot(0, 0, a) * box(HUB_R0, 20, -SLOT / 2, SLOT / 2, TAB_Z0 - 1, top)
    return one(hub)


def make_core():
    zt, zb = Z_MOTOR, Z_MOTOR - PLATE_T
    batt_top = zb - SCREW_HEAD_GAP
    floor_top = batt_top - TUN_H
    floor_bot = floor_top - HOOP_WALL
    yi, yo = TUN_W / 2, TUN_W / 2 + HOOP_WALL
    core = cyl(9.0, zb, zt) + box(-HOOP_X[1], HOOP_X[1], -yo, yo, zb, zt)
    r_in = math.sqrt((R_OUT - RIB_D) ** 2 - (Z_MOTOR - ARM_H) ** 2)
    for a in ARM_ANGLES:
        arm = box(6.0, r_in - 0.25, -ARM_W / 2, ARM_W / 2, zt - ARM_H, zt)
        w = SLOT / 2 + PRONG_W
        arm += box(r_in - 3.0, r_in + 1.6, -w, w, zt - ARM_H, zt)
        arm -= box(r_in - 0.25, r_in + 5, -SLOT / 2, SLOT / 2, zt - ARM_H - 1, zt + 1)
        arm += cyl(LED_D / 2 + 1.0, zt - ARM_H, zt, LED_R, 0)
        arm -= cyl(LED_D / 2, zt - ARM_H - 1, zt + 1, LED_R, 0)
        core += Rot(0, 0, a) * arm
    for s in (1, -1):
        x0, x1 = sorted((s * HOOP_X[0], s * HOOP_X[1]))
        hoop = box(x0, x1, -yo, yo, floor_bot, zb) - box(x0 - 1, x1 + 1, -yi, yi, floor_top, zb)
        l0, l1 = sorted((s * 9.0, s * HOOP_X[1]))
        hoop += box(l0, l1, -yo, yo, batt_top, zb)
        # rail that locates the controller board
        e0, e1 = sorted((s * (XIAO[0] / 2 + 0.25), s * HOOP_X[1]))
        hoop += box(e0, e1, -yo, yo, floor_bot - 2.0, floor_bot)
        # 45 degree pegs for the battery rubber bands
        for t in (1, -1):
            prof = Polyline((t * (yo - 0.2), -12.8), (t * (yo + 1.6), -14.6), (t * (yo + 1.6), -16.0),
                            (t * (yo - 0.2), -16.0), close=True)
            f = Plane.YZ.offset(l0) * make_face(prof)
            peg = extrude(f, 2.0)
            if peg.bounding_box().min.X < l0 - 0.01:
                peg = Pos(2.0, 0, 0) * peg
            hoop += peg
        core += hoop
    # arms must not intrude into the tunnel or the screw-head space
    core -= cyl(0.0 + 1.6, zb - 1, zt + 1)  # shaft / circlip clearance
    for a in (0, 120, 240):
        for r in (MOTOR_SCREW_R[0], sum(MOTOR_SCREW_R) / 2, MOTOR_SCREW_R[1]):
            p = Rot(0, 0, a) * Pos(r, 0, 0)
            core -= p * cyl(MOTOR_SCREW_D / 2, zb - 1, zt + 1)
    core -= box(-9, 9, -yi, yi, floor_top, zb)
    core -= box(-30, 30, -yi, yi, floor_top, batt_top)
    return one(core)


# ------------------------------------------------- bought parts (reference)
def make_bought():
    zt = Z_MOTOR
    parts = {}
    parts["motor"] = cyl(4.5, zt, zt + 2.0) + cyl(6.75, zt + 2.0, zt + 10.5) + cyl(0.75, zt + 10.5, zt + 15.5)
    zp = zt + 13.0
    prop = cyl(2.6, zp - 2.4, zp + 2.6) - cyl(0.76, zp - 5, zp + 5)
    for s in (0, 180):
        outline = [(2, -1.6), (10, -3.6), (20, -3.9), (28, -3.0), (32.0, -1.0), (32.5, 0.6),
                   (30, 1.8), (20, 2.4), (10, 2.4), (2, 1.6)]
        blade = extrude(make_face(Polyline(*outline, close=True)), 0.5, both=True)
        prop += Rot(0, 0, s) * (Pos(0, 0, zp) * (Rot(14, 0, 0) * blade))
    parts["propeller"] = prop
    zb = zt - PLATE_T
    bt = zb - SCREW_HEAD_GAP - 0.1
    parts["battery"] = box(-BATT[0] / 2, BATT[0] / 2, -BATT[1] / 2, BATT[1] / 2, bt - BATT[2], bt)
    yo = TUN_W / 2 + HOOP_WALL
    parts["esc"] = box(-8.2, 8.2, yo + 0.3, yo + 4.3, -22.0, -10.8)
    fb = bt + 0.1 - TUN_H - HOOP_WALL
    z1 = fb - 1.0
    board = box(-XIAO[0] / 2, XIAO[0] / 2, -XIAO[1] / 2, XIAO[1] / 2, z1 - XIAO[2], z1)
    usb = box(-4.5, 4.5, XIAO[1] / 2 - 6.0, XIAO[1] / 2 + 1.4, z1 - XIAO[2] - 3.2, z1 - XIAO[2])
    chip = box(-5, 5, -8.5, 2.0, z1 - XIAO[2] - 1.6, z1 - XIAO[2])
    parts["xiao"] = board + usb + chip
    # VL53L1X height sensor board, looking down through the bottom hub bore
    parts["tof"] = box(-9, 9, -6.5, 6.5, -TAB_Z0 + 0.3, -TAB_Z0 + 1.9) + box(-2.45, 2.45, -1.25, 1.25, -TAB_Z0 - 0.7, -TAB_Z0 + 0.3)
    leds = []
    for a in ARM_ANGLES:
        leds.append(Rot(0, 0, a) * (cyl(1.5, zt - ARM_H, zt + 1.5, LED_R) + cyl(1.9, zt - ARM_H - 1.0, zt - ARM_H, LED_R)))
    parts["leds"] = Compound(children=leds)
    parts["screws"] = Compound(children=[
        Rot(0, 0, a) * (cyl(0.7, zb, zt + 1.5, 3.3) + cyl(1.25, zb - 1.0, zb, 3.3)) for a in (0, 120, 240)])
    return parts


def build():
    rib, hub, core = make_rib(), make_hub(), make_core()
    flight = {f"rib_{i + 1:02d}": Rot(0, 0, a) * rib for i, a in enumerate(RIB_ANGLES)}
    for lat in RING_LATS:
        flight[f"ring_{lat:+.0f}"] = make_ring(lat)
    flight["hub_top"] = hub
    flight["hub_bottom"] = Rot(180, 0, 0) * hub
    flight["core"] = core
    return rib, hub, core, flight


def on_bed(shape):
    bb = shape.bounding_box()
    return Pos(-(bb.min.X + bb.max.X) / 2, -(bb.min.Y + bb.max.Y) / 2, -bb.min.Z) * shape


def print_parts(rib, hub, core):
    flat = {
        "orb_rib": on_bed(Rot(90, 0, 0) * rib),
        "orb_hub": on_bed(Rot(180, 0, 0) * hub),
        "orb_core": on_bed(Rot(180, 0, 0) * core),
    }
    for lat, name in ((0.0, "orb_ring_equator"), (29.0, "orb_ring_mid"), (56.0, "orb_ring_polar")):
        flat[name] = on_bed(make_ring(lat))
    return flat


def plates(flat):
    """All 16 ribs plus 2 spares on one plate, everything else on a second."""
    ribs = [Pos(-89.25 + 10.5 * i, y, 0) * flat["orb_rib"] for y in (-48, 48) for i in range(9)]
    rest = [
        Pos(-62, -62, 0) * flat["orb_ring_equator"],
        Pos(-62, -62, 0) * flat["orb_ring_polar"],
        Pos(-62, 38, 0) * flat["orb_ring_mid"],
        Pos(-62, 38, 0) * flat["orb_ring_polar"],
        Pos(38, -62, 0) * flat["orb_ring_mid"],
        Pos(-62, -62, 0) * flat["orb_hub"],
        Pos(-62, 38, 0) * flat["orb_hub"],
        Pos(45, 38, 0) * flat["orb_core"],
    ]
    return {"plate_1_ribs": Compound(children=ribs), "plate_2_rings_hubs_core": Compound(children=rest)}


def mass_report(flight, bought):
    """Weight, centre of mass and the two inertias that decide spin stability."""
    items = []
    for s in flight.values():
        items.append((s, s.volume * PETG_DENSITY))
    for k in ("motor", "propeller", "esc", "battery", "xiao", "tof", "leds"):
        items.append((bought[k], PARTS_G[k]))
    printed = sum(m for s, m in items[: len(flight)])
    total = sum(m for _, m in items) + PARTS_G["wiring_glue_tape"]
    com = Vector(0, 0, 0)
    for s, m in items:
        com += s.center() * m
    com = com / sum(m for _, m in items)
    inertia = [0.0, 0.0, 0.0]
    for s, m in items:
        solids = s.solids()
        vol = sum(x.volume for x in solids)
        for x in solids:
            mm = m * x.volume / vol
            M = x.matrix_of_inertia
            c = x.center() - com
            d = (c.Y**2 + c.Z**2, c.X**2 + c.Z**2, c.X**2 + c.Y**2)
            for i in range(3):
                inertia[i] += M[i][i] / x.volume * mm + mm * d[i]
    return {"printed_g": round(printed, 2), "all_up_g": round(total, 2),
            "center_of_mass_mm": [round(v, 2) for v in (com.X, com.Y, com.Z)],
            "inertia_g_mm2": {k: round(v) for k, v in zip(("Ixx", "Iyy", "Izz"), inertia)}}


def main():
    rib, hub, core, flight = build()
    bought = make_bought()
    flat = print_parts(rib, hub, core)
    for name, s in {**flat, **plates(flat)}.items():
        if not name.startswith("plate"):
            export_step(s, str(HERE / f"{name}.step"))
        export_stl(s, str(HERE / f"{name}.stl"), tolerance=0.02, angular_tolerance=0.2)
    children = []
    for k, s in {**flight, **bought}.items():
        s.label = k
        children.append(s)
    export_step(Compound(label="flying_orb_90", children=children), str(HERE / "flying_orb_assembly.step"))
    rep = mass_report(flight, bought)
    (HERE / "mass_report.json").write_text(json.dumps(rep, indent=2) + "\n")
    print(json.dumps(rep, indent=2))


if __name__ == "__main__":
    main()
