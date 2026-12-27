"""Exhibits card: the FBI's photos of hollow objects seized from Abel, laid out on one dark card.
Writes assets/cards/exhibits.png only if at least two of the source images exist."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../tools"))
import cards as C
from PIL import Image, ImageDraw
D = os.path.dirname(os.path.abspath(__file__))
items = [("seized_nickel", "Hollow coin"), ("seized_cufflinks", "Hollow cufflinks"), ("seized_camera", "Camera equipment")]
have = [(f"{D}/assets/img/{n}.jpg", lab) for n, lab in items if os.path.exists(f"{D}/assets/img/{n}.jpg")]
if len(have) < 2:
    sys.exit("not enough exhibit images yet")
img = Image.new("RGB", (C.W, C.H), C.BG); d = ImageDraw.Draw(img)
C.centered(d, 70, "Seized from Abel, 1957", C.font(C.SERIF_B, 64), C.INK)
d.line((C.W/2-260, 160, C.W/2+260, 160), fill=C.ACCENT, width=3)
slot = (C.W - 160) // len(have); x = 80
for path, lab in have:
    im = Image.open(path).convert("RGB"); im.thumbnail((slot - 60, 620))
    s = max((slot - 60) / im.width, 1.0); s = min(s, 620 / im.height)
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    img.paste(im, (x + (slot - im.width) // 2, 230 + (620 - im.height) // 2))
    w = d.textlength(lab, font=C.font(C.SERIF_I, 40)); d.text((x + (slot - w) / 2, 880), lab, font=C.font(C.SERIF_I, 40), fill=C.DIM)
    x += slot
d.text((80, 1000), "FBI photographs (public domain)", font=C.font(C.SERIF_I, 28), fill=C.DIM)
C.vignette(C.grain(img)).save(f"{D}/assets/cards/exhibits.png"); print("exhibits.png written")
