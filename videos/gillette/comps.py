"""Own moving plates: newspaper close-ups with a marker sweep, headline and sketch moves, and our diagrams. -> assets/comp/*.mp4
~/kvenv/bin/python videos/gillette/comps.py [name ...]"""
import cv2, json, os, subprocess, sys, numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw, ImageFont
V = os.path.dirname(os.path.abspath(__file__)); I = V+"/assets/img/"; O = V+"/assets/comp/"; os.makedirs(O, exist_ok=True); W, H, FPS = 1920, 1080, 25; T = 11.0
R = os.path.join(V, "../../tools/fonts/"); LIB = "/usr/share/fonts/truetype/liberation/"
F = lambda n, s: ImageFont.truetype(R+{"a": "Anton-Regular.ttf", "b": "BebasNeue-Regular.ttf"}[n] if n in "ab" else LIB+{"s": "LiberationSerif-Regular.ttf", "i": "LiberationSerif-Italic.ttf", "S": "LiberationSerif-Bold.ttf"}[n], s)
PAPER, INK, RED, BLUE = (236, 226, 202), (38, 30, 24), (186, 34, 30), (38, 78, 120)
ease = lambda x: 0 if x <= 0 else 1 if x >= 1 else x*x*(3-2*x)
def out(name, frame, t=T):
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", O+name+".mp4"], stdin=subprocess.PIPE)
    for k in range(int(t*FPS)): p.stdin.write(frame(k/FPS).tobytes())
    p.stdin.close(); p.wait()
def move(im, t, z0, z1, c0, c1, tt=T):
    e = ease(t/tt)*.6+t/tt*.4; z = z0+(z1-z0)*e; h, w = im.shape[:2]; s = max(W/w, H/h)*z; cx = (c0[0]+(c1[0]-c0[0])*e)*w; cy = (c0[1]+(c1[1]-c0[1])*e)*h
    cx = np.clip(cx, W/2/s, w-W/2/s); cy = np.clip(cy, H/2/s, h-H/2/s)
    return cv2.warpAffine(im, np.float32([[s, 0, W/2-cx*s], [0, s, H/2-cy*s]]), (W, H), flags=cv2.INTER_LINEAR if s >= 1 else cv2.INTER_AREA)
VIG = None
def vig(f):
    global VIG
    if VIG is None:
        y, x = np.mgrid[0:H, 0:W].astype("float32"); r = ((x-W/2)/(W/2))**2+((y-H/2)/(H/2))**2; VIG = np.clip(1.04-.17*r, .6, 1)[..., None]
    return (f*VIG).astype("uint8")
def news(n):
    im = np.asarray(Image.open(I+n+".jpg").convert("RGB")); bx = json.load(open(f"{V}/assets/marks/{n}.json")); lines = []
    for b in bx:
        if lines and abs(lines[-1][1]-b[1]) < 45 and b[0] > lines[-1][0]: l = lines[-1]; l[2] = b[2]; l[1] = min(l[1], b[1]); l[3] = max(l[3], b[3])
        else: lines.append(list(b))
    cx, cy = (np.mean([(l[0]+l[2])/2 for l in lines])/W, np.mean([(l[1]+l[3])/2 for l in lines])/H) if lines else (.5, .5)
    def fr(t):
        a = im
        if lines:
            a = im.copy(); k = (t-.7)/.45
            for l in lines:
                e = ease(k); k -= 1
                if e > 0:
                    x0, y0, x1, y1 = int(max(0, l[0])), int(max(0, l[1])), int(l[0]+(l[2]-l[0])*e), int(l[3]); r = a[y0:y1, x0:x1].astype("float32"); a[y0:y1, x0:x1] = (r*np.array([1, .87, .25], "float32")).astype("uint8")
        return vig(move(a, t, 1.02, 1.16 if lines else 1.08, (.5, .5), (.5+(cx-.5)*.8, .5+(cy-.5)*.8)))
    out(n, fr)
def plate(n, box=None):  # printed sketches and headlines, warm paper
    g = np.asarray(Image.open(I+n+".jpg").convert("L"), "float32")/255; a = (np.array(INK)*(1-g[..., None])+np.array([244, 235, 212])*g[..., None]).astype("uint8"); h, w = a.shape[:2]
    if w/h < 1.5 or w/h > 2.1:
        cw, ch = (int(h*16/9), h) if w/h < 1.5 else (w, int(w*9/16)); c = np.full((ch, cw, 3), (222, 211, 186), "uint8"); y, x = (ch-h)//2, (cw-w)//2; c[y:y+h, x:x+w] = a; a = c
    q = sum(map(ord, n)) % 3; c = [((.5, .5), (.5, .45)), ((.42, .5), (.56, .5)), ((.56, .5), (.44, .5))][q]; out(n, lambda t: vig(move(a, t, 1.03 if q == 0 else 1.10, 1.15 if q == 0 else 1.12, *c)))
def base(title, foot="our own diagram · from the trial reports in The Sun, 1906"):
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im); d.text((110, 70), title, font=F("b", 84), fill=INK); d.line((110, 168, W-110, 168), fill=RED, width=5); d.text((110, H-78), foot, font=F("i", 32), fill=(110, 96, 78)); return im
def lerp(a, b, e): return tuple(int(x+(y-x)*e) for x, y in zip(a, b))
def route():
    P = [("Cortland", 42.60, -76.18, "l"), ("Utica", 43.10, -75.23, "l"), ("Tupper Lake", 44.22, -74.46, "r"), ("Big Moose Lake", 43.82, -74.86, "l"), ("Eagle Bay", 43.74, -74.80, "r")]
    X = lambda lo: int(260+(lo+76.6)*560); Y = lambda la: int(960-(la-42.45)*425); b = base("MONDAY 9 TO WEDNESDAY 11 JULY 1906", "our own map · distances to scale, roads and railways not drawn")
    def fr(t):
        im = b.copy(); d = ImageDraw.Draw(im); k = (t-.4)/1.3
        for i in range(4):
            e = ease(k-i*1.15); (n0, a0, o0, _), (n1, a1, o1, _) = P[i], P[i+1]; p, q = (X(o0), Y(a0)), (X(o1), Y(a1))
            if e > 0: d.line((*p, p[0]+(q[0]-p[0])*e, p[1]+(q[1]-p[1])*e), fill=RED if i == 3 else INK, width=9)
        for i, (n, a, o, s) in enumerate(P):
            if k-(i-1)*1.15 > .9 or i == 0:
                x, y = X(o), Y(a); d.ellipse((x-14, y-14, x+14, y+14), fill=RED if i > 2 else INK); d.text((x+(30 if s == "r" else -30), y), n, font=F("S", 50 if i == 3 else 42), fill=RED if i == 3 else INK, anchor="lm" if s == "r" else "rm")
        for i, l in enumerate(["Night 1 · Utica · a false name", "Night 2 · Tupper Lake · a false name", "Day 3 · Big Moose · Carl Graham", "Night 3 · the Arrowhead Inn · Chester Gillette"]):
            if t > 1.5+i*1.4: d.text((1130, 640+i*66), l, font=F("s", 38), fill=RED if i == 3 else INK)
        return np.asarray(im)
    out("d_route", fr)
def luggage():
    b = base("WHAT WENT INTO THE BOAT?"); A = ["his hat", "his overcoat", "his camera", "his umbrella", "his suitcase", "his tennis racket"]
    d = ImageDraw.Draw(b); d.text((150, 210), "HIS", font=F("a", 72), fill=BLUE); d.text((1080, 210), "HERS", font=F("a", 72), fill=RED); d.line((960, 220, 960, 960), fill=(170, 154, 128), width=3)
    def fr(t):
        im = b.copy(); d = ImageDraw.Draw(im)
        for i, l in enumerate(A):
            if t > .4+i*.55: d.text((150, 330+i*100), l, font=F("S", 62), fill=INK); d.text((760, 330+i*100), "taken", font=F("i", 48), fill=BLUE)
        if t > 4.2: d.text((1080, 330), "her hat", font=F("S", 62), fill=INK)
        if t > 5.0: d.text((1420, 336), "left on the rack", font=F("i", 48), fill=RED)
        if t > 6.0: d.text((1080, 430), "her trunk", font=F("S", 62), fill=INK); d.text((1420, 436), "sent on by rail", font=F("i", 48), fill=RED)
        return np.asarray(im)
    out("d_luggage", fr)
def timeline(name="d_time"):
    b = base("WEDNESDAY 11 JULY 1906 · THE AFTERNOON", "our own diagram, not to scale · from the trial reports in The Sun, 22 and 23 November 1906")
    E = [(300, "3.00", ["Gillette, to the under sheriff:", "suitcase left on the shore"], BLUE, 0), (700, "5.20", ["Barrett:", "suitcase still in the boat"], RED, 1), (1020, "5.40", ["the Fosters:", "deep in conversation"], INK, 0), (1330, "after 5.45", ["Barrett: the boat heads", "for the south shore"], INK, 1), (1650, "6.00", ["Mrs Carey", "hears a cry"], RED, 0)]
    d = ImageDraw.Draw(b); d.line((120, 580, 1800, 580), fill=INK, width=8)
    def fr(t):
        im = b.copy(); d = ImageDraw.Draw(im)
        for i, (x, h, ls, c, dn) in enumerate(E):
            if t > .4+i*1.05:
                y = 690 if dn else 290; d.line((x, 580, x, 680 if dn else 470), fill=c, width=4); d.ellipse((x-15, 565, x+15, 595), fill=c); d.text((x, y), h, font=F("a", 62), fill=c, anchor="ma")
                for j, l in enumerate(ls): d.text((x, y+88+j*46), l, font=F("s", 38), fill=INK, anchor="ma")
        if t > 6.4: e = ease((t-6.4)/.8); d.line((700, 535, 700+950*e, 535), fill=RED, width=12)
        if t > 7.0: d.text((1175, 905), "FORTY MINUTES: THE LUGGAGE GOES ASHORE", font=F("b", 64), fill=RED, anchor="ma")
        return np.asarray(im)
    out(name, fr)
def ballots():
    b = base("THE JURY ROOM · 4 DECEMBER 1906")
    def fr(t):
        im = b.copy(); d = ImageDraw.Draw(im)
        for r in range(6):
            if t > .3+r*.8:
                y = 262+r*118; d.text((150, y), f"BALLOT {r+1}", font=F("b", 62), fill=INK, anchor="lm")
                for k in range(12):
                    x = 480+k*82; g = k < 11 or r == 5; d.ellipse((x-27, y-27, x+27, y+27), fill=INK if g else PAPER, outline=INK if g else RED, width=6)
                d.text((1500, y), "11 to 1" if r < 5 else "GUILTY", font=F("a" if r == 5 else "s", 56), fill=RED if r == 5 else INK, anchor="lm")
        return np.asarray(im)
    out("d_ballots", fr)
def answers():
    b = base("HOW DID THE BOAT TURN OVER?", "to Under Sheriff Klock, and in court · The Sun, 23 and 29 November 1906"); L = ["\"I got up to fix my hat.\"", "\"I was reaching out to pick a pond lily.\"", "He was going to the stern, to talk to her.", "In court: she stood up, and jumped."]
    def fr(t):
        im = b.copy(); d = ImageDraw.Draw(im)
        for i, l in enumerate(L):
            if t > .4+i*1.7: d.text((160, 290+i*165), str(i+1), font=F("a", 110), fill=RED, anchor="lm"); d.text((290, 290+i*165), l, font=F("S", 66), fill=INK, anchor="lm")
        return np.asarray(im)
    out("d_answers", fr)
D = {"d_route": route, "d_luggage": luggage, "d_time": timeline, "d_ballots": ballots, "d_answers": answers}
PL = "court_w court_ward court_family court_boat court_crowd court_gill court_judge gill_three gill_draw gill_seat ew_never ew_fate ew_confess ew_jury ew_innocent ew_chair ew_breaks pair_ew letters_head letters_page racket_paper boat_up boat_q grace_ew".split()
def obj():
    im = np.asarray(Image.open(I+"object_w.jpg").convert("RGB")); out("d_object", lambda t: vig(move(im, t, 1.02, 1.14, (.5, .5), (.56, .48))))
D["d_object"] = obj
def go(n):
    try: (D[n]() if n in D else news(n) if n.startswith("n_") else plate(n)); return None
    except Exception as e: return n, repr(e)
if __name__ == "__main__":
    ns = sys.argv[1:] or list(D)+PL+[f[:-5] for f in sorted(os.listdir(V+"/assets/marks"))]
    with ProcessPoolExecutor(2) as ex: print([r for r in ex.map(go, ns) if r])
