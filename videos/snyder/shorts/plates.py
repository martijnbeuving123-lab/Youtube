"""Bright paper plates for the Short: 1928 catalogue engravings (illustrative), printed on warm paper."""
import os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = D + "/sources/obj/"; I = D + "/assets/img/"; W, H = 1296, 2304
def cut(src, box, wipe=()):
    im = Image.open(O + src + ".jpg").convert("L"); w, h = im.size; d = ImageDraw.Draw(im)
    for a, b, c, e in wipe: d.rectangle((a * w, b * h, c * w, e * h), fill=255)
    return im.crop(tuple(int(v) for v in (box[0] * w, box[1] * h, box[2] * w, box[3] * h))).filter(ImageFilter.GaussianBlur(.8))
def paper(seed, hue=(232, 214, 178)):
    r = np.random.default_rng(seed); n = cv2.resize(r.standard_normal((36, 20)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * 4 + r.standard_normal((H, W)).astype(np.float32) * 3
    y, x = np.mgrid[0:H, 0:W]; v = 1 - .32 * (((x / W - .5) * 2) ** 2 + ((y / H - .5) * 2) ** 2) / 2; return np.stack([(c + n) * v for c in hue], -1)
def lay(pg, im, x, y, w, tint=(38, 26, 20), solid=None):
    """engraving multiplied on the page; solid = fill colour of the object so that it covers what is under it"""
    h = int(im.height * w / im.width); g = np.asarray(im.resize((w, h), Image.LANCZOS), np.float32) / 255; x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h); g = g[y0 - y:y1 - y, x0 - x:x1 - x]; R = pg[y0:y1, x0:x1]
    if solid is not None:
        ink = (g < .6).astype(np.uint8); ink = cv2.morphologyEx(ink, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)); cs, _ = cv2.findContours(ink, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); m = np.zeros(g.shape, np.uint8)
        cv2.drawContours(m, [c for c in cs if cv2.contourArea(c) > 6000], -1, 1, -1); mf = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.2)[..., None]
        sh = cv2.GaussianBlur(np.roll(m, (26, 10), (0, 1)).astype(np.float32), (0, 0), 20)[..., None]; R[:] = R * (1 - .45 * sh); R[:] = R * (1 - mf) + np.array(solid, np.float32) * mf
    R[:] = R * g[..., None] + np.array(tint, np.float32) * (1 - g[..., None])
def save(pg, n): Image.fromarray(pg.clip(0, 255).astype(np.uint8)).save(I + n + ".jpg", quality=93)
A = np.asarray(Image.open(O + "x_mattress.jpg").convert("L").filter(ImageFilter.GaussianBlur(.8)), np.float32).copy(); B = np.asarray(Image.open("/tmp/cat2/x_rings2.jpg" if not os.path.exists(O + "x_rings2.jpg") else O + "x_rings2.jpg").convert("L"), np.float32)
def clone(x0, y0, x1, y1, dx, dy, soft=9):
    m = np.zeros(A.shape, np.float32); m[y0:y1, x0:x1] = 1; m = cv2.GaussianBlur(m, (0, 0), soft / 3); A[:] = A * (1 - m) + np.roll(A, (-dy, -dx), (0, 1)) * m
clone(300, 40, 445, 160, 170, -48); clone(585, 235, 690, 440, 150, -44); clone(150, 415, 300, 480, 110, -90)
POLY = np.array([(0, 215), (12, 198), (690, 12), (790, 0), (900, 12), (1040, 60), (1090, 100), (1105, 128), (1085, 152), (1040, 172), (560, 345), (520, 400), (430, 470), (330, 525), (270, 530), (225, 505), (180, 440), (140, 360), (60, 310), (15, 270)])
def item(g, m, scale, rot):
    h, w = g.shape; c = cv2.getRotationMatrix2D((w / 2, h / 2), rot, scale); W2, H2 = int(w * scale * 1.3), int(max(h, w * .6) * scale * 1.3); c[0, 2] += W2 / 2 - w / 2; c[1, 2] += H2 / 2 - h / 2
    return cv2.warpAffine(g, c, (W2, H2), borderValue=255, flags=cv2.INTER_CUBIC), cv2.warpAffine(m, c, (W2, H2), flags=cv2.INTER_LINEAR)
def put(pg, g, m, cx, cy, ink, col, sh=(14, 8, 12)):
    h, w = g.shape; x, y = int(cx - w / 2), int(cy - h / 2); x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h); g, m = g[y0 - y:y1 - y, x0 - x:x1 - x], m[y0 - y:y1 - y, x0 - x:x1 - x]; r = pg[y0:y1, x0:x1]
    full = np.zeros((H, W), np.float32); full[y0:y1, x0:x1] = m; s = cv2.GaussianBlur(np.roll(full, sh[:2], (0, 1)), (0, 0), sh[2])[..., None]; pg *= 1 - .5 * s
    a = np.clip((g[..., None] - 60) / 150, 0, 1); c = np.array(ink, np.float32) * (1 - a) + np.array(col, np.float32) * a; mf = cv2.GaussianBlur(m, (0, 0), .9)[..., None]; r[:] = r * (1 - mf) + c * mf
mm = np.zeros(A.shape, np.uint8); cv2.fillPoly(mm, [POLY], 1); mm = cv2.GaussianBlur(mm.astype(np.float32), (0, 0), 2)
def ringsrc(cx, cy, rx, ry, ix, iy, dy):
    m = np.zeros(B.shape, np.uint8); cv2.ellipse(m, (cx, cy), (rx, ry), 0, 0, 360, 1, -1); cv2.ellipse(m, (cx, cy + dy), (ix, iy), 0, 0, 360, 0, -1); b = (slice(cy - ry - 8, cy + ry + 8), slice(cx - rx - 8, cx + rx + 8)); return B[b], m[b].astype(np.float32)
R1 = ringsrc(389, 383, 128, 96, 101, 66, -8); R2 = ringsrc(866, 384, 124, 93, 98, 63, -8)
INK, GOLD, G2 = (128, 76, 8), (255, 208, 74), (255, 230, 140)
pg = paper(1, (240, 214, 170))
for r, x, y, s, a, c in ((R1, 250, 1370, 1.7, 8, GOLD), (R2, 1010, 1220, 1.6, -14, G2), (R2, 640, 1500, 1.9, 4, G2), (R1, 1010, 1560, 1.5, 22, GOLD), (R1, 330, 1690, 1.3, -20, G2)): put(pg, *item(*r, s, a), x, y, INK, c)
put(pg, *item(A, mm, 1.28, 6), 700, 985, (24, 34, 52), (128, 172, 204), (46, 10, 26)); save(pg, "asis_mattress")
pg = paper(2, (128, 172, 204))
for r, x, y, s, a, c in ((R1, 600, 1080, 3.9, 10, GOLD), (R2, 820, 1560, 2.6, -16, G2)): put(pg, *item(*r, s, a), x, y, INK, c, (30, 16, 20))
save(pg, "asis_ring")
S = np.asarray(Image.open(O + "sash.jpg").convert("L"), np.float32); h, w = S.shape; S = S[int(.40 * h):int(.485 * h), int(.33 * w):int(.715 * w)]
pg = paper(5, (196, 84, 66)); m = cv2.morphologyEx((S < 150).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((19, 19), np.uint8)); cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); m = np.zeros(S.shape, np.uint8); cv2.drawContours(m, [max(cs, key=cv2.contourArea)], -1, 1, -1)
put(pg, *item(S, m.astype(np.float32), 1150 / S.shape[1], 24), 650, 1250, (30, 30, 34), (190, 196, 204), (40, 18, 26)); save(pg, "asis_sash")
# the mattress of the hook (catalogue page 892), lifted, with the jewels under it
K = 729 / 440; PM = (np.array([(50, 40), (60, 36), (280, -4), (300, -2), (660, 195), (673, 206), (669, 262), (485, 361), (477, 362), (45, 98), (37, 88)]) * K).astype(np.int32)
Mt = np.asarray(Image.open(O + "x_matt3.jpg").convert("L"), np.float32); Mt = np.clip((Mt - 40) * 1.45, 0, 255); mk = np.zeros(Mt.shape, np.uint8); cv2.fillPoly(mk, [PM], 1); mk = cv2.GaussianBlur(mk.astype(np.float32), (0, 0), 1.5)
def hook(name, rings, s, cx, cy, rot, seed):
    pg = paper(seed, (240, 214, 170))
    for r, x, y, k, a, c in rings: put(pg, *item(*r, k, a), x, y, INK, c)
    put(pg, *item(Mt, mk, s, rot), cx, cy, (22, 40, 74), (142, 190, 226), (56, 0, 30)); save(pg, name)
hook("asis_mattress", ((R2, 500, 1330, 1.7, 14, G2), (R1, 250, 1390, 1.7, -12, GOLD), (R1, 800, 1530, 1.8, 10, G2), (R2, 430, 1590, 1.7, -6, GOLD), (R2, 1100, 1660, 1.5, -18, GOLD)), 1.3, 700, 1110, 3, 1)
hook("asis_ring", ((R1, 330, 1400, 2.9, 12, GOLD), (R2, 830, 1690, 2.7, -10, G2)), 2.1, 1130, 1130, 3, 2)
