r"""Blender: render the comparison set written by cmp_set.py with the photo's exact pose and intrinsics, final materials and light.

    CMPCFG = {"dir": r"...\compare", "only": ["01_P2_sign"] or None, "spp": 128, "hide": ["Anim", "FX"], "frame": 1}
    p = SH + r"\bl_cmp_render.py"; exec(compile(open(p, encoding="utf-8").read(), p, "exec"), globals())
Writes <dir>\NN_<key>_blender.png (RGB, same size as the photo). Collections in "hide" (animated vehicles, effects, helpers) are excluded
during the render; camera, resolution, samples, motion blur and frame are restored afterwards.
A 1920x1920 Cycles render at 128 spp takes about 10 s on one RTX 3090: keep each MCP call to 4 views or fewer, or the call times out
(Blender then finishes anyway; check the file times before rendering again), or run it in a background Blender with bl_bg.py.

Options (off by default):
  "tone": "photo"    render linear and tone-map each view to the light levels of its own photo (bl_tone.py; needs SH = this folder). For 360 / drone
                     pictures, whose local tone mapping no single exposure reproduces. The levels used are returned in result["tone"].
  "sky": "photo"     with "tone": "photo", for outdoor scenes: the sky is left out of the tone mapping and filled with the plain sky colours of the photo.
                     Only for the comparison pictures: judge the sky of the scene itself in a plain render.
  "matmap": True     also write <dir>\_mat\<stem>.npz: which material shows at every 5th pixel (material index pass, fast even with millions of
                     plants, where ray casting is not) for  cmp_review.py <dir> matgain
"""
import bpy, json, os
import numpy as np
from mathutils import Matrix, Vector
cfg = globals().get("CMPCFG", {}); D_ = cfg["dir"]
cams = json.load(open(os.path.join(D_, "cameras.json"), encoding="utf-8"))
if cfg.get("only"): cams = [c for c in cams if c["stem"] in cfg["only"]]
sc = bpy.context.scene; r = sc.render
keep = dict(cam=sc.camera, rx=r.resolution_x, ry=r.resolution_y, pct=r.resolution_percentage, fp=r.filepath, fmt=r.image_settings.file_format,
            cm=r.image_settings.color_mode, mb=r.use_motion_blur, spp=sc.cycles.samples, frame=sc.frame_current, film=r.film_transparent, glass=getattr(sc.cycles, "film_transparent_glass", False), eng=r.engine, mt=getattr(r.image_settings, "media_type", None))
hidden = []
for n in cfg.get("hide", ["Anim", "FX", "RefViews", "Diff"]):
    lc = bpy.context.view_layer.layer_collection.children.get(n)
    if lc and not lc.exclude: lc.exclude = True; hidden.append(n)
cd = bpy.data.cameras.get("_CmpCam") or bpy.data.cameras.new("_CmpCam")
ob = bpy.data.objects.get("_CmpCam") or bpy.data.objects.new("_CmpCam", cd)
if ob.name not in sc.collection.objects: sc.collection.objects.link(ob)
marks = [(m, m.camera) for m in sc.timeline_markers if m.camera]          # a marker bound to a camera would take the camera back in every render
for m, _ in marks: m.camera = None
sc.camera = ob; sc.frame_set(int(cfg.get("frame", 1)))
r.engine = cfg.get("engine", "CYCLES")
if r.engine == "CYCLES":
    sc.cycles.samples = int(cfg.get("spp", 128)); sc.cycles.use_denoising = True
skyout = cfg.get("tone") == "photo" and cfg.get("sky") == "photo"; r.use_motion_blur = False; r.film_transparent = skyout; r.resolution_percentage = 100
r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGB'; r.image_settings.color_depth = '8'
if skyout: sc.cycles.film_transparent_glass = True
done, levels = [], {}; tone_on, matmap = cfg.get("tone") == "photo", bool(cfg.get("matmap")); vl = bpy.context.view_layer; keep_idx = vl.use_pass_material_index; keep_mi = {}
if tone_on: T_ = {}; exec(compile(open(os.path.join(globals().get("SH", D_), "bl_tone.py"), encoding="utf-8").read(), "bl_tone.py", "exec"), T_)
if matmap:
    os.makedirs(os.path.join(D_, "_mat"), exist_ok=True); vl.use_pass_material_index = True; MATS = [m for m in bpy.data.materials]; keep_mi = {m: m.pass_index for m in MATS}
    for k_, m_ in enumerate(MATS): m_.pass_index = k_ + 1
def read_exr(p):
    """all channels of an EXR (multilayer included): {channel: h x w}"""
    import OpenImageIO as oiio
    b = oiio.ImageBuf(p); out = {}
    for k in range(b.nsubimages):
        q = oiio.ImageBuf(p, k, 0); a = q.get_pixels(oiio.FLOAT); out.update({c: a[..., i] for i, c in enumerate(q.spec().channelnames)})
    return out
def photo01(p):
    im = bpy.data.images.load(p, check_existing=False); im.colorspace_settings.name = "Non-Color"; w_, h_ = im.size; a = np.empty(w_ * h_ * 4, np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im); return a.reshape(h_, w_, 4)[..., :3].astype(float)
def fmt(f):
    if hasattr(r.image_settings, "media_type"): r.image_settings.media_type = "MULTI_LAYER_IMAGE" if f == "OPEN_EXR_MULTILAYER" else "IMAGE"        # Blender 5: the file formats offered depend on it
    r.image_settings.file_format = f; r.image_settings.color_depth = "8" if f == "PNG" else "32"
def shoot(c):
    """linear render -> material map and / or tone-mapped PNG"""
    q = os.path.join(D_, "_tmp_%s.exr" % c["stem"]); png = os.path.join(D_, c["stem"] + "_blender.png"); fmt("OPEN_EXR_MULTILAYER" if matmap else "OPEN_EXR"); r.image_settings.color_mode = "RGBA" if skyout else "RGB"; r.filepath = q; bpy.ops.render.render(write_still=True); fmt("PNG"); r.image_settings.color_mode = "RGB"; E = read_exr(q)
    if matmap:
        k = next(n for n in E if "IndexMA" in n or "Material Index" in n); np.savez(os.path.join(D_, "_mat", c["stem"] + ".npz"), m=np.round(E[k]).astype(np.int32)[2::5, 2::5] - 1, names=np.array([m.name for m in MATS]), step=5)
    if tone_on:
        g = lambda ch: next(E[n] for n in E if n == ch or n.endswith("Combined." + ch)); x = np.stack([g(ch) for ch in "RGB"], -1).astype(float); ph = photo01(os.path.join(D_, c.get("photo_file", c["stem"] + "_photo.png")))[::-1]; al = g("A").astype(float) if skyout else None; sk = T_["skyfill"](ph, al, c["rot"], c["fx"], c["fy"], c["cx"], c["cy"]) if skyout and ph.shape[:2] == al.shape else None; al = al if sk is not None else None; t = T_["match"](x, T_["stats"](T_["small"](ph, 475)), al, sk); levels[c["stem"]] = {k: round(v, 3) for k, v in t.items()}; y = T_["tone"](x, alpha=al, sky=sk, **t)
        im = bpy.data.images.new("_tone", x.shape[1], x.shape[0], alpha=False); a = np.ones((x.shape[0], x.shape[1], 4), np.float32); a[..., :3] = y[::-1]; im.pixels.foreach_set(a.ravel()); im.filepath_raw = png; im.file_format = "PNG"; im.save(); bpy.data.images.remove(im)
    else: bpy.data.images["Render Result"].save_render(png)
    os.remove(q)
try:
    for c in cams:
        w, h = c["w"], c["h"]; m = max(w, h)
        cd.sensor_fit = 'HORIZONTAL' if w >= h else 'VERTICAL'; cd.sensor_width = cd.sensor_height = 36.0
        cd.lens = c["fx"] * 36.0 / w if w >= h else c["fy"] * 36.0 / h
        cd.shift_x = -(c["cx"] - w / 2) / m; cd.shift_y = (c["cy"] - h / 2) / m; cd.clip_start = .05; cd.clip_end = 10000
        M = Matrix(c["rot"]).to_4x4(); M.translation = Vector(c["loc"]); ob.matrix_world = M
        r.resolution_x, r.resolution_y = w, h
        r.filepath = os.path.join(D_, c["stem"] + "_blender.png")
        shoot(c) if tone_on or matmap else bpy.ops.render.render(write_still=True); done.append(c["stem"])
finally:
    vl.use_pass_material_index = keep_idx
    for m_, k_ in keep_mi.items(): m_.pass_index = k_
    if hasattr(r.image_settings, "media_type") and (tone_on or matmap): r.image_settings.media_type = keep["mt"]
    for m, c_ in marks: m.camera = c_
    sc.camera = keep["cam"]; r.resolution_x, r.resolution_y, r.resolution_percentage = keep["rx"], keep["ry"], keep["pct"]; r.filepath = keep["fp"]
    r.image_settings.file_format = keep["fmt"]; r.image_settings.color_mode = keep["cm"]; r.use_motion_blur = keep["mb"]; sc.cycles.samples = keep["spp"]
    r.film_transparent = keep["film"]; sc.cycles.film_transparent_glass = keep["glass"]; r.engine = keep["eng"]; sc.frame_set(keep["frame"])
    for n in hidden: bpy.context.view_layer.layer_collection.children[n].exclude = False
    bpy.data.objects.remove(ob); bpy.data.cameras.remove(cd)
result = {"rendered": done, **({"tone": levels} if tone_on else {})}
