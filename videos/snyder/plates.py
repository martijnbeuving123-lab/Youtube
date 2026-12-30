"""Plates for the film: catalogue objects under a torch, cleaned press photographs and their details. Our own drawing is in plan.py."""
import os, sys, glob, numpy as np, cv2
from PIL import Image, ImageOps, ImageFilter, ImageDraw
D = os.path.dirname(os.path.abspath(__file__)); I = D + "/assets/img/"; O = D + "/sources/obj/"; W, H = 1920, 1080
def lamp(cx, cy, r, seed, base=205):
    rng = np.random.default_rng(seed); y, x = np.mgrid[0:H, 0:W].astype(np.float32); d = np.hypot((x - cx) / 1.25, y - cy) / r
    n = cv2.GaussianBlur(rng.standard_normal((H, W)).astype(np.float32), (0, 0), 1.2) * 9 + cv2.resize(cv2.GaussianBlur(rng.standard_normal((135, 240)).astype(np.float32), (0, 0), 4), (W, H)) * 60
    return (base + n) * np.clip(1.08 - d ** 1.7, 0.035, 1)
def obj(name, src, box, wipe=(), size=.72, at=(.5, .5), r=640, rot=0, seed=1):
    """box and wipe in fractions of the catalogue cut-out; the engraving is laid on a surface in a pool of light"""
    im = Image.open(O + src + ".jpg").convert("L"); w, h = im.size; d = ImageDraw.Draw(im)
    for a, b, c, e in wipe: d.rectangle((a * w, b * h, c * w, e * h), fill=255)
    im = im.crop(tuple(int(v) for v in (box[0] * w, box[1] * h, box[2] * w, box[3] * h)))
    if rot: im = im.rotate(rot, expand=True, fillcolor=255, resample=Image.BICUBIC)
    s = min(W * size / im.width, H * .86 / im.height); im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.1))
    pg = Image.new("L", (W, H), 255); x, y = int(W * at[0] - im.width / 2), int(H * at[1] - im.height / 2); pg.paste(im, (x, y)); g = np.asarray(pg, np.float32) / 255
    sh = cv2.GaussianBlur(1 - g, (0, 0), 16); sh = np.roll(sh, (18, 22), (0, 1)); a = lamp(W * at[0], H * at[1], r, seed) * (1 - .5 * np.clip(sh, 0, 1)) * (0.07 + .93 * g)
    Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert("RGB").save(I + name + ".jpg", quality=93)
def press(src, out=None, box=(0, 0, 1, 1), pad=None, dark=1.0, blur=1.7):
    im = Image.open(I + src + ".jpg").convert("L"); w, h = im.size; im = im.crop(tuple(int(v) for v in (box[0] * w, box[1] * h, box[2] * w, box[3] * h)))
    k = max(1.0, 1300 / max(im.size)); im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
    im = im.filter(ImageFilter.GaussianBlur(blur * k)); im = ImageOps.autocontrast(im, cutoff=(1, .6)); a = np.asarray(im, np.float32) / 255; m = np.median(a)
    if m < .42: a = a ** (np.log(.42) / np.log(max(m, .08)))
    a = a * dark * 255; im = Image.fromarray(a.clip(0, 255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(5, 110, 2))
    im.convert("RGB").save(I + "p_" + (out or src) + ".jpg", quality=93)
def night(src, out, box=(0, 0, 1, 1), win=None):
    """the same press photograph, graded as night"""
    im = Image.open(I + "p_" + src + ".jpg").convert("L"); w, h = im.size; im = im.crop(tuple(int(v) for v in (box[0] * w, box[1] * h, box[2] * w, box[3] * h))); a = np.asarray(im, np.float32) / 255
    y, x = np.mgrid[0:a.shape[0], 0:a.shape[1]]; v = 1 - .55 * ((x / a.shape[1] - .5) ** 2 + (y / a.shape[0] - .5) ** 2) * 2
    b = (a ** 1.35) * .72 * v
    if win:
        for wx, wy, ww, wh in win:
            mm = np.zeros_like(b); cv2.rectangle(mm, (int((wx) * a.shape[1]), int(wy * a.shape[0])), (int((wx + ww) * a.shape[1]), int((wy + wh) * a.shape[0])), 1, -1); g = cv2.GaussianBlur(mm, (0, 0), 24); b = np.clip(b + mm * .75 * (.6 + .4 * a) + g * .35, 0, 1)
    Image.fromarray((b * 255).clip(0, 255).astype(np.uint8)).convert("RGB").save(I + out + ".jpg", quality=93)
if __name__ == "__main__":
    T = (0, 0, 1, 1)
    obj("o_sash", "sash", (.32, .33, .73, .54), [(.30, .33, .325, .54), (.33, .33, .37, .385), (.715, .33, .74, .54), (.32, .50, .74, .54)], .8, seed=1)
    obj("o_plier", "plier1", (0, .22, 1, .8), [(.55, .2, 1, .82) if False else (.6, .4, 1, .80), (0, .72, 1, .82), (0, 0, 1, .30) if False else (0, .10, 1, .285)], .84, rot=8, seed=2)
    obj("o_glove", "glove1", (.02, 0, .68, 1), [(.605, 0, 1, 1), (0, .62, .2, 1)], .62, rot=-6, seed=3)
    obj("o_gloves", "glove2", (.13, .15, 1, 1), [(0, 0, .55, .17), (.72, .78, 1, 1), (.6, .15, .74, .3), (.93, .1, 1, 1)], .74, seed=4)
    obj("o_watch", "watch1", (.05, .08, .82, .92), [(.4, 0, 1, .18), (.84, 0, 1, 1), (0, .9, 1, 1)], .62, seed=5)
    obj("o_watch2", "watch2", (.12, .16, .62, 1), [(.60, 0, 1, 1), (0, 0, .12, 1)], .5, rot=10, seed=6)
    obj("o_phone", "phone", (.01, .19, .55, .68), [(.5, .19, 1, .68), (0, 0, 1, .19), (.32, .61, 1, .7)], .5, seed=7)
    obj("o_wallphone", "wallphone", (.27, .19, .79, 1), [(0, .18, .315, 1), (.73, .18, 1, 1), (.3, .1, 1, .195)], .5, seed=8)
    obj("o_axe", "axe2", (0, .32, .385, .515), [(0, 0, 1, .33), (.09, .3, 1, .365)], .8, seed=9)
    obj("o_hats", "hats", (.24, .5, 1, 1), [(0, 0, .24, 1)], .78, seed=10)
    obj("o_boiler", "boiler", (.12, .03, .97, .97), [(0, 0, .22, .13), (.72, 0, 1, .1)], .5, r=560, seed=11)
    obj("o_boiler2", "boiler", (.2, .33, .95, .57), [], .9, r=620, seed=12)
    obj("o_heater", "heater", (.06, 0, .68, .74), [(.66, 0, 1, 1), (0, .72, 1, 1)], .74, seed=13)
    obj("o_lamp", "lamp", (.1, .16, .334, .93), [(0, .1, .1, 1)], .4, seed=14)
    obj("o_chloro", "chlor", (.38, .575, .62, .93), [(.3, .915, .7, .95)], .4, seed=21); obj("o_bottle", "gbottle", (.34, .06, .96, .96), [(0, .88, .33, 1)], .5, seed=22)
    obj("o_window", "storm", (.24, .2, .76, .915), [], .5, seed=15)
    obj("o_wristw", "wristw", (.0, .1, 1, .84), [(0, .8, 1, 1)], .9, seed=16)
    obj("o_case", "men", (0, .1, .72, .75), [], .5, seed=17); obj("o_corset", "corset2", (.09, .1, 1, .97), [(0, 0, .1, 1)], .62, seed=18)
    for n in "albert albert_boat albert_fish crowd_cam crowd_court crowd_night crowd_street eyes_judd eyes_ruth fidgeon gates gray_a gray_b gray_big gray_c gray_det gray_sig gray_specs gray_star haddon_det haddon_sit haddon_stand hanson hazelton hide house jurors_walk jury_return mathis mrs_gray neighbours newcombe pair ruth_blonde ruth_cell ruth_chin ruth_crowd ruth_finger ruth_glare ruth_hat ruth_leaves ruth_pony ruth_profile ruth_read ruth_seated ruth_table schneider scudder verdict3 willis exhibit jurors12".split(): press(n)
    for a in [("ruth_wide", "ruth_wide", T, .6), ("judd_studio", "judd_studio", T, .4)]: press(a[0], a[1], a[2], blur=a[3])
    # details: a second and third framing of the same photograph
    press("exhibit", "bag", (.25, .5, 1, 1)); press("exhibit", "bagman", (0, .02, 1, .55)); press("house", "house_door", (.28, .34, .82, .92)); press("house", "house_roof", (.18, .08, .86, .62)); press("house", "house_cars", (.4, .6, 1, 1)); press("ruth_wide", "ruth_hand", (.33, .42, .72, .95), blur=.6); press("ruth_wide", "ruth_eyes", (.38, .2, .72, .52), blur=.6); press("judd_studio", "judd_eyes", (.05, .2, .8, .52), blur=.4)
    press("albert_fish", "albert_fish2", (.1, .0, .85, .45)); press("albert", "albert_smile", (.3, .25, 1, .8)); press("neighbours", "harriet", (.0, .0, .62, .36)); press("fidgeon", "fidgeon2", (0, 0, 1, .42)); press("gray_det", "gray_walk", (.45, .05, 1, .45)); press("gray_det", "cuffs", (.2, .3, 1, .62)); press("haddon_sit", "haddon_face", (.18, 0, .72, .42)); press("ruth_table", "ruth_table2", (.4, .1, .75, .75)); press("ruth_table", "matron", (.62, .02, 1, .8)); press("ruth_pony", "ruth_pony2", (.3, 0, .9, .4)); press("gray_sig", "sig2", (.3, .12, .72, .9)); press("gray_star", "gray_star2", (.05, .03, .85, .4)); press("ruth_glare", "ruth_glare2", (.08, .02, .95, .4)); press("ruth_read", "ruth_read2", (.05, 0, .72, .62)); press("hazelton", "hazelton2", (.02, 0, 1, .4)); press("schneider", "schneider2", (0, 0, 1, .4)); press("ruth_chin", "ruth_chin2", (.15, .02, .95, .55)); press("mrs_gray", "mrs_gray2", (.0, 0, 1, .42)); press("hide", "hide2", (.28, .1, .8, .75)); press("jurors12", "jurors_a", (0, 0, .5, 1)); press("jurors12", "jurors_b", (.5, 0, 1, 1)); press("ruth_leaves", "ruth_leaves2", (.1, 0, .95, .45)); press("verdict3", "verdict_gray", (.33, .02, .68, .45)); press("pair", "pair_ruth", (0, 0, .49, 1)); press("pair", "pair_judd", (.52, 0, 1, 1)); press("newcombe", "newcombe2", (.05, 0, 1, .5)); press("crowd_night", "crowd_night2", (.2, 0, .7, 1)); press("ruth_cell", "ruth_cell2", (.05, .02, .95, .5)); press("ruth_seated", "ruth_seated2", (.1, .0, .95, .42)); press("albert_boat", "albert_boat2", (.0, .05, 1, .6))
    night("house", "n_house"); night("house_door", "n_door"); night("house_roof", "n_roof"); night("house_cars", "n_cars"); night("crowd_street", "n_street")
    # tight crop of the confession line, without the lines above it that name the paper
    im = Image.open(I + "rec_confessed.jpg"); im.crop((0, 505, 1920, 505 + 330)).resize((1920, 330)); q = im.crop((100, 505, 1700, 760)); pg = Image.new("RGB", (W, H), tuple(int(v) for v in np.asarray(im)[950:1050, 1750:1900].reshape(-1, 3).mean(0))); q = q.resize((1800, int(255 * 1800 / 1600)), Image.LANCZOS); pg.paste(q, (60, 400)); pg.save(I + "rec_party.jpg", quality=93)
    obj("o_radio", "x_radio", (.0, .1, 1, 1), [(0, 0, 1, .17), (0, 0, .055, 1), (0, .9, .4, 1)], .6, seed=31)
    obj("o_ring", "x_ring", (.235, .2, .665, .555), [], .66, seed=32)
    obj("o_paper", "x_paper", (.0, .05, .82, .84), [(0, 0, .42, .06), (.8, 0, 1, 1), (.4, .81, 1, 1)], .6, seed=33)
    obj("o_pillow", "x_pillow", (.06, .06, .8, .82), [(.775, 0, 1, 1), (.25, .765, 1, 1)], .62, seed=34)
    obj("o_mattress", "x_mattress", (0, .0, 1, .72), [(0, 0, .27, .19), (0, .5, .13, 1), (.39, .56, 1, 1)], .74, seed=35)
    obj("o_table", "x_table", (0, .24, 1, 1), [(0, 0, 1, .27)], .62, seed=36)
    obj("o_stove", "x_stove", (.06, .0, .98, 1), [(0, 0, .14, .38), (0, 0, .055, 1), (0, .6, .23, 1), (.3, .77, .74, 1), (.77, .62, 1, 1)], .66, seed=37)
    obj("o_porch", "x_porch", (0, 0, 1, 1), [], .4, seed=38)
    for src, out, bx in (("stair", "n_stair", (.08, .06, .92, .92)), ("stair2", "n_stair2", (.06, .06, .94, .92)), ("stair", "n_rail", (.38, .3, .82, .72))):
        press(src, "tmp", bx, blur=.8); os.path.exists(I + "p_tmp.jpg") and night("tmp", out)
    os.remove(I + "p_tmp.jpg")
    night("house", "n_win", (.32, .12, .72, .55)); night("house", "n_porch", (.02, .3, .45, .9)); night("house_roof", "n_gable", (.3, .0, .95, .75)); night("crowd_street", "n_street2", (.45, .1, 1, .75))
    press("yard", "yard", (.03, .03, .97, .97), blur=.4); press("penn", "penn", (.05,.08,.95,.93), blur=.4); press("clinton", "clinton", (.04, .05, .96, .95), blur=.4)
    for n in ("diner", "foyer", "palm", "waldorf", "observation", "singsing", "berth"):
        im = Image.open(O + f"loc_{n}.jpg").convert("L"); w, h = im.size; m = .045 if n in ("observation", "singsing", "berth") else .015; im = im.crop((int(w * m), int(h * (m + (.05 if n == "singsing" else 0))), int(w * (1 - m)), int(h * (1 - m)))); ImageOps.autocontrast(im, cutoff=.5).convert("RGB").save(I + f"l_{n}.jpg", quality=93)
