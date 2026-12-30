"""Build an OSM city massing scene, optionally draped over Copernicus GLO-30 relief.

This is still a geographic blockout, not a photoreal city scan. Building heights
without explicit OSM height/levels tags remain estimates.
"""
import argparse
import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

SCRIPT_DIR = str(Path(__file__).resolve().parent.parent)
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)
from terrain_grid import sample_height


def parse():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--building-limit", type=int, default=25000)
    parser.add_argument("--road-width-m", type=float, default=4.0)
    parser.add_argument("--camera-margin", type=float, default=1.12)
    return parser.parse_args(argv)


def coll(scene, name):
    collection = bpy.data.collections.new(name)
    scene.collection.children.link(collection)
    return collection


def material(name, color, roughness=0.85):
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


def polys(geometry):
    kind = geometry.get("type")
    coords = geometry.get("coordinates", [])
    if kind == "Polygon":
        return [coords]
    if kind == "MultiPolygon":
        return coords
    return []


def ring_of(poly):
    if not poly:
        return []
    ring = poly[0]
    if len(ring) > 1 and ring[0] == ring[-1]:
        ring = ring[:-1]
    return ring if len(ring) >= 3 else []


def build_terrain_surface(terrain, collection):
    """Create a triangulated heightfield from the compact local DEM grid."""
    if not terrain:
        return 0
    values = terrain.get("values_m") or []
    rows = int(terrain.get("rows", 0))
    cols = int(terrain.get("cols", 0))
    resolution = float(terrain.get("resolution_m", 0.0))
    if rows < 2 or cols < 2 or resolution <= 0 or len(values) != rows:
        raise ValueError("Invalid terrain grid in city_data.json.")
    if any(len(row) != cols for row in values):
        raise ValueError("Terrain grid rows have inconsistent column counts.")

    origin_x = float(terrain["origin_x_local_m"])
    origin_y = float(terrain["origin_y_local_m"])
    verts = []
    for row_index in range(rows):
        for col_index in range(cols):
            value = values[row_index][col_index]
            z = float(value) if value is not None else 0.0
            verts.append((
                origin_x + col_index * resolution,
                origin_y - row_index * resolution,
                z,
            ))

    faces = []
    for row_index in range(rows - 1):
        for col_index in range(cols - 1):
            a = row_index * cols + col_index
            b = a + 1
            c = a + cols
            d = c + 1
            # Reverse the winding for upward-facing normals (rows run south).
            faces.append((a, c, b))
            faces.append((b, c, d))

    mesh = bpy.data.meshes.new("Copernicus GLO-30 Terrain Mesh")
    mesh.from_pydata(verts, [], faces)
    mesh.materials.append(material("Copernicus Terrain", (0.13, 0.17, 0.14), 0.96))
    mesh.update()
    obj = bpy.data.objects.new("Copernicus GLO-30 | broad relief only", mesh)
    collection.objects.link(obj)
    return len(faces)


def buildings(features, collection, limit, terrain):
    verts = []
    faces = []
    estimated = 0
    count = 0
    for feature in features[:limit]:
        props = feature.get("properties", {})
        height_m = float(props.get("height_m") or 9)
        if props.get("height_is_estimated"):
            estimated += 1
        for polygon in polys(feature.get("geometry", {})):
            ring = ring_of(polygon)
            n = len(ring)
            if n < 3:
                continue
            base_z = sum(
                sample_height(terrain, float(point[0]), float(point[1]), 0.0)
                for point in ring
            ) / n
            base = len(verts)
            verts.extend([(float(point[0]), float(point[1]), base_z) for point in ring])
            verts.extend([(float(point[0]), float(point[1]), base_z + height_m) for point in ring])
            faces.append(tuple(base + i for i in reversed(range(n))))
            faces.append(tuple(base + n + i for i in range(n)))
            for i in range(n):
                j = (i + 1) % n
                faces.append((base + i, base + j, base + n + j, base + n + i))
            count += 1

    if verts:
        mesh = bpy.data.meshes.new("OSM Building Massing")
        mesh.from_pydata(verts, [], faces)
        mesh.materials.append(material("City Building", (0.48, 0.57, 0.67), 0.78))
        mesh.update()
        obj = bpy.data.objects.new("OSM Buildings | estimated heights marked in manifest", mesh)
        collection.objects.link(obj)
    return count, estimated


def roads(features, collection, width, terrain):
    curve = bpy.data.curves.new("OSM Roads", type="CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = width / 2
    curve.bevel_resolution = 1
    count = 0
    for feature in features:
        geometry = feature.get("geometry", {})
        if geometry.get("type") == "LineString":
            lines = [geometry.get("coordinates", [])]
        elif geometry.get("type") == "MultiLineString":
            lines = geometry.get("coordinates", [])
        else:
            lines = []
        for line in lines:
            if len(line) < 2:
                continue
            spline = curve.splines.new("POLY")
            spline.points.add(len(line) - 1)
            for point, xy in zip(spline.points, line):
                x, y = float(xy[0]), float(xy[1])
                z = sample_height(terrain, x, y, 0.0) + (0.25 if terrain else 0.15)
                point.co = (x, y, z, 1)
            count += 1
    if count:
        obj = bpy.data.objects.new("OSM Road Network | draped to terrain", curve)
        curve.materials.append(material("Road Asphalt", (0.055, 0.075, 0.10), 0.92))
        collection.objects.link(obj)
    return count


def land(features, collection, name, fallback_z, color, terrain=None, water=False):
    verts = []
    faces = []
    count = 0
    for feature in features:
        for polygon in polys(feature.get("geometry", {})):
            ring = ring_of(polygon)
            if len(ring) < 3:
                continue
            base = len(verts)
            for point in ring:
                x, y = float(point[0]), float(point[1])
                if water:
                    z = 0.0
                elif terrain:
                    z = sample_height(terrain, x, y, fallback_z) + 0.08
                else:
                    z = fallback_z
                verts.append((x, y, z))
            faces.append(tuple(base + i for i in range(len(ring))))
            count += 1
    if verts:
        mesh = bpy.data.meshes.new(name + " Mesh")
        mesh.from_pydata(verts, [], faces)
        mesh.materials.append(material(name, color))
        mesh.update()
        obj = bpy.data.objects.new(name, mesh)
        collection.objects.link(obj)
    return count


def xy_points(value):
    if isinstance(value, (list, tuple)):
        if len(value) >= 2 and isinstance(value[0], (int, float)) and isinstance(value[1], (int, float)):
            yield float(value[0]), float(value[1])
        else:
            for child in value:
                yield from xy_points(child)


def main():
    args = parse()
    data = json.loads(Path(args.input).expanduser().resolve().read_text(encoding="utf-8"))
    layers = data.get("layers", {})
    terrain = data.get("terrain")

    scene = bpy.context.scene
    scene.name = "TS Florianópolis | OSM + Terrain"
    terrain_collection = coll(scene, "00 Terrain | Copernicus GLO-30")
    buildings_collection = coll(scene, "01 Buildings")
    roads_collection = coll(scene, "02 Roads")
    green_collection = coll(scene, "03 Green")
    water_collection = coll(scene, "04 Water")

    terrain_triangles = build_terrain_surface(terrain, terrain_collection)
    building_count, estimated_count = buildings(
        layers.get("buildings", []), buildings_collection, args.building_limit, terrain
    )
    road_count = roads(layers.get("roads", []), roads_collection, args.road_width_m, terrain)
    green_count = land(
        layers.get("green", []), green_collection, "Parks", -0.2, (0.075, 0.22, 0.16),
        terrain=terrain,
    )
    water_count = land(
        layers.get("water", []), water_collection, "Water", -0.35, (0.025, 0.15, 0.27),
        terrain=terrain, water=True,
    )

    bounds = []
    for layer in layers.values():
        for feature in layer:
            bounds.extend(xy_points(feature.get("geometry", {}).get("coordinates", [])))
    if terrain:
        rows = int(terrain["rows"])
        cols = int(terrain["cols"])
        res = float(terrain["resolution_m"])
        ox = float(terrain["origin_x_local_m"])
        oy = float(terrain["origin_y_local_m"])
        bounds.extend([(ox, oy), (ox + (cols - 1) * res, oy - (rows - 1) * res)])

    if bounds:
        min_x = min(point[0] for point in bounds)
        max_x = max(point[0] for point in bounds)
        min_y = min(point[1] for point in bounds)
        max_y = max(point[1] for point in bounds)
        center_x = (min_x + max_x) / 2
        center_y = (min_y + max_y) / 2
        width = max(100.0, max_x - min_x)
        height = max(100.0, max_y - min_y)
    else:
        min_x = min_y = max_x = max_y = 0.0
        center_x = center_y = 0.0
        width = height = 1000.0

    center_z = sample_height(terrain, center_x, center_y, 0.0)
    camera_data = bpy.data.cameras.new("City Overview")
    camera = bpy.data.objects.new("City Overview", camera_data)
    scene.collection.objects.link(camera)
    camera_data.lens = 24
    aspect = 1920 / 1080
    sensor_width = 36.0
    sensor_height = sensor_width / aspect
    horizontal_fov = 2 * math.atan(sensor_width / (2 * camera_data.lens))
    vertical_fov = 2 * math.atan(sensor_height / (2 * camera_data.lens))
    distance = max(
        width / (2 * math.tan(horizontal_fov / 2)),
        height / (2 * math.tan(vertical_fov / 2)),
    ) * max(1.0, args.camera_margin)
    tilt = math.radians(15.0)
    target = Vector((center_x, center_y, center_z))
    camera.location = Vector((
        center_x,
        center_y - distance * math.sin(tilt),
        center_z + distance * math.cos(tilt),
    ))
    camera.rotation_euler = (target - camera.location).to_track_quat("-Z", "Y").to_euler()
    scene.camera = camera

    light_data = bpy.data.lights.new("City Sun", type="SUN")
    sun = bpy.data.objects.new("City Sun", light_data)
    scene.collection.objects.link(sun)
    sun.rotation_euler = (math.radians(25), math.radians(-20), math.radians(-30))
    light_data.energy = 2

    scene.render.engine = "BLENDER_EEVEE_NEXT" if bpy.app.version >= (4, 2, 0) else "BLENDER_EEVEE"
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.resolution_percentage = 50
    scene.render.fps = 24

    terrain_meta = None
    if terrain:
        terrain_meta = {
            "source": terrain.get("source"),
            "resolution_m": terrain.get("resolution_m"),
            "rows": terrain.get("rows"),
            "cols": terrain.get("cols"),
            "license": terrain.get("license"),
            "attribution": terrain.get("attribution"),
            "limitations": terrain.get("limitations"),
        }
    metadata = {
        "source_manifest": data.get("manifest", {}),
        "terrain": terrain_meta,
        "terrain_triangles": terrain_triangles,
        "building_features": building_count,
        "estimated_height_features": estimated_count,
        "road_lines": road_count,
        "green_polygons": green_count,
        "water_polygons": water_count,
        "city_bounds_local_m": [min_x, min_y, max_x, max_y] if bounds else None,
        "overview_camera_distance_m": distance,
        "note": (
            "OSM massing blockout, not a photoreal scan. Building heights without tags are estimates. "
            "Copernicus GLO-30 is a DSM and is used only for broad relief, not survey-grade terrain."
        ),
    }
    scene["city_manifest_json"] = json.dumps(metadata, ensure_ascii=False)
    output = Path(args.output).expanduser().resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    scene.render.filepath = str(output.with_suffix(".png"))
    bpy.ops.wm.save_as_mainfile(filepath=str(output))
    print(json.dumps(metadata, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
