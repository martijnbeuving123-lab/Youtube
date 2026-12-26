"""Vertical plates (1080x1920) for the Shorts: faces sit below the hook band (P101). Run from repo root with ~/kvenv/bin/python."""
import sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, "tools"); import anim as AN
I = "videos/beck/assets/img/"; BE = lambda s: ImageFont.truetype("tools/fonts/BebasNeue-Regular.ttf", s)
def base(): return Image.new("RGB", (1080, 1920), (24, 20, 17))
def put(S, im, cx, cy, w, h):
    im = im.convert("RGB"); r = min(w / im.width, h / im.height); im = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
    b = Image.new("RGB", (im.width + 16, im.height + 16), (226, 218, 198)); b.paste(im, (8, 8)); S.paste(b, (cx - b.width // 2, cy - b.height // 2))
def lab(S, t, cx, y, s, c=(236, 226, 204)): ImageDraw.Draw(S).text((cx - BE(s).getlength(t) / 2, y), t, font=BE(s), fill=c)
O = lambda n: Image.open(I + n + ".jpg")
R = (255, 236, 190)
def pair(n, a, b, la="", lb="", cb=R):
    S = base(); put(S, O(a), 285, 1010, 490, 680); put(S, O(b), 795, 1010, 490, 680)
    if la: lab(S, la, 285, 1385, 84); lab(S, lb, 795, 1385, 84, cb)
    S.save(I + n + ".jpg", quality=95)
pair("tall_pair", "beck04", "wyatt04"); pair("tall_side", "beck04_side", "wyatt04_side"); pair("tall_eyes", "beck04", "wyatt04", "BLUE", "BROWN")
pair("tall_names", "beck04", "wyatt04", "INNOCENT", "GUILTY")
def solo(n, a, h=940):
    S = base(); put(S, O(a), 540, 1130, 900, h); S.save(I + n + ".jpg", quality=95)
solo("tall_beck", "beck04"); solo("tall_smith", "wyatt04"); solo("tall_smith81", "smith81"); solo("tall_becktop", "beck_top"); solo("tall_hat", "wyatt_hat")
