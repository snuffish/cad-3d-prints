#!/usr/bin/env python3
"""Check validity, collisions, propeller clearance and tool access of the assembled orb."""

import math
import sys

import build_flying_orb as b


def overlap(a, c):
    ba, bc = a.bounding_box(), c.bounding_box()
    if any(getattr(ba.min, k) > getattr(bc.max, k) or getattr(bc.min, k) > getattr(ba.max, k) for k in "XYZ"):
        return 0.0
    r = a & c
    if r is None:
        return 0.0
    return sum(s.volume for s in r.solids())


def main():
    *_, flight = b.build()
    bought = b.make_bought()
    allp = {**flight, **bought}
    bad = [k for k, s in allp.items() if not s.is_valid]
    names = list(allp)
    hits = []
    for i, n in enumerate(names):
        for m in names[i + 1:]:
            if {n, m} in ({"motor", "propeller"}, {"motor", "screws"}):
                continue  # shaft in propeller bore, screws in motor threads
            v = overlap(allp[n], allp[m])
            if v > 0.001:
                hits.append((n, m, round(v, 3)))
    pb = bought["propeller"].bounding_box()
    sweep = b.cyl(32.6, pb.min.Z - 0.3, pb.max.Z + 0.3) - b.cyl(3.0, -50, 50)
    prop_hits = [n for n, s in {**flight, **bought}.items() if n not in ("propeller", "motor") and overlap(sweep, s) > 0]
    prop_gap = min(sweep.distance_to(s) for n, s in flight.items())
    cage = {n: s for n, s in flight.items() if n != "core"}
    bt = b.Z_MOTOR - b.PLATE_T - b.SCREW_HEAD_GAP
    batt_path = b.box(0, 80, -b.BATT[1] / 2, b.BATT[1] / 2, bt - b.BATT[2], bt)
    zu = bt - b.TUN_H - b.HOOP_WALL - 1.0 - b.XIAO[2] - 1.6
    usb_path = b.box(-5.5, 5.5, 12, 80, zu - 3.25, zu + 3.25)
    paths = {"battery": batt_path, "usb plug 11 x 6.5": usb_path}
    blocked = {p: [n for n, s in cage.items() if overlap(v, s) > 0] for p, v in paths.items()}
    gap = 2 * (b.R_OUT - b.RIB_D) * math.sin(math.pi / b.N_RIBS) - b.RIB_T
    print("invalid solids:", bad)
    print("collisions:", hits)
    print("propeller sweep hits:", prop_hits, f"| smallest gap to cage or core {prop_gap:.2f} mm")
    print("blocked access:", blocked)
    print(f"largest opening between ribs: {gap:.1f} mm")
    ok = not bad and not hits and not prop_hits and not any(blocked.values())
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
