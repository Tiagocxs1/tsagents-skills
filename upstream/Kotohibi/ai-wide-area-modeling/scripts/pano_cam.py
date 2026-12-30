r"""Virtual cameras for 360 captures: cut a normal perspective picture in ANY direction out of the cubemap faces of one frame,
and measure in it. The same shot spec drives the photo cutter and the Blender comparison render, so both always match.

Shot spec   frame:yaw:pitch:fov     yaw = heading in the model frame (0 = +y, 90 = +x, 180 = -y, 270 = -x), pitch up = +,
                                    fov = horizontal, degrees            e.g.  128:192:-5:90

usage: python pano_cam.py <project.json> frames [x,y,z] [--n 12] [--json c.json]   frames, or the ones nearest to a point;
                                                --json: all frame positions for blender/bl_camera_clear.py
       python pano_cam.py <project.json> look <out.jpg> SPEC ... [--cols 2]  sheet of virtual photos
       python pano_cam.py <project.json> aim  <out.jpg> x,y,z[,fov[,skip]] ... [--dmin 0.6] [--points pts.npy]
                                                photo aimed at each point from the nearest frame (skip = take the k-th next one);
                                                with --points only frames that really see the point (depth test)
       python pano_cam.py <project.json> ray  SPEC px,py,D ...               point on the pixel's ray; D = horizontal distance in
                                                metres, or a plane: x=1.2  y=0  z=-0.6
       python pano_cam.py <project.json> tri  SPEC px,py SPEC px,py ...      the same spot in 2+ photos -> 3D point and the largest
                                                distance to a ray ("miss"). Use frames that are far apart, three when it matters
       python pano_cam.py <project.json> poly SPEC "px,py px,py ..." SPEC "px,py ..."   a limb / cable / edge drawn as a polyline in two
                                                photos (same direction of travel) -> 3D polyline with the miss of every point
       python pano_cam.py <project.json> set  <dir> KEY=SPEC ...             comparison set for blender/bl_cmp_render.py, bl_cmp_probe.py
                                                and cmp_review.py (NN_KEY_photo.png + cameras.json; an existing set is replaced)
common: --size 950x700  (pixels are always those of a picture of this size)

Frame and face come from the image name: "..._00012_left.jpg" -> frame 12, face left. Other names: add to project.json
"rig": {"pattern": "(?P<frame>...)_(?P<face>...)$"} (regular expression on the name without extension; frame must be unique per
exposure). The faces must be undistorted pinhole pictures of the same instant; how many there are does not matter.
A frame that does not exist stops the run before anything is written: an old picture left in place is easily taken for the new one.
"""
import sys, os, re, json, functools, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from project import Project
PATTERN = r"(?P<frame>\d+)_(?P<face>[A-Za-z]+)$"

def basis(yaw, pitch=0.0):
    a, e = np.radians(yaw), np.radians(pitch); f = np.array([np.sin(a) * np.cos(e), np.cos(a) * np.cos(e), np.sin(e)]); r = np.array([np.cos(a), -np.sin(a), 0.0])
    return r, np.cross(r, f), f
def heading(v): v = np.asarray(v, float); return float(np.degrees(np.arctan2(v[0], v[1])) % 360), float(np.degrees(np.arctan2(v[2], np.hypot(v[0], v[1]))))
def boxblur(a, r):
    """mean over (2r+1) x (2r+1), edges repeated"""
    for ax in (0, 1):
        n = a.shape[ax]; p = np.concatenate([np.repeat(np.take(a, [0], ax), r + 1, ax), a, np.repeat(np.take(a, [n - 1], ax), r, ax)], ax); c = np.cumsum(p, ax, dtype=np.float64)
        a = (np.take(c, np.arange(2 * r + 1, n + 2 * r + 1), ax) - np.take(c, np.arange(0, n), ax)) / (2 * r + 1)
    return a

class Rig:
    def __init__(self, project):
        self.P = Project(project); pat = re.compile(self.P.cfg.get("rig", {}).get("pattern", PATTERN)); self.F = {}
        for n in self.P.names():
            m = pat.search(os.path.splitext(n)[0]); k, face = (m.group("frame"), m.group("face")) if m else (os.path.splitext(n)[0], "photo"); k = str(int(k)) if k.isdigit() else k
            if face in self.F.setdefault(k, {}): sys.exit("two images for frame %s, face %s (%s, %s): set rig.pattern in project.json" % (k, face, self.F[k][face], n))
            self.F[k][face] = n
        self.keys = list(self.F); self.C = np.array([self.P.camera(next(iter(self.F[k].values())))["loc"] for k in self.keys]); self.centre = dict(zip(self.keys, self.C))
    def parse(self, s):
        q = s.split(":")
        if len(q) < 4: sys.exit("shot spec is frame:yaw:pitch:fov, got " + s)
        k = str(int(q[0])) if q[0].isdigit() else q[0]
        if k not in self.F: sys.exit("frame %s does not exist (spec %s); nearest numbers: %s" % (k, s, ", ".join(sorted([a for a in self.keys if a.isdigit()], key=lambda a: abs(int(a) - int(k)))[:4]) if k.isdigit() else self.keys[:4]))
        return (k,) + tuple(float(v) for v in q[1:4])
    @functools.lru_cache(maxsize=48)
    def face(self, name):
        from PIL import Image
        return np.asarray(Image.open(self.P.photo_path(name)).convert("RGB"))
    @functools.lru_cache(maxsize=None)
    def cam(self, name): return self.P.camera(name)
    def sample(self, k, D):
        """colours seen from frame k along the directions D (..., 3) in the model frame; black where no face looks"""
        d = np.asarray(D, np.float32).reshape(-1, 3); out = np.zeros((len(d), 3), np.uint8); best = np.zeros(len(d), np.float32); who = np.full(len(d), -1); names = list(self.F[k].values())
        for i, n in enumerate(names):
            c = self.cam(n); q = d @ np.array(c["rot"], np.float32); z = -q[:, 2]; m = z > np.maximum(best, 1e-4); zz = np.where(z > 1e-4, z, 1); u = c["fx"] * q[:, 0] / zz + c["cx"]; v = -c["fy"] * q[:, 1] / zz + c["cy"]
            m &= (u > -1) & (v > -1) & (u < c["w"] + 1) & (v < c["h"] + 1); best[m] = z[m]; who[m] = i
        for i, n in enumerate(names):
            m = who == i
            if not m.any(): continue
            c = self.cam(n); im = self.face(n); q = d[m] @ np.array(c["rot"], np.float32); z = -q[:, 2]; h, w = im.shape[:2]
            u = np.clip((c["fx"] * q[:, 0] / z + c["cx"]) * w / c["w"] - .5, 0, w - 1.001); v = np.clip((-c["fy"] * q[:, 1] / z + c["cy"]) * h / c["h"] - .5, 0, h - 1.001); x, y = u.astype(int), v.astype(int); a, b = (u - x)[:, None], (v - y)[:, None]
            out[m] = (im[y, x] * (1 - a) * (1 - b) + im[y, x + 1] * a * (1 - b) + im[y + 1, x] * (1 - a) * b + im[y + 1, x + 1] * a * b + .5).astype(np.uint8)
        return out.reshape(np.shape(D))
    def camera(self, spec, w, h):
        """pose and intrinsics of the virtual camera, same fields as Project.camera"""
        k, yaw, pitch, fov = self.parse(spec); r, u, f = basis(yaw, pitch); fl = w / 2 / np.tan(np.radians(fov) / 2)
        return dict(name=spec, loc=self.centre[k].tolist(), rot=np.stack([r, u, -f], 1).tolist(), fx=float(fl), fy=float(fl), cx=w / 2, cy=h / 2, w=w, h=h)
    def rays(self, spec, pix, w, h):
        """camera centre and unit directions of pixels (centre of pixel 0 = 0, as read in an image viewer)"""
        c = self.camera(spec, w, h); p = np.asarray(pix, float).reshape(-1, 2); q = np.stack([(p[:, 0] + .5 - c["cx"]) / c["fx"], -(p[:, 1] + .5 - c["cy"]) / c["fy"], -np.ones(len(p))], 1) @ np.array(c["rot"]).T
        return np.array(c["loc"]), q / np.linalg.norm(q, axis=1, keepdims=True)
    def view(self, spec, w, h):
        k = self.parse(spec)[0]; X, Y = np.meshgrid(np.arange(w), np.arange(h)); return self.sample(k, self.rays(spec, np.stack([X.ravel(), Y.ravel()], 1), w, h)[1].reshape(h, w, 3))
    def pano(self, k, w, vmin, vmax):
        """equirectangular strip: column = heading (0 at the left edge), rows from vmax down to vmin degrees"""
        h = int(round(w * (vmax - vmin) / 360)); A, E = np.meshgrid(np.radians((np.arange(w) + .5) * 360 / w), np.radians(vmax - (np.arange(h) + .5) * (vmax - vmin) / h)); return self.sample(k, np.stack([np.sin(A) * np.cos(E), np.cos(A) * np.cos(E), np.sin(E)], -1))
    def nearest(self, p, dmin=0.0): d = np.linalg.norm(self.C - np.asarray(p, float), axis=1); return [(self.keys[i], float(d[i])) for i in np.argsort(d) if d[i] >= dmin]

def tri(rig, obs, w, h):
    """obs = [(spec, (px, py)), ...] -> point, largest distance to a ray, largest angle between two rays"""
    A = np.zeros((3, 3)); b = np.zeros(3); R = []
    for s, p in obs: c, d = rig.rays(s, [p], w, h); d = d[0]; M = np.eye(3) - np.outer(d, d); A += M; b += M @ c; R.append((c, d, M))
    X = np.linalg.solve(A, b); return X, max(np.linalg.norm(M @ (X - c)) for c, d, M in R), max(np.degrees(np.arccos(np.clip(p[1] @ q[1], -1, 1))) for p in R for q in R)
def poly(rig, sa, pa, sb, pb, w, h, tmax=60.0):
    """every point of polyline A is matched where its ray comes closest to the (densely sampled) polyline B"""
    pb = np.asarray(pb, float); B = np.vstack([pb[i] + (pb[i + 1] - pb[i]) * np.linspace(0, 1, 24, endpoint=False)[:, None] for i in range(len(pb) - 1)] + [pb[-1:]]); ca, da = rig.rays(sa, pa, w, h); cb, db = rig.rays(sb, B, w, h); o = cb - ca; out = []
    for i, d in enumerate(da):
        n = np.cross(d, db); L = np.maximum((n * n).sum(1), 1e-12); t = (np.cross(o, db) * n).sum(1) / L; s = (np.cross(o, d) * n).sum(1) / L; miss = np.abs(n @ o) / np.sqrt(L); miss = np.where((t < .2) | (s < .2) | (t > tmax) | (s > tmax), 9e9, miss)
        j = int(np.argmin(miss + .10 * np.abs(np.arange(len(db)) / (len(db) - 1) - i / max(1, len(da) - 1)))); out.append(((ca + d * t[j] + cb + db[j] * s[j]) / 2, float(miss[j])))
    return out

class Depth:
    """depth maps (1440 x 720, mm, column = heading) of single frames from a point file in the model frame; made on demand and kept in cache"""
    W, H = 1440, 720
    def __init__(self, rig, points, cache=None, voxel=0.03):
        self.rig = rig; st = os.stat(points); self.dir = os.path.join(cache or os.path.join(rig.P.dir, "depth_cache"), "%s_%d_%gmm" % (os.path.splitext(os.path.basename(points))[0], int(st.st_mtime), voxel * 1000)); os.makedirs(self.dir, exist_ok=True); self.vox = os.path.join(self.dir, "vox.npy")
        if not os.path.exists(self.vox):
            X = np.load(points, mmap_mode="r"); X = np.asarray(X["xyz"] if hasattr(X, "files") else X[:, :3], np.float32); k = np.floor((X - X.min(0)) / voxel).astype(np.int64); i = np.unique((k[:, 0] << 42) | (k[:, 1] << 21) | k[:, 2], return_index=True)[1]; np.save(self.vox, X[np.sort(i)]); print("depth: %d points, %d after thinning to %g m" % (len(X), len(i), voxel))
    def path(self, k): return os.path.join(self.dir, "f%s.npy" % k)
    def make(self, k):
        X = np.load(self.vox, mmap_mode="r"); d = np.asarray(X) - self.rig.centre[k].astype(np.float32); r = np.sqrt((d * d).sum(1)); m = (r > .12) & (r < 60); d, r = d[m], r[m]; W, H = self.W, self.H
        i = ((np.arctan2(d[:, 0], d[:, 1]) / (2 * np.pi)) % 1.0 * W).astype(np.int32) % W; j = np.clip(((.5 - np.arcsin(np.clip(d[:, 2] / r, -1, 1)) / np.pi) * H).astype(np.int32), 0, H - 1); D = np.full((H, W), 65535, np.uint16); o = np.argsort(-r, kind="stable"); D[j[o], i[o]] = np.clip(r[o] * 1000, 0, 65000).astype(np.uint16)
        for rad, near in ((1, 6000), (2, 2600), (4, 1300)):                                            # near points cover the gaps between them
            E = np.where(D < near, D, 65535).astype(np.uint16); E = functools.reduce(np.minimum, [np.roll(E, q, 1) for q in range(-rad, rad + 1)]); Q = np.pad(E, ((rad, rad), (0, 0)), constant_values=65535); E = functools.reduce(np.minimum, [Q[q:q + H] for q in range(2 * rad + 1)]); D = np.where(D.astype(int) > E.astype(int) + 60, E, D)
        np.save(self.path(k), D); return k
    def prepare(self, ks, jobs=None):
        ks = [k for k in ks if not os.path.exists(self.path(k))]
        if not ks: return
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(jobs or min(8, os.cpu_count() or 4)) as ex: list(ex.map(self.make, ks))
    def __call__(self, k, d, r):
        """depth in metres along the directions d (length r, any shape)"""
        self.prepare([k]); D = np.load(self.path(k), mmap_mode="r"); i = ((np.arctan2(d[..., 0], d[..., 1]) / (2 * np.pi)) % 1.0 * self.W).astype(int) % self.W; j = np.clip(((.5 - np.arcsin(np.clip(d[..., 2] / r, -1, 1)) / np.pi) * self.H).astype(int), 0, self.H - 1); return D[j, i] / 1000.0
    def sees(self, k, p, tol=0.25):
        v = np.asarray(p, float) - self.rig.centre[k]; r = np.linalg.norm(v); D = np.load(self.path(k), mmap_mode="r") if os.path.exists(self.path(k)) else (self.make(k), np.load(self.path(k), mmap_mode="r"))[1]; yaw, el = heading(v); i, j = int(yaw / 360 * self.W) % self.W, int((90 - el) / 180 * self.H); t = np.asarray(D[max(0, j - 4):j + 5, max(0, i - 4):i + 5]) / 1000.0; return t.size > 0 and np.percentile(t, 70) > r - tol

def label(a, text):
    from PIL import Image, ImageDraw
    im = Image.fromarray(a); d = ImageDraw.Draw(im); d.rectangle([0, 0, 8 + 6.2 * len(text), 14], fill=(0, 0, 0)); d.text((4, 2), text, fill=(255, 255, 0)); return np.asarray(im)
def sheet(T, cols, out):
    from PIL import Image
    T = list(T)
    while len(T) % cols: T.append(np.zeros_like(T[0]))
    im = Image.fromarray(np.vstack([np.hstack(T[i:i + cols]) for i in range(0, len(T), cols)])); im.save(out, quality=90); print("wrote", out, im.size)
def args(argv):
    """positional arguments may start with a minus sign (points); options are --name value or --name=value"""
    pos, opt, i = [], {}, 0
    while i < len(argv):
        a = argv[i]
        if a.startswith("--") and "=" in a: k, v = a[2:].split("=", 1); opt[k] = v
        elif a.startswith("--") and i + 1 < len(argv) and not argv[i + 1].startswith("--"): opt[a[2:]] = argv[i + 1]; i += 1
        elif a.startswith("--"): opt[a[2:]] = "1"
        else: pos.append(a)
        i += 1
    return pos, opt
nums = lambda s: [float(v) for v in s.split(",")]

if __name__ == "__main__":
    pos, opt = args(sys.argv[1:])
    if len(pos) < 2: sys.exit(__doc__)
    rig = Rig(pos[0]); cmd, A = pos[1], pos[2:]; w, h = (int(v) for v in opt.get("size", "950x700").split("x"))
    if cmd == "frames":
        if "json" in opt: json.dump({k: [round(float(v), 4) for v in c] for k, c in rig.centre.items()}, open(opt["json"], "w"))
        L = rig.nearest(nums(A[0]))[:int(opt.get("n", 12))] if A else [(k, None) for k in rig.keys]
        if not A: print(len(L), "frames, faces per frame:", sorted({len(v) for v in rig.F.values()}))
        for k, d in (L if A else L[::max(1, len(L) // 20)]): print("frame %-6s at %s%s" % (k, np.round(rig.centre[k], 2).tolist(), "  %.2f m" % d if d is not None else ""))
    elif cmd == "look":
        S = A[1:]; [rig.parse(s) for s in S]; sheet([label(rig.view(s, w, h), "%s  @(%.1f, %.1f, %.1f)" % ((s,) + tuple(rig.centre[rig.parse(s)[0]]))) for s in S], int(opt.get("cols", 2)), A[0])
    elif cmd == "aim":
        dep = Depth(rig, opt["points"], opt.get("cache")) if "points" in opt else None; T = []
        for s in A[1:]:
            q = nums(s); p, fov, skip = np.array(q[:3]), q[3] if len(q) > 3 else 60.0, int(q[4]) if len(q) > 4 else 0; C = rig.nearest(p, float(opt.get("dmin", .6)))
            if dep:                                                                              # nearest first, a few at a time: a depth map takes seconds
                ok = []
                for a in range(0, min(len(C), 64), 8):
                    dep.prepare([k for k, _ in C[a:a + 8]]); ok += [c for c in C[a:a + 8] if dep.sees(c[0], p)]
                    if len(ok) > skip: break
                C = ok or sys.exit("none of the 64 nearest frames sees " + s)
            k, d = C[min(skip, len(C) - 1)]; yaw, el = heading(p - rig.centre[k]); sp = "%s:%.1f:%.1f:%g" % (k, yaw, el, fov); print(sp, "-> %s  %.1f m" % (np.round(p, 2).tolist(), d)); T.append(label(rig.view(sp, w, h), "%s  %.1f m" % (sp, d)))
        sheet(T, int(opt.get("cols", 2)), A[0])
    elif cmd == "ray":
        for s in A[1:]:
            px, py, D = s.split(",", 2); c, d = rig.rays(A[0], [(float(px), float(py))], w, h); d = d[0]
            if "=" in D: ax, v = D.split("="); i = "xyz".index(ax); t = (float(v) - c[i]) / d[i]
            else: t = float(D) / np.hypot(d[0], d[1])
            print(s, np.round(c + d * t, 3).tolist() if t > 0 else "behind the camera")
    elif cmd == "tri":
        X, e, g = tri(rig, [(A[i], nums(A[i + 1])) for i in range(0, len(A), 2)], w, h); print("point", np.round(X, 3).tolist(), " miss %.3f m  angle %.1f deg%s" % (e, g, "  (small angle: depth is uncertain)" if g < 5 else ""))
    elif cmd == "poly":
        for X, e in poly(rig, A[0], [nums(v) for v in A[1].split()], A[2], [nums(v) for v in A[3].split()], w, h): print(np.round(X, 3).tolist(), "miss %.3f" % e)
    elif cmd == "set":
        from PIL import Image
        L = [a.split("=", 1) for a in A[1:]]; [rig.parse(s) for _, s in L]; os.makedirs(A[0], exist_ok=True); cams = []
        for i, (key, s) in enumerate(L, 1):
            stem = "%02d_%s" % (i, key); c = rig.camera(s, w, h); c.update(stem=stem, key=key, note="", spec=s, source_image=s, photo_file=stem + "_photo.png"); Image.fromarray(rig.view(s, w, h)).save(os.path.join(A[0], c["photo_file"])); cams.append(c); print(stem, s, np.round(c["loc"], 2).tolist())
        json.dump(cams, open(os.path.join(A[0], "cameras.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    else: sys.exit(__doc__)
