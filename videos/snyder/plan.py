"""Our own drawings, animated: the first floor of the house (from the medical examiner's testimony), the railway along the Hudson, the hotel door, and front pages."""
import os, sys, math, subprocess, json, numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); I = D + "/assets/img/"; C = D + "/assets/cards/"; W, H, FPS = 1920, 1080, 25
F = lambda n, s: ImageFont.truetype({"b": D + "/../../tools/fonts/BebasNeue-Regular.ttf", "i": "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf", "s": "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"}[n], s)
INK, DIM, RED, GOLD = (226, 226, 222), (120, 122, 124), (222, 44, 40), (240, 200, 90)
def paperish(seed=1):
    r = np.random.default_rng(seed); n = np.asarray(Image.fromarray((r.standard_normal((135, 240)) * 40 + 128).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(6)), np.float32) - 128
    y, x = np.mgrid[0:H, 0:W]; v = 1 - .5 * (((x / W - .5) * 2) ** 2 + ((y / H - .5) * 2) ** 2) / 2; a = (np.ones((H, W, 3)) * [24, 26, 29] + n[..., None] * .22) * v[..., None]; return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def write(out, dur, fn):
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", C + out + ".mp4"], stdin=subprocess.PIPE)
    n = int(dur * FPS); r = np.random.default_rng(3); g = [r.integers(-5, 6, (H, W, 1), np.int16) for _ in range(6)]
    for i in range(n): p.stdin.write((np.asarray(fn(i / FPS, i / n), np.int16) + g[i % 6]).clip(0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
# ---------- house. Front bedroom across one whole side; hall; middle room (the mother's); the child's room; bath; stairs
R = dict(front=(330, 190, 1590, 480), hall=(960, 480, 1090, 940), mother=(330, 480, 960, 720), child=(330, 720, 960, 940), stairs=(1090, 480, 1590, 720), bath=(1090, 720, 1590, 940))
def house_bg(labels=True):
    im = paperish(4); d = ImageDraw.Draw(im)
    for k, (a, b, c, e) in R.items(): d.rectangle((a, b, c, e), outline=INK, width=6)
    for x0, y0, x1, y1 in [(960, 590, 960, 670), (960, 800, 960, 880), (985, 480, 1065, 480), (1090, 800, 1090, 880), (1090, 640, 1090, 716)]: d.line((x0, y0, x1, y1), fill=(24, 26, 29), width=12)
    for i in range(9): d.line((1130 + i * 48, 486, 1130 + i * 48, 714), fill=DIM, width=3)
    for x in (1240, 1420): d.rounded_rectangle((x - 60, 206, x + 60, 380), 10, outline=DIM, width=3)
    f = F("b", 44)
    for t, x, y in [] if not labels else [("ALBERT AND RUTH", 430, 310), ("HER MOTHER'S ROOM", 400, 520), ("LORRAINE", 400, 760), ("BATH", 1300, 800)]: d.text((x, y), t, font=f, fill=(196, 198, 198))
    d.text((1104, 500), "", font=f); d.text((330, 960), "Our drawing, after the medical examiner's testimony. Not to scale.", font=F("i", 34), fill=DIM); return im
def ease(t): t = min(max(t, 0), 1); return t * t * (3 - 2 * t)
def along(pts, u):
    L = [math.dist(a, b) for a, b in zip(pts, pts[1:])]; s = u * sum(L)
    for (a, b), l in zip(zip(pts, pts[1:]), L):
        if s <= l: k = s / l if l else 0; return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k
        s -= l
    return pts[-1]
MAN, UP = (560, 640), (1560, 600)
OUTP = [MAN, (900, 640), (1025, 640), (1025, 678), (1150, 678), (1150, 600), (1420, 600)]
def zoomed(im, z, cx, cy):
    w, h = W / z, H / z; x = min(max(cx - w / 2, 0), W - w); y = min(max(cy - h / 2, 0), H - h); return im.resize((W, H), Image.BICUBIC, box=(x, y, x + w, y + h))
def plan(out, dur, tracks, z=(1.0, 1.12), c=(900, 600), flash=None, labels=False):
    """tracks: (colour, label, points, start, end, appear)"""
    bg = house_bg(labels); f = F("b", 40)
    def fr(t, u):
        im = bg.copy(); d = ImageDraw.Draw(im, "RGBA")
        if flash and flash[0] < t < flash[1]:
            k = math.sin(math.pi * (t - flash[0]) / (flash[1] - flash[0])); d.polygon([(1590, 600), (1096, 486), (1096, 716)], fill=(255, 246, 214, int(120 * k)))
        for col, lab, pts, a, b, ap in tracks:
            if t < ap: continue
            k = ease((t - a) / max(.01, b - a)); x, y = along(pts, k); trail = [along(pts, k * j / 40) for j in range(41)]
            if k > 0: d.line(trail, fill=col + (110,), width=6)
            r = 19 + 3 * math.sin(t * 5); d.ellipse((x - r * 1.9, y - r * 1.9, x + r * 1.9, y + r * 1.9), fill=col + (50,)); d.ellipse((x - r, y - r, x + r, y + r), fill=col + (255,)); d.text((x + 34, y - 24), lab, font=f, fill=col + (255,))
        return zoomed(im, z[0] + (z[1] - z[0]) * ease(u), *c)
    write(out, dur, fr)
# ---------- map
P = dict(syr=(43.048, -76.147), utica=(43.1, -75.23), alb=(42.652, -73.756), pok=(41.7, -73.93), nyc=(40.753, -73.977), queens=(40.717, -73.735))
RAIL = [P["syr"], (43.07, -75.65), P["utica"], (43.02, -74.86), (42.93, -74.2), (42.81, -73.94), P["alb"], (42.25, -73.8), (41.93, -73.95), P["pok"], (41.4, -73.97), (41.15, -73.87), (40.93, -73.9), P["nyc"], P["queens"]]
_m = {}
def mapbg():
    if "bg" in _m: return _m["bg"], _m["xy"]
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from mpl_toolkits.basemap import Basemap
    fig = plt.figure(figsize=(19.2, 10.8), dpi=100); ax = fig.add_axes([0, 0, 1, 1]); m = Basemap(ax=ax, projection="merc", llcrnrlat=40.35, urcrnrlat=43.65, llcrnrlon=-78.0, urcrnrlon=-70.1, resolution="i", fix_aspect=False)
    m.drawmapboundary(fill_color="#0c0f13", linewidth=0); m.fillcontinents(color="#24282c", lake_color="#0c0f13"); m.drawcoastlines(color="#6d7274", linewidth=1.2); m.drawstates(color="#4a4f52", linewidth=1); m.drawrivers(color="#31526b", linewidth=2.2)
    fig.canvas.draw(); a = np.asarray(fig.canvas.buffer_rgba())[..., :3].copy(); inv = ax.transData
    xy = lambda la, lo: (lambda q: (q[0], H - q[1]))(inv.transform(m(lo, la)))
    _m["bg"], _m["xy"] = Image.fromarray(a), xy; return _m["bg"], xy
def route(out, dur, a, b, z, cen, mark=(), back=False):
    bg, xy = mapbg(); pts = [xy(*p) for p in RAIL]; f = F("b", 46)
    if back: pts = pts[::-1]
    names = [("SYRACUSE", "syr", (-70, -66)), ("ALBANY", "alb", (26, -30)), ("POUGHKEEPSIE", "pok", (28, -22)), ("NEW YORK", "nyc", (-190, 6)), ("QUEENS VILLAGE", "queens", (26, -10))]
    def fr(t, u):
        im = bg.copy(); d = ImageDraw.Draw(im, "RGBA"); k = a + (b - a) * ease(u); d.line(pts, fill=(150, 154, 156, 120), width=4); tr = [along(pts, k * j / 80) for j in range(81)]; d.line(tr, fill=RED + (255,), width=8, joint="curve")
        for n, key, o in names:
            x, y = xy(*P[key]); big = n in mark; r = 13 if big else 8; d.ellipse((x - r, y - r, x + r, y + r), fill=(GOLD if big else INK) + (255,)); d.text((x + o[0], y + o[1]), n, font=f, fill=(GOLD if big else INK) + (255,))
        x, y = along(pts, k); d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=RED + (255,)); c = [cen[0][i] + (cen[1][i] - cen[0][i]) * ease(u) for i in (0, 1)]; cx, cy = xy(*c); return zoomed(im, z[0] + (z[1] - z[0]) * ease(u), cx, cy)
    write(out, dur, fr)
def door(out, dur, sign_at=0.0, z=(1.0, 1.18)):
    r = np.random.default_rng(8); y, x = np.mgrid[0:H, 0:W].astype(np.float32); g = np.asarray(Image.fromarray((r.standard_normal((H, 60)) * 30 + 128).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(3)), np.float32) - 128
    a = 74 + g * .5; a = np.where(((x < 520) | (x > 1400)), 44, a); im = Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert("RGB"); d = ImageDraw.Draw(im)
    for bx in ((600, 90, 1320, 470), (600, 560, 1320, 1160)):
        d.rectangle(bx, outline=(38, 38, 38), width=10); d.line((bx[0], bx[3], bx[2], bx[3]), fill=(120, 120, 120), width=4); d.line((bx[2], bx[1], bx[2], bx[3]), fill=(112, 112, 112), width=4)
    d.rectangle((512, 0, 524, H), fill=(20, 20, 20)); d.rectangle((1396, 0, 1408, H), fill=(20, 20, 20)); f = F("b", 120); d.text((960 - d.textlength("743", font=f) / 2, 200), "743", font=f, fill=(214, 206, 180)); d.ellipse((1290, 350, 1372, 432), fill=(176, 170, 150), outline=(30, 30, 30), width=5)
    v = np.clip(1.25 - np.hypot((x - 1080) / 900, (y - 560) / 640) ** 1.6, .06, 1)[..., None]; base = Image.fromarray((np.asarray(im, np.float32) * v * np.where(np.asarray(im, np.float32).max(-1, keepdims=True) > 150, 1, np.array([.80, 1.42, 1.95]))).clip(0, 255).astype(np.uint8))
    s = Image.new("RGBA", (430, 520), (0, 0, 0, 0)); q = ImageDraw.Draw(s); q.line((215, 0, 95, 130), fill=(210, 204, 186, 255), width=5); q.line((215, 0, 335, 130), fill=(210, 204, 186, 255), width=5); q.rounded_rectangle((40, 126, 390, 500), 14, fill=(232, 226, 206, 255)); q.rounded_rectangle((56, 142, 374, 484), 8, outline=(60, 50, 44, 255), width=4)
    for i, w in enumerate(("PLEASE", "DO NOT", "DISTURB")): ff = F("b", 50 if i == 0 else 98); q.text((215 - q.textlength(w, font=ff) / 2, (160, 222, 336)[i]), w, font=ff, fill=(44, 34, 30, 255))
    def fr(t, u):
        im = base.copy()
        if t >= sign_at: tt = t - sign_at; ang = 8 * math.exp(-tt * 1.5) * math.cos(tt * 6.5); k = s.rotate(ang, center=(215, 0), resample=Image.BICUBIC, expand=False); im.paste(k, (1331 - 215, 388), k)
        return zoomed(im, z[0] + (z[1] - z[0]) * ease(u), 1180, 640)
    write(out, dur, fr)
def fronts():
    """top of real front pages, 16:9"""
    S = sys.argv[1]
    for n, y in dict(f0322=("1927-03-22_p1", .035), f0418=("1927-04-18_p1", .03), f0427=("1927-04-27_p1", .03), f0428=("1927-04-28_p1", .03), f0502=("1927-05-02_p1", .02), f0505=("1927-05-05_p1", .02), f0513=("1927-05-13_p1", .02), f0113=("1928-01-13_p1", .03), f0426=("1927-04-26_p1", .03)).items():
        im = Image.open(f"{S}/full/{y[0]}.jpg").convert("L"); w, h = im.size; a, b = int(w * .035), int(w * .975); t = int(h * y[1]); im = im.crop((a, t, b, t + int((b - a) * 9 / 16))).resize((2200, 1238), Image.LANCZOS)
        a = np.asarray(im, np.float32); lo, hi = np.percentile(a, (2, 90)); Image.fromarray(((a - lo) / (hi - lo) * 235).clip(0, 245).astype(np.uint8)).convert("RGB").save(I + n + ".jpg", quality=92)
J = {"plan1": lambda: plan("plan1", 6, [(RED, "HE WAITS", [MAN, MAN], 0, 1, 0)], (1.35, 1.0), (700, 620)),
     "plan2": lambda: plan("plan2", 7, [(RED, "", OUTP + OUTP[::-1][1:], .3, 5.6, 0)], (1.0, 1.05), (900, 600), (2.4, 4.2)),
     "plan3": lambda: plan("plan3", 6, [(RED, "", OUTP + OUTP[::-1][1:], .3, 5, 0)], (1.05, 1.15), (900, 600), (2.2, 5.6)),
     "plan4": lambda: plan("plan4", 8, [(RED, "", [MAN, MAN], 0, 1, 0), (INK, "THE CHILD", [UP, (1160, 600), (1160, 690), (1025, 690), (1025, 840), (840, 840)], .2, 3.4, 0), (GOLD, "?", [UP, (1160, 600), (1160, 690), (1025, 690), (1025, 640), (880, 640)], 3.2, 7.4, 2.8)], (1.0, 1.2), (820, 640)),
     "plan5": lambda: plan("plan5", 7, [(RED, "JUDD", [MAN, MAN], 0, 1, 0), (GOLD, "RUTH", [(1420, 330), (1025, 400), (1025, 630), (880, 640)], 2.2, 5.6, 0), ((150, 170, 190), "ALBERT", [(1240, 300), (1240, 300)], 0, 1, 0)], (1.0, 1.12), (900, 460), None, True),
     "plan6": lambda: plan("plan6", 7, [(RED, "JUDD", [(880, 660), (1000, 650), (1025, 560), (1040, 500)], 1, 6.6, 0), (GOLD, "RUTH", [(830, 610), (980, 610), (1025, 540), (1060, 470)], .8, 6.2, 0), ((150, 170, 190), "ALBERT", [(1240, 300), (1240, 300)], 0, 1, 0)], (1.05, 1.5), (1080, 420), None, True),
     "map1": lambda: route("map1", 8, .0, .93, (1.15, 1.15), ((42.0, -74.6), (41.8, -74.5)), ("SYRACUSE", "NEW YORK")),
     "map2": lambda: route("map2", 7, .97, 1.0, (3.4, 2.6), ((40.78, -73.95), (40.74, -73.8)), ("QUEENS VILLAGE",)),
     "map3": lambda: route("map3", 8, .06, .30, (1.5, 2.3), ((41.2, -74.0), (41.6, -73.9)), ("POUGHKEEPSIE",), True),
     "map4": lambda: route("map4", 8, .50, .735, (1.3, 2.2), ((42.2, -74.1), (41.75, -73.95)), ("POUGHKEEPSIE",)),
     "map5": lambda: route("map5", 6, .0, .0, (1.0, 1.5), ((41.9, -74.6), (42.6, -75.4)), ("SYRACUSE", "QUEENS VILLAGE")),
     "door1": lambda: door("door1", 7, 1.2), "door2": lambda: door("door2", 6, 0, (1.25, 1.05)), "door3": lambda: door("door3", 6, 0, (1.0, 1.2)), "fronts": fronts}
def run(k): J[k](); return k
if __name__ == "__main__":
    K = sys.argv[2].split(",") if len(sys.argv) > 2 else list(J)
    with ProcessPoolExecutor(3) as ex: print(list(ex.map(run, K)))
