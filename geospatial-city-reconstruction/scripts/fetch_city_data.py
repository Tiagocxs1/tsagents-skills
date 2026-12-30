#!/usr/bin/env python3
"""Fetch Florianópolis OSM features and, optionally, a free Copernicus GLO-30 terrain crop.

OSM buildings/roads/land-use are mapped geometry, not photogrammetry.
Copernicus GLO-30 is a surface model (DSM), not a bare-earth DTM; use it for
broad relief only and record that limitation in every derived scene.
"""
import argparse
import json
import logging
import math
from datetime import datetime, timezone
from pathlib import Path

try:
    import geopandas as gpd
    import osmnx as ox
    from pyproj import Transformer
    from shapely.affinity import translate
    from shapely.geometry import mapping
except ImportError as exc:
    raise SystemExit("Install: pip install osmnx geopandas shapely pyproj") from exc

MODEL_CRS = "EPSG:32722"
COPERNICUS_LICENSE = "Copernicus DEM GLO-30, free and open data under the Copernicus license."
COPERNICUS_ATTRIBUTION = (
    "© DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018; "
    "provided under COPERNICUS by the European Union and ESA; all rights reserved."
)


def safe(value):
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    if hasattr(value, "item"):
        try:
            return safe(value.item())
        except Exception:
            pass
    if isinstance(value, (list, tuple, set)):
        return [safe(item) for item in value]
    return str(value)


def parse_height(props, fallback):
    for raw, multiplier in ((props.get("height"), 1.0), (props.get("building:levels"), 3.0)):
        try:
            if raw:
                value = float(
                    str(raw).lower()
                    .replace("meters", "").replace("meter", "").replace("m", "")
                    .replace(",", ".")
                ) * multiplier
                if 2.5 <= value <= 250:
                    return value, False
        except (TypeError, ValueError):
            pass
    return fallback, True


def convert_features(gdf, origin_x, origin_y, kind, fallback_height):
    result = []
    if gdf is None or gdf.empty:
        return result
    local = gdf.to_crs(MODEL_CRS)
    for _, row in local.iterrows():
        geometry = row.geometry
        if geometry is None or geometry.is_empty:
            continue
        props = {str(key): safe(value) for key, value in row.items()
                 if key != "geometry" and value is not None}
        if kind == "buildings":
            height, estimated = parse_height(props, fallback_height)
            props["height_m"] = round(height, 2)
            props["height_is_estimated"] = estimated
        shifted = translate(geometry, xoff=-origin_x, yoff=-origin_y)
        result.append({"geometry": mapping(shifted), "properties": props})
    return result


def _tile_name(latitude, longitude):
    lat_degree = math.floor(latitude)
    lon_degree = math.floor(longitude)
    ns = "N" if lat_degree >= 0 else "S"
    ew = "E" if lon_degree >= 0 else "W"
    return f"Copernicus_DSM_COG_10_{ns}{abs(lat_degree):02d}_00_{ew}{abs(lon_degree):03d}_00_DEM"


def fetch_copernicus_terrain(center_lat, center_lon, radius_m, origin_x, origin_y, out_resolution_m=30.0):
    """Read a small COG window from the public Copernicus S3 bucket and reproject it to UTM 22S."""
    try:
        import numpy as np
        import rasterio
        from rasterio.enums import Resampling
        from rasterio.transform import from_origin
        from rasterio.warp import reproject, transform_bounds
        from rasterio.windows import from_bounds
    except ImportError as exc:
        raise SystemExit(
            "Copernicus terrain needs rasterio and numpy. Install with: pip install rasterio"
        ) from exc

    # One-degree COG tiles; refuse a request that would cross a tile edge rather than
    # silently returning a partial terrain surface.
    lat_pad = (radius_m + 600.0) / 110900.0
    lon_pad = (radius_m + 600.0) / (111000.0 * max(0.2, math.cos(math.radians(center_lat))))
    west, east = center_lon - lon_pad, center_lon + lon_pad
    south, north = center_lat - lat_pad, center_lat + lat_pad
    if math.floor(west) != math.floor(east) or math.floor(south) != math.floor(north):
        raise ValueError("Requested terrain crop crosses a one-degree Copernicus tile boundary.")

    tile = _tile_name(center_lat, center_lon)
    url = f"https://copernicus-dem-30m.s3.eu-central-1.amazonaws.com/{tile}/{tile}.tif"
    logging.info("Reading public Copernicus DEM COG window: %s", tile)

    # Public bucket: no AWS credentials or paid AWS resources are used.
    with rasterio.Env(
        AWS_NO_SIGN_REQUEST="YES",
        GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR",
        CPL_VSIL_CURL_ALLOWED_EXTENSIONS=".tif",
    ):
        with rasterio.open(url) as src:
            if src.crs is None:
                raise ValueError("Copernicus DEM tile has no declared CRS.")
            crop_bounds = transform_bounds("EPSG:4326", src.crs, west, south, east, north, densify_pts=21)
            window = from_bounds(*crop_bounds, transform=src.transform)
            window = window.round_offsets().round_lengths()
            window = window.intersection(rasterio.windows.Window(0, 0, src.width, src.height))
            if window.width < 2 or window.height < 2:
                raise ValueError("Copernicus DEM returned an empty/too-small crop.")
            masked = src.read(1, window=window, masked=True).astype("float32")
            src_array = masked.filled(-9999.0)
            src_transform = src.window_transform(window)
            src_crs = src.crs

    # Build a compact 30 m local UTM grid. Copernicus heights are absolute elevations,
    # while x/y are shifted to the same local origin used by the OSM layers.
    bounds_utm = transform_bounds(
        src_crs, MODEL_CRS,
        *rasterio.transform.array_bounds(src_array.shape[0], src_array.shape[1], src_transform),
        densify_pts=21,
    )
    left, bottom, right, top = bounds_utm
    resolution = float(out_resolution_m)
    left = math.floor(left / resolution) * resolution
    top = math.ceil(top / resolution) * resolution
    width = max(2, int(math.ceil((right - left) / resolution)))
    height = max(2, int(math.ceil((top - bottom) / resolution)))
    dst_transform = from_origin(left, top, resolution, resolution)
    destination = np.full((height, width), -9999.0, dtype=np.float32)
    reproject(
        source=src_array,
        destination=destination,
        src_transform=src_transform,
        src_crs=src_crs,
        src_nodata=-9999.0,
        dst_transform=dst_transform,
        dst_crs=MODEL_CRS,
        dst_nodata=-9999.0,
        resampling=Resampling.bilinear,
    )

    # 3x3 median softens obvious roofs/tree spikes in this DSM for broad relief.
    # It does not convert a surface model into a surveyed bare-earth terrain model.
    padded = np.pad(destination, 1, mode="edge")
    stack = np.stack(
        [padded[dy:dy + height, dx:dx + width] for dy in range(3) for dx in range(3)],
        axis=0,
    )
    valid = stack != -9999.0
    with np.errstate(all="ignore"):
        filtered = np.nanmedian(np.where(valid, stack, np.nan), axis=0)
    filtered = np.where(np.isfinite(filtered), filtered, destination)
    if np.all(filtered == -9999.0):
        raise ValueError("Copernicus DEM crop contains no valid elevation samples.")

    # Use 0.1 m precision and translate the grid origin to the local city origin.
    values = np.where(filtered == -9999.0, 0.0, np.round(filtered, 1))
    terrain = {
        "source": "Copernicus DEM GLO-30 DSM",
        "license": COPERNICUS_LICENSE,
        "attribution": COPERNICUS_ATTRIBUTION,
        "source_url": url,
        "crs": MODEL_CRS,
        "resolution_m": resolution,
        "rows": int(values.shape[0]),
        "cols": int(values.shape[1]),
        "origin_x_local_m": round(left - origin_x, 3),
        "origin_y_local_m": round(top - origin_y, 3),
        "values_m": values.tolist(),
        "limitations": [
            "GLO-30 is a digital surface model (DSM), not a bare-earth terrain model.",
            "The 3x3 median filter reduces some surface spikes but does not remove all buildings or vegetation.",
            "Use for broad landscape relief and visualization, not engineering, cadastral, or survey-grade measurements.",
        ],
    }
    return terrain


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--center-lat", type=float, default=-27.595)
    parser.add_argument("--center-lon", type=float, default=-48.548)
    parser.add_argument("--radius-m", type=float, default=4500)
    parser.add_argument("--out", type=Path, default=Path("./florianopolis-centro"))
    parser.add_argument("--fallback-building-height-m", type=float, default=9.0)
    parser.add_argument("--network-type", choices=("drive", "walk", "all"), default="drive")
    parser.add_argument("--cache", type=Path, default=Path("./.osmnx-cache"))
    parser.add_argument("--include-copernicus-dem", action="store_true",
                        help="Fetch a free public Copernicus GLO-30 DSM crop for broad terrain relief.")
    parser.add_argument("--terrain-resolution-m", type=float, default=30.0)
    args = parser.parse_args()
    if not (-90 <= args.center_lat <= 90 and -180 <= args.center_lon <= 180):
        parser.error("Invalid geographic coordinate")
    if not (100 <= args.radius_m <= 15000):
        parser.error("Radius must be 100-15000 metres")
    if not (2.5 <= args.fallback_building_height_m <= 100):
        parser.error("Fallback height must be 2.5-100 metres")
    if not (10 <= args.terrain_resolution_m <= 90):
        parser.error("Terrain resolution must be between 10 and 90 metres.")

    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    args.out.mkdir(parents=True, exist_ok=True)
    args.cache.mkdir(parents=True, exist_ok=True)
    ox.settings.use_cache = True
    ox.settings.cache_folder = str(args.cache)

    center = (args.center_lat, args.center_lon)
    transformer = Transformer.from_crs("EPSG:4326", MODEL_CRS, always_xy=True)
    origin_x, origin_y = transformer.transform(args.center_lon, args.center_lat)

    def features(tags, label):
        logging.info("Fetching %s", label)
        try:
            return ox.features_from_point(center, tags=tags, dist=args.radius_m)
        except Exception as exc:
            logging.warning("%s query failed: %s", label, exc)
            return gpd.GeoDataFrame(geometry=[], crs="EPSG:4326")

    buildings = features({"building": True}, "buildings")
    green = features(
        {"leisure": ["park", "garden"], "landuse": ["grass", "forest", "meadow"],
         "natural": ["wood", "scrub"]},
        "green",
    )
    water = features(
        {"natural": ["water", "bay"], "waterway": ["river", "stream", "canal"]},
        "water",
    )
    try:
        graph = ox.graph_from_point(center, dist=args.radius_m, network_type=args.network_type, simplify=True)
        _, roads = ox.graph_to_gdfs(graph)
    except Exception as exc:
        logging.warning("Road query failed: %s", exc)
        roads = gpd.GeoDataFrame(geometry=[], crs="EPSG:4326")

    manifest = {
        "schema_version": 2,
        "place": "Florianópolis, Santa Catarina, Brazil",
        "source": "OpenStreetMap",
        "attribution": "© OpenStreetMap contributors",
        "license": "ODbL 1.0",
        "source_crs": "EPSG:4326",
        "model_crs": MODEL_CRS,
        "local_origin_projected_m": [origin_x, origin_y],
        "local_origin_lon_lat": [args.center_lon, args.center_lat],
        "radius_m": args.radius_m,
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
        "fallback_building_height_m": args.fallback_building_height_m,
        "limitations": [
            "OSM coverage may be incomplete.",
            "Missing building heights are estimates.",
            "OSM extrusion is a city massing model, not a photoreal scan.",
        ],
    }

    data = {
        "manifest": manifest,
        "layers": {
            "buildings": convert_features(buildings, origin_x, origin_y, "buildings", args.fallback_building_height_m),
            "roads": convert_features(roads, origin_x, origin_y, "roads", args.fallback_building_height_m),
            "green": convert_features(green, origin_x, origin_y, "green", args.fallback_building_height_m),
            "water": convert_features(water, origin_x, origin_y, "water", args.fallback_building_height_m),
        },
    }
    if args.include_copernicus_dem:
        try:
            data["terrain"] = fetch_copernicus_terrain(
                args.center_lat, args.center_lon, args.radius_m, origin_x, origin_y, args.terrain_resolution_m
            )
            manifest["terrain"] = {
                "source": data["terrain"]["source"],
                "license": data["terrain"]["license"],
                "attribution": data["terrain"]["attribution"],
                "source_url": data["terrain"]["source_url"],
                "resolution_m": data["terrain"]["resolution_m"],
                "limitations": data["terrain"]["limitations"],
            }
        except Exception as exc:
            raise SystemExit(f"Copernicus DEM acquisition failed; no flat fallback was silently substituted: {exc}") from exc

    (args.out / "city_data.json").write_text(
        json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8"
    )
    (args.out / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    counts = {key: len(value) for key, value in data["layers"].items()}
    logging.info("Saved city_data.json: %s", json.dumps(counts, ensure_ascii=False))
    if "terrain" in data:
        logging.info(
            "COPERNICUS_TERRAIN_OK rows=%s cols=%s resolution_m=%s",
            data["terrain"]["rows"], data["terrain"]["cols"], data["terrain"]["resolution_m"],
        )
    logging.info("OpenStreetMap attribution: © OpenStreetMap contributors (ODbL 1.0).")


if __name__ == "__main__":
    main()
