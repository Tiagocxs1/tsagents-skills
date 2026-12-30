#!/usr/bin/env python3
"""Convert GPS camera waypoints to the local-metre coordinates of a city export.

Route input uses position/target objects with latitude, longitude and height_m.
The manifest comes from fetch_city_data.py and defines model_crs/local origin.

Example:
 python project_flight_path.py --manifest ./city-data/florianopolis-centro/manifest.json --route geospatial-city-reconstruction/examples/floripa-route-gps.sample.json --out ./city-data/florianopolis-centro/flight-path-local.json
"""
import argparse
import json
from pathlib import Path

try:
    from pyproj import Transformer
except ImportError as exc:
    raise SystemExit("Install pyproj in the GIS environment: pip install pyproj") from exc


def project_point(point, transformer, origin_x, origin_y):
    lat=float(point["latitude"])
    lon=float(point["longitude"])
    height=float(point["height_m"])
    if not (-90 <= lat <= 90 and -180 <= lon <= 180):
        raise ValueError("Invalid latitude/longitude in route.")
    if height < 0:
        raise ValueError("Camera height must be zero or greater.")
    x,y=transformer.transform(lon,lat)
    return [round(x-origin_x,3),round(y-origin_y,3),round(height,3)]


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest",required=True,type=Path)
    parser.add_argument("--route",required=True,type=Path)
    parser.add_argument("--out",required=True,type=Path)
    args=parser.parse_args()

    manifest=json.loads(args.manifest.expanduser().resolve().read_text(encoding="utf-8"))
    route=json.loads(args.route.expanduser().resolve().read_text(encoding="utf-8"))
    crs=manifest.get("model_crs")
    origin=manifest.get("local_origin_projected_m")
    if not crs or not isinstance(origin,list) or len(origin)!=2:
        raise SystemExit("Manifest must contain model_crs and local_origin_projected_m.")
    origin_x,origin_y=map(float,origin)
    transformer=Transformer.from_crs("EPSG:4326",crs,always_xy=True)

    stops=route.get("waypoints")
    if not isinstance(stops,list) or len(stops)<2:
        raise SystemExit("Route must contain at least two waypoints.")
    converted=[]
    previous_frame=0
    for item in stops:
        frame=int(item["frame"])
        if frame<=previous_frame:
            raise ValueError("Waypoint frame numbers must be strictly increasing.")
        previous_frame=frame
        position=project_point(item["position"],transformer,origin_x,origin_y)
        target=project_point(item["target"],transformer,origin_x,origin_y)
        if position==target:
            raise ValueError("Camera position and target cannot be identical.")
        converted.append({
            "frame":frame,
            "position_m":position,
            "target_m":target,
            "intent":item.get("intent","")
        })

    output_data={
        "title":route.get("title","Geographic camera route"),
        "units":"local metres in the city manifest coordinate system",
        "model_crs":crs,
        "fps":int(route.get("fps",24)),
        "waypoints":converted,
        "source_manifest_place":manifest.get("place",""),
        "source_route_note":route.get("note",""),
        "limitations":[
            "Coordinate transformation does not validate altitude above terrain.",
            "Inspect building and terrain clearance, speed and airspace independently."
        ]
    }
    output=args.out.expanduser().resolve()
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(output_data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"Wrote {output} with {len(converted)} local-metre camera waypoints.")


if __name__=="__main__":
    main()
