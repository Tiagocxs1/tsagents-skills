r"""Is the SfM level everywhere? Measures the true vertical in the photos along the whole walk and, when it leans or drifts, writes a straightened copy.

A long capture (street, corridor, river) is usually not only tilted as a whole, it is bent like a bow: the vertical at the end is not the vertical at the
start. One up direction for the whole scene then leaves walls leaning at one end and heights off by metres. The camera's own "up" does not help (a 360 camera
on a stick leans), a plane through the ground does not either (roads slope). Vertical edges do: every upright edge in a photo gives one great circle, and
all of them meet in the vertical vanishing point.

  python up_drift.py <project.json> measure [--step 10] [--max 200] [--tol 8]     -> up_drift.json beside project.json and a table along the walk
  python up_drift.py <project.json> write <new_dir> [--deg 3]                     -> <new_dir>\project.json + COLMAP text model, straightened (metres, Z up)
  python up_drift.py <new_dir>\project.json cloud <in.npy> <out.npy>              -> the same correction for points in the OLD model frame (dense cloud)

Rule of thumb: total lean below 0.2 deg and drift below 0.3 deg: leave it. Do this BEFORE measuring anything: every number read in the old frame moves.
"measure" needs photos with upright edges (buildings, posts, walls), OpenCV (cv2) and numpy; frames with too few edges are left out.
"write" fits a smooth surface whose normals are the measured verticals (polynomial of degree --deg over the ground plan, continued straight outside the
walk) and unrolls it: places stay where they are in plan, heights are measured along the local vertical, cameras are turned with it. Afterwards use
<new_dir>\project.json with all other tools. The splats stay in the old frame: for pictures of both use the old project, or register them again.
Frames and faces are found as in pano_cam.py (project.json "rig": {"pattern": ...}); ordinary photos work too, one view each."""
import sys, os, json, argparse, numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def edges(job):
    """great circles of the straight edges of one frame: normals in the model frame and arc length in degrees"""
    import cv2
    cv2.setNumThreads(1); cams, up0, tol = job; G = []; lsd = cv2.createLineSegmentDetector(1)
    for c in cams:
        f = -np.array(c["rot"])[:, 2]
        if abs(f[2]) > .8: continue                                                                    # looks at the sky or the floor
        g = cv2.imdecode(np.fromfile(c["photo"], np.uint8), cv2.IMREAD_GRAYSCALE)
        if g is None: continue
        k = min(1.0, 1500 / max(g.shape)); g = cv2.resize(g, None, fx=k, fy=k, interpolation=cv2.INTER_AREA) if k < 1 else g; sx, sy = c["w"] / g.shape[1], c["h"] / g.shape[0]
        L = lsd.detect(g)[0]
        if L is None: continue
        L = L.reshape(-1, 4); L = L[np.hypot(L[:, 2] - L[:, 0], L[:, 3] - L[:, 1]) > .07 * max(g.shape)]; Rm = np.array(c["rot"])
        ray = lambda x, y: (lambda d: d / np.linalg.norm(d, axis=1, keepdims=True))(np.stack([((x + .5) * sx - c["cx"]) / c["fx"], -((y + .5) * sy - c["cy"]) / c["fy"], -np.ones(len(x))], 1) @ Rm.T)
        a, b = ray(L[:, 0], L[:, 1]), ray(L[:, 2], L[:, 3]); m = np.cross(a, b); s = np.linalg.norm(m, axis=1); ok = s > 1e-6; G.append(np.c_[m[ok] / s[ok, None], np.degrees(np.arcsin(np.clip(s[ok], 0, 1)))])
    if not G: return None
    G = np.vstack(G); G = G[np.abs(G[:, :3] @ up0) < np.sin(np.radians(tol))]
    if len(G) < 12: return None
    rg = np.random.default_rng(0); w = np.minimum(G[:, 3], 25); i, j = rg.integers(0, len(G), (2, 1500)); U = np.cross(G[i, :3], G[j, :3]); n = np.linalg.norm(U, axis=1); U = U[n > .05] / n[n > .05, None]; U *= np.sign(U @ up0)[:, None]; U = U[U @ up0 > np.cos(np.radians(tol))]
    if not len(U): return None
    u = U[((np.abs(G[:, :3] @ U.T) < np.sin(np.radians(.5))) * w[:, None]).sum(0).argmax()]; s = np.radians(1.0)
    for _ in range(30): r = G[:, :3] @ u; q = w / (1 + (r / s) ** 2) ** 2; e, v = np.linalg.eigh((G[:, :3] * q[:, None]).T @ G[:, :3]); u = v[:, 0] * np.sign(v[:, 0] @ up0); s = max(np.radians(.15), s * .85)
    ok = np.degrees(np.abs(G[:, :3] @ u)) < .25; spread = np.sqrt(e[1] / q.sum())                      # spread ~ 0: all edges in one direction of view, the lean along that view is unknown
    return u.tolist(), int(ok.sum()), float(G[ok, 3].sum()), float(spread)

def measure(a):
    from pano_cam import Rig
    G = Rig(a.project); K = G.keys; st = max(a.step, int(np.ceil(len(K) / a.max))); idx = list(range(0, len(K), st)); jobs = [([dict(G.cam(n)) for n in G.F[K[i]].values()], np.array([0, 0, 1.0]), a.tol) for i in idx]
    with ProcessPoolExecutor(min(12, max(1, (os.cpu_count() or 4) // 2))) as ex: R = list(ex.map(edges, jobs))
    O = [dict(frame=K[i], loc=G.C[i].tolist(), up=r[0], lines=r[1], length_deg=round(r[2], 1), spread=round(r[3], 3)) for i, r in zip(idx, R) if r and r[1] >= 10 and r[3] > .08]
    if len(O) < 6: sys.exit("only %d frames with enough upright edges: not enough to judge" % len(O))
    U = np.array([o["up"] for o in O]); C = np.array([o["loc"] for o in O]); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; T = np.degrees(np.c_[U[:, 0], U[:, 1]] / U[:, 2:])
    json.dump(dict(project=os.path.abspath(a.project), frames=O), open(os.path.join(G.P.dir, "up_drift.json"), "w"), indent=0)
    print("%d of %d frames used.  lean of the true vertical in the model frame, degrees (towards +x, towards +y)" % (len(O), len(idx)))
    for q in np.array_split(np.arange(len(O)), min(14, len(O) // 3)): m = np.median(T[q], 0); print("  walk %5.0f m  at (%6.0f,%6.0f)   x %+.2f  y %+.2f   scatter %.2f   edges %3.0f" % (d[q].mean(), *C[q, :2].mean(0), *m, np.median(np.abs(T[q] - m)), np.median([O[i]["lines"] for i in q])))
    S = fit(O, 3); g = np.degrees(S.grad(C[:, :2])); r = np.degrees(np.arccos(np.clip((S.up(C[:, :2]) * U).sum(1), -1, 1))); m = np.median(T, 0); v = g - g.mean(0); drift = max(np.linalg.norm(v[i] - v[j]) for i in range(0, len(v), 3) for j in range(0, len(v), 3))
    print("lean as a whole %.2f deg, drift along the walk %.2f deg, rest after the fit: median %.2f deg" % (np.hypot(*m), drift, np.median(r))); print("->", "straighten it: write <new_dir>" if np.hypot(*m) > .2 or drift > .3 else "level enough, leave it")

class Surface:
    """z = h(x, y): the surface that is level in reality, drawn in the model frame (polynomial; continued with its slope outside the box lo..hi)"""
    def __init__(s, deg, mid, size, lo, hi, coef, c0=0.0): s.c0 = float(c0); s.deg, s.mid, s.size, s.lo, s.hi, s.coef = int(deg), np.array(mid, float), float(size), np.array(lo, float), np.array(hi, float), np.array(coef, float); s.E = [(i, k - i) for k in range(1, s.deg + 1) for i in range(k, -1, -1)]
    def grad(s, P):
        q = (np.clip(P, s.lo, s.hi) - s.mid) / s.size; g = np.zeros((len(P), 2))
        for c, (i, j) in zip(s.coef, s.E): g[:, 0] += c * i * q[:, 0] ** max(i - 1, 0) * q[:, 1] ** j; g[:, 1] += c * j * q[:, 0] ** i * q[:, 1] ** max(j - 1, 0)
        return -g                                                                                       # = tangent of the lean towards +x, +y
    def h(s, P): e = np.clip(P, s.lo, s.hi); q = (e - s.mid) / s.size; z = sum(c * q[:, 0] ** i * q[:, 1] ** j for c, (i, j) in zip(s.coef, s.E)) * s.size + s.c0; return z - ((P - e) * s.grad(P)).sum(1)
    def up(s, P): g = s.grad(P); n = np.c_[g, np.ones(len(g))]; return n / np.linalg.norm(n, axis=1, keepdims=True)
    def flat(s, X):
        """points of the model frame -> straightened frame, and the plan positions they belong to"""
        X = np.asarray(X, float); p = X[:, :2].copy()
        for _ in range(6): n = s.up(p); f = np.c_[p, s.h(p)]; d = ((X - f) * n).sum(1); p = p + (X - (f + d[:, None] * n))[:, :2]
        n = s.up(p); return np.c_[p, ((X - np.c_[p, s.h(p)]) * n).sum(1)], p
    def turn(s, p):
        """rotations that bring the local vertical to +z"""
        out = []
        for u in s.up(p): v = np.array([u[1], -u[0], 0.0]); k = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); out.append(np.eye(3) + k + k @ k / (1 + u[2]))
        return np.array(out)
    def dump(s): return dict(deg=s.deg, mid=s.mid.tolist(), size=s.size, lo=s.lo.tolist(), hi=s.hi.tolist(), coef=s.coef.tolist(), c0=s.c0)

def fit(O, deg):
    C = np.array([o["loc"] for o in O])[:, :2]; U = np.array([o["up"] for o in O]); w0 = np.sqrt(np.minimum([o["lines"] for o in O], 80)); lo, hi = C.min(0), C.max(0); mid = (lo + hi) / 2; size = max((hi - lo).max() / 2, 1.0); s = Surface(deg, mid, size, lo - 5, hi + 5, []); q = (C - mid) / size; A = np.zeros((2 * len(C), len(s.E)))
    for k, (i, j) in enumerate(s.E): A[:len(C), k] = -i * q[:, 0] ** max(i - 1, 0) * q[:, 1] ** j; A[len(C):, k] = -j * q[:, 0] ** i * q[:, 1] ** max(j - 1, 0)
    b = np.r_[U[:, 0] / U[:, 2], U[:, 1] / U[:, 2]]; w = np.r_[w0, w0].astype(float); reg = np.diag([0 if i + j == 1 else 1e-2 for i, j in s.E]) * w.sum() / len(s.E); t = .02            # weak pull to zero for the bends a narrow walk cannot show
    for _ in range(30): c = np.linalg.solve((A * w[:, None]).T @ A + reg * 1e-1, (A * w[:, None]).T @ b); r = A @ c - b; r = np.hypot(r[:len(C)], r[len(C):]); v = w0 / (1 + (r / t) ** 2) ** 2; w = np.r_[v, v]; t = max(.003, t * .85)
    s.coef = c; return s

def quat(R):
    K = np.array([[R[0, 0] - R[1, 1] - R[2, 2], 0, 0, 0], [R[0, 1] + R[1, 0], R[1, 1] - R[0, 0] - R[2, 2], 0, 0], [R[0, 2] + R[2, 0], R[1, 2] + R[2, 1], R[2, 2] - R[0, 0] - R[1, 1], 0], [R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1], R[0, 0] + R[1, 1] + R[2, 2]]]) / 3
    v = np.linalg.eigh(K)[1][[3, 0, 1, 2], 3]; return v if v[0] >= 0 else -v

def write(a):
    import colmap_io as ci
    from project import Project
    P = Project(a.project); O = json.load(open(os.path.join(P.dir, "up_drift.json")))["frames"]; S = fit(O, a.deg); d = os.path.abspath(a.args[0]); os.makedirs(d, exist_ok=True)
    if os.path.exists(os.path.join(d, "project.json")): sys.exit("there is already a project in " + d)
    names = P.names(); X = P.to_model(np.array([ci.cam_center(P.imgs[n]) for n in names])); k = names.index(P.cfg["frame"]["ref_camera"]) if P.cfg["frame"].get("ref_camera") in P.imgs else 0; S.c0 = float((S.flat(X[k:k + 1])[0] - X[k])[0, 2]); N, p = S.flat(X); Q = S.turn(p)          # the reference camera keeps its height
    with open(os.path.join(d, "cameras.txt"), "w") as f: [f.write("%d %s %d %d %s\n" % (k, c["model"], c["width"], c["height"], " ".join("%.12g" % v for v in c["params"]))) for k, c in P.cams.items()]
    with open(os.path.join(d, "images.txt"), "w", encoding="utf-8") as f:
        for n, x, q in zip(names, N, Q): im = P.imgs[n]; R = ci.rotation(im) @ P.R.T @ q.T; t = -R @ x; f.write("%d %s %s %d %s\n\n" % (im["id"], " ".join("%.12g" % v for v in quat(R)), " ".join("%.12g" % v for v in t), im["camera_id"], n))
    pts = P.points_raw(); Y = S.flat(P.to_model(pts["xyz"]))[0].astype("<f4"); v = np.empty(len(Y), [("x", "<f4"), ("y", "<f4"), ("z", "<f4"), ("red", "u1"), ("green", "u1"), ("blue", "u1")]); v["x"], v["y"], v["z"] = Y.T; v["red"], v["green"], v["blue"] = pts.get("rgb", np.full((len(Y), 3), 128, np.uint8)).T
    with open(os.path.join(d, "points3D.ply"), "wb") as f: f.write(("ply\nformat binary_little_endian 1.0\nelement vertex %d\nproperty float x\nproperty float y\nproperty float z\nproperty uchar red\nproperty uchar green\nproperty uchar blue\nend_header\n" % len(v)).encode()); f.write(v.tobytes())
    c = dict(P.cfg); c.update(sfm_dir=d, sparse_dir=d, frame=dict(R=np.eye(3).tolist(), origin_raw=[0, 0, 0], up_raw=[0, 0, 1], up_method="vertical edges along the walk (up_drift.py)", ref_camera=P.cfg["frame"].get("ref_camera"), ground_d=0, note="straightened copy: metres, Z up; raw = model"), scale=dict(m_per_unit=1.0, source="frame already in metres; old: %s" % json.dumps(P.cfg["scale"], ensure_ascii=False)), straightened=dict(source=P.path, surface=S.dump())); c.pop("lfs", None); c.pop("viewport_at_setup", None)
    json.dump(c, open(os.path.join(d, "project.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False); g = np.degrees(S.grad(X[:, :2])); print("straightened %d photos and %d points -> %s" % (len(names), len(Y), d)); print("lean removed: x %+.2f .. %+.2f, y %+.2f .. %+.2f deg;  camera heights %.2f .. %.2f m (before %.2f .. %.2f)" % (g[:, 0].min(), g[:, 0].max(), g[:, 1].min(), g[:, 1].max(), *np.percentile(N[:, 2], [2, 98]), *np.percentile(X[:, 2], [2, 98]))); print("measure again there to check:  python up_drift.py %s measure" % os.path.join(d, "project.json"))

def cloud(a):
    S = Surface(**json.load(open(a.project, encoding="utf-8"))["straightened"]["surface"]); X = np.load(a.args[0], mmap_mode="r"); o = np.lib.format.open_memmap(a.args[1], "w+", np.float32, (len(X), 3))
    for i in range(0, len(X), 2000000): o[i:i + 2000000] = S.flat(np.asarray(X[i:i + 2000000, :3], float))[0]
    o.flush(); print("%d points -> %s" % (len(X), a.args[1]))

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("project"); ap.add_argument("what", choices=["measure", "write", "cloud"]); ap.add_argument("args", nargs="*"); ap.add_argument("--step", type=int, default=10); ap.add_argument("--max", type=int, default=200); ap.add_argument("--tol", type=float, default=8.0); ap.add_argument("--deg", type=int, default=3); a = ap.parse_args(); globals()[a.what](a)
