"""Thumbnail (tools/thumbnail_case.py): Lamson from the trial volume's drawing, cut out with a hand-drawn mask (U2Net drops the dark hair and coat, P94),
over the chemist's window that refused him. Usage: python make_thumbnail.py out.jpg "LINE|*RED*" "LABEL" [scene]"""
import sys, cv2, numpy as np
sys.path.insert(0, "tools"); import thumbnail_case as t
im = cv2.imread("videos/lamson/assets/img/lamson.jpg", 0)[60:1300, 130:1284].astype("float32")
lo, hi = np.percentile(im, [.5, 99.5]); im = np.clip((im - lo) / (hi - lo), 0, 1) ** .62 * 255
P = [(335,190),(345,165),(390,122),(470,112),(560,118),(640,118),(715,128),(760,165),(790,215),(798,290),(800,380),(775,470),(745,540),(745,600),(765,655),(808,715),(860,800),(900,870),(935,960),(960,1080),(980,1240),
     (120,1240),(200,1120),(280,1000),(340,900),(375,850),(388,800),(350,770),(315,740),(296,690),(300,620),(290,590),(300,555),(312,535),(295,512),(262,502),(262,488),(290,430),(302,408),(280,370),(280,340),(300,270),(335,210)]
m = np.zeros(im.shape, "uint8"); cv2.fillPoly(m, [np.array(P)], 255); m = cv2.GaussianBlur(m, (0, 0), 2.2).astype("float32") / 255
im = cv2.GaussianBlur(im, (0, 0), 1.1)[70:1090, 150:1080]; m = m[70:1090, 150:1080]
cv2.imwrite("/tmp/lm.png", cv2.merge([im] * 3))
t.subject_mask = lambda g: cv2.resize(m, (g.shape[1], g.shape[0]))
sc = cv2.imread(sys.argv[4] if len(sys.argv) > 4 else "videos/lamson/assets/img/bell_window.jpg"); cv2.imwrite("/tmp/ls.png", cv2.convertScaleAbs(sc, alpha=1.15, beta=22))
sys.argv = ["x", sys.argv[1], "--portrait", "/tmp/lm.png", "--scene", "/tmp/ls.png", "--text", sys.argv[2], "--label", sys.argv[3], "--face-height", "1.0"]
t.main()
