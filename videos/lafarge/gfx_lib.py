"""Cards, timelines and schematic maps for the Marie Lafarge video (our own graphics).

    python3 videos/chapman/make_graphics.py

Writes videos/chapman/assets/cards/*.png (1920x1080). Words and figures are from the Old Bailey
record (t18641024-920); maps and plans are schematic, positions approximate.
"""
import os, sys, textwrap
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../tools"))
import cards as C
from cards import W, H, BG, INK, DIM, ACCENT, font, centered, grain, vignette

OUT = os.path.join(HERE, "assets/cards")
os.makedirs(OUT, exist_ok=True)
P = lambda n: os.path.join(OUT, n)
MONO, MONO_B, SERIF, SERIF_B, SERIF_I = C.MONO, C.MONO_B, C.SERIF, C.SERIF_B, C.SERIF_I
CREAM = (226, 214, 184)
SRC = "Sources: Procès de Madame Lafarge (Paris, 1840); Relation complète du 2e procès (Tulle, 1840); Wikipedia; Bertomeu-Sánchez"


TYPE = font(MONO, 44)
REC = "RECONSTRUCTION · not a facsimile"
AS = "as reported · wording varies between accounts"
HEADL = "reconstruction of headline wording"


def canvas():
    img = Image.new("RGB", (W, H), BG)
    return img, ImageDraw.Draw(img)


def save(img, name, s=0.5):
    vignette(grain(img), s).save(P(name))


def label(d, text, y=90, color=ACCENT):
    f = font(MONO_B, 38)
    centered(d, y, text, f, color)
    w = d.textlength(text, font=f)
    d.line((W / 2 - w / 2, y + 56, W / 2 + w / 2, y + 56), fill=color, width=2)


def para(d, x, y, text, f, fill, width, step):
    for ln in textwrap.wrap(text, width):
        d.text((x, y), ln, font=f, fill=fill); y += step
    return y


def analysis(name, title, sub=""):
    img, d = canvas()
    label(d, "ANALYSIS", 330)
    for i, ln in enumerate(textwrap.wrap(title, 30)):
        centered(d, 440 + i * 110, ln, font(SERIF_B, 92), INK)
    if sub:
        centered(d, 700, sub, font(SERIF_I, 46), DIM)
    save(img, name)


def lines_card(name, head, rows, sub="", tag=None):
    img, d = canvas()
    if tag:
        label(d, tag, 110)
    label(d, head, 200 if tag else 150, DIM)
    y = 340 if tag else 290
    for r in rows:
        d.text((300, y + 8), "—", font=font(SERIF_B, 54), fill=ACCENT)
        y = para(d, 380, y, r, font(SERIF, 56), INK, 46, 72) + 28
    if sub:
        centered(d, 960, sub, font(SERIF_I, 34), DIM)
    save(img, name)


def tags(name, items, head=""):
    img, d = canvas()
    if head:
        label(d, head, 120, DIM)
    n = len(items); bw = 480 if n < 4 else 380; gap = (W - n * bw) / (n + 1)
    for i, (t, sub) in enumerate(items):
        x = gap + i * (bw + gap); y = 360
        d.rounded_rectangle((x, y, x + bw, y + 360), 18, outline=CREAM, width=4, fill=(30, 27, 23))
        d.ellipse((x + 30, y + 30, x + 60, y + 60), outline=ACCENT, width=4)
        yy = y + 100
        for ln in textwrap.wrap(t, 14):
            d.text((x + 36, yy), ln, font=font(MONO_B, 50), fill=ACCENT); yy += 62
        para(d, x + 36, yy + 20, sub, font(SERIF_I, 38), INK, 22, 48)
    centered(d, 960, SRC, font(SERIF_I, 30), DIM)
    save(img, name)


def timeline(name, head, pts, hi=None):
    img, d = canvas()
    label(d, head, 150, DIM)
    x0, x1, y = 220, 1700, 560
    d.line((x0, y, x1, y), fill=DIM, width=4)
    for i, (k, what) in enumerate(pts):
        x = x0 + (x1 - x0) * i / (len(pts) - 1)
        col = ACCENT if i == hi else CREAM
        d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=col)
        w = d.textlength(k, font=font(SERIF_B, 64))
        d.text((x - w / 2, y - 120), k, font=font(SERIF_B, 64), fill=col if i == hi else INK)
        for j, ln in enumerate(textwrap.wrap(what, 16)):
            w = d.textlength(ln, font=font(SERIF_I, 40))
            d.text((x - w / 2, y + 50 + j * 50), ln, font=font(SERIF_I, 40), fill=DIM)
    save(img, name)


def letter(name, head, body, foot, hi=()):
    """Typed excerpt of a letter read at the trial (our transcription, not a facsimile)."""
    img, d = canvas()
    d.rectangle((260, 120, 1660, 960), fill=(222, 210, 182))
    d.text((310, 160), head, font=font(MONO_B, 40), fill=(60, 40, 30))
    y = 250
    for ln in textwrap.wrap(body, 46):
        d.text((310, y), ln, font=TYPE, fill=(40, 30, 24))
        for h in hi:
            if h in ln:
                x = 310 + d.textlength(ln[:ln.index(h)], font=TYPE)
                d.line((x, y + 52, x + d.textlength(h, font=TYPE), y + 52), fill=ACCENT, width=5)
        y += 62
    centered(d, 1000, foot, font(SERIF_I, 30), DIM)
    save(img, name, 0.35)


def quote(name, words, who):
    C.quote(P(name), words, who)


def contested(name, big, small, src):
    img, d = canvas()
    label(d, "CONTESTED", 260)
    for i, ln in enumerate(textwrap.wrap(big, 26)):
        centered(d, 400 + i * 110, ln, font(SERIF_B, 90), INK)
    centered(d, 700, small, font(SERIF_I, 46), DIM)
    centered(d, 900, src, font(SERIF_I, 30), DIM)
    save(img, name)


def doc(name, head, rows, foot, hi=()):
    """Typed reconstruction of a record entry (not a facsimile)."""
    img, d = canvas()
    d.rectangle((260, 140, 1660, 940), fill=(222, 210, 182))
    d.text((310, 180), head, font=font(MONO_B, 42), fill=(60, 40, 30))
    d.line((310, 245, 1610, 245), fill=(120, 90, 70), width=2)
    y = 290
    for k, v in rows:
        d.text((310, y), k, font=font(MONO, 34), fill=(110, 85, 65))
        y += 46
        for ln in textwrap.wrap(v, 44):
            d.text((340, y), ln, font=TYPE, fill=(40, 30, 24))
            for h in hi:
                if h in ln:
                    x = 340 + d.textlength(ln[:ln.index(h)], font=TYPE)
                    d.ellipse((x - 18, y - 10, x + d.textlength(h, font=TYPE) + 18, y + 64), outline=ACCENT, width=5)
            y += 60
        y += 24
    centered(d, 990, foot, font(SERIF_I, 30), DIM)
    save(img, name, 0.35)


def big(name, tag, lines, sub="", subcol=None):
    img, d = canvas()
    label(d, tag, 200, DIM)
    y = 380
    for i, (t, col) in enumerate(lines):
        centered(d, y, t, font(SERIF_B, 84), col); y += 120
    if sub:
        centered(d, y + 60, sub, font(SERIF_I, 44), subcol or DIM)
    save(img, name)


def headline(name, big_, small, foot):
    img, d = canvas()
    d.rectangle((200, 150, 1720, 930), fill=(214, 204, 180))
    d.line((240, 250, 1680, 250), fill=(40, 30, 24), width=4)
    d.text((240, 180), "THE DAILY PAPERS · 1930–31", font=font(SERIF_I, 40), fill=(80, 60, 50))
    y = 320
    for ln in textwrap.wrap(big_, 18):
        w = d.textlength(ln, font=font(SERIF_B, 110)); d.text((W / 2 - w / 2, y), ln, font=font(SERIF_B, 110), fill=(20, 16, 12)); y += 130
    for ln in textwrap.wrap(small, 34):
        w = d.textlength(ln, font=font(SERIF_B, 56)); d.text((W / 2 - w / 2, y + 20), ln, font=font(SERIF_B, 56), fill=(60, 40, 30)); y += 70
    for k in range(4):
        d.line((260, 780 + k * 34, 1660, 780 + k * 34), fill=(150, 135, 115), width=10)
    centered(d, 980, foot, font(SERIF_I, 30), DIM)
    save(img, name, 0.35)


