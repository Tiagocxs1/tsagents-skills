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

## Collect licensed street-level references

Do not automate screenshots, tile capture, bulk downloads or scraping of Google Street View/Google Maps imagery. Google Maps Platform prohibits exporting, extracting or scraping content for use outside its services, including bulk downloads of Street View images; it also prohibits deriving 3D/terrain models from Maps content. Google Earth/Earth Studio has a different narrow film-use policy: properly attributed footage may be used in certain films, documentaries and non-promotional online videos, but not in promotional/commercial films or ads, and its output must not be captured with third-party tools to reconstruct 3D models. Therefore, do not treat Google products as a downloadable photogrammetry dataset. Use Earth Studio only as a finished, attributed shot when the project's purpose is permitted.

For open, downloadable ground-level references, start with **KartaView**:
- The public API supports geospatial photo searches and exposes image IDs, coordinates, headings, timestamps, sequences and processed-image URLs.
- Public endpoints are available without a token; the documented unauthenticated limit is 100 requests/hour. The collector uses a conservative 36.5-second delay.
- KartaView imagery is licensed **CC BY-SA 4.0**. Preserve each photo's ID, contributor, source URL, sequence, capture date and license. Credit KartaView and the contributor. Adaptations must comply with ShareAlike; confirm that this is compatible with the intended distribution before publication.
- Run the route-aware collector:

      python geospatial-city-reconstruction/scripts/collect_kartaview_imagery.py \
        --route geospatial-city-reconstruction/examples/floripa-route-gps.sample.json \
        --out ./city-data/florianopolis-references \
        --spacing-m 350 --max-photos 120

The collector samples ground targets from the GPS route, queries nearby-photo metadata, deduplicates by image ID, ranks candidate sequence IDs, and expands the strongest candidates through KartaView's sequence-photo endpoint (up to 150 frames per page). It selects one coherent sequence rather than mixing unrelated drives, filters clearly low-resolution/blurred candidates, downloads processed images, and writes imagery-manifest.json with sequence coverage and provenance. Use --metadata-only first to inspect coverage without downloading. Public API data is crowdsourced and coverage may be sparse; never assume the route has sufficient imagery until the manifest is inspected.

**Mapillary** is another option: its help center states that contributed imagery is CC BY-SA and the service exposes a public API, but API access requires following current Meta/Mapillary API requirements. Do not commit access tokens or download bulk imagery without validating the current API terms and rate limits.

For aerial context, use the **Florianópolis municipal GeoPortal** as the first source to audit. The municipal 2024 guide lists full and partial municipal orthophotos, satellite imagery, and sample aerial layers including 1938, 1977, 2012 (SDS) and 2016 (PMF); the 2012/2016 examples are identified at 1:1,000 scale. The 2025 municipal data instructions also point to a folder of aerial imagery and explain how to export vector layers from the map as DXF, Shapefile, GeoJSON, CSV or KML.

- GeoPortal: https://geoportal.pmf.sc.gov.br/
- Interactive map: https://geoportal.pmf.sc.gov.br/map
- Municipal layer downloads: https://geoportal.pmf.sc.gov.br/downloads/camadas-em-sig-do-mapa
- Aerial imagery folder referenced by the City's 2025 data instructions: https://drive.google.com/drive/folders/1xIld-4hSnRE-r42G75xj7Qy2ic7r2T78?usp=sharing
- GeoPortal guide: https://strapi.redeplanejamento.pmf.sc.gov.br/uploads/Cartilha_Basica_Geo_Portal_maio2024_24bf73104e.pdf
- Municipal geodata instructions (2025): https://strapi.redeplanejamento.pmf.sc.gov.br/uploads/Formulario_dados_SMPHDU_2025_b7cbfeced4.pdf

**License gate:** a layer being visible or downloadable is not blanket permission to reuse it. Read the metadata and license of each orthophoto and file before downloading, editing, training, or publishing it. The 2025 instructions describe CC BY 4.0 for data shared through the formal data-request process; do not assume that this automatically applies to every file in the aerial-imagery folder. For commercial or AI-derived use, request written confirmation from the municipal geoinformation team when the file's license is unclear. The instructions list dgt.smpiu@pmf.sc.gov.br and indicadores.smpiu@pmf.sc.gov.br as contacts.

Ortho imagery is useful for roofs, blocks, coastline, land-use context and alignment; ground-level references are needed for façades. Keep orthophoto imagery as a separately licensed texture/reference layer and maintain source date, resolution, bounds and attribution in the asset manifest.

## Prepare image references without falsifying detail

Keep untouched source files in originals/ and create enhanced derivatives separately. Record source ID, license, contributor, retrieval timestamp, dimensions, checksum, and all enhancement steps. Use Real-ESRGAN (BSD-3-Clause project) or its NCNN/Vulkan implementation (MIT) for 2×/4× restoration where compatible hardware is available; do not assume a GPU exists. Run tiled inference for large images. Do not use face restoration for city references.

AI super-resolution can synthesize plausible edges, windows, signs and textures that were not in the source. Treat enhanced images as visual references, not photogrammetric measurements. Always preserve and compare the original. Do not use generative fill to invent missing architecture when geographic fidelity is important.

For photogrammetry or 3D Gaussian Splatting, prioritize a single coherent capture sequence with substantial overlap and multiple viewpoints. COLMAP recommends that each object appear in at least three images and that captures use different viewpoints with broadly consistent lighting. Do not merge unrelated street photos from different years, lenses, seasons or camera positions into one reconstruction; use those as independent visual references instead.

For AI video, build a compact, ordered reference set from verified imagery: aerial context, skyline, façades, rooflines, landmarks and vegetation. Attach coordinates, heading and capture date to each reference. Keep the OSM/DEM/Blender camera path as the motion and spatial-control reference; use photographs for appearance. Validate that generated shots preserve landmark identity, coastline, bridge placement, building silhouette and camera direction. AI video can alter geography even when a reference image is supplied.

Sources:
- Google Maps Platform content restrictions: https://developers.google.com/maps/documentation/streetview/policies
- Google Earth Studio use restrictions: https://www.google.com/earth/studio/faq/ and https://about.google/brand-resource-center/products-and-services/geo-guidelines/
- Google Earth Studio attribution: https://earth.google.com/studio/docs/attribution/
- KartaView imagery API: https://kartaview.org/doc/photos
- KartaView license: https://kartaview.org/terms
- Mapillary CC BY-SA: https://help.mapillary.com/hc/en-us/articles/115001770409-CC-BY-SA-license-for-open-data
- Florianópolis GeoPortal: https://redeplanejamento.pmf.sc.gov.br/pt-BR/gestao-territorial/geoportal
- COLMAP capture guidance: https://colmap.github.io/tutorial
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Real-ESRGAN NCNN/Vulkan: https://github.com/xinntao/Real-ESRGAN-ncnn-vulkan

## Run the zero-cost 3D Gaussian Splatting workflow

For a reproducible GPU-backed appearance reconstruction, follow [KAGGLE-3DGS.md](KAGGLE-3DGS.md) and run [the Florianópolis Kaggle notebook](notebooks/florianopolis-kaggle-splatfacto.ipynb). It uses COLMAP + Nerfstudio Splatfacto on Kaggle's free GPU quota, preserves KartaView CC BY-SA attribution, and stops if a single coherent sequence with at least 12 downloaded images is unavailable.

The notebook produces a Gaussian Splat `.ply`, Nerfstudio configuration/checkpoints, COLMAP transforms, source images and provenance. This is an intermediate reconstruction asset, not the final georeferenced Blender scene or cinematic MP4. Align it to the OSM/DEM local coordinate frame and validate the camera path before claiming a photorealistic city flythrough.

