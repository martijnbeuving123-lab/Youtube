"""Our own comparison plates from the trial volume's police photographs and handwriting facsimiles, rendered as slow flat moves (motion.py grade).
Run: ~/kvenv/bin/python videos/beck/composites.py   -> assets/comp/*.png and *.mp4"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, "tools"); import motion as MO, anim as AN
I = "videos/beck/assets/img/"; O = "videos/beck/assets/comp/"; os.makedirs(O, exist_ok=True)
BE = lambda s: ImageFont.truetype("tools/fonts/BebasNeue-Regular.ttf", s)
SI = lambda s: ImageFont.truetype(AN.SERIF_I, s)
W, H = 1920, 1080
def base(): return AN.desk(4).convert("RGB")
def put(S, im, cx, cy, w, h):
    im = im.convert("RGB"); r = min(w / im.width, h / im.height); im = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
    b = Image.new("RGB", (im.width + 24, im.height + 24), (226, 218, 198)); b.paste(im, (12, 12))
    sh = Image.new("L", S.size, 0); ImageDraw.Draw(sh).rectangle((cx - b.width // 2 + 10, cy - b.height // 2 + 14, cx + b.width // 2 + 16, cy + b.height // 2 + 20), fill=190)
    S.paste((4, 3, 3), (0, 0), sh.filter(ImageFilter.GaussianBlur(16))); S.paste(b, (cx - b.width // 2, cy - b.height // 2)); return b.size
def lab(S, t, cx, y, s=64, c=(236, 226, 204), f=BE):
    d = ImageDraw.Draw(S); d.text((cx - d.textlength(t, font=f(s)) / 2, y), t, font=f(s), fill=c)
def pair(name, a, b, la=None, lb=None, crop=None, ca=(236, 226, 204), cb=(236, 226, 204)):
    S = base(); A, B = Image.open(I + a), Image.open(I + b); h = 800 if la else 900; cy = 470 if la else 540
    if crop: A, B = [x.crop((int(crop[0] * x.width), int(crop[1] * x.height), int(crop[2] * x.width), int(crop[3] * x.height))) for x in (A, B)]
    # same height for both
    put(S, A, 545, cy, 740, h); put(S, B, 1375, cy, 740, h)
    if la: lab(S, la, 545, 900, 74, ca); lab(S, lb, 1375, 900, 74, cb)
    S.save(O + name + ".png")
pair("pair04", "beck04.jpg", "wyatt04.jpg"); pair("pair_side", "beck04_side.jpg", "wyatt04_side.jpg"); pair("pair_ears", "ear_beck.jpg", "ear_wyatt.jpg", "ADOLF BECK", "JOHN SMITH")
pair("pair_names", "beck04.jpg", "wyatt04.jpg", "ADOLF BECK", "JOHN SMITH"); pair("pair_eyes", "beck04.jpg", "wyatt04.jpg", "EYES: BLUE", "EYES: BROWN", (0.08, .02, .92, .62), cb=(255, 236, 190))
pair("pair_hat", "beck_top.jpg", "wyatt_hat.jpg", "ADOLF BECK", "JOHN SMITH")
S = base()
for x, f, t in ((350, "smith77.jpg", "1877"), (960, "smith81.jpg", "1881"), (1570, "wyatt04.jpg", "1904")): put(S, Image.open(I + f), x, 470, 540, 760); lab(S, t, x, 890, 80)
S.save(O + "trio.png")
P = [Image.open(f"/tmp/ia/us/x_{l:03d}.jpg").convert("RGB") for l in (90, 91)]
def strip(p, x0, y0, x1, y1):  # coordinates in the 660-wide preview of the page crop (12-95 %, 10-88 %)
    w, h = p.size; cw, ch = .83 * w, .78 * h; k = min(660 / cw, 1140 / ch)
    return p.crop((int(.12 * w + x0 / k), int(.10 * h + y0 / k), int(.12 * w + x1 / k), int(.10 * h + y1 / k)))
R = {"1877": strip(P[0], 40, 32, 412, 112), "1894": strip(P[0], 40, 138, 414, 214), "1904": strip(P[0], 36, 344, 454, 434), "beck": strip(P[0], 58, 790, 414, 860), "tm77": strip(P[1], 32, 76, 392, 138), "tm04": strip(P[1], 24, 360, 392, 412)}
for k, t in (("1877", "1877 · THE TRIAL OF JOHN SMITH"), ("1894", "1894 · THE NOTE TO FANNY NUTT"), ("1904", "JULY 1904 · THE LETTER TO BEULAH TURNER")):
    S = base(); put(S, R[k], 960, 560, 1640, 640); lab(S, t, 960, 190, 84); S.save(O + f"hw_{k}.png")
S = base()
for y, k, t in ((210, "1877", "1877"), (540, "1894", "1894"), (870, "1904", "1904")): put(S, R[k], 1090, y, 1240, 285); lab(S, t, 260, y - 60, 120, (255, 236, 190))
S.save(O + "hw_three.png")
S = base()
for y, k, t in ((210, "beck", "ADOLF BECK"), (540, "tm77", "JOHN SMITH, 1877"), (870, "tm04", "JOHN SMITH, 1904")): put(S, R[k], 1240, y, 1080, 285); lab(S, t, 340, y - 45, 84, (236, 226, 204) if k == "beck" else (255, 236, 190))
S.save(O + "hw_beck.png")
S = base(); put(S, Image.open(I + "ticket.jpg"), 960, 560, 1300, 720); lab(S, "\"ADMIT MR GEORGE R. SIMS\"", 960, 70, 76); S.save(O + "ticket.png")
g = Image.open("/tmp/ia/big1/f_246.jpg").convert("RGB"); w, h = g.size
S = base(); put(S, g.crop((int(.524 * w), int(.2 * h), int(.905 * w), int(.325 * h))), 960, 420, 1420, 760); S.save(O + "griffiths.png")
def mv(a): n, m, d = a; MO.render(O + n + ".png", O + "tmp_" + n + ".mp4", d, "flat", m, (0.5, 0.5), 0.0, seed=len(n)); os.replace(O + "tmp_" + n + ".mp4", O + n + ".mp4")
if __name__ == "__main__":
    J = [(f[:-4], m, 11) for f, m in zip(sorted(x for x in os.listdir(O) if x.endswith(".png")), ["in", "out"] * 20)]
    J = [j for j in J if not sys.argv[1:] or j[0] in sys.argv[1:]]
    with ProcessPoolExecutor(2) as e: list(e.map(mv, J))
    print(len(J))
