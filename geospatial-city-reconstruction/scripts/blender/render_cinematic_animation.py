#!/usr/bin/env python3
"""Prepare and render the Florianopolis OSM city scene in Blender headless.

Run:
  blender -b city.blend --python render_cinematic_animation.py -- \
    --output-dir ./output/frames --width 1280 --height 720 --fps 24

The script supports EEVEE (preferred) and Workbench (CPU-safe fallback).
"""
import argparse
import math
import sys
from pathlib import Path

import bpy


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--width", type=int, default=1280)
    parser.add_argument("--height", type=int, default=720)
    parser.add_argument("--fps", type=int, default=24)
    parser.add_argument("--samples", type=int, default=32)
    parser.add_argument("--engine", choices=("eevee", "workbench"), default="eevee")
    parser.add_argument("--smoke-test", action="store_true")
    return parser.parse_args(argv)


def set_material_color(name, color, roughness=0.82):
    mat = bpy.data.materials.get(name)
    if mat is None:
        mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1.0)
    mat.roughness = roughness
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (*color, 1.0)
        bsdf.inputs["Roughness"].default_value = roughness
    return mat


def configure_scene(args):
    scene = bpy.context.scene
    version = bpy.app.version
    eevee_engine = "BLENDER_EEVEE_NEXT" if version >= (4, 2, 0) else "BLENDER_EEVEE"

    # Keep the city palette coherent even on Blender builds that do not sync
    # Material.diffuse_color into the Principled BSDF automatically.
    set_material_color("City Building", (0.48, 0.57, 0.67), 0.76)
    set_material_color("Road Asphalt", (0.055, 0.075, 0.10), 0.92)
    set_material_color("Parks", (0.075, 0.22, 0.16), 0.90)
    set_material_color("Water", (0.025, 0.15, 0.27), 0.68)
    ground_mat = set_material_color("Deep Navy Ground", (0.018, 0.035, 0.060), 0.96)

    # Large ground plate gives the aerial camera a clean, consistent base.
    old_ground = bpy.data.objects.get("Cinematic Ground | Florianopolis")
    if old_ground:
        bpy.data.objects.remove(old_ground, do_unlink=True)
    bpy.ops.mesh.primitive_plane_add(size=40000.0, location=(0.0, 0.0, -0.85))
    ground = bpy.context.object
    ground.name = "Cinematic Ground | Florianopolis"
    ground.data.materials.append(ground_mat)

    # A restrained dark world keeps the model readable without a fake horizon.
    if scene.world is None:
        scene.world = bpy.data.worlds.new("Florianopolis | Deep Blue Atmosphere")
    world = scene.world
    world.use_nodes = True
    background = world.node_tree.nodes.get("Background")
    if background:
        background.inputs["Color"].default_value = (0.012, 0.025, 0.045, 1.0)
        background.inputs["Strength"].default_value = 0.45
    world.color = (0.012, 0.025, 0.045)

    # Retain the existing sun from the blockout and soften its angular size.
    sun = bpy.data.objects.get("City Sun")
    if sun and sun.type == "LIGHT":
        sun.data.energy = 2.2
        if hasattr(sun.data, "angle"):
            sun.data.angle = math.radians(18.0)

    scene.render.engine = eevee_engine if args.engine == "eevee" else "BLENDER_WORKBENCH"
    scene.render.resolution_x = args.width
    scene.render.resolution_y = args.height
    scene.render.resolution_percentage = 100
    scene.render.fps = args.fps
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.image_settings.color_depth = "8"
    scene.render.film_transparent = False
    scene.render.use_file_extension = True
    scene.render.use_persistent_data = True
    scene.render.threads_mode = "FIXED"
    scene.render.threads = 4

    if args.engine == "eevee":
        eevee = getattr(scene, "eevee", None)
        if eevee:
            for prop, value in (
                ("taa_render_samples", args.samples),
                ("taa_samples", args.samples),
                ("use_gtao", True),
                ("gtao_distance", 5.0),
                ("gtao_factor", 1.25),
            ):
                if hasattr(eevee, prop):
                    try:
                        setattr(eevee, prop, value)
                    except Exception:
                        pass
    else:
        shading = scene.display.shading
        shading.light = "STUDIO"
        shading.color_type = "MATERIAL"
        shading.show_shadows = True
        shading.show_cavity = True
        shading.cavity_type = "BOTH"
        shading.cavity_ridge_factor = 1.15
        shading.cavity_valley_factor = 1.0
        shading.background_type = "WORLD"

    # AgX preserves detail in bright building faces and dark roads.
    try:
        scene.view_settings.view_transform = "AgX"
        look_names = scene.view_settings.bl_rna.properties["look"].enum_items.keys()
        if "AgX - Medium High Contrast" in look_names:
            scene.view_settings.look = "AgX - Medium High Contrast"
    except Exception:
        pass

    camera = scene.camera
    if camera and camera.type == "CAMERA":
        camera.data.clip_start = 0.1
        camera.data.clip_end = 60000.0

    # The route script sets the exact frame range; preserve it.
    if scene.frame_end < scene.frame_start:
        raise RuntimeError("Invalid animation frame range.")
    scene.frame_set(scene.frame_start)
    return scene


def main():
    args = parse_args()
    if args.width < 320 or args.height < 180 or args.fps < 1:
        raise SystemExit("Output dimensions/FPS are outside safe limits.")
    args.output_dir = args.output_dir.expanduser().resolve()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    scene = configure_scene(args)
    blend_path = Path(bpy.data.filepath)
    if blend_path:
        bpy.ops.wm.save_as_mainfile(filepath=str(blend_path))

    if args.smoke_test:
        scene.render.filepath = str(args.output_dir / "smoke-test.png")
        bpy.ops.render.render(write_still=True)
        smoke = args.output_dir / "smoke-test.png"
        if not smoke.exists() or smoke.stat().st_size < 4096:
            raise RuntimeError("Blender smoke render did not produce a valid image.")
        print(f"BLENDER_SMOKE_OK engine={scene.render.engine} file={smoke} bytes={smoke.stat().st_size}")
        return

    scene.render.filepath = str(args.output_dir / "frame_")
    scene.frame_set(scene.frame_start)
    print(
        f"RENDER_START engine={scene.render.engine} version={bpy.app.version_string} "
        f"frames={scene.frame_start}-{scene.frame_end} size={args.width}x{args.height} fps={args.fps}"
    )
    bpy.ops.render.render(animation=True)
    expected = scene.frame_end - scene.frame_start + 1
    print(f"RENDER_FINISHED expected_frames={expected} output={args.output_dir}")


if __name__ == "__main__":
    main()
