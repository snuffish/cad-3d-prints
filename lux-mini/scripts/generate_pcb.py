#!/usr/bin/env python3
"""Generate the fully routed 2-layer KiCad 7 PCB (lux-mini.kicad_pcb) using pcbnew."""

import math
import os
import sys

sys.path.insert(0, "/usr/lib/python3/dist-packages")
import pcbnew  # noqa: E402

FP_SYS = "/usr/share/kicad/footprints"
FP_LOC = "/home/antigravity/lux-mini/hardware/LuxMini.pretty"
OUT_PCB = "/home/antigravity/lux-mini/hardware/lux-mini.kicad_pcb"

# Board origin & size (mm)
OX, OY = 100.0, 100.0
W, H = 18.0, 30.0
CORNER_R = 2.0


def mm(val: float) -> int:
    return pcbnew.FromMM(val)


def pt(x: float, y: float):
    return pcbnew.VECTOR2I(mm(OX + x), mm(OY + y))


def add_board_outline(board):
    """Draw 18.0 x 30.0 mm rounded rectangle (R=2.0 mm) on Edge.Cuts."""
    r = CORNER_R
    edges = [
        ((r, 0), (W - r, 0)),
        ((W, r), (W, H - r)),
        ((W - r, H), (r, H)),
        ((0, H - r), (0, r)),
    ]
    for (x1, y1), (x2, y2) in edges:
        seg = pcbnew.PCB_SHAPE(board)
        seg.SetShape(pcbnew.SHAPE_T_SEGMENT)
        seg.SetLayer(pcbnew.Edge_Cuts)
        seg.SetWidth(mm(0.1))
        seg.SetStart(pt(x1, y1))
        seg.SetEnd(pt(x2, y2))
        board.Add(seg)

    d = r * (1.0 - math.sqrt(2.0) / 2.0)
    arcs = [
        ((0, r), (d, d), (r, 0)),
        ((W - r, 0), (W - d, d), (W, r)),
        ((W, H - r), (W - d, H - d), (W - r, H)),
        ((r, H), (d, H - d), (0, H - r)),
    ]
    for s, m, e in arcs:
        arc = pcbnew.PCB_SHAPE(board)
        arc.SetShape(pcbnew.SHAPE_T_ARC)
        arc.SetLayer(pcbnew.Edge_Cuts)
        arc.SetWidth(mm(0.1))
        arc.SetArcGeometry(pt(*s), pt(*m), pt(*e))
        board.Add(arc)


def add_silk_text(board, text, x, y, size=0.75, thickness=0.13, layer=pcbnew.F_SilkS, mirror=False):
    t = pcbnew.PCB_TEXT(board)
    t.SetText(text)
    t.SetPosition(pt(x, y))
    t.SetLayer(layer)
    t.SetTextSize(pcbnew.VECTOR2I(mm(size), mm(size)))
    t.SetTextThickness(mm(thickness))
    t.SetMirrored(mirror)
    board.Add(t)


def load_fp(
    board,
    lib_path,
    fp_name,
    ref,
    val,
    x,
    y,
    rot_deg=0.0,
    bottom=False,
    ref_abs=None,
    ref_rot=None,
    hide_val=True,
):
    fp = pcbnew.FootprintLoad(lib_path, fp_name)
    if fp is None:
        raise RuntimeError(f"Failed to load footprint {lib_path}:{fp_name}")
    fp.SetReference(ref)
    fp.SetValue(val)
    fp.SetPosition(pt(x, y))
    board.Add(fp)
    if bottom:
        fp.Flip(pt(x, y), False)
    if rot_deg != 0.0:
        fp.SetOrientationDegrees(rot_deg)

    ref_obj = fp.Reference()
    ref_obj.SetTextSize(pcbnew.VECTOR2I(mm(0.70), mm(0.70)))
    ref_obj.SetTextThickness(mm(0.12))
    if ref_abs is not None:
        ref_obj.SetPosition(pt(ref_abs[0], ref_abs[1]))
    if ref_rot is not None:
        ref_obj.SetTextAngleDegrees(ref_rot)
    val_obj = fp.Value()
    if hide_val:
        val_obj.SetVisible(False)
    return fp


def assign_pads(fp, nets, pad_map):
    for pad in fp.Pads():
        pnum = pad.GetNumber()
        if pnum in pad_map:
            pad.SetNet(nets[pad_map[pnum]])


def add_track(board, net, pts_mm, width_mm=0.25, layer=pcbnew.F_Cu):
    for i in range(len(pts_mm) - 1):
        tr = pcbnew.PCB_TRACK(board)
        tr.SetStart(pt(*pts_mm[i]))
        tr.SetEnd(pt(*pts_mm[i + 1]))
        tr.SetWidth(mm(width_mm))
        tr.SetLayer(layer)
        tr.SetNet(net)
        board.Add(tr)


def add_via(board, net, x, y, diam_mm=0.6, drill_mm=0.3):
    v = pcbnew.PCB_VIA(board)
    v.SetPosition(pt(x, y))
    v.SetWidth(mm(diam_mm))
    v.SetDrill(mm(drill_mm))
    v.SetViaType(pcbnew.VIATYPE_THROUGH)
    v.SetNet(net)
    board.Add(v)


def add_gnd_zone(board, gnd_net, layer):
    zone = pcbnew.ZONE(board)
    zone.SetNet(gnd_net)
    zone.SetLayer(layer)
    zone.SetIsFilled(True)
    zone.SetMinThickness(mm(0.2))
    zone.SetLocalClearance(mm(0.22))
    zone.SetThermalReliefGap(mm(0.25))
    zone.SetThermalReliefSpokeWidth(mm(0.3))
    zone.SetPadConnection(pcbnew.ZONE_CONNECTION_THERMAL)

    margin = 0.35
    outline = zone.Outline()
    outline.NewOutline()
    for x, y in [
        (margin, margin),
        (W - margin, margin),
        (W - margin, H - margin),
        (margin, H - margin),
    ]:
        outline.Append(mm(OX + x), mm(OY + y))
    board.Add(zone)
    return zone


def pad_xys(fp, pad_num: str) -> list[tuple[float, float]]:
    res = []
    for p in fp.Pads():
        if p.GetNumber() == pad_num:
            pos = p.GetPosition()
            res.append((round(pcbnew.ToMM(pos.x) - OX, 4), round(pcbnew.ToMM(pos.y) - OY, 4)))
    if not res:
        raise KeyError(f"Pad {pad_num} not found on {fp.GetReference()}")
    return sorted(res)


def pad_xy(fp, pad_num: str) -> tuple[float, float]:
    return pad_xys(fp, pad_num)[0]


def main():
    board = pcbnew.NewBoard(OUT_PCB)

    # JLCPCB-friendly 2-layer design settings
    ds = board.GetDesignSettings()
    ds.SetCopperLayerCount(2)
    ds.m_CopperEdgeClearance = mm(0.3)
    ds.m_MinClearance = mm(0.15)
    ds.m_TrackMinWidth = mm(0.15)
    ds.m_ViasMinSize = mm(0.5)
    ds.m_ViasMinAnnulus = mm(0.13)
    ds.m_MinThroughDrill = mm(0.3)
    ds.m_BoardThickness = mm(1.0)

    net_names = [
        "+3V3", "GND", "/VBAT", "/PWM_R", "/PWM_G", "/PWM_B",
        "/BTN", "/UPDI", "Net-(D1-RK)", "Net-(D1-GK)", "Net-(D1-BK)"
    ]
    nets = {}
    for i, name in enumerate(net_names, start=1):
        ni = pcbnew.NETINFO_ITEM(board, name, i)
        board.Add(ni)
        nets[name] = ni

    # 1. Board Outline (18.0 x 30.0 mm, R=2.0 mm corners)
    add_board_outline(board)

    # 2. Place Components (Top = all SMD + LED TH; Bottom = Keystone 3012 battery retainer only)
    d1 = load_fp(
        board, os.path.join(FP_SYS, "LED_THT.pretty"), "LED_D5.0mm-4_RGB",
        "D1", "5mm RGB CA", 9.0 - 1.905, 2.2, rot_deg=0.0, ref_abs=(5.3, 2.2), ref_rot=0.0
    )
    assign_pads(d1, nets, {"1": "Net-(D1-RK)", "2": "+3V3", "3": "Net-(D1-GK)", "4": "Net-(D1-BK)"})

    r1 = load_fp(board, os.path.join(FP_SYS, "Resistor_SMD.pretty"), "R_0603_1608Metric",
                 "R1", "82", 4.0, 5.6, rot_deg=-90.0, ref_abs=(2.0, 5.6), ref_rot=0.0)
    assign_pads(r1, nets, {"1": "Net-(D1-RK)", "2": "/PWM_R"})

    r2 = load_fp(board, os.path.join(FP_SYS, "Resistor_SMD.pretty"), "R_0603_1608Metric",
                 "R2", "22", 11.4, 5.6, rot_deg=-90.0, ref_abs=(9.5, 5.6), ref_rot=0.0)
    assign_pads(r2, nets, {"1": "Net-(D1-GK)", "2": "/PWM_G"})

    r3 = load_fp(board, os.path.join(FP_SYS, "Resistor_SMD.pretty"), "R_0603_1608Metric",
                 "R3", "22", 14.2, 5.6, rot_deg=-90.0, ref_abs=(12.8, 7.6), ref_rot=0.0)
    assign_pads(r3, nets, {"1": "Net-(D1-BK)", "2": "/PWM_B"})

    sw1 = load_fp(board, os.path.join(FP_SYS, "Button_Switch_SMD.pretty"), "SW_SPST_PTS810",
                  "SW1", "PTS810", 9.0, 9.8, rot_deg=0.0, ref_abs=(9.0, 7.6), ref_rot=0.0)
    assign_pads(sw1, nets, {"1": "/BTN", "2": "GND"})

    u1 = load_fp(board, os.path.join(FP_SYS, "Package_SO.pretty"), "SOIC-14_3.9x8.7mm_P1.27mm",
                 "U1", "ATtiny1614-SSNR", 9.0, 17.9, rot_deg=180.0, ref_abs=(9.0, 18.0), ref_rot=0.0)
    assign_pads(u1, nets, {
        "1": "+3V3",
        "7": "/PWM_B",
        "8": "/PWM_G",
        "9": "/PWM_R",
        "10": "/UPDI",
        "12": "/BTN",
        "14": "GND",
    })

    # Shift U2 slightly right (X=15.6) for >0.5 mm clearance between +3V3 trace and U2.1(GND)
    u2 = load_fp(board, os.path.join(FP_SYS, "Package_TO_SOT_SMD.pretty"), "SOT-23",
                 "U2", "MCP1703AT-3302E/CB", 15.6, 20.6, rot_deg=0.0, ref_abs=(15.6, 18.3), ref_rot=0.0)
    assign_pads(u2, nets, {"1": "GND", "2": "+3V3", "3": "/VBAT"})

    c2 = load_fp(board, os.path.join(FP_SYS, "Capacitor_SMD.pretty"), "C_0603_1608Metric",
                 "C2", "10uF", 15.5, 16.5, rot_deg=0.0, ref_abs=(15.5, 15.2), ref_rot=0.0)
    assign_pads(c2, nets, {"1": "+3V3", "2": "GND"})

    c1 = load_fp(board, os.path.join(FP_SYS, "Capacitor_SMD.pretty"), "C_0603_1608Metric",
                 "C1", "1uF", 15.5, 24.1, rot_deg=180.0, ref_abs=(15.5, 25.4), ref_rot=0.0)
    assign_pads(c1, nets, {"1": "/VBAT", "2": "GND"})

    # C3 shifted slightly right (X=10.0, Y=23.7) so UPDI cleanly passes left of it
    c3 = load_fp(board, os.path.join(FP_SYS, "Capacitor_SMD.pretty"), "C_0603_1608Metric",
                 "C3", "100nF", 10.0, 23.7, rot_deg=180.0, ref_abs=(10.0, 24.9), ref_rot=0.0)
    assign_pads(c3, nets, {"1": "+3V3", "2": "GND"})

    j1 = load_fp(board, FP_LOC, "UPDI_Pads_1x03_P2.54mm",
                 "J1", "UPDI", 9.0, 27.4, rot_deg=0.0, ref_abs=(4.1, 27.4), ref_rot=0.0)
    assign_pads(j1, nets, {"1": "+3V3", "2": "GND", "3": "/UPDI"})

    bt1 = load_fp(board, FP_LOC, "BatteryHolder_Keystone_3012_2xCR1616",
                  "BT1", "2xCR1616", 9.0, 16.5, rot_deg=0.0, bottom=True, ref_abs=(3.2, 6.5), ref_rot=0.0)
    assign_pads(bt1, nets, {"1": "/VBAT", "2": "GND"})

    # 3. Route All Nets with >= 0.25 mm Clearance & Zero Crossings
    d1_1, d1_2, d1_3, d1_4 = pad_xy(d1, "1"), pad_xy(d1, "2"), pad_xy(d1, "3"), pad_xy(d1, "4")
    r1_1, r1_2 = pad_xy(r1, "1"), pad_xy(r1, "2")
    r2_1, r2_2 = pad_xy(r2, "1"), pad_xy(r2, "2")
    r3_1, r3_2 = pad_xy(r3, "1"), pad_xy(r3, "2")

    # LED cathodes -> current-limiting resistors (F.Cu, 0.30 mm)
    add_track(board, nets["Net-(D1-RK)"], [d1_1, (d1_1[0], 3.5), (r1_1[0], 3.5), r1_1], 0.30, pcbnew.F_Cu)
    add_track(board, nets["Net-(D1-GK)"], [d1_3, (d1_3[0], 3.5), (r2_1[0], 3.5), r2_1], 0.30, pcbnew.F_Cu)
    add_track(board, nets["Net-(D1-BK)"], [d1_4, (d1_4[0], 3.0), (r3_1[0], 3.0), r3_1], 0.30, pcbnew.F_Cu)

    u1_1 = pad_xy(u1, "1")
    u1_7 = pad_xy(u1, "7")
    u1_8 = pad_xy(u1, "8")
    u1_9 = pad_xy(u1, "9")
    u1_10 = pad_xy(u1, "10")
    u1_12 = pad_xy(u1, "12")
    u1_14 = pad_xy(u1, "14")

    # PWM_R: R1 Pin 2 -> down X=3.8 -> U1 Pin 9 (all F.Cu)
    add_track(board, nets["/PWM_R"], [
        r1_2, (3.8, 7.2), (3.8, u1_9[1]), u1_9
    ], 0.25, pcbnew.F_Cu)

    # PWM_G: R2 Pin 2 -> right of SW1 -> under SW1 -> U1 Pin 8 (all F.Cu)
    add_track(board, nets["/PWM_G"], [
        r2_2, (11.4, 7.0), (12.6, 8.2), (12.6, 11.8), (12.0, 12.4), (7.2, 12.4), (6.525, 13.1), u1_8
    ], 0.25, pcbnew.F_Cu)

    # PWM_B: R3 Pin 2 -> straight down X=14.2 -> U1 Pin 7 (all F.Cu)
    add_track(board, nets["/PWM_B"], [
        r3_2, (14.2, 13.2), (13.3, u1_7[1]), u1_7
    ], 0.25, pcbnew.F_Cu)

    # BTN: U1 Pin 12 -> left to X=2.2 -> up to (2.2, 9.4) -> short B.Cu bridge under PWM_R (Y=9.4, cleanly between BT1 +tab and -pad!) -> via up at (5.4, 9.4) -> SW1 Pin 1 left AND bridge to SW1 Pin 1 right!
    sw1_1_left, sw1_1_right = pad_xys(sw1, "1")
    add_track(board, nets["/BTN"], [
        u1_12, (2.2, u1_12[1]), (2.2, 9.4)
    ], 0.25, pcbnew.F_Cu)
    add_via(board, nets["/BTN"], 2.2, 9.4, 0.6, 0.3)
    add_track(board, nets["/BTN"], [
        (2.2, 9.4), (5.4, 9.4)
    ], 0.25, pcbnew.B_Cu)
    add_via(board, nets["/BTN"], 5.4, 9.4, 0.6, 0.3)
    add_track(board, nets["/BTN"], [
        (5.4, 9.4), (6.1, sw1_1_left[1]), sw1_1_left, sw1_1_right
    ], 0.25, pcbnew.F_Cu)

    # UPDI: U1 Pin 10 -> inside U1 spine X=8.0 -> down cleanly left of C3 (C3.2 left edge is 8.85) -> J1 Pin 3
    j1_1, j1_2, j1_3 = pad_xy(j1, "1"), pad_xy(j1, "2"), pad_xy(j1, "3")
    add_track(board, nets["/UPDI"], [
        u1_10, (8.0, u1_10[1]), (8.0, 24.4), (j1_3[0], 25.9), j1_3
    ], 0.25, pcbnew.F_Cu)

    # +3V3 Power Distribution (0.35-0.40 mm)
    u2_2 = pad_xy(u2, "2")  # VO (+3V3) at (14.6625, 21.55)
    c2_1 = pad_xy(c2, "1")  # +3V3 at (14.725, 16.5)
    c3_1 = pad_xy(c3, "1")  # +3V3 at (10.775, 23.7)

    # U2 VO -> U1 VCC (Pin 1) -> C3 Pin 1 -> J1 Pin 1 (+3V3)
    add_track(board, nets["+3V3"], [u2_2, (u2_2[0], u1_1[1]), u1_1], 0.40, pcbnew.F_Cu)
    add_track(board, nets["+3V3"], [u1_1, (11.54, u1_1[1]), (11.54, c3_1[1]), c3_1], 0.35, pcbnew.F_Cu)
    add_track(board, nets["+3V3"], [(11.54, c3_1[1]), j1_1], 0.35, pcbnew.F_Cu)

    # U2 VO -> up X=13.2 (dead center between U1 right pads [<=12.45] and U2.1 [>=13.92]!) -> C2 Pin 1 -> up X=16.5 -> via at (16.5, 3.8) -> B.Cu to D1 Pin 2
    add_track(board, nets["+3V3"], [
        u2_2, (13.2, u2_2[1]), (13.2, c2_1[1]), c2_1
    ], 0.35, pcbnew.F_Cu)
    add_track(board, nets["+3V3"], [
        c2_1, (14.725, 15.0), (16.5, 13.2), (16.5, 3.8)
    ], 0.35, pcbnew.F_Cu)
    add_via(board, nets["+3V3"], 16.5, 3.8, 0.65, 0.35)
    add_track(board, nets["+3V3"], [
        (16.5, 3.8), (d1_2[0], 3.8), d1_2
    ], 0.35, pcbnew.B_Cu)

    # VBAT Power Distribution (0.45 mm)
    u2_3 = pad_xy(u2, "3")  # VI (VBAT)
    c1_1 = pad_xy(c1, "1")  # VBAT
    add_track(board, nets["/VBAT"], [
        u2_3, (u2_3[0], c1_1[1]), c1_1, (c1_1[0], 26.5)
    ], 0.45, pcbnew.F_Cu)
    add_via(board, nets["/VBAT"], c1_1[0], 26.5, 0.7, 0.35)
    add_track(board, nets["/VBAT"], [
        (c1_1[0], 26.5), (9.0, 26.5)
    ], 0.50, pcbnew.B_Cu)
    # Tie BT1 upper + tab (9.0, 6.5) to lower + tab (9.0, 26.5) along B.Cu right outer edge (X=16.9)
    add_track(board, nets["/VBAT"], [
        (9.0, 6.5), (15.1, 6.5), (16.9, 8.3), (16.9, 24.7), (15.1, 26.5), (9.0, 26.5)
    ], 0.45, pcbnew.B_Cu)

    # Direct low-inductance GND trace from C3 Pin 2 up into center GND via under U1 (cleanly right of UPDI X=8.0!)
    c3_2 = pad_xy(c3, "2")  # (9.225, 23.7)
    add_track(board, nets["GND"], [c3_2, (9.225, 19.6)], 0.35, pcbnew.F_Cu)

    # GND Stitching Vias (every single one well clear of all pads & traces!)
    gnd_vias = [
        (9.225, 19.6), # Connects C3 GND + F.Cu center GND directly into BT1's 12mm GND pad!
        (9.0, 15.8),   # Center of BT1 GND pad under U1
        (5.2, 22.8),   # Right next to U1 Pin 14 (GND)
        (13.3, 23.2),  # Near U2 Pin 1 (GND) & C1 Pin 2 (GND)
        (2.4, 26.5),   # Bottom-left corner GND stitch
        (2.0, 3.6),    # Top-left corner GND stitch
        (9.0, 11.2),   # Right below SW1 Pin 2 (GND) -> into BT1 GND pad
    ]
    for vx, vy in gnd_vias:
        add_via(board, nets["GND"], vx, vy, 0.65, 0.35)

    # 4. Crisp Silkscreen Markings
    add_silk_text(board, "R  +  G  B", 9.0, 0.72, size=0.62, thickness=0.11, layer=pcbnew.F_SilkS)
    add_silk_text(board, "LUX-MINI v1.0", 9.0, 29.30, size=0.65, thickness=0.12, layer=pcbnew.F_SilkS)
    add_silk_text(board, "2x CR1616 (+ UP)", 9.0, 29.15, size=0.72, thickness=0.13, layer=pcbnew.B_SilkS, mirror=True)

    # 5. Add and Fill Dual-Layer GND Copper Pours
    z_top = add_gnd_zone(board, nets["GND"], pcbnew.F_Cu)
    z_bot = add_gnd_zone(board, nets["GND"], pcbnew.B_Cu)

    filler = pcbnew.ZONE_FILLER(board)
    zones = pcbnew.ZONES()
    zones.append(z_top)
    zones.append(z_bot)
    filler.Fill(zones)

    board.Save(OUT_PCB)
    print(f"Saved routed PCB to {OUT_PCB}")


if __name__ == "__main__":
    main()
