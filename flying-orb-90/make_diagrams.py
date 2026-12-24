#!/usr/bin/env python3
"""Draw assembly_wiring_diagram.png and circuit_wiring_map.png.

Run `render_previews.py mesh` and `render_previews.py poster` first.
"""

import json
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tools"))
import assembly_diagram_kit as k  # noqa: E402

TMP = Path(tempfile.gettempdir()) / "flying_orb_90"
RED, BLACK, GREEN, BLUE, ORANGE = "#DC2626", "#1E293B", "#15803D", "#0284C7", "#EA580C"


def wire(d, pts, col, w=6):
    d.line(pts, fill="#FFFFFF", width=w + 6, joint="curve")
    d.line(pts, fill=col, width=w, joint="curve")


def block(d, x, y, w, h, title, sub, pins_l=(), pins_r=(), fill="#EEF4FA"):
    d.rounded_rectangle((x, y, x + w, y + h), 16, fill=fill, outline=k.PALETTE["card_border"], width=3)
    d.text((x + w / 2, y + 34), title, font=k.load_font(26, "bold"), fill=k.PALETTE["title"], anchor="mm")
    for i, s in enumerate(sub):
        d.text((x + w / 2, y + 66 + 26 * i), s, font=k.load_font(18), fill=k.PALETTE["label_sub"], anchor="mm")
    f = k.load_font(19, "bold")
    for name, py in pins_l:
        d.ellipse((x - 9, y + py - 9, x + 9, y + py + 9), fill="#F59E0B", outline=BLACK, width=2)
        d.text((x + 18, y + py), name, font=f, fill=BLACK, anchor="lm")
    for name, py in pins_r:
        d.ellipse((x + w - 9, y + py - 9, x + w + 9, y + py + 9), fill="#F59E0B", outline=BLACK, width=2)
        d.text((x + w - 18, y + py), name, font=f, fill=BLACK, anchor="rm")


def circuit():
    im = Image.new("RGB", (2000, 1300), "white")
    d = ImageDraw.Draw(im)
    k.draw_header(d, "FLYING ORB 90 · WIRING MAP", "Battery feeds the ESC, the controller and the LEDs directly. There is no switch: the battery plug is the switch.", 2000)
    ybus, gbus = 330, 1130
    # buses first, so blocks sit on top
    wire(d, [(330, 520), (440, 520), (440, ybus), (1700, ybus)], RED, 8)
    wire(d, [(330, 600), (440, 600), (440, gbus), (1700, gbus)], BLACK, 8)
    f = k.load_font(20, "bold")
    d.text((460, ybus - 30), "BATTERY +  (3.3 to 4.35 V)", font=f, fill=RED, anchor="lm")
    d.text((460, gbus + 32), "BATTERY −  (common ground)", font=f, fill=BLACK, anchor="lm")
    # controller
    wire(d, [(600, 520), (540, 520), (540, ybus)], RED)
    wire(d, [(600, 600), (540, 600), (540, gbus)], BLACK)
    # esc
    wire(d, [(1230, 480), (1180, 480), (1180, ybus)], RED)
    wire(d, [(1230, 560), (1140, 560), (1140, gbus)], BLACK)
    wire(d, [(980, 640), (1230, 640)], ORANGE)
    d.text((1000, 615), "D2: throttle", font=k.load_font(18, "bold"), fill=ORANGE, anchor="lm")
    # motor
    for y in (480, 560, 640):
        wire(d, [(1530, y), (1680, y)], BLUE)
    d.text((1605, 448), "any order", font=k.load_font(17), fill=BLUE, anchor="mm")
    # height sensor
    for y, y2, c, x in ((700, 1040, RED, 1075), (760, 1000, BLUE, 1050), (820, 960, GREEN, 1025), (880, 920, BLACK, 1000)):
        wire(d, [(980, y), (x, y), (x, y2), (1230, y2)], c)
    # leds
    wire(d, [(1700, ybus), (1970, ybus), (1970, 910), (1940, 910)], RED)
    wire(d, [(1760, 1030), (1760, gbus), (1700, gbus)], BLACK)
    # redraw the buses over the branch halos and mark the joints
    d.line([(440, ybus), (1970, ybus)], fill=RED, width=8)
    d.line([(440, gbus), (1760, gbus)], fill=BLACK, width=8)
    for x, y, c in ((540, ybus, RED), (1180, ybus, RED), (540, gbus, BLACK), (1140, gbus, BLACK)):
        d.ellipse((x - 10, y - 10, x + 10, y + 10), fill=c)
    block(d, 60, 440, 270, 230, "BATTERY", ["1S LiHV 300 mAh"], pins_r=(("+", 80), ("−", 160)), fill="#FEF3C7")
    block(d, 600, 420, 380, 520, "CONTROLLER", ["XIAO nRF52840 Sense"],
          pins_l=(("BAT +", 100), ("BAT −", 180)),
          pins_r=(("D2", 220), ("3V3", 280), ("SDA  D4", 340), ("SCL  D5", 400), ("GND", 460)), fill="#DBEAFE")
    d.text((790, 905), "BAT pads are on the back", font=k.load_font(17), fill=k.PALETTE["label_sub"], anchor="mm")
    block(d, 1230, 400, 300, 300, "ESC", [], pins_l=(("+", 80), ("−", 160), ("signal", 240)),
          pins_r=(("A", 80), ("B", 160), ("C", 240)), fill="#DCFCE7")
    d.text((1380, 725), "1S, 7 A, no 5 V output", font=k.load_font(17), fill=k.PALETTE["label_sub"], anchor="mm")
    block(d, 1680, 420, 260, 280, "MOTOR", ["1103, 11000 KV"], fill="#E5E7EB")
    block(d, 1230, 800, 330, 280, "HEIGHT SENSOR", ["VL53L1X, looks down"],
          pins_l=(("GND", 120), ("SCL", 160), ("SDA", 200), ("VIN", 240)), fill="#F3E8FF")
    block(d, 1610, 850, 330, 180, "4 × LED, 3 mm", ["Each with its own", "100 ohm resistor", "in the + leg"], fill="#E0F2FE")
    d.text((64, 1230), "Swap any two motor wires if the propeller blows up instead of down. Fit the propeller only for the thrust test and for flying.",
           font=k.load_font(22, "bold"), fill=RED)
    im.save(HERE / "circuit_wiring_map.png")


def poster():
    im = Image.new("RGB", (k.POSTER_W, k.POSTER_H), "white")
    d = ImageDraw.Draw(im)
    k.draw_header(d, "FLYING ORB 90 · EXPLODED ASSEMBLY & WIRING", "Ø90 mm single-propeller flying ball · PETG cage 11.2 g · about 30 g ready to fly")
    r = Image.open(TMP / "poster.png")
    H = 1690
    W = round(H * r.width / r.height)
    X, Y = (k.POSTER_W - W) // 2, 172
    a = json.loads((TMP / "anchors.json").read_text())
    k.draw_dashed_line(d, (1000, 185), (1000, 1850))
    r = r.resize((W, H), Image.LANCZOS)
    im.paste(r, (X, Y), r)

    def at(p):
        return (int(X + p[0] * W), int(Y + p[1] * H))

    left = [("hub_top", 205, "Top hub", ["Print 2, same part as the bottom"]),
            ("ring_+29", 380, "Middle rings, Ø78.7", ["Print 2, one per half"]),
            ("propeller", 560, "Propeller", ["65 mm two-blade, 1.5 mm bore", "Must push air down"]),
            ("core", 775, "Core", ["Motor mount, battery tunnel,", "4 LED seats, snaps onto 4 ribs"]),
            ("battery", 925, "Battery", ["1S LiHV 300 mAh, 50 × 11 × 6.5 mm", "Slides in through the cage"]),
            ("rib_01", 1290, "Ribs", ["Print 16, all identical"]),
            ("ring_-56", 1590, "Polar rings, Ø49", ["Print 2, one per half"])]
    right = [("ring_+0", 440, "Equator ring, Ø90", ["Print 1"]),
             ("motor", 655, "Motor", ["1103, 11000 KV brushless", "3 × M1.4 × 3 screws from below"]),
             ("leds", 830, "4 × 3 mm LED", ["Push up from below"]),
             ("esc", 960, "ESC", ["1S, 7 A, foam tape on tunnel side"]),
             ("xiao", 1075, "Controller", ["XIAO nRF52840 Sense", "USB-C faces out between the ribs"]),
             ("tof", 1590, "Height sensor", ["VL53L1X, looks down", "through the bottom hub"]),
             ("hub_bottom", 1735, "Bottom hub", ["Slots face up"])]
    for key, y, t, ls in left:
        k.draw_callout_left(d, 64, y, t, ls, at(a[key]["left"]))
    for key, y, t, ls in right:
        k.draw_callout_right(d, 1520, y, t, ls, at(a[key]["right"]))

    # inset 1: the half-lap joint, to scale (32 px per mm)
    k.draw_inset_frame(d, (64, 1900, 980, 2490), "HOW A RING LOCKS ONTO A RIB (SECTION, EQUATOR)")
    s = 62
    ox, oy = 420, 2230
    blue, silver = "#7BA7C7", "#CBD5E1"
    d.rectangle((ox - 1.8 * s, oy - 200, ox, oy + 200), fill=blue)
    d.rectangle((ox - 0.9 * s, oy - 0.65 * s, ox + 1, oy + 0.65 * s), fill=k.PALETTE["card_bg"])
    d.rectangle((ox - 0.85 * s, oy - 0.6 * s, ox + 0.15 * s, oy + 0.6 * s), fill=silver, outline=BLACK, width=2)
    fb, fr = k.load_font(20, "bold"), k.load_font(18)
    d.text((ox - 1.8 * s - 16, 2070), "Rib, 1.8 mm deep", font=fb, fill="#1D4E6F", anchor="rm")
    d.text((ox + 40, oy), "Ring, 1.2 mm tall", font=fb, fill=BLACK, anchor="lm")
    d.text((ox + 40, oy + 32), "0.05 mm gap all round", font=fr, fill=k.PALETTE["label_sub"], anchor="lm")
    d.text((ox + 40, oy + 58), "One drop of thin CA glue", font=fr, fill=k.PALETTE["label_sub"], anchor="lm")
    d.text((ox - 1.8 * s - 16, oy), "Inside", font=fr, fill=k.PALETTE["label_sub"], anchor="rm")
    d.text((ox + 40, 2070), "Outside", font=fr, fill=k.PALETTE["label_sub"], anchor="lm")

    # inset 2: wiring summary
    k.draw_inset_frame(d, (1020, 1900, 1936, 2490), "WIRING IN SHORT (FULL MAP IN CIRCUIT_WIRING_MAP.PNG)")
    rows = [(RED, "Battery +", "ESC +, controller BAT +, LED resistors"),
            (BLACK, "Battery −", "ESC −, controller BAT −, LED − legs"),
            (ORANGE, "Controller D2", "ESC signal"),
            (BLUE, "Controller D4", "height sensor SDA"),
            (GREEN, "Controller D5", "height sensor SCL"),
            (RED, "Controller 3V3", "height sensor VIN"),
            (BLACK, "Controller GND", "height sensor GND"),
            (BLUE, "ESC A, B, C", "motor, any order")]
    for i, (c, x1, x2) in enumerate(rows):
        y = 1995 + i * 58
        d.line((1050, y, 1110, y), fill=c, width=8)
        d.text((1130, y), x1, font=fb, fill=BLACK, anchor="lm")
        d.text((1370, y), x2, font=fr, fill=k.PALETTE["label_sub"], anchor="lm")
    im.save(HERE / "assembly_wiring_diagram.png")


if __name__ == "__main__":
    circuit()
    poster()
