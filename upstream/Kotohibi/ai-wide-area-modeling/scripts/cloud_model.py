r"""A large dense cloud against the Blender model: which parts are missing, misplaced or invented; the cut through the model drawn over the cloud;
planes measured in the cloud.  The cloud is read with cloud_slice.py (<prefix>_xyz.npy ..., indexed once with  python cloud_slice.py <prefix> index).

usage: python cloud_model.py voxels  <prefix> <out.npz> x0,x1,y0,y1,z0,z1 [--voxel .025] [--min 3]     thinned cloud for blender/bl_cloud_diff.py (mode dist)
       python cloud_model.py list    <out.npz> [--dmin .035] [--min 60] [--top 60]                     clusters of cloud points far from the model, largest first
       python cloud_model.py section <prefix> <out.jpg> PX "z at half x0 x1 y0 y1" "x at half y0 y1 z0 z1" "y at half x0 x1 z0 z1" ... [--tris tris.npz]
                                                    slab of the cloud in its colours, the cut through the model at `at` in red (tris.npz: bl_cloud_diff.py, mode tris); PX = pixels per metre
       python cloud_model.py plane   <prefix> x0,x1,y0,y1,z0,z1 [box 2] [--normal 0,-.4,.9[;0,.4,.9]]    robust plane: slope, height, spread, extent.  Two boxes: also the line
                                                    where the planes meet (ridge of a roof, corner of a room)
How to work with it: references/verification.md, "G".  Needs numpy and Pillow; `list` also scipy."""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
def fit(c, b, normal=None):
    """plane n . x = d: normal prior, then a limit that shrinks from 30 to 2 cm, so that things standing on or beside the face drop out"""
    P, _, N = c.box(b[::2], b[1::2]); N = np.zeros((0, 3)) if N is None else N; pr = None if normal is None else np.asarray(normal, float) / np.linalg.norm(normal)
    if pr is not None and len(N): m = N @ pr > .75; P = P[m]
    if len(P) < 200: sys.exit("only %d points in the box (with that normal)" % len(P))
    P = P.astype(float); w = np.ones(len(P), bool); n, d = None, 0
    if pr is not None: n = pr; d = float(np.median(P @ n)); w = np.abs(P @ n - d) < .3
    for t in (.3, .12, .05, .03, .02):
        q = P[w]; o = q.mean(0); n = np.linalg.svd(np.cov((q - o).T))[0][:, 2]; d = float(n @ o); w = np.abs(P @ n - d) < t
    n = n if n[2] > 1e-3 or (abs(n[2]) <= 1e-3 and n[np.argmax(np.abs(n))] > 0) else -n; d = float(n @ P[w].mean(0)); q = P[w]; lo, hi = np.percentile(q, (.3, 99.7), 0); print("normal %s  slope %.2f / 10 (%.1f deg)  towards heading %.0f   n.x = %.3f   spread %.1f mm of %d points (%.0f %% of the box)   extent x %.2f..%.2f  y %.2f..%.2f  z %.2f..%.2f" % (n.round(4), 10 * np.hypot(n[0], n[1]) / max(abs(n[2]), 1e-6), np.degrees(np.arccos(np.clip(abs(n[2]), 0, 1))), np.degrees(np.arctan2(n[0], n[1])) % 360, d, 1e3 * np.std(q @ n - d), len(q), 100 * w.mean(), lo[0], hi[0], lo[1], hi[1], lo[2], hi[2])); return n, d
def meet(p, q, at):
    """line where two planes meet, given at the middle of the boxes"""
    u = np.cross(p[0], q[0]); u /= np.linalg.norm(u); x = np.linalg.solve(np.stack([p[0], q[0], u]), [p[1], q[1], u @ at]); print("meet: through %s  direction %s" % (x.round(3), u.round(4)))
def section(c, out, S, specs, tris=None):
    from PIL import Image, ImageDraw
    T = np.load(tris)["T"] if tris else None; L = []
    for a in specs:
        q = a.split(); ax = "xyz".index(q[0]); at, hf, u0, u1, v0, v1 = map(float, q[1:7]); iu, iv = [(1, 2), (0, 2), (0, 1)][ax]; b = [0] * 6; b[2 * ax:2 * ax + 2] = at - hf, at + hf; b[2 * iu:2 * iu + 2] = u0, u1; b[2 * iv:2 * iv + 2] = v0, v1; P, C, _ = c.box(b[::2], b[1::2]); w, h = int((u1 - u0) * S), int((v1 - v0) * S); n = np.zeros((h, w)); K = np.zeros((h, w, 3)); x, y = ((P[:, iu] - u0) * S).astype(int).clip(0, w - 1), ((v1 - P[:, iv]) * S).astype(int).clip(0, h - 1); np.add.at(n, (y, x), 1); [np.add.at(K[..., k], (y, x), C[:, k]) for k in range(3)]
        k = np.clip(n / (np.percentile(n[n > 0], 95) if (n > 0).any() else 1), 0, 1)[..., None] ** .5; I = Image.fromarray((255 - k * (255 - .8 * K / np.maximum(n, 1)[..., None])).clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(I); st = 1.0 if S < 60 else .5 if S < 110 else .2 if S < 300 else .1
        for g in np.arange(np.ceil(u0 / st) * st, u1, st): X = (g - u0) * S; d.line([(X, 0), (X, h)], fill=(190, 210, 255)); d.text((X + 2, h - 11), "%.1f" % g, fill=(0, 0, 200))
        for g in np.arange(np.ceil(v0 / st) * st, v1, st): Y = (v1 - g) * S; d.line([(0, Y), (w, Y)], fill=(190, 210, 255)); d.text((2, Y - 11), "%.1f" % g, fill=(0, 0, 200))
        if T is not None:
            lo, hi = T.min(1), T.max(1); s = T[(lo[:, ax] <= at) & (hi[:, ax] >= at) & (hi[:, iu] >= u0) & (lo[:, iu] <= u1) & (hi[:, iv] >= v0) & (lo[:, iv] <= v1)]
            for tr, e in zip(s, s[..., ax] - at):
                p = [tr[i] + (tr[j] - tr[i]) * (e[i] / (e[i] - e[j])) for i, j in ((0, 1), (1, 2), (2, 0)) if (e[i] > 0) != (e[j] > 0)]
                if len(p) == 2: d.line([((v[iu] - u0) * S, (v1 - v[iv]) * S) for v in p], fill=(230, 0, 0))
        d.text((4, 2), a, fill=(0, 120, 0)); L.append(I)
    O = Image.new("RGB", (max(i.width for i in L), sum(i.height + 6 for i in L)), (120, 120, 120)); y = 0
    for i in L: O.paste(i, (0, y)); y += i.height + 6
    O.save(out, quality=92); print(out, O.size)
def voxels(c, out, b, vx=.025, mc=3):
    P, C, _ = c.box(b[::2], b[1::2]); P, C = P.astype(float), C.astype(float); g = np.floor((P - np.array(b[::2])) / vx).astype(np.int64); n = g.max(0) + 1; key = (g[:, 0] * n[1] + g[:, 1]) * n[2] + g[:, 2]; u, inv, cnt = np.unique(key, return_inverse=True, return_counts=True); inv = inv.ravel(); av = lambda A: np.stack([np.bincount(inv, A[:, i]) / cnt for i in range(3)], 1); m = cnt >= mc; np.savez(out, X=av(P)[m].astype("f4"), C=av(C)[m].astype("f4"), n=cnt[m]); print(out, len(P), "points ->", int(m.sum()), "voxels")
def list_(f, dm=.035, mv=60, top=60):
    from scipy import ndimage; import glob
    Z = np.load(f); X, C = Z["X"], Z["C"]; O = np.full((len(X), 4), np.nan, "f4"); M = np.zeros(len(X), "U40")
    for p in glob.glob(f[:-4] + "_part*.npz"): z = np.load(p); O[z["I"]] = z["O"]; M[z["I"]] = z["M"]
    if np.isnan(O).any(): sys.exit("%d of %d voxels have no distance yet: a part of bl_cloud_diff.py is missing" % (np.isnan(O[:, 3]).sum(), len(X)))
    print("voxels", len(X), "  within 1 / 2 / 3.5 / 5 cm of the model:", " ".join("%.1f %%" % (100 * (O[:, 3] < t).mean()) for t in (.01, .02, .035, .05))); m = O[:, 3] > dm
    if not m.any(): return
    P, Q, C, M = X[m], O[m], C[m], M[m]; ax = np.abs(Q[:, :3]).argmax(1); way = np.where(M == "-", 6, 2 * ax + (Q[np.arange(len(Q)), ax] > 0)); g = np.floor((P - P.min(0)) / .06).astype(int); r = []      # points shifted the same way belong together: a ceiling that is too high is one line, noise falls apart
    for k in range(7):
        w = np.flatnonzero(way == k)
        if len(w) < mv: continue
        G = np.zeros(g.max(0) + 1, bool); G[tuple(g[w].T)] = 1; L, _ = ndimage.label(G, np.ones((3, 3, 3))); l = L[tuple(g[w].T)]; n = np.bincount(l); r += [(n[i], w[l == i], k) for i in np.flatnonzero(n >= mv) if i]
    print("%d clusters\n  voxels  way to the model   where (5..95 %%)                                             median vector          dist   colour       nearest material      thickness" % len(r))
    for n, s, k in sorted(r, key=lambda q: -q[0])[:top]:
        p = P[s]; u, q = np.unique(M[s], return_counts=True); a, b = np.percentile(p, 5, 0), np.percentile(p, 95, 0); th = np.sqrt(max(np.linalg.eigvalsh(np.cov(p.T))[0], 0)); o = np.median(Q[s], 0); c = C[s].mean(0)
        print("%7d  %-14s  x %6.2f..%6.2f  y %6.2f..%6.2f  z %5.2f..%5.2f   %+.2f %+.2f %+.2f   %.2f   %3d %3d %3d   %-20s  %.3f" % (n, "nothing near" if k == 6 else "-+"[k % 2] + "xyz"[k // 2], a[0], b[0], a[1], b[1], a[2], b[2], *o[:3], o[3], *c, u[q.argmax()], th))
if __name__ == "__main__":
    from pano_cam import args, nums
    V, O = args(sys.argv[1:])
    if len(V) < 2 or V[0] not in ("voxels", "list", "section", "plane"): sys.exit(__doc__)
    if V[0] == "list": list_(V[1], float(O.get("dmin", .035)), int(O.get("min", 60)), int(O.get("top", 60))); sys.exit()
    from cloud_slice import Cloud
    c = Cloud(V[1])
    if V[0] == "voxels": voxels(c, V[2], nums(V[3]), float(O.get("voxel", .025)), int(O.get("min", 3)))
    elif V[0] == "section": section(c, V[2], float(V[3]), V[4:], O.get("tris"))
    else:
        b = [nums(v) for v in V[2:4]]; no = [nums(q) for q in O["normal"].split(";")] if "normal" in O else [None]; r = [fit(c, q, no[min(i, len(no) - 1)]) for i, q in enumerate(b)]
        if len(r) == 2: meet(r[0], r[1], np.array(b).reshape(2, 3, 2).mean((0, 2)))
