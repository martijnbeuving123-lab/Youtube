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
    p = grade(Image.open(I + "ruth_studio.jpg")); s = 860 / p.width; p = p.resize((860, int(p.height * s)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(3, 90, 2))
    p = p.crop((0, 40, 860, 760)); im = Image.new("RGB", (W, H)); im.paste(p, (420, 0))
    a = np.asarray(im).copy(); edge = a[:, 424:444].mean(1, keepdims=True); a[:, :424] = edge       # her own studio wall, continued
    a = a.astype(np.float32); a[:, :424] = cv2.GaussianBlur(a[:, :424], (0, 0), 9); a[:, :430] += np.random.default_rng(1).normal(0, 4, a[:, :430].shape[:2])[..., None]
    a[:, :520] = a[:, :520] + (255 - a[:, :520]) * np.linspace(.42, 0, 520)[None, :, None]
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); words(im, ["HAS HE", "CONFESSED?"], 44, 236, 138, (1,)); im.save(D + "/thumbs/a.jpg", quality=93)
def b():
    r = grade(Image.open(I + "ruth_studio.jpg")).crop((120, 0, 380, 292)); j = grade(Image.open(I + "judd_studio.jpg")); w, h = j.size; j = j.crop((int(w * .06), int(h * .03), int(w * .96), int(h * .03 + w * .9 * 292 / 260)))
    im = Image.new("RGB", (W, H)); im.paste(r.resize((640, 720), Image.LANCZOS), (0, 0)); im.paste(j.resize((640, 720), Image.LANCZOS), (640, 0)); d = ImageDraw.Draw(im); d.rectangle((636, 0, 644, H), fill=(245, 240, 230))
    f = ImageFont.truetype(ANT, 128); t = "WHO LIED?"; x = (W - d.textlength(t, font=f)) / 2; d.rectangle((x - 26, 556, W - x + 26, 706), fill=(196, 20, 20)); d.text((x, 550), t, font=f, fill="white"); im.save(D + "/thumbs/b.jpg", quality=93)
a(); b()
S = Image.new("RGB", (1300, 370), "white")
for i, k in enumerate("ab"): m = Image.open(f"{D}/thumbs/{k}.jpg"); S.paste(m.resize((640, 360)), (i * 650, 0)); S.paste(m.resize((168, 94)), (i * 650 + 470, 264))
S.save(sys.argv[1])
