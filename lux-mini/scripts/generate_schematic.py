#!/usr/bin/env python3
"""Generate the KiCad 7 schematic (lux-mini.kicad_sch) for Build A (Lux-Mini)."""

import os
import re
import uuid

SYM_DIR = "/usr/share/kicad/symbols"
OUT_SCH = "/home/antigravity/lux-mini/hardware/lux-mini.kicad_sch"
ROOT_UUID = "11111111-2222-4333-8444-555555555555"


def uid(seed: str) -> str:
    return str(uuid.uuid5(uuid.NAMESPACE_DNS, f"lux-mini.sch.{seed}"))


def extract_symbol_block(lib_file: str, sym_name: str) -> str:
    with open(os.path.join(SYM_DIR, lib_file), "r", encoding="utf-8") as f:
        text = f.read()
    needle = f'(symbol "{sym_name}"'
    idx = text.find(needle)
    if idx == -1:
        raise ValueError(f"Symbol {sym_name} not found in {lib_file}")
    depth = 0
    for i in range(idx, len(text)):
        if text[i] == "(":
            depth += 1
        elif text[i] == ")":
            depth -= 1
            if depth == 0:
                return text[idx : i + 1]
    raise ValueError(f"Unbalanced parens for {sym_name}")


def flatten_symbol(lib_file: str, lib_prefix: str, sym_name: str) -> str:
    blk = extract_symbol_block(lib_file, sym_name)
    m = re.search(r'\(extends "([^"]+)"\)', blk)
    if m:
        parent_name = m.group(1)
        parent_blk = extract_symbol_block(lib_file, parent_name)
        subs = []
        pos = 0
        while True:
            s_idx = parent_blk.find(f'(symbol "{parent_name}_', pos)
            if s_idx == -1:
                break
            depth = 0
            for j in range(s_idx, len(parent_blk)):
                if parent_blk[j] == "(":
                    depth += 1
                elif parent_blk[j] == ")":
                    depth -= 1
                    if depth == 0:
                        sub = parent_blk[s_idx : j + 1].replace(
                            f'(symbol "{parent_name}_', f'(symbol "{sym_name}_', 1
                        )
                        subs.append(sub)
                        pos = j + 1
                        break
        header_flags = ""
        for pat in [r'\(pin_numbers[^)]*\)', r'\(pin_names[^)]*\)', r'\(in_bom[^)]*\)', r'\(on_board[^)]*\)']:
            pm = re.search(pat, parent_blk)
            if pm and not re.search(pat, blk):
                header_flags += " " + pm.group(0)
        blk = re.sub(r'\s*\(extends "[^"]+"\)', header_flags, blk, count=1)
        blk = blk[:-1].rstrip() + "\n" + "\n".join(subs) + "\n)"

    blk = blk.replace(f'(symbol "{sym_name}"', f'(symbol "{lib_prefix}:{sym_name}"', 1)
    return blk


def wire(x1, y1, x2, y2, name):
    return (
        f'  (wire (pts (xy {x1:.2f} {y1:.2f}) (xy {x2:.2f} {y2:.2f}))\n'
        f'    (stroke (width 0) (type default))\n'
        f'    (uuid {uid("wire." + name)})\n'
        f'  )'
    )


def junction(x, y, name):
    return (
        f'  (junction (at {x:.2f} {y:.2f}) (diameter 0) (color 0 0 0 0)\n'
        f'    (uuid {uid("junc." + name)})\n'
        f'  )'
    )


def no_connect(x, y, name):
    return f'  (no_connect (at {x:.2f} {y:.2f}) (uuid {uid("nc." + name)}))'


def label(text, x, y, rot=0, just="left"):
    return (
        f'  (label "{text}" (at {x:.2f} {y:.2f} {rot}) (fields_autoplaced)\n'
        f'    (effects (font (size 1.27 1.27)) (justify {just} bottom))\n'
        f'    (uuid {uid(f"lbl.{text}.{x}.{y}")})\n'
        f'  )'
    )


def sym_instance(
    lib_id: str,
    ref: str,
    val: str,
    fp: str,
    x: float,
    y: float,
    rot: int = 0,
    mirror: str = "",
    pins: list[str] = None,
    ref_xy: tuple[float, float] = None,
    val_xy: tuple[float, float] = None,
    hide_ref: bool = False,
    hide_val: bool = False,
    mpn: str = "",
    in_bom: bool = True,
):
    rx, ry = ref_xy if ref_xy else (x, y - 3.81)
    vx, vy = val_xy if val_xy else (x, y + 3.81)
    mirror_s = f' (mirror {mirror})' if mirror else ""
    in_bom_s = "yes" if in_bom else "no"
    ref_hide = " hide" if hide_ref else ""
    val_hide = " hide" if hide_val else ""

    pin_lines = "\n".join(
        f'    (pin "{p}" (uuid {uid(f"{ref}.p{p}")}))' for p in (pins or [])
    )
    mpn_prop = (
        f'    (property "MPN" "{mpn}" (at {x:.2f} {y:.2f} 0)\n'
        f'      (effects (font (size 1.27 1.27)) hide)\n'
        f'    )\n'
        if mpn
        else ""
    )

    return f'''  (symbol (lib_id "{lib_id}") (at {x:.2f} {y:.2f} {rot}){mirror_s} (unit 1)
    (in_bom {in_bom_s}) (on_board {in_bom_s}) (dnp no)
    (uuid {uid("sym." + ref)})
    (property "Reference" "{ref}" (at {rx:.2f} {ry:.2f} 0)
      (effects (font (size 1.27 1.27)){ref_hide})
    )
    (property "Value" "{val}" (at {vx:.2f} {vy:.2f} 0)
      (effects (font (size 1.27 1.27)){val_hide})
    )
    (property "Footprint" "{fp}" (at {x:.2f} {y:.2f} 0)
      (effects (font (size 1.27 1.27)) hide)
    )
    (property "Datasheet" "~" (at {x:.2f} {y:.2f} 0)
      (effects (font (size 1.27 1.27)) hide)
    )
{mpn_prop}{pin_lines}
    (instances
      (project "lux-mini"
        (path "/{ROOT_UUID}"
          (reference "{ref}") (unit 1)
        )
      )
    )
  )'''


def text_note(txt, x, y, size=1.5):
    return (
        f'  (text "{txt}" (at {x:.2f} {y:.2f} 0)\n'
        f'    (effects (font (size {size} {size})) (justify left top))\n'
        f'    (uuid {uid(f"txt.{x}.{y}")})\n'
        f'  )'
    )


def main():
    lib_entries = [
        flatten_symbol("MCU_Microchip_ATtiny.kicad_sym", "MCU_Microchip_ATtiny", "ATtiny1614-SS"),
        flatten_symbol("Regulator_Linear.kicad_sym", "Regulator_Linear", "MCP1703Ax-330xxTT"),
        flatten_symbol("Device.kicad_sym", "Device", "LED_RAGB"),
        flatten_symbol("Device.kicad_sym", "Device", "R"),
        flatten_symbol("Device.kicad_sym", "Device", "C"),
        flatten_symbol("Device.kicad_sym", "Device", "Battery_Cell"),
        flatten_symbol("Switch.kicad_sym", "Switch", "SW_Push"),
        flatten_symbol("Connector_Generic.kicad_sym", "Connector_Generic", "Conn_01x03"),
        flatten_symbol("power.kicad_sym", "power", "+3V3"),
        flatten_symbol("power.kicad_sym", "power", "GND"),
        flatten_symbol("power.kicad_sym", "power", "PWR_FLAG"),
    ]

    items = []

    # =========================================================================
    # 1. POWER SUPPLY (Top-Left: BT1 -> C1 -> U2 MCP1703A-33 -> C2 -> +3V3)
    # =========================================================================
    # BT1 at (45.72, 58.42): Pin 1 (+) at (45.72, 53.34), Pin 2 (-) at (45.72, 60.96)
    items.append(sym_instance(
        "Device:Battery_Cell", "BT1", "2x CR1616 (6V)",
        "LuxMini:BatteryHolder_Keystone_3012_2xCR1616",
        45.72, 58.42, 0, pins=["1", "2"],
        ref_xy=(33.02, 54.61), val_xy=(33.02, 57.15),
        mpn="Keystone 3012"
    ))
    # C1 (1uF) at (68.58, 57.15): Pin 1 at (68.58, 53.34), Pin 2 at (68.58, 60.96)
    items.append(sym_instance(
        "Device:C", "C1", "1uF", "Capacitor_SMD:C_0603_1608Metric",
        68.58, 57.15, 0, pins=["1", "2"],
        ref_xy=(73.66, 55.88), val_xy=(73.66, 58.42),
        mpn="CL10B105KO8NNNC"
    ))
    # U2 (MCP1703A-33) at (91.44, 53.34):
    #   Pin 3 (VI)  at (83.82, 53.34)
    #   Pin 2 (VO)  at (99.06, 53.34)
    #   Pin 1 (GND) at (91.44, 60.96)
    items.append(sym_instance(
        "Regulator_Linear:MCP1703Ax-330xxTT", "U2", "MCP1703AT-3302E/CB",
        "Package_TO_SOT_SMD:SOT-23",
        91.44, 53.34, 0, pins=["1", "2", "3"],
        ref_xy=(91.44, 44.45), val_xy=(91.44, 46.99),
        mpn="MCP1703AT-3302E/CB"
    ))
    # C2 (10uF) at (111.76, 57.15): Pin 1 at (111.76, 53.34), Pin 2 at (111.76, 60.96)
    items.append(sym_instance(
        "Device:C", "C2", "10uF", "Capacitor_SMD:C_0603_1608Metric",
        111.76, 57.15, 0, pins=["1", "2"],
        ref_xy=(116.84, 55.88), val_xy=(116.84, 58.42),
        mpn="CL10A106KP8NNNC"
    ))

    # Power flags & rails (PWR_FLAG on VBAT and GND; U2 VO drives +3V3)
    items.append(sym_instance("power:PWR_FLAG", "#FLG01", "PWR_FLAG", "", 55.88, 48.26, 0, pins=["1"], hide_ref=True, val_xy=(55.88, 44.45), in_bom=False))
    items.append(sym_instance("power:PWR_FLAG", "#FLG02", "PWR_FLAG", "", 55.88, 66.04, 180, pins=["1"], hide_ref=True, val_xy=(55.88, 69.85), in_bom=False))
    items.append(sym_instance("power:+3V3", "#PWR01", "+3V3", "", 111.76, 48.26, 0, pins=["1"], hide_ref=True, val_xy=(111.76, 44.45), in_bom=False))
    items.append(sym_instance("power:GND", "#PWR02", "GND", "", 91.44, 66.04, 0, pins=["1"], hide_ref=True, val_xy=(91.44, 69.85), in_bom=False))

    # Segmented VBAT bus (every T-junction splits the wire cleanly!)
    items.append(wire(45.72, 53.34, 55.88, 53.34, "vbat_1"))
    items.append(wire(55.88, 53.34, 68.58, 53.34, "vbat_2"))
    items.append(wire(68.58, 53.34, 83.82, 53.34, "vbat_3"))
    items.append(wire(55.88, 48.26, 55.88, 53.34, "vbat_flg"))
    items.append(junction(55.88, 53.34, "vbat_flg_j"))
    items.append(junction(68.58, 53.34, "vbat_c1_j"))
    items.append(label("VBAT", 73.66, 53.34))

    # Regulated +3V3 output bus
    items.append(wire(99.06, 53.34, 111.76, 53.34, "vout_bus"))
    items.append(wire(111.76, 48.26, 111.76, 53.34, "vout_3v3"))
    items.append(junction(111.76, 53.34, "vout_c2_j"))

    # Segmented GND bus
    items.append(wire(45.72, 60.96, 55.88, 60.96, "gnd_1"))
    items.append(wire(55.88, 60.96, 68.58, 60.96, "gnd_2"))
    items.append(wire(68.58, 60.96, 91.44, 60.96, "gnd_3"))
    items.append(wire(91.44, 60.96, 111.76, 60.96, "gnd_4"))
    items.append(wire(55.88, 60.96, 55.88, 66.04, "gnd_flg"))
    items.append(wire(91.44, 60.96, 91.44, 66.04, "gnd_sym"))
    items.append(junction(55.88, 60.96, "gnd_flg_j"))
    items.append(junction(68.58, 60.96, "gnd_c1_j"))
    items.append(junction(91.44, 60.96, "gnd_u2_j"))

    # =========================================================================
    # 2. MICROCONTROLLER (Center: U1 ATtiny1614 + C3 100nF decoupling)
    # =========================================================================
    # U1 at (167.64, 121.92):
    #   Pin 1  (VCC)  at (167.64, 104.14)
    #   Pin 14 (GND)  at (167.64, 139.70)
    #   Left pins (x=152.40):
    #     Pin 9 (PB0) at y=111.76
    #     Pin 8 (PB1) at y=114.30
    #     Pin 7 (PB2) at y=116.84
    #     Pin 6 (PB3) at y=119.38
    #   Right pins (x=182.88):
    #     Pin 10 (PA0/UPDI) at y=111.76
    #     Pin 11 (PA1)      at y=114.30
    #     Pin 12 (PA2/BTN)  at y=116.84
    #     Pin 13 (PA3)      at y=119.38
    #     Pin 2  (PA4)      at y=121.92
    #     Pin 3  (PA5)      at y=124.46
    #     Pin 4  (PA6)      at y=127.00
    #     Pin 5  (PA7)      at y=129.54
    items.append(sym_instance(
        "MCU_Microchip_ATtiny:ATtiny1614-SS", "U1", "ATtiny1614-SSNR",
        "Package_SO:SOIC-14_3.9x8.7mm_P1.27mm",
        167.64, 121.92, 0,
        pins=[str(i) for i in range(1, 15)],
        ref_xy=(161.29, 101.60), val_xy=(167.64, 143.51),
        mpn="ATTINY1614-SSNR"
    ))
    items.append(sym_instance("power:+3V3", "#PWR03", "+3V3", "", 167.64, 96.52, 0, pins=["1"], hide_ref=True, val_xy=(167.64, 92.71), in_bom=False))
    items.append(sym_instance("power:GND", "#PWR04", "GND", "", 167.64, 147.32, 0, pins=["1"], hide_ref=True, val_xy=(167.64, 151.13), in_bom=False))
    items.append(wire(167.64, 96.52, 167.64, 104.14, "u1_vcc"))
    items.append(wire(167.64, 139.70, 167.64, 147.32, "u1_gnd"))

    # C3 (100nF) decoupling cleanly positioned to the right-above U1
    items.append(sym_instance(
        "Device:C", "C3", "100nF", "Capacitor_SMD:C_0603_1608Metric",
        182.88, 93.98, 0, pins=["1", "2"],
        ref_xy=(187.96, 92.71), val_xy=(187.96, 95.25),
        mpn="CL10B104KB8NNNC"
    ))
    items.append(sym_instance("power:+3V3", "#PWR05", "+3V3", "", 182.88, 86.36, 0, pins=["1"], hide_ref=True, val_xy=(182.88, 82.55), in_bom=False))
    items.append(sym_instance("power:GND", "#PWR06", "GND", "", 182.88, 101.60, 0, pins=["1"], hide_ref=True, val_xy=(182.88, 105.41), in_bom=False))
    items.append(wire(182.88, 86.36, 182.88, 90.17, "c3_vcc"))
    items.append(wire(182.88, 97.79, 182.88, 101.60, "c3_gnd"))

    # No-connect markers on unused MCU pins
    for pname, (px, py) in [
        ("PB3", (152.40, 119.38)),
        ("PA1", (182.88, 114.30)),
        ("PA3", (182.88, 119.38)),
        ("PA4", (182.88, 121.92)),
        ("PA5", (182.88, 124.46)),
        ("PA6", (182.88, 127.00)),
        ("PA7", (182.88, 129.54)),
    ]:
        items.append(no_connect(px, py, pname))

    # =========================================================================
    # 3. 5mm COMMON-ANODE RGB LED + CURRENT-LIMIT RESISTORS (Left of U1)
    # =========================================================================
    # Space R1/R2/R3 cleanly at 7.62mm vertical spacing so text never crowds!
    r_x = 121.92
    items.append(sym_instance(
        "Device:R", "R1", "82", "Resistor_SMD:R_0603_1608Metric",
        r_x, 111.76, 90, pins=["1", "2"],
        ref_xy=(r_x, 109.22), val_xy=(r_x, 114.30), mpn="RC0603FR-0782RL"
    ))
    items.append(sym_instance(
        "Device:R", "R2", "22", "Resistor_SMD:R_0603_1608Metric",
        r_x, 119.38, 90, pins=["1", "2"],
        ref_xy=(r_x, 116.84), val_xy=(r_x, 121.92), mpn="RC0603FR-0722RL"
    ))
    items.append(sym_instance(
        "Device:R", "R3", "22", "Resistor_SMD:R_0603_1608Metric",
        r_x, 127.00, 90, pins=["1", "2"],
        ref_xy=(r_x, 124.46), val_xy=(r_x, 129.54), mpn="RC0603FR-0722RL"
    ))

    # D1 (LED_RAGB, mirrored across Y) at (93.98, 119.38):
    #   Pin 1 (RK) at (99.06, 114.30)
    #   Pin 3 (GK) at (99.06, 119.38)
    #   Pin 4 (BK) at (99.06, 124.46)
    #   Pin 2 (A)  at (88.90, 119.38)
    items.append(sym_instance(
        "Device:LED_RAGB", "D1", "5mm RGB CA",
        "LED_THT:LED_D5.0mm-4_RGB",
        93.98, 119.38, 0, mirror="y", pins=["1", "2", "3", "4"],
        ref_xy=(93.98, 109.22), val_xy=(93.98, 129.54),
        mpn="5mm Clear RGB Common-Anode"
    ))
    items.append(sym_instance("power:+3V3", "#PWR07", "+3V3", "", 83.82, 114.30, 0, pins=["1"], hide_ref=True, val_xy=(83.82, 110.49), in_bom=False))
    items.append(wire(88.90, 119.38, 83.82, 119.38, "d1_anode_h"))
    items.append(wire(83.82, 119.38, 83.82, 114.30, "d1_anode_v"))

    # D1 cathodes -> R1/R2/R3 (clean orthogonal jogs for R and B)
    items.append(wire(99.06, 114.30, 109.22, 114.30, "d1_r1"))
    items.append(wire(109.22, 114.30, 109.22, 111.76, "d1_r2"))
    items.append(wire(109.22, 111.76, r_x - 3.81, 111.76, "d1_r3"))

    items.append(wire(99.06, 119.38, r_x - 3.81, 119.38, "d1_g"))

    items.append(wire(99.06, 124.46, 109.22, 124.46, "d1_b1"))
    items.append(wire(109.22, 124.46, 109.22, 127.00, "d1_b2"))
    items.append(wire(109.22, 127.00, r_x - 3.81, 127.00, "d1_b3"))

    # R1/R2/R3 right -> U1 PB0/PB1/PB2
    items.append(wire(r_x + 3.81, 111.76, 152.40, 111.76, "pwm_r"))
    items.append(label("PWM_R", 137.16, 111.76))

    items.append(wire(r_x + 3.81, 119.38, 132.08, 119.38, "pwm_g1"))
    items.append(wire(132.08, 119.38, 132.08, 114.30, "pwm_g2"))
    items.append(wire(132.08, 114.30, 152.40, 114.30, "pwm_g3"))
    items.append(label("PWM_G", 137.16, 114.30))

    items.append(wire(r_x + 3.81, 127.00, 134.62, 127.00, "pwm_b1"))
    items.append(wire(134.62, 127.00, 134.62, 116.84, "pwm_b2"))
    items.append(wire(134.62, 116.84, 152.40, 116.84, "pwm_b3"))
    items.append(label("PWM_B", 137.16, 116.84))

    # =========================================================================
    # 4. TACTILE BUTTON (Right of U1, connected to PA2 Pin 12)
    # =========================================================================
    items.append(sym_instance(
        "Switch:SW_Push", "SW1", "PTS810",
        "Button_Switch_SMD:SW_SPST_PTS810",
        215.90, 116.84, 0, pins=["1", "2"],
        ref_xy=(215.90, 113.03), val_xy=(215.90, 120.65),
        mpn="PTS810 SJM 250 SMTR LFS"
    ))
    items.append(sym_instance("power:GND", "#PWR08", "GND", "", 226.06, 121.92, 0, pins=["1"], hide_ref=True, val_xy=(226.06, 125.73), in_bom=False))
    items.append(wire(182.88, 116.84, 210.82, 116.84, "btn_wire"))
    items.append(label("BTN", 193.04, 116.84))
    items.append(wire(220.98, 116.84, 226.06, 116.84, "sw1_gnd1"))
    items.append(wire(226.06, 116.84, 226.06, 121.92, "sw1_gnd2"))

    # =========================================================================
    # 5. UPDI 3-PAD PROGRAMMING INTERFACE (Top-Right of U1, connected to PA0)
    # =========================================================================
    items.append(sym_instance(
        "Connector_Generic:Conn_01x03", "J1", "UPDI",
        "LuxMini:UPDI_Pads_1x03_P2.54mm",
        226.06, 93.98, 0, pins=["1", "2", "3"],
        ref_xy=(226.06, 86.36), val_xy=(226.06, 101.60),
        mpn="SMD Pads (3V3/GND/UPDI)"
    ))
    items.append(sym_instance("power:+3V3", "#PWR09", "+3V3", "", 213.36, 86.36, 0, pins=["1"], hide_ref=True, val_xy=(213.36, 82.55), in_bom=False))
    items.append(sym_instance("power:GND", "#PWR10", "GND", "", 210.82, 101.60, 0, pins=["1"], hide_ref=True, val_xy=(210.82, 105.41), in_bom=False))
    items.append(wire(220.98, 91.44, 213.36, 91.44, "j1_3v3_h"))
    items.append(wire(213.36, 91.44, 213.36, 86.36, "j1_3v3_v"))
    items.append(wire(220.98, 93.98, 210.82, 93.98, "j1_gnd_h"))
    items.append(wire(210.82, 93.98, 210.82, 101.60, "j1_gnd_v"))

    items.append(wire(220.98, 96.52, 215.90, 96.52, "updi_1"))
    items.append(wire(215.90, 96.52, 215.90, 111.76, "updi_2"))
    items.append(wire(215.90, 111.76, 182.88, 111.76, "updi_3"))
    items.append(label("UPDI", 193.04, 111.76))

    # Section Titles (cleanly separated from all symbols)
    items.append(text_note("1. POWER (2x CR1616 -> 3.3V, ~2uA Iq)", 33.02, 35.56, 1.8))
    items.append(text_note("2. RGB LED (Common Anode @ 3.3V, 25kHz PWM)", 73.66, 99.06, 1.5))
    items.append(text_note("3. MCU (ATtiny1614, 10MHz, <1uA Sleep)", 147.32, 73.66, 1.5))
    items.append(text_note("4. UPDI PROG & BUTTON", 205.74, 73.66, 1.5))

    sch = f'''(kicad_sch (version 20230121) (generator eeschema)

  (uuid {ROOT_UUID})

  (paper "A4")

  (title_block
    (title "Lux-Mini (Build A) - Custom LED Microlight")
    (date "2027-01-01")
    (rev "1.0")
    (company "Open Hardware")
    (comment 1 "ATtiny1614 + MCP1703A 3.3V LDO + 5mm CA RGB LED + 2x CR1616")
    (comment 2 "25 kHz Hardware PWM | 35 Colors | 9 Modes | <3 uA Standby")
  )

  (lib_symbols
{chr(10).join("    " + line for entry in lib_entries for line in entry.splitlines())}
  )

{chr(10).join(items)}

  (sheet_instances
    (path "/" (page "1"))
  )
)
'''
    with open(OUT_SCH, "w", encoding="utf-8") as f:
        f.write(sch)
    print(f"Wrote {OUT_SCH} ({len(sch)} bytes)")


if __name__ == "__main__":
    main()
