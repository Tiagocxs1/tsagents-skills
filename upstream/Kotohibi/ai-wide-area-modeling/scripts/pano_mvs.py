r"""Own dense cloud from 360 photos: PatchMatch multi-view stereo on panoramas that are turned into the axes of the model (torch, one or more
GPUs). For captures of which only the sparse SfM result (and perhaps a 3DGS) exists. No trained network: every point is a surface patch that
looks the same in several photos, so distances can be measured in it.  300 frames: 55 minutes of GPU time (two GPUs: half of it), 9 * 10^7 points.

usage: python pano_mvs.py <project.json> pano  <workdir> [--masks dir] [--jobs 12] [--frames 10,11,12]
       python pano_mvs.py <project.json> depth <workdir> [--gpu 0] [--part 0/2] [--frames 10,11,12] [--every 1] [--skip 7,8] [--tracks colmap_dir]
                                               [--base 0.35,1.3,2.6,5.5] [--near 0.8] [--far 60]
       python pano_mvs.py <project.json> fuse  <workdir> <prefix> [--gpu 0] [--skip 7,8] [--voxel 0.012] [--views 3] [--sky keep]
1. pano   cubemap faces -> one equirect picture per frame (heading 0 = +y at the left edge). Masks: same file name, black = leave out
2. depth  4 upright views (90 deg wide, 60 up, 42 down) per frame -> depth, normal, matching cost. One process per GPU with --part 0/2, 1/2.
          --base: distances (m) of the neighbour frames that are compared: two from each interval, in directions that differ most.
          --near / --far: range of the random start depths (indoors 0.4 / 15; there also --base 0.2,0.8,1.6,3.3)
          --tracks: only frames that share SfM points are neighbours. Needed in buildings, where the nearest frame may stand behind a wall.
          The folder is a COLMAP result whose points3D has its tracks (a dataset exported for 3DGS often has none)
          --every 3: a third of the frames first, for an early look; run again without it for the rest (existing files are skipped)
3. fuse   keeps a point if at least --views neighbours measured the same place, drops blue sky (--sky keep: leave it), keeps the point that was
          seen from nearest per voxel -> <prefix>_xyz/_rgb/_nrm/_rng.npy, indexed for cloud_slice.py
--skip    frames whose SfM pose is wrong: a single frame registered in the wrong room puts a second set of walls into the cloud
Try two or three frames first (--frames, all of pano must exist for their neighbours) and look at "good" (share of pixels with a safe match:
0.2 - 0.5 outdoors) and at a slice of the fused points.  Needs a Python with torch (CUDA) and opencv.  Smooth, shiny and see-through things
and thin twigs give no points; moving people and cars mostly vanish in step 3.
"""
import sys, os, time, functools, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from concurrent.futures import ThreadPoolExecutor
from pano_cam import Rig, args, nums
PW, PH = 4096, 2048; YAW = (0, 90, 180, 270); F0 = 360.0; W = 720; UP, DN = int(F0 * np.tan(np.radians(60))), int(F0 * np.tan(np.radians(42))); H = UP + DN          # size of the panoramas; focal length and size of the views
CH = 260000                                                                                       # pixels per step on the GPU

# ---- 1. panoramas
RIG = DIRS = None
def pano_start(pj):
    global RIG, DIRS
    RIG = Rig(pj); A, E = np.meshgrid((np.arange(PW) + .5) / PW * 2 * np.pi, np.pi / 2 - (np.arange(PH) + .5) / PH * np.pi); DIRS = np.stack([np.sin(A) * np.cos(E), np.cos(A) * np.cos(E), np.sin(E)], -1).astype(np.float32)
def pano(job):
    import cv2; k, out, masks = job; f = os.path.join(out, "e%s.jpg" % k)
    if os.path.exists(f) and os.path.exists(f[:-4] + "_m.png"): return k
    im_, ok_, best = np.zeros((PH, PW, 3), np.uint8), np.zeros((PH, PW), np.uint8), np.full((PH, PW), .05, np.float32)
    for n in RIG.F[k].values():
        c = RIG.cam(n); im = cv2.imread(c["photo"]); h, w = im.shape[:2]; q = DIRS @ np.array(c["rot"], np.float32); z = np.maximum(-q[..., 2], 1e-3); u = ((c["fx"] * q[..., 0] / z + c["cx"]) * w / c["w"] - .5).astype(np.float32); v = ((-c["fy"] * q[..., 1] / z + c["cy"]) * h / c["h"] - .5).astype(np.float32); m = (-q[..., 2] > best) & (u > -1.5) & (v > -1.5) & (u < w + .5) & (v < h + .5); best[m] = z[m]
        im_[m] = cv2.remap(im, u, v, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)[m]; ok_[m] = 255; p = os.path.join(masks, n) if masks else ""; p = next((q_ for q_ in (p, p + ".png", os.path.splitext(p)[0] + ".png") if masks and os.path.exists(q_)), None)
        if p: ok_[m] = cv2.remap(cv2.imread(p, 0), u * cv2.imread(p, 0).shape[1] / w, v * cv2.imread(p, 0).shape[0] / h, cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE)[m]
    cv2.imwrite(f[:-4] + "_m.png", ok_); cv2.imwrite(f + ".part.jpg", im_, [cv2.IMWRITE_JPEG_QUALITY, 94]); os.replace(f + ".part.jpg", f); return k

# ---- 2. depth maps
def shared(rig, folder):
    """number of SfM points that every pair of frames has in common"""
    import re, struct, colmap_io; from pano_cam import PATTERN; d = colmap_io.find_sparse(folder); T = []; f = os.path.join(d, "points3D.bin")
    if os.path.exists(f):
        b = open(f, "rb").read(); p = 8
        for _ in range(struct.unpack_from("<Q", b)[0]): L = struct.unpack_from("<Q", b, p + 43)[0]; T.append(np.frombuffer(b, "<i4", 2 * L, p + 51)[::2]); p += 51 + 8 * L
    else: T = [np.array(l.split()[8::2], np.int64) for l in open(os.path.join(d, "points3D.txt"), encoding="utf-8") if l[0] != "#" and l.strip()]
    if not T or max(map(len, T)) < 2: sys.exit("points3D in %s has no tracks: give the original COLMAP result" % d)
    pat = re.compile(rig.P.cfg.get("rig", {}).get("pattern", PATTERN)); at = {k: i for i, k in enumerate(rig.keys)}; ims = {}
    if os.path.exists(os.path.join(d, "images.bin")): ims = {v["id"]: n for n, v in colmap_io._read_images_bin(os.path.join(d, "images.bin")).items()}
    else:
        with open(os.path.join(d, "images.txt"), encoding="utf-8") as g:                           # every second line holds the 2D points (hundreds of MB)
            g = (l for l in g if l[0] != "#")
            for l in g: a = l.split(None, 9); ims[int(a[0])] = a[9].strip(); next(g, None)
    lut = np.full(max(ims) + 1, -1)
    for i, n in ims.items(): q = os.path.splitext(os.path.basename(n))[0]; m = pat.search(q) or pat.search(q + "_front"); k = m.group("frame") if m else q; lut[i] = at.get(str(int(k)) if k.isdigit() else k, -1)                  # the original run may hold the panoramas themselves: names without a face
    print("%d of %d images of the original run belong to a frame" % ((lut >= 0).sum(), len(ims)), flush=True)
    L = np.array([len(t) for t in T]); n = len(rig.keys); fr = lut[np.concatenate(T)]; pt = np.repeat(np.arange(len(T)), L); m = fr >= 0; key = np.unique(pt[m] * n + fr[m]); pt, fr = key // n, key % n; V = np.zeros((n, n), np.int32); d = 1
    while (q := pt[d:] == pt[:-d]).any(): np.add.at(V, (fr[:-d][q], fr[d:][q]), 1); d += 1
    V += V.T; b = V.max(1); print("shared points with the best neighbour: least %d, median %d; frames below 40: %s" % (b.min(), np.median(b), [rig.keys[i] for i in np.nonzero(b < 40)[0][:20]]), flush=True); return V
class Stereo:
    def __init__(s, rig, wd, gpu, base, near, far, share=None, skip=()):
        import torch; s.rig, s.wd, s.base, s.near, s.far, s.share, s.skip = rig, wd, base, near, far, share, {rig.keys.index(k) for k in skip}; s.dev = torch.device("cuda:%d" % gpu); s.C = rig.C.astype(np.float32); s.T = {}
        xs, ys = np.meshgrid((np.arange(W) + .5 - W / 2) / F0, (UP - np.arange(H) - .5) / F0); s.ray = torch.tensor(np.stack([xs, ys, np.ones_like(xs)], -1), dtype=torch.float32, device=s.dev).reshape(-1, 3)                 # right, up, forward
        s.off = torch.tensor([(a, b) for b in (-4, -2, 0, 2, 4) for a in (-4, -2, 0, 2, 4)], dtype=torch.float32, device=s.dev) / F0                                                                             # patch of 5 x 5 points, 2 pixels apart
        try: X = rig.P.to_model(rig.P.points_raw()["xyz"]).astype(np.float32); s.sfm = X[np.isfinite(X).all(1) & (X > s.C.min(0) - far).all(1) & (X < s.C.max(0) + far).all(1)]
        except Exception as e: print("no SfM points to start from (%s): random start" % e); s.sfm = np.zeros((0, 3), np.float32)
    def read(s, i):
        import cv2; f = os.path.join(s.wd, "e%s.jpg" % s.rig.keys[i]); g, m = cv2.imread(f, 0), cv2.imread(f[:-4] + "_m.png", 0)
        if g is None or m is None: sys.exit("panorama missing: %s (run pano for the neighbours too)" % f)
        return i, np.where(m > 0, np.maximum(g, 1), 0).astype(np.uint8)
    def need(s, L, pool):
        import torch
        for i, g in pool.map(s.read, [i for i in L if i not in s.T]): s.T[i] = torch.from_numpy(g).to(s.dev).half()[None, None] / 255
    def look(s, i, D):
        """grey values of panorama i along the directions D"""
        import torch; az = torch.atan2(D[..., 0], D[..., 1]) / np.pi; el = torch.asin((D[..., 2] / D.norm(dim=-1)).clamp(-1, 1)) / (np.pi / 2); return torch.nn.functional.grid_sample(s.T[i].float(), torch.stack([torch.where(az < 0, az + 1, az - 1), -el], -1)[None], mode="bilinear", padding_mode="border", align_corners=False)[0, 0]
    def basis(s, yaw): import torch; a = np.radians(yaw); return torch.tensor([[np.cos(a), -np.sin(a), 0], [0, 0, 1], [np.sin(a), np.cos(a), 0]], dtype=torch.float32, device=s.dev)                      # rows right, up, forward
    def pick(s, i):
        """neighbour frames: per interval of distance the one nearest to its middle and the one in the most different direction"""
        d = np.linalg.norm(s.C - s.C[i], axis=1); out = []; can = np.array([j not in s.skip for j in range(len(d))])
        if s.share is not None: can &= s.share[i] >= max(15, .04 * s.share[i].max())
        for lo, hi in zip(s.base[:-1], s.base[1:]):
            c = sorted([j for j in np.nonzero(can)[0] if lo < d[j] <= hi], key=lambda j: abs(d[j] - (lo + hi) / 2))
            if c: v = (s.C[c[0]] - s.C[i])[:2]; out.append(c[0]); out += [min(c[1:], key=lambda j: float((s.C[j] - s.C[i])[:2] @ v) / (d[j] * np.linalg.norm(v) + 1e-6))] if len(c) > 1 else []
        return out
    def start(s, i, B):
        """depth of the nearest SfM point in the picture for every pixel (0 = none)"""
        import cv2; X = (s.sfm - s.C[i]) @ B.cpu().numpy().T; X = X[X[:, 2] > .4]; u = (X[:, 0] / X[:, 2] * F0 + W / 2).astype(int); v = (UP - X[:, 1] / X[:, 2] * F0).astype(int); m = (u >= 0) & (u < W) & (v >= 0) & (v < H); X, u, v = X[m], u[m], v[m]; D = np.zeros((H, W), np.float32)
        if not len(X): return D
        o = np.argsort(-X[:, 2]); D[v[o], u[o]] = X[o, 2]; L = cv2.distanceTransformWithLabels((D == 0).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)[1]; lut = np.zeros(L.max() + 1, np.float32); lut[L[D > 0]] = D[D > 0]; return lut[L]
    def cost(s, i, B, src, ray, ref, wt, d, n):
        """1 - weighted correlation of the patch in the three best neighbours; the patch lies in the plane (d, n)"""
        import torch; q = ray[:, None].expand(len(d), 25, 3).clone(); q[..., :2] += s.off; den = (q * n[:, None]).sum(-1); den = torch.where(den.abs() < 1e-3, torch.full_like(den, -1e-3), den); t = ((n * ray).sum(-1) * d)[:, None] / den; t = torch.where((t > .2 * d[:, None]) & (t < 5 * d[:, None]), t, d[:, None]); X = (q * t[..., None]) @ B; cs = []
        for j in src: I = s.look(j, X + torch.from_numpy(s.C[i] - s.C[j]).to(s.dev)); bad = (I < .002).float().mean(1) > .2; a = I - (I * wt).sum(1, keepdim=True); v = (a * a * wt).sum(1); c = 1 - (a * ref[0] * wt).sum(1) / torch.sqrt(v * ref[1] + 1e-9); cs.append(torch.where(bad | (v < 2e-6), torch.full_like(c, 1.2), c))
        return torch.stack(cs).sort(0)[0][:min(3, len(src))].mean(0)
    def run(s, i, yaw, iters=5):
        import torch; norm = torch.nn.functional.normalize; dev = s.dev; B = s.basis(yaw); src = s.pick(i); ray = s.ray; N = len(ray); g = torch.Generator(device=dev); g.manual_seed(i * 7 + yaw); rnd = lambda *a: torch.rand(*a, generator=g, device=dev); rn = lambda *a: torch.randn(*a, generator=g, device=dev)
        q = ray[:, None].repeat(1, 25, 1); q[..., :2] += s.off; I = s.look(i, q @ B); I0 = I[:, 12:13]; wt = torch.exp(-(I - I0).abs() / .12 - s.off.norm(dim=1) * F0 / 8); wt = wt / wt.sum(1, keepdim=True); a = I - (I * wt).sum(1, keepdim=True); va = (a * a * wt).sum(1); ok = (I0[:, 0] > .002) & (va > 6e-6); del q, I
        d = torch.from_numpy(s.start(i, B)).to(dev).reshape(-1); r = 1 / (rnd(N) * (1 / s.near - 1 / s.far) + 1 / s.far); d = torch.where((rnd(N) < .35) | (d < s.near / 2), r, d * (1 + .05 * rn(N)))                          # near the SfM points, a third at random
        n = norm(rn(N, 3), dim=1); n = torch.where(((ray[:, 1] < -.12) & (rnd(N) < .5))[:, None], torch.tensor([0., 1., 0.], device=dev).expand(N, 3), n); n = torch.where(((n * ray).sum(1) > 0)[:, None], -n, n)               # half of the lower part starts as level ground
        c = torch.full((N,), 2., device=dev); yy, xx = torch.meshgrid(torch.arange(H, device=dev), torch.arange(W, device=dev), indexing="ij"); par = ((xx + yy) % 2).reshape(-1); xx, yy = xx.reshape(-1), yy.reshape(-1); far = s.far * 1.5
        ev = lambda ix, dd, nn: s.cost(i, B, src, ray[ix], (a[ix], va[ix]), wt[ix], dd, nn)
        def tryout(ix, dd, nn, m):
            for e in torch.nonzero(m)[:, 0].split(CH):
                if len(e): cc = ev(ix[e], dd[e], nn[e]); b = cc < c[ix[e]]; t = ix[e][b]; d[t] = dd[e][b]; n[t] = nn[e][b]; c[t] = cc[b]
        for ch in torch.nonzero(ok)[:, 0].split(CH): c[ch] = ev(ch, d[ch], n[ch])
        for it in range(iters):
            for p in (0, 1):                                                                       # checkerboard: take over the plane of a neighbour if it matches better
                ix = torch.nonzero(ok & (par == p))[:, 0]
                for k, (dx, dy) in enumerate(((1, 0), (-1, 0), (0, 1), (0, -1), (5, 0), (-5, 0), (0, 7), (0, -7))):
                    if k >= 4 and it % 2: dx, dy = dx * 3 + (dx != 0), dy * 3
                    X, Y = xx[ix] + dx, yy[ix] + dy; j = Y.clamp(0, H - 1) * W + X.clamp(0, W - 1); nn = n[j]; den = (nn * ray[ix]).sum(1); dd = (nn * ray[j]).sum(1) * d[j] / torch.where(den.abs() < 1e-3, torch.full_like(den, -1e-3), den); tryout(ix, dd, nn, (X >= 0) & (X < W) & (Y >= 0) & (Y < H) & (dd > .3) & (dd < far) & (den < -.02) & (c[j] < c[ix] + .6))
                for k in range(3):                                                                 # small random changes of depth and normal, finer every round
                    z = .25 * .45 ** (it + k * .7); M = len(ix); dd = d[ix] * (1 + z * .5 * rn(M)) if k != 1 else d[ix]; nn = norm(n[ix] + z * 2.2 * rn(M, 3), dim=1) if k != 2 else n[ix]; tryout(ix, dd, nn, (dd > .3) & ((nn * ray[ix]).sum(1) < -.02))
        return torch.where(ok, d, torch.zeros_like(d)).reshape(H, W).cpu().numpy(), (n @ B).reshape(H, W, 3).cpu().numpy(), c.reshape(H, W).cpu().numpy()

# ---- 3. fusion
def fuse(rig, wd, prefix, gpu, voxel, views, sky, skip=(), maxcost=.45):
    import torch, cv2, cloud_slice; dev = torch.device("cuda:%d" % gpu); C = rig.C.astype(np.float32); Ct = torch.from_numpy(C).to(dev); s = Stereo.__new__(Stereo); s.dev = dev; B = torch.stack([s.basis(y) for y in YAW]); xs, ys = np.meshgrid((np.arange(W) + .5 - W / 2) / F0, (UP - np.arange(H) - .5) / F0); RAY = torch.tensor(np.stack([xs, ys, np.ones_like(xs)], -1), dtype=torch.float32, device=dev)
    path = lambda i, y: os.path.join(wd, "d%s_%03d.npz" % (rig.keys[i], y)); have = np.array([rig.keys[i] not in skip and all(os.path.exists(path(i, y)) for y in YAW) for i in range(len(C))]); print(have.sum(), "of", len(C), "frames have depth maps", flush=True); pool = ThreadPoolExecutor(8)
    @functools.lru_cache(maxsize=400)
    def raw(i): return pool.submit(lambda: [(lambda z: (np.where(z["c"] < maxcost * 100, z["d"], 0).astype(np.float16), z["n"]))(np.load(path(i, y))) for y in YAW])
    @functools.lru_cache(maxsize=400)
    def depth(i): return torch.from_numpy(np.stack([q[0] for q in raw(i).result()])).to(dev)
    XY, RG, NN, CF = [], [], [], []; done = 0; near = lambda i: [j for j in np.argsort(np.linalg.norm(C - C[i], axis=1)) if .3 < np.linalg.norm(C[j] - C[i]) < 9 and have[j]][:16]
    with torch.no_grad():
        for i in np.nonzero(have)[0]:
            src = near(i); [raw(j) for j in src]; Di = depth(i); im = torch.from_numpy(cv2.imread(os.path.join(wd, "e%s.jpg" % rig.keys[i]))[:, :, ::-1].copy()).to(dev)
            for q in range(4):
                d = Di[q].float(); m = (d > .35) & (d < 80); r = RAY[m]; X = (r * d[m][:, None]) @ B[q] + Ct[i]; rng = d[m] * r.norm(dim=1); nn = torch.from_numpy(raw(i).result()[q][1]).to(dev)[m]; cnt = torch.zeros(len(X), device=dev); acc = X.clone()
                for j in src: v = X - Ct[j]; hd = torch.round(torch.atan2(v[:, 0], v[:, 1]) / (np.pi / 2)).long() % 4; p = torch.einsum("nij,nj->ni", B[hd], v); z = p[:, 2].clamp(min=.05); a, b = p[:, 0] / z * F0 + W / 2, UP - p[:, 1] / z * F0; dj = depth(j)[hd, b.long().clamp(0, H - 1), a.long().clamp(0, W - 1)].float(); g = (a >= 0) & (a < W) & (b >= 0) & (b < H) & (p[:, 2] > .3) & (dj > 0) & ((dj - z).abs() / z < .012 + .0006 * z); acc += torch.where(g[:, None], v * (dj / z)[:, None] + Ct[j], torch.zeros_like(X)); cnt += g
                k = cnt >= views; X = acc[k] / (cnt[k] + 1)[:, None]; v = X - Ct[i]; az = (torch.atan2(v[:, 0], v[:, 1]) / (2 * np.pi)) % 1; el = torch.asin((v[:, 2] / v.norm(dim=1)).clamp(-1, 1)); XY.append(X.cpu().numpy()); RG.append(im[((.5 - el / np.pi) * PH).long().clamp(0, PH - 1), (az * PW).long().clamp(0, PW - 1)].cpu().numpy()); NN.append(nn[k].cpu().numpy()); CF.append(rng[k].cpu().numpy())
            done += 1
            if done % 50 == 0: print(done, "frames", sum(map(len, XY)), "points", flush=True)
    if not sum(map(len, XY)): sys.exit("no point was confirmed by %d neighbours: depth maps of too few frames, or wrong poses" % views)
    X, R, Q, G = np.concatenate(XY).astype(np.float32), np.concatenate(RG), np.concatenate(NN), np.concatenate(CF).astype(np.float32); del XY, RG, NN, CF
    if not sky: r, g, b = R.astype(np.int16).T; m = ~((b > 135) & (b - r > 18) & (r > 70) & (X[:, 2] > 1)); print("blue sky dropped:", int((~m).sum())); X, R, Q, G = X[m], R[m], Q[m], G[m]
    o = np.argsort(G, kind="stable"); k = np.floor((X[o] - X.min(0)) / voxel).astype(np.int64); i = o[np.sort(np.unique((k[:, 0] << 42) | (k[:, 1] << 21) | k[:, 2], return_index=True)[1])]
    for n, a in (("xyz", X), ("rgb", R), ("nrm", Q), ("rng", G)): np.save("%s_%s.npy" % (prefix, n), a[i])
    print("points", len(X), "->", len(i)); cloud_slice.index(prefix)

if __name__ == "__main__":
    pos, opt = args(sys.argv[1:])
    if len(pos) < 3 or pos[1] not in ("pano", "depth", "fuse") or (pos[1] == "fuse") != (len(pos) == 4): sys.exit(__doc__)
    pj, cmd, wd = pos[:3]; os.makedirs(wd, exist_ok=True); rig = Rig(pj); gpu = int(opt.get("gpu", 0)); K = [rig.parse(k + ":0:0:90")[0] for k in opt["frames"].split(",")] if "frames" in opt else rig.keys[::int(opt.get("every", 1))]; bad = {rig.parse(k + ":0:0:90")[0] for k in opt["skip"].split(",")} if "skip" in opt else set(); K = [k for k in K if k not in bad]; t0 = time.time()
    if cmd == "pano":
        from multiprocessing import Pool
        with Pool(int(opt.get("jobs", min(12, max(1, (os.cpu_count() or 4) // 2)))), pano_start, (pj,)) as p:
            for i, k in enumerate(p.imap_unordered(pano, [(k, wd, opt.get("masks")) for k in K]), 1):
                if i % 50 == 0 or i == len(K): print("%d / %d panoramas, %.0f s" % (i, len(K), time.time() - t0), flush=True)
    elif cmd == "depth":
        import torch; s = Stereo(rig, wd, gpu, nums(opt.get("base", "0.35,1.3,2.6,5.5")), float(opt.get("near", .8)), float(opt.get("far", 60)), shared(rig, opt["tracks"]) if "tracks" in opt else None, bad); a, b = [int(v) for v in opt.get("part", "0/1").split("/")]; pool = ThreadPoolExecutor(6)
        for k in K[a::b]:
            i = rig.keys.index(k); f = lambda y: os.path.join(wd, "d%s_%03d.npz" % (k, y)); todo = [y for y in YAW if not os.path.exists(f(y))]; src = s.pick(i)
            if not todo: continue
            if not src: print("frame", k, "has no neighbour within --base: left out", flush=True); continue
            s.need([i] + src, pool)
            for y in todo:
                t = time.time()
                with torch.no_grad(): D, N, Q = s.run(i, y)
                np.savez(f(y)[:-4] + ".part.npz", d=D.astype(np.float32), n=(N * 127).astype(np.int8), c=np.clip(Q * 100, 0, 250).astype(np.uint8)); os.replace(f(y)[:-4] + ".part.npz", f(y)); print("frame %s heading %d  %.1f s  good %.2f" % (k, y, time.time() - t, float((Q < .25).mean())), flush=True)
            while len(s.T) > 200: s.T.pop(next(iter(s.T)))
        print("depth: %.0f s" % (time.time() - t0))
    else: fuse(rig, wd, pos[3], gpu, float(opt.get("voxel", .012)), int(opt.get("views", 3)), opt.get("sky") == "keep", bad); print("fuse: %.0f s" % (time.time() - t0))
