#!/usr/bin/env python3
"""Prepare a deterministic, CPU-renderable Florianópolis map-to-drone scene.

Run after build_city_scene.py and keyframe_drone_camera.py:
  blender -b floripa.blend --python prepare_floripa_render.py -- --output-prefix ./frames/floripa_ --width 1280 --height 720 --samples 8 --threads 4

The scene uses Cycles on CPU so a dedicated GPU is not required.
"""
from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path

import bpy


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", required=True, help="PNG sequence prefix, e.g. ./frames/floripa_")
    parser.add_argument("--width", type=int, default=1280)
    parser.add_argument("--height", type=int, default=720)
    parser.add_argument("--samples", type=int, default=8)
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--start-frame", type=int, default=1)
    parser.add_argument("--end-frame", type=int, default=480)
    return parser.parse_args(argv)


def set_principled_material(name: str, color, roughness: float, metallic: float = 0.0):
    material = bpy.data.materials.get(name)
    if material is None:
        material = bpy.data.materials.new(name)
    material.diffuse_color = (*color, 1.0)
    material.use_nodes = True
    nodes = material.node_tree.nodes
    shader = nodes.get("Principled BSDF")
    if shader is None:
        shader = nodes.new("ShaderNodeBsdfPrincipled")
    shader.inputs["Base Color"].default_value = (*color, 1.0)
    shader.inputs["Roughness"].default_value = roughness
    shader.inputs["Metallic"].default_value = metallic
    return material


def emission_material(name: str, color, strength: float = 1.0):
    material = bpy.data.materials.new(name)
    material.use_nodes = True
    nodes = material.node_tree.nodes
    nodes.clear()
    emission = nodes.new("ShaderNodeEmission")
    emission.inputs["Color"].default_value = (*color, 1.0)
    emission.inputs["Strength"].default_value = strength
    output = nodes.new("ShaderNodeOutputMaterial")
    material.node_tree.links.new(emission.outputs["Emission"], output.inputs["Surface"])
    return material


def add_camera_text(camera, body: str, name: str, size: float, location, material):
    curve = bpy.data.curves.new(name, type="FONT")
    curve.body = body
    curve.size = size
    curve.extrude = 0.0
    curve.bevel_depth = 0.0
    curve.space_character = 1.08
    text_object = bpy.data.objects.new(name, curve)
    bpy.context.scene.collection.objects.link(text_object)
    text_object.parent = camera
    text_object.location = location
    text_object.rotation_euler = (0.0, 0.0, 0.0)
    curve.materials.append(material)
    return text_object


def main():
    args = parse_args()
    if args.width < 640 or args.height < 360:
        raise SystemExit("Render resolution must be at least 640x360.")
    if not 1 <= args.samples <= 128:
        raise SystemExit("Samples must be between 1 and 128.")
    if not 1 <= args.threads <= 32:
        raise SystemExit("Threads must be between 1 and 32.")
    if args.start_frame < 1 or args.end_frame < args.start_frame:
        raise SystemExit("Frame range must satisfy 1 <= start-frame <= end-frame.")

    scene = bpy.context.scene
    camera = scene.camera
    if camera is None:
        raise SystemExit("The animated scene has no active camera. Run keyframe_drone_camera.py first.")

    # Restrained, high-contrast urban palette. Keep the base geometry readable.
    palette = {
        "City Building": ((0.43, 0.52, 0.62), 0.78, 0.08),
        "Road Asphalt": ((0.035, 0.055, 0.080), 0.92, 0.0),
        "Parks": ((0.035, 0.20, 0.14), 0.92, 0.0),
        "Water": ((0.018, 0.105, 0.18), 0.30, 0.18),
    }
    for name, (color, roughness, metallic) in palette.items():
        set_principled_material(name, color, roughness, metallic)

    ground_material = set_principled_material(
        "TS Floripa Deep Navy Ground", (0.012, 0.022, 0.040), 0.95, 0.0
    )
    # One continuous background surface under the local projected map.
    if bpy.data.objects.get("TS Deep Navy Ground") is None:
        mesh = bpy.data.meshes.new("TS Deep Navy Ground Mesh")
        mesh.from_pydata(
            [(-16000, -16000, -0.62), (16000, -16000, -0.62),
             (16000, 16000, -0.62), (-16000, 16000, -0.62)],
            [], [(0, 1, 2, 3)]
        )
        mesh.materials.append(ground_material)
        ground = bpy.data.objects.new("TS Deep Navy Ground", mesh)
        scene.collection.objects.link(ground)

    if scene.world is None:
        scene.world = bpy.data.worlds.new("TS Floripa Night Atmosphere")
    scene.world.use_nodes = True
    background = scene.world.node_tree.nodes.get("Background")
    if background:
        background.inputs["Color"].default_value = (0.006, 0.012, 0.024, 1.0)
        background.inputs["Strength"].default_value = 0.35

    for obj in scene.objects:
        if obj.type == "LIGHT" and obj.data.type == "SUN":
            obj.data.energy = 2.0
            if hasattr(obj.data, "angle"):
                obj.data.angle = math.radians(1.5)

    # Camera-space titles stay pinned to the frame during the animated fly-through.
    white = emission_material("TS Overlay White", (0.82, 0.91, 1.0), 1.0)
    cyan = emission_material("TS Overlay Cyan", (0.12, 0.72, 0.88), 1.0)
    add_camera_text(camera, "FLORIANÓPOLIS", "TS Title Florianopolis", 0.125, (-1.45, -0.50, -2.05), white)
    add_camera_text(camera, "SANTA CATARINA  /  BRASIL", "TS Subtitle Florianopolis", 0.045, (-1.445, -0.62, -2.05), cyan)
    add_camera_text(camera, "3D CITY RECONSTRUCTION  •  MAP TO DRONE", "TS Project Label", 0.031, (-1.445, -0.79, -2.05), white)
    add_camera_text(camera, "DATA: © OPENSTREETMAP CONTRIBUTORS  /  ODbL 1.0", "TS OSM Attribution", 0.024, (-1.445, -0.88, -2.05), white)

    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    # Ubuntu-packaged Blender may be built without OpenImageDenoiser (OIDN).
    # Keep the render portable across cloud CPU runners and compensate with more samples.
    scene.cycles.samples = max(args.samples, 16)
    scene.cycles.use_denoising = False
    scene.cycles.use_preview_denoising = False
    scene.render.threads_mode = "FIXED"
    scene.render.threads = args.threads
    scene.render.resolution_x = args.width
    scene.render.resolution_y = args.height
    scene.render.resolution_percentage = 100
    scene.render.fps = 24
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.image_settings.color_depth = "8"
    scene.render.film_transparent = False
    scene.render.use_persistent_data = True
    scene.render.filepath = str(Path(args.output_prefix).expanduser().resolve())
    scene.frame_start = args.start_frame
    scene.frame_end = args.end_frame

    try:
        scene.view_settings.view_transform = "AgX"
        scene.view_settings.look = "AgX - Medium High Contrast"
    except Exception:
        pass

    scene.camera.data.clip_start = 0.1
    scene.camera.data.clip_end = 50000.0
    scene.frame_set(scene.frame_start)

    output_prefix = Path(args.output_prefix).expanduser().resolve()
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)

    print(
        "FLORIPA_RENDER_READY",
        f"engine={scene.render.engine}",
        f"device={scene.cycles.device}",
        f"frames={scene.frame_start}-{scene.frame_end}",
        f"resolution={args.width}x{args.height}",
        f"samples={scene.cycles.samples}",
        "denoising=off (portable CPU build)",
        f"output={output_prefix}",
    )


if __name__ == "__main__":
    main()
