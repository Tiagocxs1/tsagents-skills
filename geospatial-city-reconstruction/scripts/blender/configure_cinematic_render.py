"""Configure and render a cinematic CPU-only Blender flythrough.

Run after build_city_scene.py and keyframe_drone_camera.py:
  blender -b city_blockout.blend --threads 4 --python configure_cinematic_render.py -- \
    --output ./output/florianopolis-3d-aerial-reveal.mp4 --width 1280 --height 720

This creates an illustrative OpenStreetMap massing animation, not a photoreal scan.
"""
import argparse
import sys
from pathlib import Path

import bpy


def args():
    raw = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--output", required=True)
    p.add_argument("--width", type=int, default=1280)
    p.add_argument("--height", type=int, default=720)
    p.add_argument("--samples", type=int, default=4)
    return p.parse_args(raw)


def principled(name, color, roughness=0.82, metallic=0.0):
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1.0)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (*color, 1.0)
        bsdf.inputs["Roughness"].default_value = roughness
        bsdf.inputs["Metallic"].default_value = metallic
    return mat


def make_camera_label(camera, body, name, local_location, size, material, align="LEFT"):
    curve = bpy.data.curves.new(name, "FONT")
    curve.body = body
    curve.size = size
    curve.align_x = align
    curve.extrude = 0
    obj = bpy.data.objects.new(name, curve)
    bpy.context.scene.collection.objects.link(obj)
    obj.parent = camera
    obj.location = local_location
    obj.rotation_euler = (0.0, 0.0, 0.0)
    curve.materials.append(material)
    return obj


def main():
    a = args()
    scene = bpy.context.scene
    camera = scene.camera
    if camera is None:
        raise SystemExit("The scene has no animated camera. Keyframe the route first.")

    # Restrained nocturnal coastal-city palette; preserve the mapped geometry.
    palette = {
        "City Building": (0.50, 0.57, 0.66),
        "Road Asphalt": (0.15, 0.19, 0.23),
        "Parks": (0.055, 0.22, 0.15),
        "Water": (0.018, 0.095, 0.17),
    }
    for name, color in palette.items():
        if bpy.data.materials.get(name):
            principled(name, color, roughness=0.88, metallic=0.06 if name == "City Building" else 0.0)

    ground = principled("Deep Coastal Ground", (0.012, 0.022, 0.038), roughness=1.0)
    bpy.ops.mesh.primitive_plane_add(size=14000, location=(0, 0, -0.62))
    plane = bpy.context.object
    plane.name = "Deep Coastal Ground | render background"
    plane.data.materials.append(ground)

    # Keep a stable graphic title in camera space, outside the main mapped view.
    title_mat = bpy.data.materials.new("Title | soft ivory emission")
    title_mat.diffuse_color = (0.86, 0.91, 0.95, 1.0)
    title_mat.use_nodes = True
    nodes = title_mat.node_tree.nodes
    bsdf = nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (0.86, 0.91, 0.95, 1.0)
        emission_input = "Emission Color" if "Emission Color" in bsdf.inputs else "Emission"
        if emission_input in bsdf.inputs:
            bsdf.inputs[emission_input].default_value = (0.72, 0.84, 0.95, 1.0)
        if "Emission Strength" in bsdf.inputs:
            bsdf.inputs["Emission Strength"].default_value = 1.0
        bsdf.inputs["Roughness"].default_value = 1.0

    make_camera_label(camera, "FLORIANÓPOLIS", "Title | Florianópolis",
                      (-5.65, -3.15, -10.0), 0.43, title_mat)
    make_camera_label(camera, "SANTA CATARINA  /  BRAZIL  •  URBAN 3D STUDY",
                      "Subtitle | location and format",
                      (-5.62, -3.56, -10.0), 0.16, title_mat)
    make_camera_label(camera, "OPENSTREETMAP  •  ESTIMATED BUILDING HEIGHTS",
                      "Attribution | OSM massing",
                      (5.65, 3.28, -10.0), 0.12, title_mat, align="RIGHT")

    # Use CPU Cycles: no local or cloud GPU dependency.
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = max(1, a.samples)
    scene.cycles.use_denoising = True
    scene.render.threads_mode = "FIXED"
    scene.render.threads = 4
    scene.render.resolution_x = a.width
    scene.render.resolution_y = a.height
    scene.render.resolution_percentage = 100
    scene.render.fps = 24
    scene.render.fps_base = 1.0
    scene.render.image_settings.file_format = "FFMPEG"
    scene.render.ffmpeg.format = "MPEG4"
    scene.render.ffmpeg.codec = "H264"
    scene.render.ffmpeg.constant_rate_factor = "MEDIUM"
    scene.render.ffmpeg.ffmpeg_preset = "GOOD"
    scene.render.ffmpeg.audio_codec = "NONE"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.film_transparent = False

    world = scene.world or bpy.data.worlds.new("Florianópolis | deep blue night")
    scene.world = world
    world.use_nodes = True
    background = world.node_tree.nodes.get("Background")
    if background:
        background.inputs["Color"].default_value = (0.006, 0.012, 0.023, 1.0)
        background.inputs["Strength"].default_value = 0.35

    try:
        scene.view_settings.view_transform = "AgX"
        scene.view_settings.look = "AgX - Medium High Contrast"
    except Exception:
        pass

    camera.data.lens = 24
    camera.data.clip_start = 0.1
    camera.data.clip_end = 50000
    scene.render.filepath = str(Path(a.output).expanduser().resolve())
    scene["project_title"] = "Florianópolis | cinematic OSM 3D massing flythrough"
    scene["render_method"] = "Blender Cycles CPU"
    scene["source_and_limitations"] = (
        "© OpenStreetMap contributors, ODbL 1.0. Buildings are extruded from footprints; "
        "heights without source values are estimates. This is not photogrammetry or a photoreal scan."
    )

    output = Path(a.output).expanduser().resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    blend_output = output.with_suffix(".blend")
    bpy.ops.wm.save_as_mainfile(filepath=str(blend_output))
    print(f"RENDER_START frames={scene.frame_start}-{scene.frame_end} "
          f"size={a.width}x{a.height} samples={scene.cycles.samples} output={output}", flush=True)
    bpy.ops.render.render(animation=True)
    print(f"RENDER_COMPLETE output={output}", flush=True)


if __name__ == "__main__":
    main()
