"""Keyframe a camera from a metric waypoint JSON file.

Run: blender -b city_blockout.blend --python keyframe_drone_camera.py -- --path floripa-drone-path.sample.json
This is camera previs, not a physical multirotor simulation. Validate clearances.
"""
import argparse,json,sys
from pathlib import Path
import bpy
from mathutils import Vector

def main():
 argv=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
 p=argparse.ArgumentParser();p.add_argument("--path",required=True);p.add_argument("--fps",type=int,default=24);a=p.parse_args(argv)
 route=json.loads(Path(a.path).expanduser().resolve().read_text(encoding="utf-8"));points=route.get("waypoints",[])
 if len(points)<2:raise SystemExit("At least two waypoints required.")
 scene=bpy.context.scene;cam=bpy.data.objects.get("TS Drone Camera")
 if cam is None:
  d=bpy.data.cameras.new("TS Drone Camera");cam=bpy.data.objects.new("TS Drone Camera",d);scene.collection.objects.link(cam)
 cam.data.lens=24;cam.data.clip_start=0.1;cam.data.clip_end=50000.0;scene.camera=cam;scene.render.fps=a.fps
 for item in points:
  pos=Vector(item["position_m"]);target=Vector(item["target_m"])
  if (target-pos).length<0.001:raise ValueError("Camera target must differ from position")
  frame=int(item["frame"]);cam.location=pos;cam.rotation_euler=(target-pos).to_track_quat("-Z","Y").to_euler()
  cam.keyframe_insert(data_path="location",frame=frame,group="Flight");cam.keyframe_insert(data_path="rotation_euler",frame=frame,group="Flight")
 if cam.animation_data and cam.animation_data.action:
  for curve in cam.animation_data.action.fcurves:
   for key in curve.keyframe_points:
    key.interpolation="BEZIER";key.handle_left_type="AUTO_CLAMPED";key.handle_right_type="AUTO_CLAMPED"
 scene.frame_start=min(int(x["frame"]) for x in points);scene.frame_end=max(int(x["frame"]) for x in points)
 scene.render.filepath=str(Path(a.path).with_suffix(""))+"_"
 scene["ts_flight_path_source"]=str(Path(a.path).expanduser().resolve())
 scene["ts_flight_waypoints"]=len(points)
 bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
 print("Camera previs keyed and saved. Inspect camera view, speed and terrain/building clearance.")

if __name__=="__main__":main()
