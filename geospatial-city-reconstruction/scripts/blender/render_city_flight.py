"""Render a low-cost Blender workbench city flythrough preview."""
import argparse
import sys
from pathlib import Path
import bpy
from mathutils import Vector

def arguments():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--outdir", required=True, type=Path)
    p.add_argument("--width", type=int, default=960)
    p.add_argument("--height", type=int, default=540)
    p.add_argument("--fps", type=int, default=12)
    p.add_argument("--end-frame", type=int, default=72)
    p.add_argument("--save-blend", type=Path, default=None)
    return p.parse_args(argv)

def add_ground(scene):
    if bpy.data.objects.get("TS City Ground") is not None:
        return
    points = []
    for obj in scene.objects:
        if obj.type not in {"MESH", "CURVE"} or obj.hide_render:
            continue
        try:
            points.extend([obj.matrix_world @ Vector(corner) for corner in obj.bound_box])
        except Exception:
            continue
    if points:
        min_x, max_x = min(p.x for p in points), max(p.x for p in points)
        min_y, max_y = min(p.y for p in points), max(p.y for p in points)
        cx, cy = (min_x + max_x) / 2, (min_y + max_y) / 2
        width, height = max(1000.0, max_x-min_x)*1.18, max(1000.0, max_y-min_y)*1.18
    else:
        cx = cy = 0.0
        width = height = 3000.0
    material = bpy.data.materials.new("TS City Ground | muted terrain")
    material.diffuse_color = (0.11, 0.15, 0.14, 1.0)
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(cx, cy, -0.55))
    ground = bpy.context.object
    ground.name = "TS City Ground"
    ground.dimensions = (width, height, 0.0)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    ground.data.materials.append(material)

def main():
    a = arguments()
    scene = bpy.context.scene
    if scene.camera is None:
        raise SystemExit("Scene has no camera; run the drone keyframe script first.")
    a.outdir = a.outdir.expanduser().resolve()
    a.outdir.mkdir(parents=True, exist_ok=True)
    add_ground(scene)
    scene.camera.data.clip_start = 0.1
    scene.camera.data.clip_end = max(scene.camera.data.clip_end, 50000.0)
    scene.render.engine = "BLENDER_WORKBENCH"
    shade = scene.display.shading
    shade.light = "STUDIO"
    shade.color_type = "MATERIAL"
    shade.background_type = "WORLD"
    shade.show_shadows = True
    shade.show_cavity = True
    shade.cavity_type = "BOTH"
    shade.cavity_ridge_factor = 1.0
    shade.cavity_valley_factor = 1.0
    scene.render.resolution_x = a.width
    scene.render.resolution_y = a.height
    scene.render.resolution_percentage = 100
    scene.render.fps = a.fps
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.film_transparent = False
    scene.render.use_file_extension = True
    scene.render.use_compositing = False
    scene.render.use_sequencer = False
    scene.render.filepath = str(a.outdir / "frame_")
    scene.frame_start = 1
    scene.frame_end = a.end_frame
    scene.render.threads_mode = "FIXED"
    scene.render.threads = 4
    save_path = a.save_blend.expanduser().resolve() if a.save_blend else a.outdir / "florianopolis_drone_preview.blend"
    save_path.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(save_path))
    print(f"RENDER_START engine={scene.render.engine} size={a.width}x{a.height} fps={a.fps} frames={a.end_frame}")
    bpy.ops.render.render(animation=True)
    print(f"RENDER_DONE blend={save_path} frames_dir={a.outdir}")

if __name__ == "__main__":
    main()
