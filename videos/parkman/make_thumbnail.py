"""Thumbnail: the 1850 engraving of George Parkman, cut out along its own outline, over a real scene; nothing generated.
~/kvenv/bin/python videos/parkman/make_thumbnail.py out.jpg "HIS TEETH|*TOLD*" "LABEL" park|web scene"""
import sys, cv2, numpy as np
sys.path.insert(0, "tools"); import thumbnail_case as t
D = "videos/parkman/assets/img/"
who = sys.argv[4]; src, (x0, y0, x1, y1) = {"park": ("park_top.jpg", (.08, 0, .92, 1)), "web": ("web_a.jpg", (0, 0, 1, .82))}[who]
im = cv2.imread(D + src, 0); h, w = im.shape; im = im[int(y0*h):int(y1*h), int(x0*w):int(x1*w)]; h, w = im.shape
g = cv2.GaussianBlur(im, (0, 0), 1.2); bg = np.percentile(g, 92); ink = (g < bg - (38 if who == "park" else 60)).astype("uint8")
ink = cv2.morphologyEx(ink, cv2.MORPH_OPEN, np.ones((3, 3), "uint8")) if who == "park" else ink
k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19)); c = cv2.morphologyEx(ink, cv2.MORPH_CLOSE, k); c[-4:] = c[-8:-4]
n, lb, st, _ = cv2.connectedComponentsWithStats(c); c = (lb == 1 + np.argmax(st[1:, 4])).astype("uint8")
pad = cv2.copyMakeBorder(c, 20, 0, 20, 20, cv2.BORDER_CONSTANT, value=0); pad = np.vstack([pad, np.ones((4, pad.shape[1]), "uint8")])
f = pad.copy(); cv2.floodFill(f, None, (0, 0), 2); m = (f != 2).astype("uint8")[20:20+h, 20:20+w]
if who == "web":  # drop the engraver's background hatching: below the jaw only the coat counts
    q = np.zeros((h, w), "uint8"); P = [(-5,-5),(905,-5),(905,440),(660,440),(590,530),(690,632),(765,705),(822,790),(845,900),(848,965),(178,965),(186,860),(150,800),(62,775),(35,765),(100,682),(185,632),(245,505),(262,474),(200,440),(-5,440)]
    cv2.fillPoly(q, [np.int32([(x / 900 * w, y / 957 * h) for x, y in P])], 1); m = m * q
m = cv2.erode(m, np.ones((3, 3), "uint8")); m = cv2.GaussianBlur(m.astype("float32"), (0, 0), 1.6)
lo, hi = np.percentile(im, [1, 85]); im = np.clip((im.astype("float32") - lo) / (hi - lo), 0, 1) ** .9 * 250
cv2.imwrite("/tmp/pk.png", cv2.merge([im] * 3)); cv2.imwrite("/tmp/pm.png", m * 255)
t.subject_mask = lambda g: cv2.resize(m, (g.shape[1], g.shape[0]))
sc = cv2.imread(D + sys.argv[5] + ".jpg"); cv2.imwrite("/tmp/ps.png", cv2.convertScaleAbs(sc, alpha=.8, beta=-15))
A = sys.argv; sys.argv = ["x", sys.argv[1], "--portrait", "/tmp/pk.png", "--scene", "/tmp/ps.png", "--text", sys.argv[2], "--label", sys.argv[3], "--face-height", sys.argv[7] if len(sys.argv) > 7 else "1.1"] + (["--inset", D + sys.argv[6] + ".jpg"] if len(sys.argv) > 6 and sys.argv[6] else [])
t.main()
