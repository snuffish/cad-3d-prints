#!/usr/bin/env python3
"""Reusable house-style kit for high-res exploded assembly & wiring posters in cad-3d-prints.

Standard pipeline:
  1. Render real .stl/.step parts + exact-coordinate 3D electronics/fasteners in Blender Cycles
     with `film_transparent=True` and export normalized [0..1] anchors via `world_to_camera_view`.
  2. Composite the transparent render onto a 2000x2550 pure-white canvas with crisp NotoSans
     callouts, haloed leader lines, dashed explosion axes, and bottom engineering insets using
     the helpers below.
"""

import math
import os
from PIL import Image, ImageDraw, ImageFont

POSTER_W, POSTER_H = 2000, 2550

# Standard Apple/industrial-CAD poster palette
PALETTE = {
    "bg": "#FFFFFF",
    "title": "#0F172A",
    "subtitle": "#64748B",
    "rule": "#CBD5E1",
    "label_main": "#111827",
    "label_sub": "#475569",
    "leader": "#334155",
    "dot_default": "#1E293B",
    "axis": "#94A3B8",
    "red": "#DC2626",
    "blue": "#0284C7",
    "orange": "#EA580C",
    "copper": "#B45309",
    "green": "#15803D",
    "card_bg": "#FAFCFF",
    "card_border": "#94A3B8",
}

# Avoid Unicode arrow glyphs (e.g. U+2192, U+21C4) that render as tofu boxes in NotoSans;
# prefer plain words ("to", "&") or verified ASCII/Latin symbols (Ø, ×, °, ·, −, —, •).
SAFE_SYMBOLS_NOTE = "Verified glyphs in NotoSans: Ø × ° · − — •"


def load_font(size: int, weight: str = "regular") -> ImageFont.FreeTypeFont:
    paths = {
        "bold": [
            "/usr/share/fonts/noto/NotoSans-Bold.ttf",
            "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        ],
        "semibold": [
            "/usr/share/fonts/noto/NotoSans-SemiBold.ttf",
            "/usr/share/fonts/noto/NotoSans-Bold.ttf",
            "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf",
            "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        ],
        "regular": [
            "/usr/share/fonts/noto/NotoSans-Regular.ttf",
            "/usr/share/fonts/TTF/DejaVuSans.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/System/Library/Fonts/Supplemental/Arial.ttf",
        ],
    }
    for p in paths.get(weight, paths["regular"]):
        if os.path.isfile(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def make_blender_projector(
    res_x: int,
    res_y: int,
    target: tuple[float, float, float],
    az_deg: float,
    el_deg: float,
    dist: float,
    lens_mm: float = 85.0,
    sensor_mm: float = 36.0,
):
    """Exact pinhole projector matching Blender's camera (`sensor_fit='AUTO'`).

    Returns `project(world_xyz) -> (nx, ny)` in top-down normalized [0..1] image coords.
    """
    az = math.radians(az_deg)
    el = math.radians(el_deg)
    cam = (
        target[0] + dist * math.cos(el) * math.cos(az),
        target[1] + dist * math.cos(el) * math.sin(az),
        target[2] + dist * math.sin(el),
    )

    def sub(a, b):
        return (a[0] - b[0], a[1] - b[1], a[2] - b[2])

    def dot(a, b):
        return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]

    def cross(a, b):
        return (
            a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0],
        )

    def norm(a):
        length = math.sqrt(dot(a, a))
        return (a[0] / length, a[1] / length, a[2] / length)

    fwd = norm(sub(target, cam))
    right = norm(cross(fwd, (0.0, 0.0, 1.0)))
    up = cross(right, fwd)
    scale_px = (lens_mm / sensor_mm) * max(res_x, res_y)

    def project(pt: tuple[float, float, float]) -> tuple[float, float]:
        d = sub(pt, cam)
        zc = dot(d, fwd)
        xc = dot(d, right)
        yc = dot(d, up)
        nx = 0.5 + (xc / zc) * (scale_px / res_x)
        ny = 0.5 - (yc / zc) * (scale_px / res_y)
        return (nx, ny)

    return project


def text_size(draw: ImageDraw.ImageDraw, txt: str, font) -> tuple[int, int]:
    bb = draw.textbbox((0, 0), txt, font=font)
    return bb[2] - bb[0], bb[3] - bb[1]


def draw_header(draw: ImageDraw.ImageDraw, title: str, subtitle: str, width: int = POSTER_W, margin_x: int = 64):
    f_title = load_font(44, "bold")
    f_sub = load_font(22, "regular")
    draw.text((margin_x, 52), title, font=f_title, fill=PALETTE["title"])
    draw.text((margin_x, 112), subtitle, font=f_sub, fill=PALETTE["subtitle"])
    draw.line([(margin_x, 160), (width - margin_x, 160)], fill=PALETTE["rule"], width=2)


def draw_dashed_line(draw: ImageDraw.ImageDraw, p0, p1, fill=None, width: int = 2, dash: int = 10, gap: int = 8):
    fill = fill or PALETTE["axis"]
    x0, y0 = p0
    x1, y1 = p1
    dx, dy = x1 - x0, y1 - y0
    dist = math.hypot(dx, dy)
    if dist < 1:
        return
    ux, uy = dx / dist, dy / dist
    cur = 0.0
    while cur < dist:
        end = min(cur + dash, dist)
        draw.line(
            [(x0 + ux * cur, y0 + uy * cur), (x0 + ux * end, y0 + uy * end)],
            fill=fill,
            width=width,
        )
        cur += dash + gap


def draw_leader(draw: ImageDraw.ImageDraw, p_start, p_elbow, p_target, line_col=None, dot_col=None):
    line_col = line_col or PALETTE["leader"]
    dot_col = dot_col or PALETTE["dot_default"]
    pts = [p_start, p_target] if p_elbow is None else [p_start, p_elbow, p_target]
    for i in range(len(pts) - 1):
        draw.line([pts[i], pts[i + 1]], fill="#FFFFFF", width=5)
    for i in range(len(pts) - 1):
        draw.line([pts[i], pts[i + 1]], fill=line_col, width=2)
    tx, ty = p_target
    draw.ellipse([tx - 8, ty - 8, tx + 8, ty + 8], fill="#FFFFFF")
    draw.ellipse([tx - 5.5, ty - 5.5, tx + 5.5, ty + 5.5], fill=dot_col)


def draw_callout_left(
    draw: ImageDraw.ImageDraw,
    x_left: int,
    y_top: int,
    title: str,
    lines: list,
    target_pt: tuple[int, int],
    title_col: str | None = None,
    line_col: str | None = None,
    dot_col: str | None = None,
    elbow_x: int | None = None,
):
    f_main = load_font(23, "bold")
    f_sub = load_font(18, "regular")
    title_col = title_col or PALETTE["label_main"]
    line_col = line_col or PALETTE["leader"]
    dot_col = dot_col or (title_col if title_col != PALETTE["label_main"] else PALETTE["dot_default"])

    draw.text((x_left, y_top), title, font=f_main, fill=title_col)
    tw, th = text_size(draw, title, f_main)
    cy = y_top + th + 6
    for ln in lines:
        txt, col = ln if isinstance(ln, tuple) else (ln, PALETTE["label_sub"])
        draw.text((x_left, cy), txt, font=f_sub, fill=col)
        _, lh = text_size(draw, txt, f_sub)
        cy += lh + 4

    p_start = (x_left + tw + 14, y_top + th // 2 + 2)
    p_elbow = (elbow_x, p_start[1]) if (elbow_x is not None and elbow_x > p_start[0] + 10) else None
    draw_leader(draw, p_start, p_elbow, target_pt, line_col=line_col, dot_col=dot_col)


def draw_callout_right(
    draw: ImageDraw.ImageDraw,
    x_left: int,
    y_top: int,
    title: str,
    lines: list,
    target_pt: tuple[int, int],
    title_col: str | None = None,
    line_col: str | None = None,
    dot_col: str | None = None,
    elbow_x: int | None = None,
):
    f_main = load_font(23, "bold")
    f_sub = load_font(18, "regular")
    title_col = title_col or PALETTE["label_main"]
    line_col = line_col or PALETTE["leader"]
    dot_col = dot_col or (title_col if title_col != PALETTE["label_main"] else PALETTE["dot_default"])

    draw.text((x_left, y_top), title, font=f_main, fill=title_col)
    _, th = text_size(draw, title, f_main)
    cy = y_top + th + 6
    for ln in lines:
        txt, col = ln if isinstance(ln, tuple) else (ln, PALETTE["label_sub"])
        draw.text((x_left, cy), txt, font=f_sub, fill=col)
        _, lh = text_size(draw, txt, f_sub)
        cy += lh + 4

    p_start = (x_left - 14, y_top + th // 2 + 2)
    p_elbow = (elbow_x, p_start[1]) if (elbow_x is not None and elbow_x < p_start[0] - 10) else None
    draw_leader(draw, p_start, p_elbow, target_pt, line_col=line_col, dot_col=dot_col)


def draw_inset_frame(draw: ImageDraw.ImageDraw, box: tuple[int, int, int, int], title: str):
    x0, y0, x1, _ = box
    draw.rounded_rectangle(box, radius=18, fill=PALETTE["card_bg"], outline=PALETTE["card_border"], width=2)
    draw.text((x0 + 28, y0 + 20), title, font=load_font(22, "bold"), fill=PALETTE["title"])
    draw.line([(x0 + 28, y0 + 54), (x1 - 28, y0 + 54)], fill="#E2E8F0", width=2)
