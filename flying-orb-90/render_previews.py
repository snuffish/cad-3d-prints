#!/usr/bin/env python3
"""Render the orb with Blender Cycles (bpy).

  python render_previews.py mesh            write meshes to the temp folder (do this first)
  python render_previews.py hero top ...    render those views: hero top bottom exploded poster
"""

import json
import math
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
TMP = Path(tempfile.gettempdir()) / "flying_orb_90"

# Vertical offsets for the exploded views (mm)
EXPLODE = {"hub_top": 238, "ring_+56": 222, "ring_+29": 216, "ring_+0": 214, "propeller": 182, "motor": 167,
           "screws": 146, "core": 144, "leds": 128, "battery": 115, "esc": 115, "xiao": 100, "tof": -76,
           "ring_-29": -50, "ring_-56": -62, "hub_bottom": -90}
COLORS = {"rib": (0.10, 0.27, 0.42), "ring": (0.42, 0.50, 0.58), "hub": (0.42, 0.50, 0.58),
          "core": (0.06, 0.07, 0.09), "propeller": (0.85, 0.22, 0.03), "motor": (0.25, 0.25, 0.28),
          "battery": (0.75, 0.50, 0.04), "esc": (0.03, 0.25, 0.12), "xiao": (0.02, 0.10, 0.30), "tof": (0.30, 0.05, 0.35),
          "leds": (0.75, 0.85, 0.95), "screws": (0.5, 0.5, 0.5)}


def write_meshes():
    import build_flying_orb as b
    from build123d import export_stl
    TMP.mkdir(exist_ok=True)
    *_, flight = b.build()
    for k, s in {**flight, **b.make_bought()}.items():
        export_stl(s, str(TMP / f"{k}.stl"), tolerance=0.02, angular_tolerance=0.15)


def render(view):
    import bpy
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector

    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    exploded = view in ("exploded", "poster")
    objs = {}
    for f in sorted(TMP.glob("*.stl")):
        bpy.ops.wm.stl_import(filepath=str(f))
        o = bpy.context.selected_objects[0]
        key = f.stem
        o.location.z = EXPLODE.get(key, 0) if exploded else 0
        if view == "bottom":
            o.rotation_euler.x = math.pi
        kind = key.split("_")[0]
        m = bpy.data.materials.new(key)
        m.use_nodes = True
        p = m.node_tree.nodes["Principled BSDF"]
        p.inputs["Base Color"].default_value = (*COLORS[kind], 1)
        p.inputs["Roughness"].default_value = 0.35
        p.inputs["Metallic"].default_value = 0.8 if kind in ("motor", "screws") else 0
        if kind == "leds":
            p.inputs["Emission Color"].default_value = (0.2, 0.6, 1, 1)
            p.inputs["Emission Strength"].default_value = 3 if not exploded else 0.5
        o.data.materials.clear()
        o.data.materials.append(m)
        objs[key] = o
    bpy.context.view_layer.update()

    if exploded:
        target, az, el, dist = Vector((0, 0, 75)), 62, 20, 1040
    elif view == "hero":
        target, az, el, dist = Vector((0, 0, 0)), 62, 22, 275
    else:
        target, az, el, dist = Vector((0, 0, 0)), 90, 89.9 if view == "top" else 62, 275
    a, e = math.radians(az), math.radians(el)
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    cam.location = target + dist * Vector((math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)))
    cam.rotation_euler = (target - cam.location).to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = 85
    cam.data.clip_end = 5000
    sc.collection.objects.link(cam)
    sc.camera = cam

    for loc, power, size in (((300, 250, 420), 5.5e6, 220), ((-350, 200, 200), 2.5e6, 300), ((0, -400, 300), 3e6, 250)):
        l = bpy.data.lights.new("key", "AREA")
        l.energy, l.size = power * (2.0 if exploded else 1), size
        o = bpy.data.objects.new("key", l)
        o.location = Vector(loc) + (Vector((0, 0, 88)) if exploded else Vector())
        o.rotation_euler = (target - o.location).to_track_quat("-Z", "Y").to_euler()
        sc.collection.objects.link(o)
    sc.world = bpy.data.worlds.new("w")
    sc.world.use_nodes = True
    sc.world.node_tree.nodes["Background"].inputs[0].default_value = (0.32, 0.34, 0.37, 1)

    sc.render.engine = "CYCLES"
    sc.cycles.samples = 32
    sc.cycles.use_denoising = True
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.exposure = -1.5 if exploded else -1.7
    sc.render.threads_mode, sc.render.threads = "FIXED", 1
    sc.render.film_transparent = view == "poster"
    sc.render.resolution_x, sc.render.resolution_y = (1000, 1786) if exploded else (1200, 1200)
    out = TMP / "poster.png" if view == "poster" else HERE / f"preview_orb_{view}.png"
    sc.render.filepath = str(out)
    bpy.ops.render.render(write_still=True)
    if view == "poster":
        anchors = {}
        for k, o in objs.items():
            vs = [o.matrix_world @ v.co for v in o.data.vertices]
            pr = [world_to_camera_view(sc, cam, v) for v in vs]
            anchors[k] = {"left": min((p.x, 1 - p.y) for p in pr), "right": max((p.x, 1 - p.y) for p in pr),
                          "center": tuple(sum(c) / len(pr) for c in zip(*((p.x, 1 - p.y) for p in pr)))}
        (TMP / "anchors.json").write_text(json.dumps(anchors))


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        write_meshes() if arg == "mesh" else render(arg)
