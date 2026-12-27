"""Our own diagrams from the 1849-50 plates, rendered as slow flat moves. Run: ~/kvenv/bin/python videos/parkman/plates.py -> assets/comp/*.mp4"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, "tools"); import motion as MO, anim as AN
I = "videos/parkman/assets/img/"; O = "videos/parkman/assets/comp/"; os.makedirs(O, exist_ok=True)
BE = lambda s: ImageFont.truetype("tools/fonts/BebasNeue-Regular.ttf", s); CR = (236, 226, 204); GO = (255, 236, 190)
def base(): return AN.desk(4).convert("RGB")
def put(S, im, cx, cy, w, h):
    im = im.convert("RGB"); r = min(w / im.width, h / im.height); im = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
    b = Image.new("RGB", (im.width + 24, im.height + 24), (226, 218, 198)); b.paste(im, (12, 12))
    sh = Image.new("L", S.size, 0); ImageDraw.Draw(sh).rectangle((cx - b.width // 2 + 10, cy - b.height // 2 + 14, cx + b.width // 2 + 16, cy + b.height // 2 + 20), fill=190)
    S.paste((4, 3, 3), (0, 0), sh.filter(ImageFilter.GaussianBlur(16))); S.paste(b, (cx - b.width // 2, cy - b.height // 2))
def lab(S, t, cx, y, s=64, c=CR):
    d = ImageDraw.Draw(S); d.text((cx - d.textlength(t, font=BE(s)) / 2, y), t, font=BE(s), fill=c)
def im(n, *b):
    x = Image.open(I + n + ".jpg"); return x.crop((int(b[0] * x.width), int(b[1] * x.height), int(b[2] * x.width), int(b[3] * x.height))) if b else x
P = {}
S = base(); put(S, im("park_face_f"), 545, 450, 740, 780); put(S, im("web_a_f"), 1375, 450, 740, 780); lab(S, "GEORGE PARKMAN", 545, 880, 84); lab(S, "JOHN W. WEBSTER", 1375, 880, 84); P["pair"] = S
S = base(); put(S, im("jaw_cast", .18, .08, .72, .36), 960, 270, 900, 400); put(S, im("jaw_cast", .02, .36, .98, .93), 960, 740, 1000, 480); lab(S, "FROM THE FURNACE", 270, 230, 62, GO); lab(S, "FROM THE CELLAR", 1670, 700, 62, GO); P["match"] = S
S = base()
for x, n, b, t in ((350, "jaw_cast", (.18, .08, .72, .36), "ONE BLOCK"), (960, "blocks", (0, .0, 1, 1), "THE WHOLE SET"), (1570, "jaw_cast2", (0, 0, 1, 1), "HOW THE JAWS MEET")): put(S, im(n, *b), x, 400, 540, 420); lab(S, t, x, 650, 68)
lab(S, "\"MIGHT ANSWER\"", 350, 760, 60, GO); lab(S, "ONCE IN A THOUSAND", 960, 760, 60, GO); lab(S, "\"VERY MUCH LESS\"", 1570, 760, 60, GO); P["ladder"] = S
S = base()
for x, n, t in ((270, "web_a_f", "LONDON"), (730, "web_b_f", "BOSTON HERALD"), (1190, "web_c_f", "DAILY MAIL"), (1650, "web_d_f", "PAMPHLET, 1849")): put(S, im(n), x, 460, 420, 560); lab(S, t, x, 780, 60)
P["four"] = S
S = base(); m = im("sitemap"); d = ImageDraw.Draw(m); w, h = m.size; d.ellipse((.485 * w, .32 * h, .66 * w, .57 * h), outline=(150, 20, 16), width=14); put(S, m, 960, 520, 1180, 940); P["route"] = S
for k, v in P.items(): v.save(O + k + ".png")
def mv(a): n, m, d = a; MO.render(O + n + ".png", O + "tmp_" + n + ".mp4", d, "flat", m, (0.5, 0.5), 0.0, seed=len(n)); os.replace(O + "tmp_" + n + ".mp4", O + n + ".mp4")
if __name__ == "__main__":
    with ProcessPoolExecutor(1) as e: list(e.map(mv, [(k, m, 9) for k, m in zip(P, ["in", "out"] * 4)]))
