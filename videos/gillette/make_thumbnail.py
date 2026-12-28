"""Thumbnail (real 1906-1911 material only): ~/kvenv/bin/python videos/gillette/make_thumbnail.py <variant> out.jpg
Portraits: Commons (PD). Racket: drawing of the exhibit, Evening World 1 Dec 1906. Scene: the real Big Moose Lake, LoC 1911."""
import sys, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "tools"); from motion import subject_mask
D = "videos/gillette/assets/img/"; W, H = 1280, 720; ANTON = "tools/fonts/Anton-Regular.ttf"
BODY = {"chester.jpg": [(95, 268), (62, 318), (0, 352), (0, 442), (309, 442), (309, 318), (262, 292), (226, 252), (180, 240)],
        "grace.jpg": [(97, 225), (84, 236), (40, 262), (28, 300), (0, 328), (0, 442), (308, 442), (308, 368), (288, 345), (210, 306), (206, 282), (196, 235)]}
def person(f, box, h, warm=(1.0, .955, .9), gamma=.88):
    p = cv2.imread(D + f); hh, ww = p.shape[:2]
    if f == "chester.jpg":  # the paper crease and the white scratch of the print
        k = np.zeros((hh, ww), "uint8"); cv2.line(k, (0, 349), (309, 353), 255, 5); cv2.rectangle(k, (240, 372), (262, 408), 255, -1); p = cv2.inpaint(p, k, 4, cv2.INPAINT_TELEA)
    m = subject_mask(cv2.resize(p, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)); m = cv2.resize(m, (ww*4, hh*4))
    m = np.clip((m-.4)/.3, 0, 1); q = np.zeros((hh*4, ww*4), "uint8"); cv2.fillPoly(q, [np.int32(BODY[f])*4], 255); m = np.maximum(m, cv2.GaussianBlur(q, (0, 0), 4).astype("float32")/255)
    p = cv2.resize(p, None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC); p = cv2.bilateralFilter(cv2.GaussianBlur(p, (0, 0), 3.2), 15, 24, 11); g = cv2.cvtColor(p, cv2.COLOR_BGR2GRAY).astype("float32")
    lo, hi = np.percentile(g[m > .5], [.5, 99.5]); g = np.clip((g-lo)/(hi-lo), 0, 1)**gamma*246
    y0, y1, x0, x1 = int(box[1]*hh*4), int(box[3]*hh*4), int(box[0]*ww*4), int(box[2]*ww*4); g, m = g[y0:y1, x0:x1], m[y0:y1, x0:x1]
    sz = (int(g.shape[1]*h/g.shape[0]), h); g = cv2.resize(g, sz, interpolation=cv2.INTER_AREA); m = cv2.GaussianBlur(cv2.erode(cv2.resize(m, sz), np.ones((3, 3), "uint8")), (0, 0), 1.4)
    rgb = np.stack([np.clip(g*c+8, 0, 255) for c in warm], -1).astype("uint8")
    return Image.fromarray(rgb).filter(ImageFilter.UnsharpMask(3, 90, 2)), Image.fromarray((np.clip(m, 0, 1)*255).astype("uint8"))
def scene(f, box, tint=(.72, .93, 1.1), gain=1.0):
    im = Image.open(D + f).convert("L"); w, h = im.size; im = im.crop((int(box[0]*w), int(box[1]*h), int(box[2]*w), int(box[3]*h)))
    s = max(W/im.width, H/im.height); im = im.resize((int(im.width*s)+1, int(im.height*s)+1), Image.LANCZOS); im = im.crop(((im.width-W)//2, (im.height-H)//2, (im.width-W)//2+W, (im.height-H)//2+H))
    g = np.asarray(im, "float32"); return Image.fromarray(np.stack([np.clip(g*c*gain+12, 0, 255) for c in tint], -1).astype("uint8"))
def racket(size, angle, paper=(236, 196, 138)):
    im = cv2.imread(D + "racket_ink.jpg", 0); g = cv2.GaussianBlur(im, (0, 0), 1.0); ink = (g < 150).astype("uint8")
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)); c = cv2.morphologyEx(cv2.copyMakeBorder(ink, 30, 30, 30, 30, cv2.BORDER_CONSTANT), cv2.MORPH_CLOSE, k)
    n, lb, st, _ = cv2.connectedComponentsWithStats(c); c = (lb == 1+np.argmax(st[1:, 4])).astype("uint8"); f = c.copy(); cv2.floodFill(f, None, (0, 0), 2); m = (f != 2).astype("uint8")[30:-30, 30:-30]
    a = np.clip((g.astype("float32")-60)/130, 0, 1)[..., None]; col = np.array(paper, "float32")*a + np.array([40, 22, 12], "float32")*(1-a)
    o = Image.merge("RGBA", (*Image.fromarray(col.astype("uint8")).split(), Image.fromarray(m*255))); s = size/max(o.size); o = o.resize((int(o.width*s), int(o.height*s)), Image.LANCZOS)
    return o.rotate(angle, expand=True, resample=Image.BICUBIC)
def shadow(cv, a, xy, off=(10, 14), blur=14, k=.6):
    sh = Image.new("L", cv.size, 0); sh.paste(a, (xy[0]+off[0], xy[1]+off[1])); sh = sh.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v*k)); cv.paste((8, 12, 20), (0, 0), sh)
def put(cv, im, a, xy, **k): shadow(cv, a, xy, **k); cv.paste(im, xy, a)
def text(cv, lines, x, y, size, anchor="la"):
    import re
    d = ImageDraw.Draw(cv); f = ImageFont.truetype(ANTON, size)
    for l, _ in lines:
        parts = [q for q in re.findall(r"\*[^*]+\*|[^*]+", l)]; w = sum(d.textlength(q.strip("*"), font=f) for q in parts); xx = x-w/2 if anchor[0] == "m" else x
        for q in parts: d.text((xx, y), q.strip("*"), font=f, fill=YEL if q[0] == "*" else WHITE, stroke_width=max(7, size//14), stroke_fill=(10, 10, 14)); xx += d.textlength(q.strip("*"), font=f)
        y += int(size*1.14)
WHITE, YEL, RED = (255, 255, 255), (255, 222, 40), (240, 40, 36)
LAKE = ("g2007661119.jpg", (.67, .335, .925, .80))
def obj(w, ang=0):
    o = Image.open(D+"object.png"); o = o.resize((w, int(o.height*w/o.width)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2)); return o.rotate(ang, expand=True, resample=Image.BICUBIC)
def main(v, out):
    warm = dict(warm=(1.04, .95, .84), gamma=.80)
    if v == "a":      # a real rowing boat (LoC, about 1900) with the packed suitcase in it, and his face
        cv = scene("rowboat_scan.png", (.03, .42, .80, 1.0), tint=(.70, .92, 1.12), gain=1.10); M = lambda P, r: (lambda i: (ImageDraw.Draw(i).polygon(P, fill=255), i.filter(ImageFilter.GaussianBlur(r)))[1])(Image.new("L", cv.size, 0))
        boat = M([(150, 455), (195, 405), (260, 362), (360, 342), (475, 346), (560, 388), (1150, 725), (372, 725), (300, 640), (228, 572), (156, 462)], 2); far = cv.filter(ImageFilter.GaussianBlur(7)); fa = np.asarray(far, "float32"); far = Image.fromarray((fa*.72+np.array([70, 98, 122])*.36).clip(0, 255).astype("uint8"))
        bt = np.asarray(cv, "float32"); bt = Image.fromarray(((bt-120)*1.18+118).clip(0, 255).astype("uint8")); wood = Image.fromarray((np.asarray(bt, "float32")*np.array([1.42, 1.06, .74])).clip(0, 255).astype("uint8")); cv = Image.composite(wood, far, boat); clean = cv.copy()
        p, m = person("chester.jpg", (0, 0, 1, 1), 880, **warm); put(cv, p, m, (W-p.width+84, -52), off=(-18, 10), blur=26, k=.7)
        o = obj(545, 8); sh = Image.new("L", cv.size, 0); ImageDraw.Draw(sh).polygon([(330, 560), (800, 480), (900, 610), (420, 690)], fill=190); cv.paste((10, 14, 20), (0, 0), sh.filter(ImageFilter.GaussianBlur(24))); put(cv, o.convert("RGB"), o.split()[3], (286, 186), off=(12, 22), blur=16, k=.7)
        cv.paste(clean, (0, 0), M([(148, 452), (214, 450), (330, 512), (470, 588), (600, 655), (720, 724), (372, 724), (300, 640), (228, 572)], 1.5))
        text(cv, [("FOR A *BOAT RIDE?*", 0)], 34, 4, 122); n = np.random.default_rng(1).normal(0, 4, (H, W, 1)); cv = Image.fromarray((np.asarray(cv, "float32")+n).clip(0, 255).astype("uint8"))
    if v == "b":      # both of them, the suitcase in the middle
        cv = scene(*LAKE, tint=(.76, .95, 1.08)); p, m = person("grace.jpg", (0, 0, 1, 1), 742, **warm); put(cv, p, m, (-90, -14)); q, n = person("chester.jpg", (0, 0, 1, 1), 760, **warm); put(cv, q, n, (W-q.width+80, -20))
        o = obj(520, 3); put(cv, o.convert("RGB"), o.split()[3], (W//2-o.width//2, 300), off=(8, 18)); text(cv, [("WHOSE IDEA?", 0)], W//2, 20, 110, "ma")
    if v == "c":      # the real hotel with its guests, the suitcase, his face
        cv = scene("glen1.jpg", (.13, .02, .37, .86), tint=(1.0, .96, .88), gain=1.05); p, m = person("chester.jpg", (0, 0, 1, 1), 800, **warm); put(cv, p, m, (W-p.width+18, -34))
        o = obj(640, 3); put(cv, o.convert("RGB"), o.split()[3], (24, 220), off=(8, 22)); text(cv, [("FOR A *BOAT RIDE?*", 0)], 36, 14, 122)
    cv.save(out, quality=94)
if __name__ == "__main__": main(sys.argv[1], sys.argv[2])
