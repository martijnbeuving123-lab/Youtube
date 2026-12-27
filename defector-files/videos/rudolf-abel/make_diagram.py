"""VIC cipher diagram card (our own graphic; simplified for orientation)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../tools"))
import cards as C
from PIL import Image, ImageDraw
out = sys.argv[1]
img = Image.new("RGB", (C.W, C.H), C.BG); d = ImageDraw.Draw(img)
C.centered(d, 70, "How the VIC cipher worked (simplified)", C.font(C.SERIF_B, 64), C.INK)
d.line((C.W/2-300, 160, C.W/2+300, 160), fill=C.ACCENT, width=3)
boxes = [("1", "KEYS", "a date · a number\nwords of a song"), ("2", "CHECKERBOARD", "letters become digits\n(common letters: 1 digit)"),
         ("3", "CHAIN ADDITION", "a stream of digits\nadded, mod 10"), ("4", "TRANSPOSITION ×2", "columns shuffled twice,\nthe second one disrupted")]
x = 110; bw = 380
for i, (n, h, s) in enumerate(boxes):
    d.rectangle((x, 330, x+bw, 700), outline=C.DIM, width=3)
    d.text((x+30, 350), n, font=C.font(C.SERIF_B, 90), fill=C.ACCENT)
    d.text((x+30, 480), h, font=C.font(C.SERIF_B, 38), fill=C.INK)
    d.multiline_text((x+30, 550), s, font=C.font(C.SERIF_I, 34), fill=C.DIM, spacing=10)
    if i < 3:
        d.line((x+bw+8, 515, x+bw+52, 515), fill=C.ACCENT, width=5)
        d.polygon([(x+bw+52, 503), (x+bw+66, 515), (x+bw+52, 527)], fill=C.ACCENT)
    x += bw + 70
C.centered(d, 790, "PLAINTEXT  →  DIGITS  →  ENCIPHERED GROUPS OF FIVE", C.font(C.MONO_B, 44), C.INK)
C.centered(d, 900, "Pencil and paper only. Unread by U.S. code breakers from 1953 until Häyhänen gave the keys in 1957.", C.font(C.SERIF_I, 36), C.DIM)
C.vignette(C.grain(img)).save(out)
