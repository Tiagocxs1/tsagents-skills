#!/usr/bin/env python3
"""Fetch a bounded OSM area and export local metre geometry for Blender.

Dependencies: osmnx geopandas shapely pyproj.
Example: python fetch_city_data.py --center-lat -27.595 --center-lon -48.548 --radius-m 4500 --out ./florianopolis
Data is © OpenStreetMap contributors under ODbL. This is city massing input, not a photoreal scan.
"""
import argparse,json,logging
from datetime import datetime,timezone
from pathlib import Path
try:
 import geopandas as gpd
 import osmnx as ox
 from pyproj import Transformer
 from shapely.affinity import translate
 from shapely.geometry import mapping
except ImportError as exc:
 raise SystemExit("Install in a virtualenv: pip install osmnx geopandas shapely pyproj") from exc

MODEL_CRS="EPSG:32722"

def safe(v):
 if v is None or isinstance(v,(str,int,float,bool)): return v
 if hasattr(v,"item"):
  try: return safe(v.item())
  except Exception: pass
 if isinstance(v,(list,tuple,set)): return [safe(x) for x in v]
 return str(v)

def height(props,fallback):
 for raw,mult in ((props.get("height"),1.0),(props.get("building:levels"),3.0)):
  try:
   if raw:
    value=float(str(raw).lower().replace("meters","").replace("meter","").replace("m","").replace(",","."))*mult
    if 2.5<=value<=250: return value,False
  except (TypeError,ValueError): pass
 return fallback,True

def convert(gdf,ox0,oy0,kind,fallback):
 result=[]
 if gdf is None or gdf.empty: return result
 local=gdf.to_crs(MODEL_CRS)
 for _,row in local.iterrows():
  geom=row.geometry
  if geom is None or geom.is_empty: continue
  props={str(k):safe(v) for k,v in row.items() if k!="geometry" and v is not None}
  if kind=="buildings":
   h,estimated=height(props,fallback); props["height_m"]=round(h,2); props["height_is_estimated"]=estimated
  shifted=translate(geom,xoff=-ox0,yoff=-oy0)
  result.append({"geometry":mapping(shifted),"properties":props})
 return result

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument("--center-lat",type=float,default=-27.595);p.add_argument("--center-lon",type=float,default=-48.548)
 p.add_argument("--radius-m",type=float,default=4500);p.add_argument("--out",type=Path,default=Path("./florianopolis-centro"))
 p.add_argument("--fallback-building-height-m",type=float,default=9.0);p.add_argument("--network-type",choices=("drive","walk","all"),default="drive")
 p.add_argument("--cache",type=Path,default=Path("./.osmnx-cache"))
 a=p.parse_args()
 if not(-90<=a.center_lat<=90 and -180<=a.center_lon<=180): p.error("Invalid geographic coordinate")
 if not(100<=a.radius_m<=15000): p.error("Radius must be 100-15000 metres")
 if not(2.5<=a.fallback_building_height_m<=100): p.error("Fallback height must be 2.5-100 metres")
 logging.basicConfig(level=logging.INFO,format="%(levelname)s %(message)s")
 a.out.mkdir(parents=True,exist_ok=True);a.cache.mkdir(parents=True,exist_ok=True)
 ox.settings.use_cache=True;ox.settings.cache_folder=str(a.cache)
 center=(a.center_lat,a.center_lon)
 transformer=Transformer.from_crs("EPSG:4326",MODEL_CRS,always_xy=True)
 ox0,oy0=transformer.transform(a.center_lon,a.center_lat)
 def features(tags,label):
  logging.info("Fetching %s",label)
  try: return ox.features_from_point(center,tags=tags,dist=a.radius_m)
  except Exception as exc:
   logging.warning("%s query failed: %s",label,exc)
   return gpd.GeoDataFrame(geometry=[],crs="EPSG:4326")
 buildings=features({"building":True},"buildings")
 green=features({"leisure":["park","garden"],"landuse":["grass","forest","meadow"],"natural":["wood","scrub"]},"green")
 water=features({"natural":["water","bay"],"waterway":["river","stream","canal"]},"water")
 try:
  graph=ox.graph_from_point(center,dist=a.radius_m,network_type=a.network_type,simplify=True)
  _,roads=ox.graph_to_gdfs(graph)
 except Exception as exc:
  logging.warning("Road query failed: %s",exc);roads=gpd.GeoDataFrame(geometry=[],crs="EPSG:4326")
 manifest={"schema_version":1,"place":"Florianópolis, Santa Catarina, Brazil","source":"OpenStreetMap","attribution":"© OpenStreetMap contributors","license":"ODbL 1.0","source_crs":"EPSG:4326","model_crs":MODEL_CRS,"local_origin_projected_m":[ox0,oy0],"local_origin_lon_lat":[a.center_lon,a.center_lat],"radius_m":a.radius_m,"retrieved_at_utc":datetime.now(timezone.utc).isoformat(),"fallback_building_height_m":a.fallback_building_height_m,"limitations":["OSM coverage may be incomplete.","Missing heights are estimates.","This is massing data, not a photoreal scan."]}
 data={"manifest":manifest,"layers":{"buildings":convert(buildings,ox0,oy0,"buildings",a.fallback_building_height_m),"roads":convert(roads,ox0,oy0,"roads",a.fallback_building_height_m),"green":convert(green,ox0,oy0,"green",a.fallback_building_height_m),"water":convert(water,ox0,oy0,"water",a.fallback_building_height_m)}}
 (a.out/"city_data.json").write_text(json.dumps(data,ensure_ascii=False,separators=(",",":")),encoding="utf-8")
 (a.out/"manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding="utf-8")
 logging.info("Saved city_data.json: buildings=%s roads=%s green=%s water=%s",len(data["layers"]["buildings"]),len(data["layers"]["roads"]),len(data["layers"]["green"]),len(data["layers"]["water"]))
 logging.info("Review ODbL obligations and display attribution when redistributing.")

if __name__=="__main__": main()
