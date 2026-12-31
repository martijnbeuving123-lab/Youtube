"""Thumbnails. Police photos are shown whole, straight and in their own colours (Met "Media Use"); the card is our own typography."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = "videos/pexton/assets/img/"; W, H = 1280, 720; F = "tools/fonts/"
A = lambda n, s: ImageFont.truetype(F + n, s)
def grad(a, b):
    im = Image.new("RGB", (1, H)); [im.putpixel((0, y), tuple(int(p + (q - p) * y / H) for p, q in zip(a, b))) for y in range(H)]; return im.resize((W, H))
def framed(cv, im, x, y, h, b=10):
    im = im.resize((int(im.width * h / im.height), h), Image.LANCZOS); fr = Image.new("RGB", (im.width + 2 * b, h + 2 * b), "white"); fr.paste(im, (b, b))
    sh = Image.new("L", cv.size, 0); sh.paste(150, (x + 8, y + 12, x + 8 + fr.width, y + 12 + fr.height)); cv.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(16))); cv.paste(fr, (x, y)); return x + fr.width
def words(cv, t, x, y, s, fill="white", hl=(255, 221, 45)):
    d = ImageDraw.Draw(cv); f = A("Anton-Regular.ttf", s)
    for k, l in enumerate(t.split("|")): d.text((x, y + k * s * 1.12), l.strip("*"), font=f, fill=hl if l[0] == "*" else fill, stroke_width=s // 16, stroke_fill=(12, 12, 16))
def card(cv, x, y, w, h):
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rounded_rectangle((x + 6, y + 14, x + w + 6, y + h + 14), 40, fill=150); cv.paste((0, 0, 0), (0, 0), m.filter(ImageFilter.GaussianBlur(18)))
    d = ImageDraw.Draw(cv); d.rounded_rectangle((x, y, x + w, y + h), 40, fill="white"); return d
def a():
    cv = grad((38, 92, 150), (16, 34, 62)); x = framed(cv, Image.open(D + "pexton.jpg"), 24, 24, 652)
    ph = Image.open(D + "msg2.jpg"); framed(cv, ph, x + 28, 300, 380, 8); words(cv, "JUST A|*THOUGHT?", x + 40, 14, 122); return cv
def b():
    cv = grad((206, 203, 190), (164, 160, 146)); im = Image.open(D + "pexton.jpg"); im = im.resize((int(im.width * 720 / im.height), 720), Image.LANCZOS)
    x, y, w, h = 610, 26, 640, 760; m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rounded_rectangle((x - 6, y + 14, x + w + 4, y + h), 84, fill=190); cv.paste((30, 28, 24), (0, 0), m.filter(ImageFilter.GaussianBlur(24)))
    d = ImageDraw.Draw(cv); d.rounded_rectangle((x, y, x + w, y + h), 84, fill=(14, 15, 18)); d.rounded_rectangle((x + 2, y + 2, x + w - 2, y + h), 82, outline=(92, 96, 104), width=3); d.rounded_rectangle((x + 20, y + 20, x + w - 20, y + h), 64, fill=(252, 252, 254))
    f = A("InterDisplay-Bold.otf", 58); d.text((x + 58, y + 58), "Reminders", font=f, fill=(24, 104, 230)); d.text((x + w - 58, y + 58), "41", font=f, fill=(24, 104, 230), anchor="ra"); d.line((x + 58, y + 150, x + w - 58, y + 150), fill=(212, 214, 220), width=3)
    g = A("InterDisplay-Bold.otf", 148); d.ellipse((x + 54, y + 226, x + 118, y + 290), outline=(130, 134, 142), width=8)
    for k, t in enumerate(["…kill", "my", "sister"]): d.text((x + 146, y + 160 + k * 162), t, font=g, fill=(16, 16, 20))
    cv.paste(im, (0, 0)); return cv
def c():
    cv = grad((236, 240, 246), (178, 190, 206)); x = framed(cv, Image.open(D + "rolex_close.jpg"), 24, 24, 652); im = Image.open(D + "pexton.jpg"); framed(cv, im, W - 24 - 500, 60, 600 - 0 if False else 600); words(cv, "WHO HAS|*IT NOW?", 330, 420, 118); return cv
for n, f in (("a", a), ("b", b), ("c", c)): f().save(f"videos/pexton/thumbs/{n}.jpg", quality=94)
