r"""Review a comparison set (cmp_set.py + blender/bl_cmp_render.py): sheets, full-resolution crops, tone patches, versions.

usage: python cmp_review.py <dir> sheets [--tile 400]
           -> _overview_XX.jpg  (photo | blender | overlay: render outline in red on the darkened photo; 6 views per sheet)
           -> _before_after_XX.jpg  (photo | previous version | current) when a _v* folder exists (latest one is used)
       python cmp_review.py <dir> keep [tag] [--gains gains.json]
           copy the current *_blender.png (and the gains they were made with) to <dir>/_<tag>/ (default: next free v1, v2, ...)
       python cmp_review.py <dir> rank [n]
           all views, worst first: mean Lab difference of 16 x 12 blocks, with the block that is off most. Says where to look, not what is wrong
       python cmp_review.py <dir> crop <out.jpg> <stem> x0 y0 x1 y1 [<stem> x0 y0 x1 y1 ...]
           photo | blender side by side at full resolution with pixel ticks every 100 px (read pixels for bl_cmp_probe / pick3d)
       python cmp_review.py <dir> patch <stem> x0 y0 x1 y1 [label] [<stem> x0 y0 x1 y1 label ...]
           mean RGB (0-255) of the same box in the photo, the render and the previous version: calibrate light and materials with numbers
       python cmp_review.py <dir> matgain [--skip glass|sky] [--apply gains.json]
           colour check per MATERIAL over all views (needs bl_cmp_render with "matmap": True): median photo and render colour of the pixels
           where each material shows, their ratio and a damped gain to multiply into the material's colour; --apply multiplies the gains into
           {material: [r, g, b]}, which the build script reads. One material seen in many views gives one correction, so that fixing one
           picture does not spoil another; two or three rounds are enough. Materials whose views disagree (large +-) need a look, not a gain.
           "in" = spread of the difference INSIDE a view; ? marks materials that are in the sun in one picture and in the shade in the other:
           their ratio is an error of the light, a gain would only tint them (blue stones, green roofs), so --apply leaves them alone
           (foliage is often marked as well, because every leaf has its own light: judge leaves tree by tree)
       python cmp_review.py <dir> gainfit [--gains now.json] [--skip re] [--apply out.json]
           after ONE round of gains: how strongly each material really answered (photo / render, before and after), and the gain that is left.
           Needs the version before (keep --gains). A gain can act twice (two places that read the table) or hardly at all (tone mapping,
           a shader that normalises its colour); guessing the strength makes every round overshoot. "k" = measured strength, 1 = as written
Reading order: overlay first (geometry: red lines off the photo edges = position or size error, red lines on empty photo = extra object,
photo object without red = missing), then before/after, then crops and probes for each difference, then patches for tone.
"""
import os, sys, json, glob, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

D = sys.argv[1]; cmd = sys.argv[2]; args = sys.argv[3:]
cams = json.load(open(os.path.join(D, "cameras.json"), encoding="utf-8"))
def photo_path(stem):
    c = [c for c in cams if c["stem"] == stem][0]; return os.path.join(D, c.get("photo_file", stem + "_photo.png"))
def versions(): return sorted([p for p in glob.glob(os.path.join(D, "_v*")) if os.path.isdir(p)], key=lambda p: int(p.rsplit("_v", 1)[1]) if p.rsplit("_v", 1)[1].isdigit() else 0)
def label(im, t):
    d = ImageDraw.Draw(im); d.rectangle([0, 0, im.width, 18], fill=(0, 0, 0)); d.text((4, 3), t, fill=(255, 255, 0)); return im
def edges(im):
    g = im.convert("L").filter(ImageFilter.GaussianBlur(1.5)).filter(ImageFilter.FIND_EDGES); a = np.asarray(g, float)
    m = a > max(18.0, np.percentile(a, 92)); return np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))) > 0

if cmd == "sheets":
    T = int(args[args.index("--tile") + 1]) if "--tile" in args else 400
    vs = versions(); prev = vs[-1] if vs else None; rows, ba = [], []
    for c in cams:
        st = c["stem"]; bp = os.path.join(D, st + "_blender.png")
        if not os.path.exists(bp): continue
        ph = Image.open(photo_path(st)).convert("RGB"); bl = Image.open(bp).convert("RGB")
        e = edges(bl); ov = (np.asarray(ph, float) * .6).astype(np.uint8); ov[e] = (255, 0, 0); ov = Image.fromarray(ov)
        t = [x.resize((T, T * ph.height // ph.width)) for x in (ph, bl, ov)]
        for im, s in zip(t, ("photo", "blender", "overlay")): label(im, "%s  %s" % (st, s))
        rows.append(t)
        if prev and os.path.exists(os.path.join(prev, st + "_blender.png")):
            pv = Image.open(os.path.join(prev, st + "_blender.png")).convert("RGB"); t2 = [x.resize((T, T * ph.height // ph.width)) for x in (ph, pv, bl)]
            for im, s in zip(t2, ("photo", os.path.basename(prev)[1:], "current")): label(im, "%s  %s" % (st, s))
            ba.append(t2)
    for name, R in (("_overview", rows), ("_before_after", ba)):
        for i in range(0, len(R), 6):
            ch = R[i:i + 6]; H = sum(r[0].height for r in ch); S = Image.new("RGB", (3 * T, H)); y = 0
            for r in ch:
                for k, im in enumerate(r): S.paste(im, (k * T, y))
                y += r[0].height
            S.save(os.path.join(D, "%s_%02d.jpg" % (name, i // 6)), quality=88)
    print("sheets:", len(rows), "views", ("before/after vs " + os.path.basename(prev)) if prev and ba else "")
elif cmd == "keep":
    vs = versions(); gf = args.pop(args.index("--gains") + 1) if "--gains" in args else None; args = [a for a in args if a != "--gains"]; tag = args[0] if args else "v%d" % (len(vs) + 1); od = os.path.join(D, "_" + tag); os.makedirs(od, exist_ok=True)
    n = 0
    for p in glob.glob(os.path.join(D, "*_blender.png")): shutil.copy2(p, od); n += 1
    if gf: shutil.copy2(gf, os.path.join(od, "gains.json")) if os.path.exists(gf) else open(os.path.join(od, "gains.json"), "w").write("{}")
    print("kept", n, "renders in", od)
elif cmd == "rank":
    def lab(im):
        a = np.asarray(im.convert("RGB").resize((16, 12), Image.BOX), float) / 255; a = np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4) @ np.array([[.4124, .2126, .0193], [.3576, .7152, .1192], [.1805, .0722, .9505]]) / np.array([.9505, 1, 1.089]); f = np.where(a > .008856, np.cbrt(a), 7.787 * a + 16 / 116); return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)
    R = []
    for c in cams:
        bp = os.path.join(D, c["stem"] + "_blender.png")
        if os.path.exists(bp): d = lab(Image.open(bp)) - lab(Image.open(photo_path(c["stem"]))); e = np.abs(d[..., 0]) + np.hypot(d[..., 1], d[..., 2]); j, i = np.unravel_index(e.argmax(), e.shape); R.append((e.mean(), *d.mean((0, 1)), c["stem"], int((i + .5) * c["w"] / 16), int((j + .5) * c["h"] / 12), *d[j, i]))
    R.sort(key=lambda t: -t[0]); print("mean of all views %.1f   (render minus photo: dL light, da green to red, db blue to yellow)" % np.mean([t[0] for t in R]))
    for t in R[:int(args[0]) if args else None]: print("%5.1f  dL %+5.1f da %+5.1f db %+5.1f  %-28s worst at px %4d,%4d  dL %+.0f da %+.0f db %+.0f" % t)
elif cmd in ("matgain", "gainfit"):
    import re
    opt = lambda n: args[args.index(n) + 1] if n in args else None; load = lambda p: json.load(open(p, encoding="utf-8")) if p and os.path.exists(p) else {}
    skip = re.compile(opt("--skip")) if opt("--skip") else None; lin = lambda a: np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4); to8 = lambda a: "%3d,%3d,%3d" % tuple(np.round(255 * np.where(a <= .0031308, a * 12.92, 1.055 * np.maximum(a, 1e-6) ** (1 / 2.4) - .055)).astype(int)); Y = np.array([.2126, .7152, .0722])
    vs = versions(); prev = vs[-1] if vs else None; G = {}
    if cmd == "gainfit" and not (prev and os.path.exists(os.path.join(prev, "gains.json"))): sys.exit("gainfit needs the version before: cmp_review.py <dir> keep --gains gains.json, change the gains, render again")
    for c in cams:
        st = c["stem"]; mp = os.path.join(D, "_mat", st + ".npz"); bp = os.path.join(D, st + "_blender.png"); pp = os.path.join(prev, st + "_blender.png") if cmd == "gainfit" else bp
        if not (os.path.exists(mp) and os.path.exists(bp) and os.path.exists(pp)): continue
        z = np.load(mp); M, names, k = z["m"], [str(n) for n in z["names"]], int(z["step"]); size = Image.open(bp).size; f = lambda p: np.log(lin(np.asarray(Image.open(p).convert("RGB").resize(size).resize((size[0] // k, size[1] // k), Image.BOX), float) / 255) + .004); A, B, C = f(photo_path(st)), f(bp), f(pp); h, w = min(M.shape[0], A.shape[0]), min(M.shape[1], A.shape[1]); M, A, B, C = M[:h, :w], A[:h, :w], B[:h, :w], C[:h, :w]
        same = np.all([np.roll(np.roll(M, y, 0), x, 1) == M for y in (-1, 0, 1) for x in (-1, 0, 1)], 0); same[[0, -1]] = False; same[:, [0, -1]] = False
        soft = sum(np.roll(np.roll((A - B) @ Y, y, 0), x, 1) for y in (-1, 0, 1) for x in (-1, 0, 1)) / 9          # texture grain out, patches of sun and shade stay
        for m in np.unique(M[same]):
            q = same & (M == m)
            if m >= 0 and q.sum() >= 14 and not (skip and skip.search(names[m])): G.setdefault(names[m], []).append((int(q.sum()), np.median(A[q], 0), np.median(B[q], 0), np.median(C[q], 0), float(np.subtract(*np.percentile(soft[q], [84, 16]))) / 2))
    if not G: sys.exit("no material maps in _mat: render with \"matmap\": True first")
    def wmed(r, wt): return np.array([np.interp(.5, (np.cumsum(wt[o]) - wt[o] / 2) / wt.sum(), r[o, i]) for i in range(r.shape[1]) for o in [np.argsort(r[:, i])]])
    order = sorted(G.items(), key=lambda t: -sum(e[0] for e in t[1])); W = {n: np.minimum([e[0] for e in d], 400) ** .5 for n, d in order}; gf = opt("--apply")
    if cmd == "matgain":
        old = load(gf); left = 0; print("%-24s views pixels  photo        render       dL(log)  +-    in     gain" % "material")
        for n, d in order:
            wt = W[n]; r = np.array([e[1] - e[2] for e in d]); med = wmed(r, wt); l = float(med @ Y); sp = float(np.std(r @ Y)); inn = float(np.average([e[4] for e in d], weights=wt)); bad = inn > .60; g = np.exp((med - l) * .55 + np.clip(l, -.9, .9) * .4)
            print("%-24s %4d %6d  %s  %s  %+.2f  %.2f  %.2f %s %.2f %.2f %.2f" % (n[:24], len(d), sum(e[0] for e in d), to8(np.exp(np.average([e[1] for e in d], 0, wt))), to8(np.exp(np.average([e[2] for e in d], 0, wt))), l, sp, inn, "?" if bad else " ", *g)); left += bad
            if gf and not bad and (len(d) > 1 or d[0][0] > 140): old[n] = [round(float(v), 3) for v in np.clip(np.array(old.get(n, [1, 1, 1])) * np.clip(g, .55, 1.8), .3, 2.4)]
        if left: print(left, "materials marked ?: sun and shade differ from the photo there; correct the light or what throws the shadow first")
        if gf: json.dump(old, open(gf, "w", encoding="utf-8"), indent=0); print("gains written:", gf, len(old))
    else:
        g0, g1 = load(os.path.join(prev, "gains.json")), load(opt("--gains")); L = lambda g, n: np.log(np.maximum(g.get(n, [1, 1, 1]), 1e-3)); new = dict(g1); R = {}
        for n, d in order:
            dg = L(g1, n) - L(g0, n); wt = W[n]; dr = wmed(np.array([e[2] - e[3] for e in d]), wt); u = np.abs(dg) > .05; R[n] = (dg, dr, np.where(u, np.clip(dr / np.where(u, dg, 1), .25, 4), np.nan))
        K = np.concatenate([v[2] for v in R.values()]); typ = float(np.nanmedian(K)) if np.isfinite(K).any() else sys.exit("no material changed its gain by more than 5 % between the two versions"); print("typical strength k = %.2f\n%-24s views  photo / render left   k (r g b)       next gain" % (typ, "material"))
        for n, d in order:
            dg, dr, k_ = R[n]; own = np.isfinite(k_); k_ = np.where(own, k_, np.nanmean(k_) if own.any() else typ); rest = wmed(np.array([e[1] - e[2] for e in d]), W[n]); g = np.exp(L(g1, n) + np.clip(rest / k_, -.7, .7))
            if own.any() or np.abs(rest).max() > .15: print("%-24s %4d   %.2f %.2f %.2f        %s  %.3f %.3f %.3f%s" % (n[:24], len(d), *np.exp(rest), " ".join("%.1f" % v for v in k_), *g, "" if own.any() else "   (k assumed)"))
            if own.any() and (len(d) > 1 or d[0][0] > 140): new[n] = [round(float(v), 3) for v in np.clip(g, .2, 3.5)]
        if gf: json.dump(new, open(gf, "w", encoding="utf-8"), indent=0); print("gains written:", gf, len(new), "(only materials that were changed in the last round)")
elif cmd == "crop":
    out = args[0]; rows = []
    for i in range(1, len(args), 5):
        st = args[i]; x0, y0, x1, y1 = [int(v) for v in args[i + 1:i + 5]]; pair = []
        for p, s in ((photo_path(st), "photo"), (os.path.join(D, st + "_blender.png"), "blender")):
            im = Image.open(p).convert("RGB").crop((x0, y0, x1, y1)); d = ImageDraw.Draw(im)
            for x in range((x0 // 100 + 1) * 100, x1, 100): d.line([(x - x0, 0), (x - x0, 10)], fill=(255, 255, 0)); d.text((x - x0 + 2, 10), str(x), fill=(255, 255, 0))
            for y in range((y0 // 100 + 1) * 100, y1, 100): d.line([(0, y - y0), (10, y - y0)], fill=(255, 255, 0)); d.text((12, y - y0 - 5), str(y), fill=(255, 255, 0))
            d.text((6, im.height - 14), "%s %s" % (st, s), fill=(255, 255, 0)); pair.append(im)
        rows.append(pair)
    W = max(r[0].width for r in rows) * 2; H = sum(r[0].height for r in rows); S = Image.new("RGB", (W, H)); y = 0
    for a_, b_ in rows: S.paste(a_, (0, y)); S.paste(b_, (a_.width, y)); y += a_.height
    S.save(out, quality=88); print(out)
elif cmd == "patch":
    vs = versions(); prev = vs[-1] if vs else None; i = 0
    while i < len(args):
        st = args[i]; x0, y0, x1, y1 = [int(v) for v in args[i + 1:i + 5]]; i += 5; lab = ""
        if i < len(args) and not any(c["stem"] == args[i] for c in cams): lab = args[i]; i += 1
        m = lambda p: np.asarray(Image.open(p).convert("RGB").crop((x0, y0, x1, y1)), float).reshape(-1, 3).mean(0).round().astype(int).tolist()
        line = "%-24s %-14s photo %s  blender %s" % (st, lab, m(photo_path(st)), m(os.path.join(D, st + "_blender.png")))
        if prev and os.path.exists(os.path.join(prev, st + "_blender.png")): line += "  %s %s" % (os.path.basename(prev)[1:], m(os.path.join(prev, st + "_blender.png")))
        print(line)
