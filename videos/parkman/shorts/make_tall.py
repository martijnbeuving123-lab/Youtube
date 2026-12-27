"""Vertical plates (1080x1920) for the Shorts: faces sit below the hook band (P101/P118: nothing above y=640)."""
import sys
from PIL import Image, ImageDraw, ImageFont
I = "videos/parkman/assets/img/"; BE = lambda s: ImageFont.truetype("tools/fonts/BebasNeue-Regular.ttf", s)
def base(): return Image.new("RGB", (1080, 1920), (24, 20, 17))
def put(S, im, cx, cy, w, h):
    im = im.convert("RGB"); r = min(w / im.width, h / im.height); im = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
    b = Image.new("RGB", (im.width + 16, im.height + 16), (226, 218, 198)); b.paste(im, (8, 8)); S.paste(b, (cx - b.width // 2, cy - b.height // 2))
def lab(S, t, cx, y, s, c=(236, 226, 204)): ImageDraw.Draw(S).text((cx - BE(s).getlength(t) / 2, y), t, font=BE(s), fill=c)
O = lambda n: Image.open(I + n + ".jpg")
def solo(n, a, h=860, w=960, cy=1090): S = base(); put(S, O(a), 540, cy, w, h); S.save(I + n + ".jpg", quality=95)
for n, a in (("tall_park", "park_face_f"), ("tall_litt", "litt_f"), ("tall_litt2", "litt_face_f"), ("tall_web", "web_a_f"), ("tall_web2", "web_a_face_f"), ("tall_parkwalk", "park"), ("tall_vault", "vault"), ("tall_plan", "plan1"), ("tall_skel", "skel_top"), ("tall_blocks", "blocks"), ("tall_college", "colyellow"), ("tall_lab", "lab2")): solo(n, a)
S = base(); put(S, O("jaw_block"), 540, 860, 940, 520); put(S, O("jaw_cast2"), 540, 1340, 940, 480); S.save(I + "tall_jaw.jpg", quality=95)
S = base(); put(S, O("jaw_cast"), 540, 860, 940, 520); put(S, O("jaw_burnt"), 540, 1330, 940, 430); S.save(I + "tall_jaw2.jpg", quality=95)
S = base(); put(S, O("college_w"), 540, 900, 1000, 560); put(S, O("college_door"), 540, 1420, 1000, 480); S.save(I + "tall_college2.jpg", quality=95)
S = base(); put(S, O("vault_box"), 540, 880, 1000, 540); put(S, O("vault_steps"), 540, 1400, 1000, 500); S.save(I + "tall_vault2.jpg", quality=95)
S = base(); put(S, O("dusk_w"), 540, 880, 1000, 540); put(S, O("vault_stove"), 540, 1400, 1000, 500); S.save(I + "tall_oven.jpg", quality=95)
