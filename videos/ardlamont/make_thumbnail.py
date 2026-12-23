"""Thumbnail: tools/thumbnail_case.py with a hand-drawn cut-out mask of Dr Bell (U2Net drops the dark coat, P80/P94)."""
import sys, numpy as np, cv2
sys.path.insert(0, "tools"); import thumbnail_case as t
P = [(20,1330),(40,1130),(90,990),(190,930),(400,850),(520,750),(560,730),(592,660),(588,560),(605,430),(640,310),(700,250),(790,212),(880,212),(990,235),(1080,290),(1130,350),(1138,400),(1112,470),(1118,560),(1092,625),(1078,720),(1066,775),(1020,790),(1024,820),(998,850),(985,875),(960,930),(935,958),(1000,970),(1080,1000),(1150,1070),(1250,1140),(1390,1220),(1500,1280),(1500,1420),(20,1420)]
X0, Y0, X1, Y1 = 20, 170, 1500, 1330
def mask(img):
    m = np.zeros(img.shape[:2], np.uint8); s = img.shape[1] / (X1 - X0)
    cv2.fillPoly(m, [np.array([((x - X0) * s, (y - Y0) * s) for x, y in P], np.int32)], 255)
    return cv2.GaussianBlur(m, (0, 0), 3).astype(np.float32) / 255
t.subject_mask = mask
im = cv2.imread("videos/ardlamont/assets/img/bell.jpg")[Y0:Y1, X0:X1]; cv2.imwrite("/tmp/bell_p.png", im)
out, scene, text = sys.argv[1:4]
sys.argv = ["x", out, "--portrait", "/tmp/bell_p.png", "--scene", scene, "--text", text, "--label", "ARDLAMONT · 1893", "--face-height", "1.0"] + sys.argv[4:]
t.main()
