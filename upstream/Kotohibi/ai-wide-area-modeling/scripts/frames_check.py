r"""Check a frame sequence (Blender, Unreal, or the finished pictures of a film) before it becomes a video:
missing numbers, frames that are almost one flat colour (the camera is inside a wall, a door leaf, the ground),
sudden jumps between neighbours (a pop, a wrong cut), and a contact sheet to look at.

  python frames_check.py <dir> [--pattern f_%04d] [--range 1 1459] [--sheet sheet.jpg] [--rename] [--pops]
--rename: .jpeg -> .jpg first (Movie Render Queue writes .jpeg).
--pops:   finer test for single shots AND for the composed film: steps that are small in themselves but large against the frames
          around them (something appears, vanishes or changes brightness from one frame to the next), single odd frames, sudden loss
          of sharpness.  Every hard cut of the edit is listed too: each line must be a cut that you wanted.
Needs numpy and Pillow.  5000 pictures of 1920 x 1080: under a minute."""
import sys, os, numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw
def small(j):
    p, fine = j
    if not p: return None
    im = Image.open(p).convert("L"); g = np.asarray(im.resize((64, 36), Image.BOX), np.float32)
    if not fine: return g, 0.0
    m = np.asarray(im.resize((480, 270), Image.BOX), np.float32); return g, float(np.abs(4 * m[1:-1, 1:-1] - m[:-2, 1:-1] - m[2:, 1:-1] - m[1:-1, :-2] - m[1:-1, 2:]).mean())
if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    def opt(name, n, default):
        if name in a:
            i = a.index(name); v = a[i + 1:i + 1 + n]; del a[i:i + 1 + n]; return v
        return default
    def flag(name):
        if name in a: a.remove(name); return True
        return False
    pat = opt("--pattern", 1, ["f_%04d"])[0]; rng = opt("--range", 2, None); sheet = opt("--sheet", 1, [None])[0]; ren = flag("--rename"); pops = flag("--pops")
    d = a[0]
    if ren:
        for f in os.listdir(d):
            if f.lower().endswith(".jpeg"): os.replace(os.path.join(d, f), os.path.join(d, f[:-5] + ".jpg"))
    names = set(os.listdir(d))
    def path(i):
        for ext in (".jpg", ".jpeg", ".png"):
            if pat % i + ext in names: return os.path.join(d, pat % i + ext)
    if rng: s, e = int(rng[0]), int(rng[1])
    else:
        have = [i for i in range(0, 100000) if path(i)]
        if not have: sys.exit("no frames match %s in %s" % (pat, d))
        s, e = have[0], have[-1]
    miss = [i for i in range(s, e + 1) if not path(i)]; print("frames %d..%d: %d present, missing %s" % (s, e, e - s + 1 - len(miss), miss[:30]))
    n = min(12, os.cpu_count() or 4); J = [(path(i), pops) for i in range(s, e + 1)]
    if len(J) < 200: Q = list(map(small, J))
    else:
        with ProcessPoolExecutor(n) as ex: Q = list(ex.map(small, J, chunksize=16))
    flat = [(s + k, round(float(q[0].std()), 1)) for k, q in enumerate(Q) if q and q[0].std() < 9]
    D = np.array([np.abs(b[0] - c[0]).mean() if b and c else np.nan for b, c in zip(Q[:-1], Q[1:])] or [np.nan])             # D[k]: step from frame s+k to s+k+1
    jump = [(s + k + 1, round(float(v), 1)) for k, v in enumerate(D) if v > 38]
    print("flat frames (grey std < 9):", flat[:40], "..." if len(flat) > 40 else ""); print("jumps (mean difference to the previous frame > 38):", jump)
    if pops:
        def usual(X, k, r=8): w = np.r_[X[max(0, k - r):max(0, k - 1)], X[k + 2:k + r + 1]]; w = w[np.isfinite(w)]; return float(np.median(w)) if len(w) else 0.0
        step = [(s + k + 1, round(float(v), 2), round(usual(D, k), 2)) for k, v in enumerate(D) if np.isfinite(v) and v > max(1.0, 4 * usual(D, k))]
        O = np.array([np.abs(Q[k][0] - (Q[k - 1][0] + Q[k + 1][0]) / 2).mean() if Q[k - 1] and Q[k] and Q[k + 1] else np.nan for k in range(1, len(Q) - 1)] or [np.nan])
        odd = [(s + k + 1, round(float(v), 2)) for k, v in enumerate(O) if np.isfinite(v) and v > max(.8, 4 * usual(O, k)) and np.abs(Q[k][0] - Q[k + 2][0]).mean() < v]
        L = np.array([q[1] if q else np.nan for q in Q]); R = L[1:-1] / np.maximum((L[:-2] + L[2:]) / 2, 1e-3) if len(L) > 2 else np.array([]); soft = [(s + k + 1, round(float(v), 2)) for k, v in enumerate(R) if np.isfinite(v) and L[k + 1] > .3 and not .8 < v < 1.25]
        print("steps (frame, difference, usual difference around it) - each must be a wanted cut:", step); print("single odd frames:", odd); print("sharpness against both neighbours (0.8..1.25 is normal):", soft)
    if sheet:
        ok = [i for i in range(s, e + 1) if path(i)]; pick = [ok[int(round(k * (len(ok) - 1) / 15))] for k in range(16)]; im = Image.new("RGB", (4 * 480, 4 * 270))
        for k, i in enumerate(pick):
            t = Image.open(path(i)).convert("RGB").resize((480, 270)); ImageDraw.Draw(t).text((6, 4), str(i), fill=(255, 255, 0)); im.paste(t, ((k % 4) * 480, (k // 4) * 270))
        im.save(sheet, quality=85); print("sheet", sheet)
