"""Vertical plates for the Short: every real photograph or page as a print on coloured paper, below the headline."""
import re, os, sys, numpy as np, cv2
from PIL import Image, ImageOps
src = open(os.path.dirname(os.path.abspath(__file__)) + "/plates.py").read(); exec(src[:src.index("A = np.asarray")].replace("__file__", repr(os.path.abspath(__file__))))
C = {"b": (118, 166, 200), "a": (244, 190, 84), "c": (240, 214, 170), "r": (196, 84, 66), "g": (150, 178, 150)}
def panel(name, col, box=(0, 0, 1, 1), w=1130, cy=1290, rot=-1.5, hmax=1420, out=None):
    im = Image.open(I + name + ".jpg").convert("RGB"); iw, ih = im.size; im = im.crop((int(box[0] * iw), int(box[1] * ih), int(box[2] * iw), int(box[3] * ih)))
    if not name.startswith("rec_"): im = ImageOps.autocontrast(im, cutoff=.5)
    s = min(w / im.width, hmax / im.height); im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS); im = ImageOps.expand(im, 20, (250, 246, 236))
    a = np.asarray(im, np.float32); h0, w0 = a.shape[:2]; M = cv2.getRotationMatrix2D((w0 / 2, h0 / 2), rot, 1); M[0, 2] += W / 2 - w0 / 2; M[1, 2] += cy - h0 / 2
    p = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_CUBIC); m = cv2.warpAffine(np.ones((h0, w0), np.float32), M, (W, H)); pg = paper(len(name) * 7 + ord(name[-1]), C[col]); sh = cv2.GaussianBlur(np.roll(m, (26, 16), (0, 1)), (0, 0), 24)[..., None]
    pg = pg * (1 - .5 * sh); m = m[..., None]; save(pg * (1 - m) + p * m, "asis_s_" + (out or name))
if __name__ == "__main__":
    F = (0, 0, 1, 1)
    for a in [("p_albert", "a"), ("p_house", "c", F, 1200), ("p_albert_boat", "b"), ("p_albert_fish", "g", (0, 0, 1, .62)), ("ruth_studio", "a", (.05, .0, .95, .72)), ("f0322", "r", (.0, .0, .55, 1), 1200), ("p_ruth_cell", "b", (0, 0, 1, .7)), ("p_crowd_cam", "c", F, 1200), ("p_ruth_finger", "g"),
              ("p_house_door", "a", F, 1200), ("p_pair_ruth", "b", (.03, .02, .97, .97)), ("p_judd_studio", "a"), ("p_eyes_judd", "r", F, 1230), ("p_clinton", "b", F, 1230), ("p_haddon_face", "c"), ("p_yard", "c", F, 1130), ("p_gray_star", "b", (0, 0, 1, .75)),
              ("p_ruth_leaves", "a", (0, 0, 1, .75)), ("p_ruth_glare2", "c"), ("ruth_wide", "b", (.1, 0, .95, 1), 1200), ("p_gray_det", "r", (0, 0, 1, .8)), ("p_pair_judd", "a", (.03, .02, .97, .97)), ("p_ruth_chin", "b"), ("p_crowd_night", "c", (.05, 0, .6, 1), 1230), ("p_ruth_eyes", "a", F, 1230), ("p_judd_eyes", "b", F, 1230),
              ("rec_loose", "r", (.2, .36, .62, .64), 1230), ("rec_slip", "a", (.03, .40, .64, .72), 1230), ("rec_party", "r", (.04, .2, .86, .75), 1240), ("rec_ex90", "b", (0, .1, .66, .72), 1200)]: panel(*a, rot=[-1.6, 1.3, -1, 1.8][len(a[0]) % 4])
    for n, col, w in (("o_phone", "c", 900), ("o_chloro", "r", 560), ("o_glove", "a", 800)):                      # coloured catalogue objects on bright paper
        fg = cv2.imread(I + "c_" + n + ".fg.png", -1); ys, xs = np.nonzero(fg[..., 3] > 200); fg = fg[ys.min():ys.max(), xs.min():xs.max()]; s = min(w / fg.shape[1], 1250 / fg.shape[0]); fg = cv2.resize(fg, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)
        h, wd = fg.shape[:2]; m = np.zeros((H, W), np.float32); p = np.zeros((H, W, 3), np.float32); x, y = (W - wd) // 2, 1300 - h // 2; m[y:y + h, x:x + wd] = np.clip((fg[..., 3].astype(np.float32) - 150) / 105, 0, 1); p[y:y + h, x:x + wd] = fg[..., 2::-1]
        pg = paper(len(n), C[col]); sh = cv2.GaussianBlur(np.roll(m, (26, 16), (0, 1)), (0, 0), 24)[..., None]; m = m[..., None]; save(pg * (1 - .5 * sh) * (1 - m) + p * m, "asis_s_" + n)
