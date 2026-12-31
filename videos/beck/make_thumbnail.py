"""Thumbnail: one face made of two real police photographs, Beck left and "John Smith" right, joined at a torn edge (a juxtaposition, nothing generated).
Usage: ~/kvenv/bin/python videos/beck/make_thumbnail.py out.jpg "WRONG|*MAN*" "LABEL" [scene]"""
import sys, cv2, numpy as np
sys.path.insert(0, "tools"); import thumbnail_case as t
D = "videos/beck/assets/img/"
def prep(p, s, ax, ay, W=900, H=1080, cx=450, cy=360):
    im = cv2.imread(D + p, 0).astype("float32"); lo, hi = np.percentile(im, [.5, 99.5]); im = (np.clip((im - lo) / (hi - lo), 0, 1) ** .9 * 255)
    M = np.float32([[s, 0, cx - ax * s], [0, s, cy - ay * s]])
    im = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    m = np.zeros((H, W), "uint8"); cv2.fillPoly(m, [np.int32([[(x - ax) * s + cx, (y - ay) * s + cy] for x, y in P[p]])], 255)
    return im, cv2.GaussianBlur(m, (0, 0), 3).astype("float32") / 255
P = {"beck04.jpg": [(500,36),(435,42),(330,45),(300,80),(230,105),(200,140),(188,190),(195,300),(173,325),(176,380),(195,440),(215,480),(245,488),(290,560),(270,592),(240,640),(200,672),(100,722),(-60,775),(-60,1132),(500,1132)],
     "wyatt04.jpg": [(300,122),(398,124),(470,137),(520,167),(560,222),(588,292),(597,390),(618,386),(628,410),(624,460),(605,540),(612,550),(600,562),(598,612),(640,652),(700,692),(800,742),(960,810),(960,1193),(300,1193)]}
A, ma = prep("beck04.jpg", 1.42, 432, 292); B, mb = prep("wyatt04.jpg", 1.42 * .82, 398, 415)
B = np.clip(B * .92, 0, 255)
rng = np.random.default_rng(5); k = np.cumsum(rng.normal(0, 2.2, A.shape[0])); k = cv2.GaussianBlur(k.reshape(-1, 1), (1, 41), 0)[:, 0]; k = k - np.linspace(k[0], k[-1], len(k)); edge = 450 + k
xx = np.arange(A.shape[1])[None]; L = np.clip(edge[:, None] - xx, 0, 1); im = A * L + B * (1 - L); m = ma * L + mb * (1 - L)
line = np.abs(xx - edge[:, None]) < 5; im = np.where(line & (m > .3), 252, im)
im, m = im[60:1000, 40:860], m[60:1000, 40:860]
cv2.imwrite("/tmp/bk.png", cv2.merge([im] * 3)); cv2.imwrite("/tmp/bm.png", m * 255)
t.subject_mask = lambda g: cv2.resize(m.astype("float32"), (g.shape[1], g.shape[0]))
sc = cv2.imread(sys.argv[4] if len(sys.argv) > 4 else D + "bailey_out_w.jpg"); cv2.imwrite("/tmp/bs.png", cv2.convertScaleAbs(sc, alpha=.95, beta=-10))
sys.argv = ["x", sys.argv[1], "--portrait", "/tmp/bk.png", "--scene", "/tmp/bs.png", "--text", sys.argv[2], "--label", sys.argv[3], "--face-height", "1.12"]
t.main()
