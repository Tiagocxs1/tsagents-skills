r"""Plans, sections and elevations of a large dense cloud (10^8 points) in a few seconds, with a labelled metre grid: the nearest point wins,
so a thin slab in front of a wall reads like a photograph of the facade. Any turned local frame, so that buildings which are not in line
with the axes are drawn square.  (plot_points.py: small clouds, density of the whole slab; plane_rect.py: the same wall from the photos)

usage: python cloud_slice.py <prefix> index [--from cloud.npz|cloud.npy|cloud.ply]
       python cloud_slice.py <prefix> <out.png> VIEW a0,a1,b0,b1,n0,n1 px [--rot 0] [--at cx,cy] [--mode color] [--splat 1] [--step m]
<prefix>  the cloud as <prefix>_xyz.npy (N x 3 float32, metres, model frame), <prefix>_rgb.npy (uint8), optional <prefix>_nrm.npy (int8, x 127)
index     once per cloud: sorts these files by 2 m cells and writes <prefix>_idx.npz (pano_mvs.py fuse has already done it); --from makes them first
VIEW      top / bot       a = x, b = y, n = range of z
          y+ / y-         seen from the +y / -y side: a = x, b = z, n = range of y          x+ / x-   a = y, b = z, n = range of x
px        metres per pixel
--rot --at   local frame turned by rot degrees (counter-clockwise from above) about (cx, cy); a, b, n are then measured in it
--mode    color | height (rainbow along the viewing direction) | density | ground (VIEW top: the lowest upward-facing points only, small gaps
          filled: a picture of the paving, kerbs and paint under trees and roofs)
In Python: from cloud_slice import Cloud; P, C, N = Cloud(prefix).grab("y-", a0, a1, b0, b1, n0, n1, rot, cx, cy)   local coordinates
"""
import sys, os, numpy as np
CS = 2.0                                                                                          # cell of the index, metres

def load(path):
    """points, colours, normals (or None) from npz / npy / ply in the model frame"""
    if path.lower().endswith(".ply"):
        import colmap_io; d = colmap_io.read_ply(path); return d["xyz"], d["rgb"], np.stack([d["nx"], d["ny"], d["nz"]], 1) if "nx" in d else None
    d = np.load(path)
    if hasattr(d, "files"): return d["xyz"], d["rgb"], d["nrm"] if "nrm" in d.files else None
    return d[:, :3], (np.clip(d[:, 3:6], 0, 1) * 255).astype(np.uint8), None
def index(prefix, src=None):
    f = lambda k: "%s_%s.npy" % (prefix, k)
    if src:
        X, C, N = load(src); np.save(f("xyz"), np.asarray(X, np.float32)); np.save(f("rgb"), np.asarray(C, np.uint8))
        if N is not None: np.save(f("nrm"), np.clip(np.asarray(N, float) * (127 if np.abs(N[:1000]).max() < 1.5 else 1), -127, 127).astype(np.int8))
    X = np.load(f("xyz")); o0 = np.floor(X[:, :2].min(0) / CS).astype(np.int64); g = np.floor(X[:, :2] / CS).astype(np.int64) - o0; nx, ny = g.max(0) + 1; key = g[:, 0] * ny + g[:, 1]; o = np.argsort(key, kind="stable")
    for k in ("xyz", "rgb", "nrm", "rng"):
        if os.path.exists(f(k)): a = np.load(f(k))[o]; np.save(f(k)[:-4] + "_new.npy", a); os.replace(f(k)[:-4] + "_new.npy", f(k))
    np.savez(prefix + "_idx.npz", start=np.searchsorted(key[o], np.arange(nx * ny + 1)), origin=o0, shape=[nx, ny]); print("indexed %d points in %d x %d cells of %g m" % (len(X), nx, ny, CS))

class Cloud:
    def __init__(s, prefix):
        if not os.path.exists(prefix + "_idx.npz"): sys.exit("no index: python cloud_slice.py %s index" % prefix)
        z = np.load(prefix + "_idx.npz"); s.st, s.o, (s.nx, s.ny) = z["start"], z["origin"], z["shape"]; r = lambda k: np.load("%s_%s.npy" % (prefix, k), mmap_mode="r"); s.X, s.C = r("xyz"), r("rgb"); s.N = r("nrm") if os.path.exists(prefix + "_nrm.npy") else None
        if len(s.X) != s.st[-1]: sys.exit("the index does not belong to this cloud: run index again")
    def box(s, lo, hi):
        """points, colours, normals (unit, or None) inside an upright box of the model frame"""
        a = np.floor(np.array(lo[:2]) / CS).astype(int) - s.o; b = np.floor(np.array(hi[:2]) / CS).astype(int) - s.o; P, C, N = [np.zeros((0, 3), np.float32)], [np.zeros((0, 3), np.uint8)], [np.zeros((0, 3), np.float32)]; y0, y1 = max(0, a[1]), min(s.ny - 1, b[1])
        for g in range(max(0, a[0]), min(s.nx - 1, b[0]) + 1):
            if y1 < y0: break
            i, j = s.st[g * s.ny + y0], s.st[g * s.ny + y1 + 1]; X = np.asarray(s.X[i:j]); m = np.all((X >= lo) & (X < hi), 1); P.append(X[m]); C.append(np.asarray(s.C[i:j])[m])
            if s.N is not None: N.append(np.asarray(s.N[i:j])[m].astype(np.float32) / 127)
        return np.concatenate(P), np.concatenate(C), np.concatenate(N) if s.N is not None else None
    def grab(s, view, a0, a1, b0, b1, n0, n1, rot=0.0, cx=0.0, cy=0.0):
        """the same for a slab given like on the command line; coordinates and normals in the local frame"""
        lo, hi = ((a0, b0, n0), (a1, b1, n1)) if view in ("top", "bot") else ((a0, n0, b0), (a1, n1, b1)) if view[0] == "y" else ((n0, a0, b0), (n1, a1, b1))
        t = np.radians(rot); R = np.array([[np.cos(t), np.sin(t), 0], [-np.sin(t), np.cos(t), 0], [0, 0, 1]]); c = np.array([cx, cy, 0]); q = np.array([(u, v, 0) for u in (lo[0], hi[0]) for v in (lo[1], hi[1])]) @ R + c
        P, C, N = s.box((q[:, 0].min(), q[:, 1].min(), lo[2]), (q[:, 0].max(), q[:, 1].max(), hi[2])); P = (P - c) @ R.T; m = np.all((P >= lo) & (P < hi), 1); return P[m], C[m], N[m] @ R.T if N is not None else None

def ground(P, C, N, a0, b0, px, w, h):
    """colours of the lowest upward-facing points: 20 % height per cell of 4 pixels + 6 cm"""
    if N is not None: m = N[:, 2] > .6; P, C = P[m], C[m]
    q = 4; lx = w // q + 1; k = ((P[:, 1] - b0) / px / q).astype(int) * lx + ((P[:, 0] - a0) / px / q).astype(int); o = np.lexsort((P[:, 2], k)); u, st, n = np.unique(k[o], return_index=True, return_counts=True); L = np.full(lx * (h // q + 2), np.inf); L[u] = P[o[st + (n * .2).astype(int)], 2]
    g = P[:, 2] < L[k] + .06; P, C = P[g], C[g]; f = np.clip(h - 1 - ((P[:, 1] - b0) / px).astype(int), 0, h - 1) * w + np.clip(((P[:, 0] - a0) / px).astype(int), 0, w - 1); n = np.bincount(f, minlength=w * h).astype(float); S = np.stack([np.bincount(f, C[:, i], w * h) for i in range(3)], 1).reshape(h, w, 3); n = n.reshape(h, w); im = S / np.maximum(n, 1)[..., None]
    for _ in range(8):                                                                            # fill small gaps from the neighbours
        e = n == 0; nb = sum(np.roll(n > 0, d, x) for d in (-1, 1) for x in (0, 1)); s_ = sum(np.roll(im * (n > 0)[..., None], d, x) for d in (-1, 1) for x in (0, 1)); m = e & (nb > 0); im[m] = s_[m] / nb[m][:, None]; n = np.where(m, 1, n)
    return np.clip(im * 1.2, 0, 255).astype(np.uint8)
def draw(cloud, out, view, a0, a1, b0, b1, n0, n1, px, rot=0.0, cx=0.0, cy=0.0, mode="color", splat=1, step=None):
    from PIL import Image, ImageDraw, ImageFont
    P, C, N = cloud.grab(view, a0, a1, b0, b1, n0, n1, rot, cx, cy); w, h = max(1, int(round((a1 - a0) / px))), max(1, int(round((b1 - b0) / px)))
    if w * h > 6e7: sys.exit("%d x %d pixels: choose a coarser px" % (w, h))
    A, B, D = (P[:, 0], P[:, 1], P[:, 2] * (1 if view == "top" else -1)) if view in ("top", "bot") else (P[:, 0], P[:, 2], P[:, 1] * (1 if view[1] == "+" else -1)) if view[0] == "y" else (P[:, 1], P[:, 2], P[:, 0] * (1 if view[1] == "+" else -1))
    flip = view in ("y+", "x-"); im = np.zeros((h, w, 3), np.uint8); i = np.clip(((A - a0) / px).astype(int), 0, w - 1); i = w - 1 - i if flip else i; j = np.clip(h - 1 - ((B - b0) / px).astype(int), 0, h - 1)
    if not len(P): print("no points in this slab")
    elif mode == "ground": im = ground(P, C, N, a0, b0, px, w, h)
    elif mode == "density": n = np.bincount(j * w + i, minlength=w * h).reshape(h, w); im[:] = (np.clip(np.log1p(n) / np.log1p(np.percentile(n[n > 0], 97)), 0, 1) * 255).astype(np.uint8)[..., None]
    else:
        o = np.argsort(D, kind="stable"); q = C[o]
        if mode == "height": import colorsys; t = np.clip((D - D.min()) / (np.ptp(D) + 1e-6), 0, 1)[o]; q = (np.array([colorsys.hsv_to_rgb(.7 * (1 - k / 255), 1, 1) for k in range(256)]) * 255).astype(np.uint8)[(t * 255).astype(int)]
        for dj in range(splat):
            for di in range(splat): im[np.clip(j[o] + dj, 0, h - 1), np.clip(i[o] + di, 0, w - 1)] = q             # the last one written = the nearest
    k = max(1, int(np.ceil(1400 / max(w, h)))) if max(w, h) < 700 else 1; m = 44; big = np.asarray(Image.fromarray(im).resize((w * k, h * k), 0)); I = Image.new("RGB", (w * k + m, h * k + 22)); d = ImageDraw.Draw(I)
    try: ft = ImageFont.truetype("arial.ttf", 14)
    except OSError: ft = ImageFont.load_default()
    s = max(a1 - a0, b1 - b0); g = step or next((q for lim, q in ((2, .1), (4, .25), (12, .5), (30, 1), (150, 5)) if s < lim), 10); L = []
    for v in np.arange(np.ceil(a0 / g - 1e-6) * g, a1 + 1e-6, g): x = m + int(((a1 - v) if flip else (v - a0)) / px * k); d.line([x, 0, x, h * k], fill=(110, 110, 40) if round(v / g) % 2 == 0 else (55, 55, 25)); L.append(((x - 10, h * k + 3), v, (255, 255, 0)))
    for v in np.arange(np.ceil(b0 / g - 1e-6) * g, b1 + 1e-6, g): y = int(h * k - (v - b0) / px * k); d.line([m, y, m + w * k, y], fill=(40, 110, 110) if round(v / g) % 2 == 0 else (25, 55, 55)); L.append(((1, y - 8), v, (0, 255, 255)))
    a = np.asarray(I).copy(); q = big.any(2); a[:h * k, m:m + w * k][q] = (big[q] * (.82 if mode == "ground" else 1) + a[:h * k, m:m + w * k][q] * (.4 if mode == "ground" else 0)).clip(0, 255).astype(np.uint8); I = Image.fromarray(a); d = ImageDraw.Draw(I)          # grid behind the points (faintly in front of the ground)
    for p, v, c in L: d.text(p, "%g" % (round(v, 2) + 0.0), font=ft, fill=c)
    d.text((m + 4, 2), "%s n %g..%g rot %g at (%g, %g)  %d points" % (view, n0, n1, rot, cx, cy, len(P)), font=ft, fill=(255, 255, 255), stroke_width=1, stroke_fill=(0, 0, 0)); I.save(out); print("wrote", out, I.size, len(P), "points"); return len(P)

if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from pano_cam import args, nums
    pos, opt = args(sys.argv[1:])
    if len(pos) == 2 and pos[1] == "index": index(pos[0], opt.get("from")); sys.exit()
    if len(pos) != 5 or pos[2] not in ("top", "bot", "y+", "y-", "x+", "x-") or len(nums(pos[3])) != 6 or opt.get("mode", "color") not in ("color", "height", "density", "ground"): sys.exit(__doc__)
    draw(Cloud(pos[0]), pos[1], pos[2], *nums(pos[3]), float(pos[4]), float(opt.get("rot", 0)), *nums(opt.get("at", "0,0")), mode=opt.get("mode", "color"), splat=int(opt.get("splat", 1)), step=float(opt["step"]) if "step" in opt else None)
