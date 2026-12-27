"""Thumbnail: tools/thumbnail_case.py with a hand-drawn cut-out mask (U2Net drops the dark suit, P80)."""
import sys, numpy as np, cv2
sys.path.insert(0, "tools"); import thumbnail_case as t
P = [(640,250),(638,170),(665,100),(720,55),(790,40),(870,42),(930,72),(975,90),(1000,150),(1006,265),(1035,262),(1046,300),(1030,370),(985,405),(972,470),(985,540),(1060,600),(1180,650),(1290,720),(1370,830),(1420,960),(1450,1100),(1450,1140),(60,1140),(110,1040),(180,900),(290,740),(375,650),(500,630),(600,600),(680,555),(676,490),(655,415),(630,390),(610,300),(618,278)]
X0, Y0, X1, Y1 = 60, 0, 1470, 1080
def mask(img):
    m = np.zeros(img.shape[:2], np.uint8); s = img.shape[1] / (X1 - X0)
    cv2.fillPoly(m, [np.array([((x - X0) * s, (y - Y0) * s) for x, y in P], np.int32)], 255)
    return cv2.GaussianBlur(m, (0, 0), 3).astype(np.float32) / 255
t.subject_mask = mask
im = cv2.imread("videos/slater/assets/img/slater.jpg")[Y0:Y1, X0:X1]; cv2.imwrite("/tmp/slater_p.png", im)
out, scene, text = sys.argv[1:4]
sys.argv = ["x", out, "--portrait", "/tmp/slater_p.png", "--scene", scene, "--text", text, "--label", "GLASGOW · 1908", "--face-height", "1.0"] + sys.argv[4:]
t.main()
