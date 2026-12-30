"""The look of this film: real photographs and pages as prints on coloured paper. The two clocks have their own colour:
red = the house in Queens, blue = the hotel in Syracuse; amber = Ruth and the money, green = Albert, cream = the police and the trial. Night = deep blue.
Writes assets/img/c_<name>.jpg (flat), .bg.jpg and .fg.png (the print with its shadow); tools/motion.py moves the two layers apart."""
import os, re, sys, glob, zlib, numpy as np, cv2
from concurrent.futures import ProcessPoolExecutor
D = os.path.dirname(os.path.abspath(__file__)); I = D + "/assets/img/"; O = D + "/sources/obj/"; W, H = 2112, 1188
COL = {"red": (184, 66, 50), "blue": (74, 124, 164), "amber": (236, 176, 66), "green": (112, 146, 112), "cream": (224, 200, 156), "night": (24, 36, 66)}
def paper(col, seed, pool=None):
    r = np.random.default_rng(seed); n = cv2.resize(r.standard_normal((22, 39)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * 4.5 + cv2.GaussianBlur(r.standard_normal((H, W)).astype(np.float32), (0, 0), .8) * 6
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); d2 = ((x / W - .5) * 2) ** 2 + ((y / H - .5) * 2) ** 2; c = np.array(COL[col], np.float32); pg = (c + n[..., None]) * (1 - .2 * d2)[..., None]
    if pool: g = np.exp(-(((x - pool[0]) / 780) ** 2 + ((y - pool[1]) / 520) ** 2))[..., None]; pg = pg * .8 + np.array(pool[2], np.float32) * g
    return pg.clip(0, 255)
def compose(name, pg, layers):
    """layers: (rgb float h w 3, alpha h w, cx, cy, rot)"""
    A = np.zeros((H, W), np.float32); F = np.zeros((H, W, 3), np.float32)
    for im, al, cx, cy, rot in layers:
        h, w = al.shape; M = cv2.getRotationMatrix2D((w / 2, h / 2), rot, 1); M[0, 2] += cx - w / 2; M[1, 2] += cy - h / 2
        p = cv2.warpAffine(im.astype(np.float32), M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); a = cv2.warpAffine(al.astype(np.float32), M, (W, H))
        sh = cv2.GaussianBlur(np.roll(a, (22, 14), (0, 1)), (0, 0), 20) * .55; A2 = sh + A * (1 - sh); F = F * (A * (1 - sh) / np.maximum(A2, 1e-4))[..., None]; A = A2          # shadow on what lies below
        A2 = a + A * (1 - a); F = (p * a[..., None] + F * (A * (1 - a))[..., None]) / np.maximum(A2, 1e-4)[..., None]; A = A2
    b = I + "c_" + name; cv2.imwrite(b + ".bg.jpg", pg[..., ::-1].astype(np.uint8), [1, 94]); cv2.imwrite(b + ".fg.png", np.dstack([F[..., ::-1], A * 255]).clip(0, 255).astype(np.uint8), [16, 3])
    cv2.imwrite(b + ".jpg", (pg * (1 - A[..., None]) + F * A[..., None])[..., ::-1].clip(0, 255).astype(np.uint8), [1, 92])
def rgb(p): return cv2.imread(p)[..., ::-1]
def border(im, k=16): return cv2.copyMakeBorder(im, k, k, k, k, cv2.BORDER_CONSTANT, value=(250, 246, 236))
def fit(im, w, h): s = min(w / im.shape[1], h / im.shape[0]); return cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
def tone(im):
    g = im.astype(np.float32).mean(-1); lo, hi = np.percentile(g, (1, 99)); g = np.clip((g - lo) / max(1, hi - lo), 0, 1) ** .9; return np.array([26, 22, 24.]) + (np.array([246, 238, 224.]) - np.array([26, 22, 24.])) * g[..., None]
def pr(name, col, box=None, side=None):
    z = zlib.crc32(name.encode()); im = rgb(I + name + ".jpg"); h, w = im.shape[:2]
    if name[:4] == "rec_":
        q = im.astype(np.int16); m = ((q[..., 0] - q[..., 2] > 95) & (q[..., 0] > 170)).astype(np.uint8); ys, xs = np.nonzero(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)))
        cx, cy, hw = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2, xs.max() - xs.min(); cw = int(max(1330, hw + 300)); cw = min(cw, w); ch = int(cw * .46); x0 = int(np.clip(cx - cw / 2, 0, w - cw)); y0 = int(np.clip(cy - ch / 2, 0, max(0, h - ch)))
        im = im[y0:y0 + ch, x0:x0 + cw].astype(np.float32); s = 1.14 if im.mean() < 200 else 1; im = (im * s).clip(0, 255); im = fit(im, 1720, 900)
    else:
        if box: im = im[int(box[1] * h):int(box[3] * h), int(box[0] * w):int(box[2] * w)]
        h, w = im.shape[:2]
        if w / h < .82 and name[0] != "f": im = im[:int(w / .82)]                              # tall portraits: the head and shoulders, not the shoes
        im = tone(im) if name[0] != "f" else im.astype(np.float32); im = fit(im, 1640, 980)
    im = border(im); h, w = im.shape[:2]; rot = (1 if z & 1 else -1) * (.7 + (z >> 3) % 10 / 9)
    cx = W / 2 if w > 1250 else W * ({"l": .37, "r": .63, "c": .5}[side] if side else (.38, .62)[(z >> 1) & 1]); compose(name, paper(col, z % 9999), [(im, np.ones((h, w), np.float32), cx, H / 2, rot)])
BODY = {"gloves": (150, 92, 52), "glove": (150, 92, 52), "bottle": (70, 118, 80), "chloro": (226, 232, 236), "sash": (150, 156, 166), "plier": (176, 182, 190), "pillow": (240, 236, 226), "watch": (238, 226, 196), "watch2": (238, 226, 196), "wristw": (232, 206, 140), "ring": (255, 208, 74), "mattress": (150, 180, 205), "hats": (150, 128, 104),
        "phone": (120, 120, 128), "wallphone": (164, 112, 66), "axe": (190, 150, 100), "stove": (120, 124, 132), "table": (176, 116, 66), "boiler": (170, 84, 60), "boiler2": (170, 84, 60), "heater": (188, 98, 62), "paper": (172, 196, 214), "radio": (178, 128, 84), "window": (240, 220, 160), "case": (150, 140, 130), "corset": (238, 214, 200), "porch": (246, 214, 130)}
def ob(name, src, box, wipe=(), size=.72, at=(.5, .5), r=640, rot=0, seed=1):
    n = name[2:]
    if n not in BODY: return
    if n == "ring":                                                     # two loose rings, cut out of the 1928 catalogue
        B = cv2.imread(O + "x_rings2.jpg", 0).astype(np.float32); L = []
        for cx, cy, rx, ry, ix, iy, k, x, y, a in ((389, 383, 128, 96, 101, 66, 3.6, 860, 520, 10), (866, 384, 124, 93, 98, 63, 2.7, 1330, 780, -14)):
            mm = np.zeros(B.shape, np.uint8); cv2.ellipse(mm, (cx, cy), (rx, ry), 0, 0, 360, 1, -1); cv2.ellipse(mm, (cx, cy - 8), (ix, iy), 0, 0, 360, 0, -1); q = (slice(cy - ry - 8, cy + ry + 8), slice(cx - rx - 8, cx + rx + 8))
            g = cv2.resize(B[q], None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); mm = cv2.resize(mm[q].astype(np.float32), (g.shape[1], g.shape[0])); t = np.clip((g - 60) / 150, 0, 1)[..., None]; L.append((np.array((128, 76, 8.)) * (1 - t) + np.array((255, 212, 84.)) * t, mm, x, y, a))
        return compose(name, paper("night", 5, (W / 2, H / 2, (150, 132, 96))), L)
    if n == "mattress":                                                 # the tufted mattress of page 892
        k = 729 / 440; P = (np.array([(50, 40), (60, 36), (280, -4), (300, -2), (660, 195), (673, 206), (669, 262), (485, 361), (477, 362), (45, 98), (37, 88)]) * k).astype(np.int32); g = np.clip((cv2.imread(O + "x_matt3.jpg", 0).astype(np.float32) - 40) * 1.45, 0, 255); mm = np.zeros(g.shape, np.uint8); cv2.fillPoly(mm, [P], 1)
        t = np.clip((g - 40) / 190, 0, 1)[..., None]; c = np.array(BODY[n], np.float32); q = 1.2; t2 = cv2.resize(c * .2 + c * .8 * t, None, fx=q, fy=q); return compose(name, paper("night", 7, (W / 2, H / 2, (150, 132, 96))), [(t2, cv2.resize(cv2.GaussianBlur(mm.astype(np.float32), (0, 0), 1.4), (t2.shape[1], t2.shape[0])), W / 2 + 40, H / 2 + 60, 0)])
    im = cv2.imread(O + src + ".jpg", 0); h, w = im.shape; im = im.copy()
    for a, b, c, e in wipe: im[int(b * h):int(e * h), int(a * w):int(c * w)] = 255
    im = im[int(box[1] * h):int(box[3] * h), int(box[0] * w):int(box[2] * w)]
    k = 1000 / max(im.shape); im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); im = cv2.copyMakeBorder(im, 40, 40, 40, 40, cv2.BORDER_CONSTANT, value=255); im = cv2.GaussianBlur(im, (0, 0), .8)
    ink = cv2.morphologyEx((im < 170).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8)); cs, _ = cv2.findContours(ink, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); big = max(cv2.contourArea(c) for c in cs); m = np.zeros(im.shape, np.uint8); cv2.drawContours(m, [c for c in cs if cv2.contourArea(c) > .12 * big], -1, 1, -1); m = cv2.erode(m, np.ones((3, 3), np.uint8)); m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.2)
    if n == "pillow": m = np.zeros(im.shape, np.uint8); cv2.fillConvexPoly(m, cv2.convexHull(np.vstack([c for c in cs if cv2.contourArea(c) > .12 * big])), 1); m = m.astype(np.float32)
    if n == "chloro": q = np.nonzero(m.max(1) > .5)[0]; m[int(q[0] + .905 * (q[-1] - q[0])):] = 0
    ys, xs = np.nonzero(m > .5); im, m = im[ys.min():ys.max() + 1, xs.min():xs.max() + 1], m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; s = min(1420 / im.shape[1], 900 / im.shape[0]); im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC); m = cv2.resize(m, (im.shape[1], im.shape[0]))
    t = np.clip((im.astype(np.float32) - 40) / 190, 0, 1)[..., None]; c = np.array(BODY[n], np.float32); body = c * .2 + c * .8 * t + 14 * t
    z = zlib.crc32(name.encode()); compose(name, paper("night", z % 9999, (W / 2, H / 2, (150, 132, 96))), [(body, m, W / 2, H / 2, rot)])
def ni(name, src, box=(0, 0, 1, 1), win=None):
    """night: the same photograph in deep blue"""
    im = rgb(I + src + ".jpg").astype(np.float32).mean(-1); h, w = im.shape; im = im[int(box[1] * h):int(box[3] * h), int(box[0] * w):int(box[2] * w)]; h, w = im.shape; ar = W / H
    if w / h > ar: c = int(h * ar); im = im[:, (w - c) // 2:(w - c) // 2 + c]
    else: c = int(w / ar); y = int((h - c) * .35); im = im[y:y + c]
    im = cv2.resize(cv2.GaussianBlur(im, (0, 0), 1.0), (W, H), interpolation=cv2.INTER_CUBIC); im = cv2.GaussianBlur(im, (0, 0), 1.6); lo, hi = np.percentile(im, (1, 99)); g = np.clip((im - lo) / (hi - lo), 0, 1)[..., None]
    a, b, c = np.array([8, 12, 30.]), np.array([44, 72, 122.]), np.array([176, 202, 232.]); o = np.where(g < .5, a + (b - a) * g * 2, b + (c - b) * (g * 2 - 1)); cv2.imwrite(I + "c_" + name + ".jpg", o[..., ::-1].clip(0, 255).astype(np.uint8), [1, 92])
def job(a): globals()[a[0]](*a[1], **a[2])
if __name__ == "__main__":
    J = []; exec(open(D + "/cues.py").read()); used = {c.strip().partition("@")[0] for v in CUES.values() for c in v.split("|")}
    src = open(D + "/plates.py").read(); obj = lambda *a, **k: J.append(("ob", a, k)); T = (0, 0, 1, 1)
    for m in re.findall(r'(obj\("o_.*?seed=\d+\))', src[src.index("__main__"):]): eval(m)
    J = [j for j in J if j[1][0] in used and j[1][0] != "o_corset"]; J.append(("pr", ("o_corset", "blue", (.24, .05, .76, .97)), {}))
    for n, s, b in (("n_house", "p_house", T), ("n_win", "p_house", (.32, .12, .72, .55)), ("n_porch", "p_house", (.0, .35, .62, .95)), ("n_gable", "p_house_roof", (.3, .0, .95, .75)), ("n_roof", "p_house_roof", T), ("n_door", "p_house_door", T), ("n_cars", "p_house_cars", T), ("n_street", "p_crowd_street", T), ("n_street2", "p_crowd_street", (.4, .1, 1, .8)), ("n_stair", "stair", (.05, .05, .95, .95)), ("n_rail", "stair", (.3, .32, .9, .75)), ("n_stair2", "stair2", (.05, .1, .95, .9))): J.append(("ni", (n, s, b), {}))
    def col(n):
        if n[:4] == "rec_": return {"rec_hello": "blue", "rec_note": "blue", "rec_perfect": "blue", "rec_blank": "amber", "rec_ex90": "amber", "rec_boat": "green", "rec_athouse": "red", "rec_party": "red", "rec_loose": "red", "rec_slip": "red"}.get(n, "cream")
        if n[0] == "f": return "red"
        if re.search("albert|fidgeon", n): return "green"
        if re.search("house|harriet|neighb|hanson|stair", n): return "red"
        if re.search("gray|judd|haddon|clinton|sig|willis|mathis|yard|diner|willis|jurors_b", n) and "ruth" not in n: return "blue"
        if re.search("ruth|foyer|palm|waldorf|hide|pair", n): return "amber"
        return "cream"
    for n in sorted(used):
        if n[:2] in ("p_", "l_", "f0") or n[:4] == "rec_" or n == "stair2" or n == "stair": J.append(("pr", (n, col(n)), {}))
    if len(sys.argv) > 1: J = [j for j in J if re.search(sys.argv[1], j[1][0])]
    with ProcessPoolExecutor(4) as ex: list(ex.map(job, J))
    print(len(J))
