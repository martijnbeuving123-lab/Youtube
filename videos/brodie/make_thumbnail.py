"""Thumbnail (tools/thumbnail_case.py): Brodie from Kay's etching over his own keys. The cut-out mask is computed on the wider crop
(U2Net keeps only the hat on a tight one) and then cropped to head and shoulders."""
import sys, cv2
sys.path.insert(0, "tools"); import thumbnail_case as t, motion
A = "videos/brodie/assets/img/"
im = cv2.imread(A + "meeting.jpg"); h, w = im.shape[:2]
big = cv2.GaussianBlur(im[int(.02*h):int(.50*h), int(.50*w):], (0, 0), 1.8); H, W = big.shape[:2]
m = motion.subject_mask(big); y0, y1, x1 = int(.13*H), int(.72*H), int(.93*W)
cv2.imwrite("/tmp/bh.png", big[y0:y1, :x1]); M = m[y0:y1, :x1]
t.subject_mask = lambda img: cv2.resize(M, (img.shape[1], img.shape[0]))
s = cv2.imread(A + "lantern_keys.jpg"); cv2.imwrite("/tmp/ks.png", cv2.convertScaleAbs(s, alpha=1.3, beta=20))
sys.argv = ["x", sys.argv[1], "--portrait", "/tmp/bh.png", "--scene", "/tmp/ks.png", "--text", "HE HAD|*YOUR KEYS*", "--label", "EDINBURGH · 1788", "--face-height", "0.98"]
t.main()
