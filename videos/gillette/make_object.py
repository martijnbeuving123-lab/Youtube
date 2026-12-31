"""Thumbnail object from two real photographs (LoC): a 1909 suitcase and a 1915 racket, cut out, toned, and strapped together as the witnesses described.
Illustrative objects, not the exhibits. The racket's washed-out upper half is a mirror of its lower half. -> assets/img/object.png"""
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFilter
D = "videos/gillette/assets/img/"; Q = 4
def tone(g, c0, c1, c2):
    g = np.clip(g, 0, 1)[..., None]; a, b, c = (np.array(x, "float32") for x in (c0, c1, c2)); return np.where(g < .5, a+(b-a)*g*2, b+(c-b)*(g-.5)*2).astype("uint8")
def smooth(p, n=14):  # Catmull-Rom through the points
    p = np.array(p, "float32"); o = []
    for i in range(len(p)-1):
        a, b, c, d = p[max(i-1, 0)], p[i], p[i+1], p[min(i+2, len(p)-1)]
        for t in np.linspace(0, 1, n, endpoint=False): o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return [tuple(x) for x in o]+[tuple(p[-1])]
def mask(sz, polys): im = Image.new("L", sz, 0); d = ImageDraw.Draw(im); [d.polygon(p, fill=v) for p, v in polys]; return im.filter(ImageFilter.GaussianBlur(1.6))
# suitcase
b = (1040, 2480, 2200, 3440); s = Image.open(D+"suitcase_scan.png").crop(b); P = [(1138,2645),(1290,2646),(1300,2632),(1365,2632),(1368,2647),(1900,2655),(1990,2658),(2136,2684),(2140,2760),(2128,3000),(2108,3250),(2104,3330),(2094,3396),(2070,3399),(1890,3394),(1700,3377),(1330,3344),(1240,3334),(1090,3315),(1092,3250),(1115,3000),(1130,2800)]
m = mask(s.size, [([(x-b[0], y-b[1]) for x, y in P], 255)]); g = np.asarray(s.filter(ImageFilter.GaussianBlur(1.5)), "float32"); q = g[np.asarray(m) > 128]; lo, hi = np.percentile(q, [1, 99.3]); g = np.clip((g-lo)/(hi-lo), 0, 1)**.72
case = Image.fromarray(tone(g, (46, 24, 12), (176, 104, 52), (255, 232, 190))); case.putalpha(m); d = ImageDraw.Draw(case)

def leather(sz, base, seed):  # straps and handle use the photographed leather itself, darkened
    t = Image.fromarray(tone(np.clip(g[180:180+sz[1] % 560 or 1, 120:120+sz[0] % 700 or 1], 0, 1), *base)); return t.resize(sz, Image.BICUBIC)
hm = Image.new("L", case.size, 0); hd = ImageDraw.Draw(hm); hd.arc((500, 84, 690, 300), 184, 356, fill=255, width=27); hm = hm.filter(ImageFilter.GaussianBlur(1.6)); tex = Image.fromarray(tone(np.clip(np.roll(g, 90, 0)*.85, 0, 1), (22, 11, 6), (84, 46, 24), (190, 140, 96)))
yy0 = np.clip((np.arange(case.height)-84)/110, 0, 1)[:, None, None]; tex = Image.fromarray((np.asarray(tex)*(1.15-.65*yy0)).clip(0, 255).astype("uint8")); case.paste(tex, (0, 0), hm)
# racket: lower half, mirrored
Y = 1094; bx = (3480, Y, 4900, 1400); r = Image.open(D+"racket_scan.png").crop(bx); sh = lambda p: [(x-bx[0], y-bx[1]) for x, y in p]
low = [(3506,Y),(3506,1137),(3930,1138),(4000,1136),(4060,1156),(4115,1198),(4160,1250),(4230,1300),(4320,1348),(4420,1371),(4520,1375),(4620,1364),(4700,1335),(4770,1288),(4820,1230),(4850,1160),(4862,Y)]
throat = [(4004,Y),(4008,1106),(4060,1124),(4105,1158),(4138,1186),(4156,1160),(4154,Y)]; bed = [(4166,Y),(4170,1172),(4205,1222),(4265,1272),(4345,1312),(4425,1331),(4520,1333),(4615,1318),(4695,1288),(4755,1238),(4796,1178),(4812,Y)]
g = np.asarray(r, "float32"); body = np.asarray(mask(r.size, [(sh(low[:2]+smooth(low[2:])), 255), (sh(smooth(throat)), 0), (sh(smooth(bed)), 0)]), "float32")/255; bedm = np.asarray(mask(r.size, [(sh(smooth(bed)), 255)]), "float32")/255
loc = cv2.GaussianBlur(g, (0, 0), 22); strg = np.clip((g-loc-2)/26, 0, 1); al = np.clip(body+bedm*strg*.95, 0, 1); wood = np.clip((cv2.GaussianBlur(g, (0, 0), 3)-90)/165, 0, 1)
yy = np.arange(g.shape[0], dtype="float32")[:, None]/281; wood = np.clip(.30+.62*wood-.28*yy**2, 0, 1); col = tone(wood, (92, 48, 18), (226, 164, 88), (255, 240, 206)).astype("float32"); xs = np.arange(g.shape[1]); hand = (xs < 330)[None, :, None]
col = np.where(hand, col*np.array([.55, .42, .36]), col); col = np.where((bedm > .5)[..., None], np.array([255, 246, 222], "float32"), col); h = np.dstack([col, al*255]).astype("uint8"); full = np.vstack([np.clip(h[::-1].astype("float32")*np.array([1.06, 1.06, 1.06, 1]), 0, 255).astype("uint8")[:-1], h]); rk = Image.fromarray(full, "RGBA")
rk = rk.resize((int(rk.width*.90), int(rk.height*.90)), Image.LANCZOS).rotate(24, expand=True, resample=Image.BICUBIC)
cv = Image.new("RGBA", (1500, 1240), (0, 0, 0, 0)); cv.alpha_composite(case, (150, 230)); at = (110, 200)
sd = Image.new("L", cv.size, 0); sd.paste(rk.split()[3], (at[0]+12, at[1]+20)); sd = sd.filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(v*.62)); cm = Image.new("L", cv.size, 0); cm.paste(case.split()[3], (150, 230)); sd = Image.fromarray(np.minimum(np.asarray(sd), np.asarray(cm))); cv.paste((20, 9, 4, 255), (0, 0), sd); cv.alpha_composite(rk, at)
G = np.clip(np.roll(g, 200, 1), 0, 1); st = Image.fromarray(tone(G*.8, (20, 10, 5), (74, 40, 20), (176, 124, 82))).resize((1500, 1240))  # straps: photographed leather, shaded, with a shadow
for x0, x1, y0, y1 in ((455, 433, 398, 1086), (850, 826, 402, 1121)):
    sm = Image.new("L", cv.size, 0); ImageDraw.Draw(sm).polygon([(x0, y0), (x0+46, y0+1), (x1+46, y1+3), (x1, y1)], fill=255); ds = Image.fromarray(np.minimum(np.asarray(sm.transform(sm.size, Image.AFFINE, (1, 0, -10, 0, 1, -6)).filter(ImageFilter.GaussianBlur(7))), np.asarray(cv.split()[3]))).point(lambda v: int(v*.6)); cv.paste((14, 6, 2, 255), (0, 0), ds)
    X = np.arange(1500)[None, :].repeat(1240, 0); Yy = np.arange(1240)[:, None]; u = (X-(x0+(x1-x0)*(Yy-y0)/(y1-y0)))/46; sh_ = (.55+.75*np.exp(-((u-.42)/.30)**2)); ln = (np.abs(u-.12) < .03) | (np.abs(u-.88) < .03); a_ = np.asarray(st, "float32")*sh_[..., None]; a_[ln] = a_[ln]*.6+np.array([120, 84, 52])*.4
    cv.paste(Image.fromarray(a_.clip(0, 255).astype("uint8")), (0, 0), sm.filter(ImageFilter.GaussianBlur(1.1)))
cv.crop(cv.getbbox()).save(D+"object.png")
