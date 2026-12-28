"""Thumbnail (real 1906-1911 material only): ~/kvenv/bin/python videos/gillette/make_thumbnail.py <variant> out.jpg
Portraits: Commons (PD). Racket: drawing of the exhibit, Evening World 1 Dec 1906. Scene: the real Big Moose Lake, LoC 1911."""
import sys, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "tools"); from motion import subject_mask
D = "videos/gillette/assets/img/"; W, H = 1280, 720; ANTON = "tools/fonts/Anton-Regular.ttf"
BODY = {"chester.jpg": [(95, 268), (62, 318), (0, 352), (0, 442), (309, 442), (309, 318), (262, 292), (226, 252), (180, 240)],
        "grace.jpg": [(97, 225), (84, 236), (40, 262), (28, 300), (0, 328), (0, 442), (308, 442), (308, 368), (288, 345), (210, 306), (206, 282), (196, 235)]}
def person(f, box, h, warm=(1.0, .955, .9), gamma=.88):
    p = cv2.imread(D + f); hh, ww = p.shape[:2]; m = subject_mask(cv2.resize(p, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)); m = cv2.resize(m, (ww*4, hh*4))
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
    d = ImageDraw.Draw(cv); f = ImageFont.truetype(ANTON, size)
    for l, c in lines:
        d.text((x, y), l, font=f, fill=c, stroke_width=max(6, size//16), stroke_fill=(12, 12, 16), anchor=anchor); y += int(size*1.14)
WHITE, YEL, RED = (255, 255, 255), (255, 222, 40), (240, 40, 36)
LAKE = ("g2007661119.jpg", (.665, .335, .93, .835))
def main(v, out):
    if v == "a":      # his face, the racket across the lake
        cv = scene(*LAKE, tint=(.78, .95, 1.08), gain=1.02); p, m = person("chester.jpg", (0, 0, 1, 1), 790); put(cv, p, m, (W-p.width+10, -30), off=(-14, 8))
        r = racket(760, 12); put(cv, r.convert("RGB"), r.split()[3], (-20, 10)); text(cv, [("WHY THIS?", YEL)], 44, 556, 132)
    if v == "b":      # the two of them, the racket between, the lake behind
        cv = scene(*LAKE, tint=(.8, .95, 1.05)); p, m = person("grace.jpg", (0, 0, 1, 1), 742); put(cv, p, m, (-60, -14))
        q, n = person("chester.jpg", (0, 0, 1, 1), 760); put(cv, q, n, (W-q.width+20, -20)); r = racket(700, 62); put(cv, r.convert("RGB"), r.split()[3], (W//2-r.width//2+5, 40))
        text(cv, [("ONLY HE PACKED", YEL)], W//2-10, 575, 112, "ma")
    if v == "c":      # the real hotel, his face, the racket in front of him
        cv = scene("glen1.jpg", (.13, .02, .37, .86), tint=(1.0, .97, .9), gain=1.05); p, m = person("chester.jpg", (0, 0, 1, 1), 780); put(cv, p, m, (W-p.width+10, -30))
        r = racket(800, 75); put(cv, r.convert("RGB"), r.split()[3], (90, -10)); text(cv, [("A RACKET?", WHITE)], 44, 560, 130)
    cv.save(out, quality=93)
if __name__ == "__main__": main(sys.argv[1], sys.argv[2])
