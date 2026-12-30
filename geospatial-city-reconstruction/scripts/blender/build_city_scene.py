"""Build a simplified city massing scene from fetch_city_data.py output.

Run: blender -b --python build_city_scene.py -- --input city_data.json --output city_blockout.blend
Outer building rings are extruded; polygon holes and detailed roof topology are intentionally omitted.
"""
import argparse,json,math,sys
from pathlib import Path
import bpy
from mathutils import Vector

def parse():
 argv=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
 p=argparse.ArgumentParser();p.add_argument("--input",required=True);p.add_argument("--output",required=True)
 p.add_argument("--building-limit",type=int,default=25000);p.add_argument("--road-width-m",type=float,default=4.0)
 return p.parse_args(argv)

def coll(scene,name):
 c=bpy.data.collections.new(name);scene.collection.children.link(c);return c

def material(name,color):
 m=bpy.data.materials.get(name)
 if m is None:
  m=bpy.data.materials.new(name);m.diffuse_color=(*color,1.0);m.roughness=0.85
 return m

def polys(g):
 kind=g.get("type");coords=g.get("coordinates",[])
 if kind=="Polygon":return [coords]
 if kind=="MultiPolygon":return coords
 return []

def ring_of(poly):
 if not poly:return []
 r=poly[0]
 if len(r)>1 and r[0]==r[-1]:r=r[:-1]
 return r if len(r)>=3 else []

def buildings(features,c,limit):
 verts=[];faces=[];estimated=0;count=0
 for f in features[:limit]:
  props=f.get("properties",{});h=float(props.get("height_m") or 9)
  if props.get("height_is_estimated"):estimated+=1
  for poly in polys(f.get("geometry",{})):
   r=ring_of(poly);n=len(r)
   if n<3:continue
   base=len(verts);verts.extend([(float(p[0]),float(p[1]),0) for p in r]);verts.extend([(float(p[0]),float(p[1]),h) for p in r])
   faces.append(tuple(base+i for i in reversed(range(n))));faces.append(tuple(base+n+i for i in range(n)))
   for i in range(n):
    j=(i+1)%n;faces.append((base+i,base+j,base+n+j,base+n+i))
   count+=1
 if verts:
  mesh=bpy.data.meshes.new("OSM Building Massing");mesh.from_pydata(verts,[],faces);mesh.materials.append(material("City Building",(0.55,0.60,0.66)));mesh.update()
  obj=bpy.data.objects.new("OSM Buildings | estimated heights marked in manifest",mesh);c.objects.link(obj)
 return count,estimated

def roads(features,c,width):
 curve=bpy.data.curves.new("OSM Roads","CURVE");curve.dimensions="3D";curve.bevel_depth=width/2;curve.bevel_resolution=1;count=0
 for f in features:
  g=f.get("geometry",{})
  lines=[g.get("coordinates",[])] if g.get("type")=="LineString" else g.get("coordinates",[]) if g.get("type")=="MultiLineString" else []
  for line in lines:
   if len(line)<2:continue
   s=curve.splines.new("POLY");s.points.add(len(line)-1)
   for point,xy in zip(s.points,line):point.co=(float(xy[0]),float(xy[1]),0.15,1)
   count+=1
 if count:
  o=bpy.data.objects.new("OSM Road Network",curve);curve.materials.append(material("Road Asphalt",(0.09,0.10,0.12)));c.objects.link(o)
 return count

def land(features,c,name,z,color):
 verts=[];faces=[];count=0
 for f in features:
  for poly in polys(f.get("geometry",{})):
   r=ring_of(poly)
   if len(r)<3:continue
   base=len(verts);verts.extend([(float(p[0]),float(p[1]),z) for p in r]);faces.append(tuple(base+i for i in range(len(r))));count+=1
 if verts:
  mesh=bpy.data.meshes.new(name+" Mesh");mesh.from_pydata(verts,[],faces);mesh.materials.append(material(name,color));mesh.update()
  o=bpy.data.objects.new(name,mesh);c.objects.link(o)
 return count

def main():
 a=parse();data=json.loads(Path(a.input).expanduser().resolve().read_text(encoding="utf-8"));layers=data.get("layers",{})
 scene=bpy.context.scene;scene.name="TS City Blockout"
 b=coll(scene,"01 Buildings");r=coll(scene,"02 Roads");g=coll(scene,"03 Green");w=coll(scene,"04 Water")
 bc,be=buildings(layers.get("buildings",[]),b,a.building_limit)
 rc=roads(layers.get("roads",[]),r,a.road_width_m)
 gc=land(layers.get("green",[]),g,"Parks",-0.2,(0.10,0.25,0.16))
 wc=land(layers.get("water",[]),w,"Water",-0.35,(0.03,0.18,0.31))
 camd=bpy.data.cameras.new("City Overview");cam=bpy.data.objects.new("City Overview",camd);scene.collection.objects.link(cam)
 cam.location=(0,-2600,2300);cam.rotation_euler=(Vector((0,0,0))-cam.location).to_track_quat("-Z","Y").to_euler();camd.lens=42;scene.camera=cam
 ld=bpy.data.lights.new("City Sun","SUN");sun=bpy.data.objects.new("City Sun",ld);scene.collection.objects.link(sun);sun.rotation_euler=(math.radians(25),math.radians(-20),math.radians(-30));ld.energy=2
 scene.render.engine="BLENDER_EEVEE_NEXT";scene.render.resolution_x=1920;scene.render.resolution_y=1080;scene.render.resolution_percentage=50;scene.render.fps=24
 meta={"source_manifest":data.get("manifest",{}),"building_features":bc,"estimated_height_features":be,"road_lines":rc,"green_polygons":gc,"water_polygons":wc,"note":"Massing blockout, not photoreal; inspect and replace estimates."}
 scene["city_manifest_json"]=json.dumps(meta,ensure_ascii=False)
 out=Path(a.output).expanduser().resolve();out.parent.mkdir(parents=True,exist_ok=True);scene.render.filepath=str(out.with_suffix(".png"))
 bpy.ops.wm.save_as_mainfile(filepath=str(out));print(json.dumps(meta,ensure_ascii=False,indent=2))

if __name__=="__main__":main()
