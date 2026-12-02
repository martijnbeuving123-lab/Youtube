#!/usr/bin/env python3
"""Precinct Archive thumbnail, "poster" house style (owner's choice 2026-12-02).

    python3 tools/thumbnail_poster.py out.jpg --bg scene.jpg "LINE ONE." "LINE TWO." \
        [--bg-crop x,y,w,h] [--portrait p.jpg[:x,y,w,h]] [--portrait ...] [--object obj.jpg[:x,y,w,h]]

Layout (reference: channel/style/thumbnail-reference-poster.png, the owner's example):
- a full-bleed real archive scene (place or object), graded dark and cold (teal-grey), with grain
  and a heavy vignette;
- one to three real archive portraits across the upper half, black-and-white, their edges
  feathered into the dark;
- optional real archive object in the lower middle (the evidence), also feathered;
- headline in two lines across the lower half: line one large cream Playfair Display Black
  capitals with a dark shadow; line two black bold-italic serif capitals on a rough red
  brush-stroke band.

Rules: real archive images only (never an AI face or AI "likeness" of a real person, never AI
scenes); no hate symbols; the two lines say what the video is about in 2-6 words and make it
tense. Crops are percentages (x,y,w,h). Output 1280x720 JPEG under 2 MB.
"""
import argparse, os, random
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

W, H = 1280, 720
HERE = os.path.dirname(os.path.abspath(__file__))
HEAD = os.path.join(HERE, "fonts", "PlayfairDisplay-Black.ttf")
ITAL = "/usr/share/fonts/truetype/freefont/FreeSerifBoldItalic.ttf"
CREAM = (240, 230, 208)
RED = (206, 22, 18)


def load(spec):
    path, _, crop = spec.partition(":")
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    if crop:
        x, y, w, h = [float(v) / 100 for v in crop.split(",")]
        im = im.crop((int(x * im.width), int(y * im.height), int((x + w) * im.width), int((y + h) * im.height)))
    return im


def cover(im, w, h):
    s = max(w / im.width, h / im.height)
    im = im.resize((max(w, int(im.width * s)), max(h, int(im.height * s))), Image.LANCZOS)
    l, t = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((l, t, l + w, t + h))


def grade(im, black=(4, 14, 18), mid=(58, 88, 94), white=(214, 232, 228), con=1.35):
    g = ImageOps.autocontrast(ImageOps.grayscale(im), cutoff=1)
    g = ImageEnhance.Contrast(g).enhance(con)
    return ImageOps.colorize(g, black=black, white=white, mid=mid)


def feather_mask(w, h, f, bottom=0.0):
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rectangle((f, f, w - f, h - f), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(f * 0.6))
    if bottom:
        fade = Image.linear_gradient("L").resize((w, h))  # 0 top -> 255 bottom
        fade = fade.point(lambda v: 255 if v < 255 * (1 - bottom) else int(255 * (255 - v) / (255 * bottom) * 1))
        m = Image.composite(m, Image.new("L", (w, h), 0), fade)
    return m


def vignette(img, k=0.92):
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).ellipse((-W * 0.25, -H * 0.35, W * 1.25, H * 1.35), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(120))
    dark = Image.new("RGB", (W, H), (4, 6, 7))
    return Image.composite(img, Image.blend(img, dark, k), m)


def grain(img, amt=18, seed=3):
    n = Image.effect_noise((W, H), amt).convert("RGB")
    return Image.blend(img, ImageEnhance.Brightness(n).enhance(1.0), 0.07)


def brush(w, h, seed=7):
    """A rough red brush-stroke band, RGBA."""
    rnd = random.Random(seed)
    band = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(band)
    # body: many horizontal strokes with ragged ends
    for y in range(0, h, 3):
        x0 = rnd.randint(0, int(w * 0.04)) + (rnd.randint(0, 30) if rnd.random() < 0.3 else 0)
        x1 = w - rnd.randint(0, int(w * 0.05)) - (rnd.randint(0, 40) if rnd.random() < 0.3 else 0)
        top = abs(y - h / 2) / (h / 2)
        if top > 0.9 and rnd.random() < 0.6:
            continue
        d.line((x0, y, x1, y), fill=rnd.randint(230, 255), width=5)
    # dry-brush gaps
    for _ in range(int(w / 14)):
        x = rnd.randint(0, w); y = rnd.randint(0, h)
        d.line((x, y, x + rnd.randint(20, 120), y), fill=rnd.randint(60, 160), width=rnd.randint(1, 2))
    band = band.filter(ImageFilter.GaussianBlur(0.8))
    col = Image.new("RGB", (w, h), RED)
    shade = Image.linear_gradient("L").resize((w, h)).point(lambda v: int(v * 0.35))
    col = Image.composite(Image.new("RGB", (w, h), (120, 8, 6)), col, shade)
    out = col.convert("RGBA"); out.putalpha(band)
    return out


def fit_font(path, text, maxw, start, d):
    s = start
    while s > 20:
        f = ImageFont.truetype(path, s)
        if d.textlength(text, font=f) <= maxw:
            return f
        s -= 2
    return ImageFont.truetype(path, s)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out"); ap.add_argument("line1"); ap.add_argument("line2")
    ap.add_argument("--bg", required=True)
    ap.add_argument("--portrait", action="append", default=[])
    ap.add_argument("--object")
    ap.add_argument("--bg-bright", type=float, default=0.55)
    a = ap.parse_args()

    img = grade(cover(load(a.bg), W, H))
    img = ImageEnhance.Brightness(img).enhance(a.bg_bright)

    n = len(a.portrait)
    if n:
        pw = {1: 560, 2: 470, 3: 400}[min(n, 3)]
        ph = 470
        xs = {1: [W // 2], 2: [W // 2 - 250, W // 2 + 250], 3: [W // 2 - 400, W // 2, W // 2 + 400]}[min(n, 3)]
        for i, spec in enumerate(a.portrait[:3]):
            p = cover(load(spec), pw, ph)
            p = grade(p, black=(8, 10, 10), mid=(112, 112, 106), white=(242, 238, 228), con=1.15)
            m = feather_mask(pw, ph, 46, bottom=0.35)
            img.paste(p, (xs[i] - pw // 2, 0), m)

    if a.object:
        o = load(a.object)
        ow = 900; oh = int(o.height * ow / o.width)
        oh = min(oh, 420); o = cover(o, ow, oh)
        o = grade(o, black=(8, 10, 11), mid=(80, 88, 88), white=(230, 228, 218), con=1.2)
        img.paste(o, (W // 2 - ow // 2, H - oh + 30), feather_mask(ow, oh, 60).point(lambda v: int(v * 0.8)))

    img = vignette(img)
    # darken the lower half under the words
    lo = Image.linear_gradient("L").resize((W, H)).point(lambda v: int(max(0, v - 90) * 1.2))
    img = Image.composite(Image.new("RGB", (W, H), (3, 4, 5)), img, lo.point(lambda v: int(v * 0.55)))
    img = grain(img)

    d = ImageDraw.Draw(img)
    l1, l2 = a.line1.upper(), a.line2.upper()
    f1 = fit_font(HEAD, l1, W - 110, 150, d)
    f2 = fit_font(ITAL, l2, W - 220, 128, d)
    w1 = d.textlength(l1, font=f1); w2 = d.textlength(l2, font=f2)
    y1 = 352
    # line one with soft shadow
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).text(((W - w1) / 2 + 5, y1 + 7), l1, font=f1, fill=230)
    sh = sh.filter(ImageFilter.GaussianBlur(7))
    img = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), img, sh)
    d = ImageDraw.Draw(img)
    d.text(((W - w1) / 2, y1), l1, font=f1, fill=CREAM)
    # line two on the red brush band
    asc, desc = f2.getmetrics()
    bw, bh = int(w2 + 140), int((asc + desc) * 1.12)
    by = y1 + f1.size + 10
    band = brush(bw, bh, seed=len(l2) * 13 + 5)
    img.paste(band, (int((W - bw) / 2), by), band)
    d = ImageDraw.Draw(img)
    d.text(((W - w2) / 2, by + (bh - (asc + desc)) / 2 + 2), l2, font=f2, fill=(10, 8, 8),
           stroke_width=2, stroke_fill=(10, 8, 8))
    img.save(a.out, quality=90)
    print(a.out, os.path.getsize(a.out) // 1024, "KB")


if __name__ == "__main__":
    main()
