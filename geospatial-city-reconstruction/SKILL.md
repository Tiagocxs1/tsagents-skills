---
name: geospatial-city-reconstruction
description: Reconstruct real districts and cities for cinematic video and 3D environments using OpenStreetMap, DEM, GIS, COLMAP, photogrammetry, point clouds and Gaussian splats.
---
# Geospatial City Reconstruction

## Choose representation
OSM: footprints, roads, land use and waterways; not verified facade/height. DEM: terrain/hills/coast, not buildings. LiDAR/survey: measured geometry, with rights checked. COLMAP/SfM: camera poses and point clouds, scale requires known measurements. Photogrammetry/MVS: textured meshes from overlapping views, no hidden geometry. 3DGS: captured appearance, not clean editable mesh. Procedural extrusion: fast massing, not photoreal city.

Never call OSM extrusion photoreal. Label estimated heights and missing detail.

## Florianópolis example
The starter area is bounded downtown, not the entire municipality. For an island-wide film, use regional map/terrain and detailed local tiles around the flight route.

Create an isolated Python environment and install OSMnx, GeoPandas, Shapely and PyProj. For a broad-relief terrain crop, also install Rasterio. Run:
    python geospatial-city-reconstruction/scripts/fetch_city_data.py --center-lat -27.595 --center-lon -48.548 --radius-m 2200 --include-copernicus-dem --out ./city-data/florianopolis-centro

The optional Copernicus GLO-30 input is a public, free-to-download 30 m digital surface model (DSM), not bare-earth survey terrain. It can contain buildings and vegetation; the script applies a 3×3 median filter and labels this limitation. Use it for broad relief only, not survey, engineering or cadastral accuracy. The download reads a cropped window from the public Copernicus S3 COG bucket without AWS credentials or paid cloud resources. The crop helper currently requires the requested radius plus its margin to remain inside one one-degree tile.

Then:
    blender -b --python geospatial-city-reconstruction/scripts/blender/build_city_scene.py -- --input ./city-data/florianopolis-centro/city_data.json --output ./city-data/florianopolis-centro/city_blockout.blend

The dataset must record OSM attribution, retrieval date, CRS, local origin and whether building height is estimated. When terrain is enabled, keep Copernicus source URL, license, attribution, CRS, resolution and DSM limitations in the manifest. Test the grid sampler with:
    PYTHONPATH=geospatial-city-reconstruction/scripts python -m unittest discover -s geospatial-city-reconstruction/scripts/tests -v

### Project a GPS camera route into the city coordinates

Create a route whose camera position and target each contain latitude, longitude and altitude in metres. Convert it into the same projected CRS and local origin as the city data:

    python geospatial-city-reconstruction/scripts/project_flight_path.py --manifest ./city-data/florianopolis-centro/manifest.json --route ./geospatial-city-reconstruction/examples/floripa-route-gps.sample.json --out ./city-data/florianopolis-centro/flight-path-local.json

Use the output with cinematic-3d-drone-film/scripts/keyframe_drone_camera.py. The sample GPS values are approximate creative placeholders, not a surveyed flight or permission to operate a drone. Check terrain/building clearance, altitude and airspace separately before rendering or any real flight.

## Improve fidelity
Replace fallback heights with verified municipal data/measurements. Prefer the state UDESC/GeoLab 1 m digital terrain model for detailed terrain: https://geolab.faed.udesc.br/index.php/downloads/download-mdt . The page states that it is free for public, private and commercial use with attribution to "Governo de Santa Catarina – IDESC / SEPLAN"; downloading the selected map-sheet files requires an authenticated session. Do not put a user's login or password in a public workflow. Once the required GeoTIFF is legitimately obtained, use it as the preferred local terrain source and resample for the Blender mesh. Copernicus GLO-30 is the automatically downloadable fallback broad-relief surface, not a bare-earth DTM. Add photogrammetry/LiDAR/COLMAP near approach zones. Use 3DGS for captured appearance and proxy geometry for occlusion/shadows. Compare photo, splat and mesh from identical camera poses. Correct scale, registration and vertical drift before shading.

## Coordinates
Keep source/model CRS, units, north/east/up and origin explicit. Use local projected CRS such as UTM 22S for Florianópolis, not raw longitude/latitude. Preserve geographic-to-local transform. Use floating origin/spatial partitioning for large scenes. Never mix COLMAP/OpenCV and Blender camera conventions without tested conversion.

## Video and web
Video uses fixed camera path, render quality, frame QA, sound and edit. Website uses streamed tiles or optimized GLB, LOD, texture compression, mobile tiers, accessibility and semantic HTML. Reuse source geography, not necessarily same render assets.

## Rights
OSM is © OpenStreetMap contributors under ODbL. Attribute and review redistribution/derivative database obligations. Public OSM tiles are not unlimited production CDN. Check each DEM, orthophoto, LiDAR, image, point cloud, tile and 3D asset separately. The official Florianópolis GeoPortal offers municipal thematic layers and downloads: https://geoportal.pmf.sc.gov.br/downloads/camadas-em-sig-do-mapa . Its data must still be checked for the individual layer's reuse terms; portal availability alone is not a blanket commercial license. Do not scrape Google Earth/Maps imagery. Record URL, date, license, attribution, bounds and processing.

Sources: https://www.openstreetmap.org/copyright ; https://osmnx.readthedocs.io/ ; https://geopandas.org/ ; https://colmap.github.io/ ; https://docs.gsplat.studio/main/ ; https://github.com/Kotohibi/ai-wide-area-modeling
