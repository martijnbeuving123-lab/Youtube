"""Our own diagrams for the Toebbe video (house card style). Run from repo root:
python3 defector-files/videos/toebbe/make_diagrams.py"""
import os, sys, math
sys.path.insert(0, "tools")
from PIL import Image, ImageDraw
import cards as K

OUT = "defector-files/videos/toebbe/assets/cards"
os.makedirs(OUT, exist_ok=True)
F = lambda s, b=False: K.font(K.SERIF_B if b else K.SERIF, s)
FI = lambda s: K.font(K.SERIF_I, s)


def box(d, xy, label, sub="", outline=K.INK, color=K.INK, size=48):
    x0, y0, x1, y1 = xy
    d.rectangle(xy, outline=outline, width=4)
    w = d.textlength(label, font=F(size, True))
    d.text(((x0 + x1 - w) / 2, (y0 + y1) / 2 - (44 if sub else 28)), label, font=F(size, True), fill=color)
    if sub:
        w2 = d.textlength(sub, font=FI(32))
        d.text(((x0 + x1 - w2) / 2, (y0 + y1) / 2 + 18), sub, font=FI(32), fill=K.DIM)


def arrow(d, a, b, color=K.INK, width=4):
    d.line((a, b), fill=color, width=width)
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    for s in (-0.45, 0.45):
        d.line((b, (b[0] - 26 * math.cos(ang + s), b[1] - 26 * math.sin(ang + s))), fill=color, width=width)


def head(d, text, sub):
    K.centered(d, 70, text, F(64, True), K.INK)
    K.centered(d, 160, sub, FI(36), K.DIM)


def reactor():
    img = Image.new("RGB", (K.W, K.H), K.BG); d = ImageDraw.Draw(img)
    head(d, "Why a reactor design matters", "Analysis · a simplified diagram, not a drawing of any real reactor")
    box(d, (760, 400, 1160, 640), "REACTOR", "design · operating limits", outline=K.ACCENT, color=K.ACCENT)
    for xy, a, b in [((110, 760, 560, 920), "QUIET", "a boat that is heard is hunted"),
                     ((735, 760, 1185, 920), "ENDURANCE", "no refueling for the boat's life"),
                     ((1360, 760, 1810, 920), "SPEED", "how fast it can run")]:
        box(d, xy, a, b, size=44)
        arrow(d, (960, 640), ((xy[0] + xy[2]) / 2, xy[1]), color=K.ACCENT)
    K.vignette(K.grain(img)).save(f"{OUT}/diag_reactor.png")


def control(final=False):
    img = Image.new("RGB", (K.W, K.H), K.BG); d = ImageDraw.Draw(img)
    head(d, "Who controlled what", "From December 2020 · by the court papers as reported" if not final else
         "The buyer's column · every line was the FBI")
    d.text((260, 250), "THE SELLER", font=F(48, True), fill=K.INK)
    d.text((1160, 250), "THE BUYER" + ("  =  FBI" if final else ""), font=F(48, True), fill=K.ACCENT)
    rows = [("encrypted email", "chose to answer"), ("paid in Monero", "set the payments"),
            ("no meetings", "chose the drop sites"), ("asked for a signal", "put up the signal"),
            ("hid the cards", "watched every drop")]
    for i, (a, b) in enumerate(rows):
        y = 360 + i * 125
        d.text((260, y), a, font=F(44), fill=K.INK)
        d.text((1160, y), b, font=F(44), fill=K.ACCENT)
        arrow(d, (760, y + 26), (1110, y + 26), color=K.DIM, width=3)
    d.text((260, 990), "Analysis · what each side controlled, as the record describes it", font=FI(32), fill=K.DIM)
    K.vignette(K.grain(img)).save(f"{OUT}/diag_control{'_fbi' if final else ''}.png")


reactor(); control(); control(True)
print("diagrams done")
