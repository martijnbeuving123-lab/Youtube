"""Real photographs only. Writes thumbs/a.jpg (Ruth, her own sworn words) and thumbs/b.jpg (both faces)."""
import os, sys, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); I = D + "/assets/img/"; W, H = 1280, 720
ANT = D + "/../../tools/fonts/Anton-Regular.ttf"
def grade(im, warm=True):
    g = np.asarray(ImageOps.autocontrast(im.convert("L"), cutoff=0.5), np.float32) / 255; g = np.clip(g ** 0.82, 0, 1)[..., None]
    lo, hi = np.array([30, 26, 26.]), np.array([255, 243, 224.]); return Image.fromarray((lo + (hi - lo) * g).astype(np.uint8))
def words(im, rows, x, y, size, red=()):
    d = ImageDraw.Draw(im); f = ImageFont.truetype(ANT, size)
    for i, r in enumerate(rows): d.text((x, y + i * int(size * 1.12)), r, font=f, fill=(214, 24, 24) if i in red else (18, 16, 16))
def a():
    """the whole real portrait, tight on eyes and finger; hand-tinted: the wall behind her gets colour, her face is only toned"""
    p = Image.open(I + "ruth_studio.jpg").convert("L"); w0 = 1190; s = w0 / p.width; p = p.resize((w0, int(p.height * s)), Image.LANCZOS); ox, oy = 250, 62; X = W - w0 + ox
    p = p.crop((0, oy, w0 - 0, oy + H)); g = np.asarray(ImageOps.autocontrast(p, cutoff=.4), np.float32) / 255
    P = np.array([(758, 236), (752, 150), (775, 85), (820, 35), (872, 4), (900, -10), (1075, -10), (1140, 45), (1178, 110), (1190, 215), (1172, 290), (1150, 322), (1168, 352), (1235, 418), (1290, 482), (1300, 740), (682, 740), (690, 660), (674, 600), (684, 565), (735, 540), (768, 520), (796, 470), (815, 440), (800, 425), (786, 385), (766, 320), (770, 262)]) - (X, 0)
    pol = np.zeros(g.shape, np.uint8); cv2.fillPoly(pol, [P.astype(np.int32)], 1); inn = cv2.erode(pol, np.ones((23, 23), np.uint8)); out = cv2.dilate(pol, np.ones((21, 21), np.uint8)); m = np.where(inn == 1, 1, np.where(out == 0, 0, np.where(pol == 1, 3, 2))).astype(np.uint8)
    b3 = np.repeat((g * 255).astype(np.uint8)[..., None], 3, 2); bg = np.zeros((1, 65)); fg = np.zeros((1, 65)); cv2.grabCut(b3, m, None, bg, fg, 4, cv2.GC_INIT_WITH_MASK); f = ((m == 1) | (m == 3)).astype(np.uint8)
    f = cv2.morphologyEx(cv2.morphologyEx(f, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); f = cv2.GaussianBlur(f.astype(np.float32), (0, 0), 2.2)[..., None]
    G = np.clip(g ** .74, 0, 1)[..., None]; person = np.array([24, 20, 24.]) + (np.array([255, 232, 208.]) - np.array([24, 20, 24.])) * G
    can = np.zeros((H, W, 3), np.float32); y, x = np.mgrid[0:H, 0:W]; glow = np.exp(-(((x - 520) / 760.) ** 2 + ((y - 300) / 520.) ** 2)); wall = np.array([196, 128, 40.]) + (np.array([255, 214, 120.]) - np.array([196, 128, 40.])) * glow[..., None]
    wall += np.random.default_rng(1).normal(0, 3, (H, W))[..., None]; can[:] = wall; x0 = W - w0 + ox; q = person[:, :W - x0]; k = f[:, :W - x0]; tex = 1; can[:, x0:] = can[:, x0:] * tex * (1 - k) + q * k
    im = Image.fromarray(can.clip(0, 255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(3, 70, 2)); d = ImageDraw.Draw(im); F = ImageFont.truetype(ANT, 150); F2 = ImageFont.truetype(ANT, 150)
    d.text((40, 190), "HAS HE", font=F, fill=(20, 16, 14)); d.text((40, 360), "CONFESSED?", font=F2, fill=(206, 16, 20), stroke_width=7, stroke_fill=(255, 250, 238)); im.save(D + "/thumbs/a.jpg", quality=93)
def b():
    r = grade(Image.open(I + "ruth_studio.jpg")).crop((120, 0, 380, 292)); j = grade(Image.open(I + "judd_studio.jpg")); w, h = j.size; j = j.crop((int(w * .06), int(h * .03), int(w * .96), int(h * .03 + w * .9 * 292 / 260)))
    im = Image.new("RGB", (W, H)); im.paste(r.resize((640, 720), Image.LANCZOS), (0, 0)); im.paste(j.resize((640, 720), Image.LANCZOS), (640, 0)); d = ImageDraw.Draw(im); d.rectangle((636, 0, 644, H), fill=(245, 240, 230))
    f = ImageFont.truetype(ANT, 128); t = "WHO LIED?"; x = (W - d.textlength(t, font=f)) / 2; d.rectangle((x - 26, 556, W - x + 26, 706), fill=(196, 20, 20)); d.text((x, 550), t, font=f, fill="white"); im.save(D + "/thumbs/b.jpg", quality=93)
a(); b()
S = Image.new("RGB", (1300, 370), "white")
for i, k in enumerate("ab"): m = Image.open(f"{D}/thumbs/{k}.jpg"); S.paste(m.resize((640, 360)), (i * 650, 0)); S.paste(m.resize((168, 94)), (i * 650 + 470, 264))
S.save(sys.argv[1])
