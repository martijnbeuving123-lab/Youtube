"""Our own diagrams for the John Walker video (house card style). Run from repo root:
python3 defector-files/videos/john-walker/make_diagrams.py"""
import os, sys
sys.path.insert(0, "tools")
from PIL import Image, ImageDraw
import cards as K

OUT = "defector-files/videos/john-walker/assets/cards"
os.makedirs(OUT, exist_ok=True)
F = lambda s, b=False: K.font(K.SERIF_B if b else K.SERIF, s)
FI = lambda s: K.font(K.SERIF_I, s)


def box(d, xy, label, sub="", fill=None, outline=K.INK, color=K.INK, size=48):
    x0, y0, x1, y1 = xy
    d.rectangle(xy, outline=outline, width=4, fill=fill)
    w = d.textlength(label, font=F(size, True))
    d.text(((x0 + x1 - w) / 2, (y0 + y1) / 2 - (44 if sub else 28)), label, font=F(size, True), fill=color)
    if sub:
        w2 = d.textlength(sub, font=FI(34))
        d.text(((x0 + x1 - w2) / 2, (y0 + y1) / 2 + 18), sub, font=FI(34), fill=K.DIM)


def arrow(d, a, b, color=K.INK, width=4):
    d.line((a, b), fill=color, width=width)
    import math
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    for s in (-0.45, 0.45):
        d.line((b, (b[0] - 26 * math.cos(ang + s), b[1] - 26 * math.sin(ang + s))), fill=color, width=width)


def head(d, text, sub):
    K.centered(d, 70, text, F(64, True), K.INK)
    K.centered(d, 160, sub, FI(36), K.DIM)


def keylist():
    img = Image.new("RGB", (K.W, K.H), K.BG); d = ImageDraw.Draw(img)
    head(d, "What a key list unlocks", "Analysis · a simplified diagram, not a technical drawing of any one machine")
    box(d, (110, 420, 520, 640), "MESSAGE", "plain text")
    box(d, (760, 380, 1160, 680), "CIPHER", "MACHINE", outline=K.INK)
    box(d, (1400, 420, 1810, 640), "TRAFFIC", "scrambled on the air")
    arrow(d, (520, 530), (760, 530)); arrow(d, (1160, 530), (1400, 530))
    box(d, (760, 800, 1160, 960), "KEY LIST", "the day's setting", outline=K.ACCENT, color=K.ACCENT)
    arrow(d, (960, 800), (960, 680), color=K.ACCENT)
    d.text((1230, 820), "Copied by Walker,", font=FI(40), fill=K.ACCENT)
    d.text((1230, 870), "month after month", font=FI(40), fill=K.ACCENT)
    K.vignette(K.grain(img)).save(f"{OUT}/diag_keylist.png")


def ring(outside=False):
    img = Image.new("RGB", (K.W, K.H), K.BG); d = ImageDraw.Draw(img)
    if outside:
        head(d, "A family business, with a family's witnesses", "Who knew · who told · by the public record")
    else:
        head(d, "The Walker ring, 1967–1985", "As established by the convictions and guilty pleas")
    box(d, (1420, 250, 1820, 410), "KGB", "the buyer", outline=K.ACCENT, color=K.ACCENT)
    box(d, (760, 450, 1160, 610), "JOHN WALKER", "the broker · 1967–1985", size=44)
    arrow(d, (1160, 500), (1420, 360), color=K.ACCENT)
    kids = [((110, 760, 560, 920), "JERRY WHITWORTH", "friend · 1973–1983"),
            ((735, 760, 1185, 920), "ARTHUR WALKER", "brother · by 1984"),
            ((1360, 760, 1810, 920), "MICHAEL WALKER", "son · USS Nimitz")]
    for xy, a, b in kids:
        box(d, xy, a, b, size=40)
        arrow(d, ((xy[0] + xy[2]) / 2, xy[1]), (960, 610))
    if outside:
        box(d, (110, 250, 560, 410), "BARBARA WALKER", "former wife · told the FBI, 1984", outline=K.DIM, size=40)
        box(d, (110, 450, 560, 610), "LAURA WALKER", "daughter · refused · confirmed", outline=K.DIM, size=40)
        d.text((600, 300), "knew from 1968", font=FI(36), fill=K.DIM)
    K.vignette(K.grain(img)).save(f"{OUT}/diag_ring{'_out' if outside else ''}.png")


keylist(); ring(); ring(True)
print("diagrams done")
