"""One moving picture per beat, cut on the narrator's words. ~/kvenv/bin/python videos/pexton/comps.py [ids...] [--still]
Police photos: whole, in their own colours, only the camera moves. Everything typed is our own typography; quotes come from the
sentencing remarks or the reports in research.md. Shots live in plan.py: PLAN[id] = [(cue phrase, kind, args...), ...]."""
import sys, os, re, json, math, subprocess, functools
from concurrent.futures import ProcessPoolExecutor
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
V = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(V)); I = f"{V}/assets/img/"; O = f"{V}/assets/cards/"
W, H, FPS = 1920, 1080, 25
NAVY, NAVY2, WHITE, YEL, RED, GREY, INK, BLUE = (15, 24, 40), (30, 50, 82), (245, 246, 248), (255, 214, 56), (222, 48, 44), (150, 162, 180), (22, 26, 34), (24, 104, 230)
@functools.lru_cache(None)
def F(k, s): return ImageFont.truetype({"b": f"{R}/tools/fonts/InterDisplay-Bold.otf", "s": f"{R}/tools/fonts/Inter-SemiBold.otf", "m": "/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf", "a": f"{R}/tools/fonts/Anton-Regular.ttf"}[k], s)
ease = lambda x: (lambda y: 1 - (1 - y) ** 3)(min(1, max(0, x)))
sm = lambda x: (lambda y: y * y * (3 - 2 * y))(min(1, max(0, x)))
@functools.lru_cache(None)
def bg(kind="n"):
    a, b = {"n": (NAVY2, NAVY), "l": ((248, 249, 251), (219, 225, 234)), "r": ((120, 26, 30), (40, 8, 14)), "y": ((255, 214, 70), (240, 176, 30)), "g": ((30, 92, 84), (10, 36, 38))}[kind]
    yy, xx = np.mgrid[0:H, 0:W]; t = np.clip(np.hypot(xx - W * .5, yy - H * .3) / (W * .72), 0, 1)[..., None]
    return Image.fromarray((np.array(a) * (1 - t) + np.array(b) * t).astype("uint8"))
def src(d, t, c=GREY): d.text((70, H - 66), t, font=F("s", 34), fill=c)
def wrap(t, f, w):
    out, l = [], ""
    for x in t.split():
        if f.getlength((l + " " + x).strip()) > w: out.append(l); l = x
        else: l = (l + " " + x).strip()
    return out + [l]
def warp(a, z, cx, cy):
    """crop window of zoom z centred on (cx, cy), kept inside the picture, sub-pixel smooth"""
    h, w = a.shape[:2]; ww, hh = w / z, h / z; x = min(max(cx * w - ww / 2, 0), w - ww); y = min(max(cy * h - hh / 2, 0), h - hh)
    return cv2.warpAffine(a, np.float32([[W / ww, 0, -x * W / ww], [0, H / hh, -y * H / hh]]), (W, H), flags=cv2.INTER_AREA if ww > W * 1.3 else cv2.INTER_LINEAR)
# ---- kinds: each returns fr(t, d) -> uint8 array; t = seconds since the cut, d = length of the shot
def pol(n, z0=1.0, z1=1.12, c=(.5, .5), cap="", back="l", side=None):
    """whole police photo on a plain ground; the camera may move closer. side: text lines next to it"""
    S = 2; cv = bg(back).resize((W * S, H * S)); im = Image.open(I + n + ".jpg").convert("RGB"); h = 900 * S; w = int(im.width * h / im.height)
    if w > 1500 * S: w = 1500 * S; h = int(im.height * w / im.width)
    im = im.resize((w, h), Image.LANCZOS); x = (W * S - w) // 2 if not side else 150 * S; y = (H * S - h) // 2 - 20 * S
    sh = Image.new("L", cv.size, 0); sh.paste(120, (x + 16, y + 26, x + w + 16, y + h + 26)); cv.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(34)))
    cv.paste("white", (x - 14 * S, y - 14 * S, x + w + 14 * S, y + h + 14 * S)); cv.paste(im, (x, y)); a = np.asarray(cv); C = ((x + c[0] * w) / cv.width, (y + c[1] * h) / cv.height)
    if z1 <= 1.2 and z0 <= 1.2: C = (.5, .5)
    dark = back != "l"
    def fr(t, d):
        z = z0 + (z1 - z0) * sm(t / max(d, .1)); o = Image.fromarray(warp(a, max(1, z), *C)); dr = ImageDraw.Draw(o)
        if side:
            yy = 300
            for k, l in enumerate(side):
                e = ease((t - .25 - k * .7) / .5)
                if e > 0:
                    f = F("a" if l[0] == "*" else "b", 118 if l[0] == "*" else 60)
                    for q in wrap(l.strip("*"), f, W - (150 + w // S + 110) - 70): dr.text((150 + w // S + 90 + 40 * (1 - e), yy), q, font=f, fill=(RED if l[0] == "*" else INK) if not dark else (YEL if l[0] == "*" else WHITE)); yy += int(f.size * 1.25)
                    yy += 26
        t_ = "Metropolitan Police" + (" · " + cap if cap else ""); L = F("s", 34).getlength(t_); dr.rounded_rectangle((52, H - 80, 88 + L, H - 18), 10, fill=(12, 16, 24)); src(dr, t_, WHITE); return np.asarray(o)
    return fr
def place(n, cap, move="in", c=(.5, .5)):
    im = Image.open(I + n + ".jpg").convert("RGB"); s = max(W / im.width, H / im.height); k = max(1.0, min(1.5, 1 / s)); im = im.resize((int(im.width * s * k) + 1, int(im.height * s * k) + 1), Image.LANCZOS)
    x, y = int((im.width - W * k) * c[0]), int((im.height - H * k) * c[1]); a = np.asarray(im.crop((x, y, x + int(W * k), y + int(H * k))))
    def fr(t, d):
        e = t / max(d, .1); z = {"in": 1.02 + .1 * e, "out": 1.12 - .1 * e}.get(move, 1.1); cx = {"left": .56 - .12 * e, "right": .44 + .12 * e}.get(move, .5)
        o = Image.fromarray(warp(a, z, cx, .5)); dr = ImageDraw.Draw(o); L = F("s", 30).getlength(cap); dr.rounded_rectangle((52, H - 82, 92 + L, H - 24), 10, fill=(12, 16, 24)); dr.text((72, H - 72), cap, font=F("s", 30), fill=WHITE); return np.asarray(o)
    return fr
@functools.lru_cache(None)
def words(p):
    t = open(f"{V}/sources/bbox.html").read().split("<page")[p]; import html
    return [(html.unescape(w[4]), *map(float, w[:4])) for w in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', t)]
nrm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
# injuries and the state of the body stay unreadable on screen (said so in the caption)
HIDE = {2: ["One was a deep slit to your sister's throat causing severe internal damage The other was a deep stab wound to her neck"],
        4: ["You positioned your sisters almost naked body on the sofa and covered it with a blanket"],
        8: ["during which time it had begun to decompose"],
        7: ["You did not just stab her once You subjected your sister to repeated stabbing and slashing with a focus upon her neck both back and front",
            "You slit her throat dividing her larynx between the hyoid bone and the thyroid cartilages", "You stabbed deeply into her lower left side of her neck puncturing her lung"]}
def find(p, phrase):
    ww = [w for w in words(p) if nrm(w[0])]; q = [nrm(x) for x in phrase.split() if nrm(x)]; i = next((i for i in range(len(ww)) if [nrm(w[0]) for w in ww[i:i + len(q)]] == q), None)
    assert i is not None, (p, phrase); return ww[i:i + len(q)]
@functools.lru_cache(None)
def sheet(p):
    a = np.asarray(Image.open(f"{V}/assets/pages/p{p}.png").convert("RGB")).copy(); s = a.shape[1] / 595.32
    for ph in HIDE.get(p, []):
        for w in find(p, ph): y0, y1, x0, x1 = int((w[2] - 1) * s), int((w[4] + 1) * s), int((w[1] - 4) * s), int((w[3] + 4) * s); a[y0:y1, x0:x1] = cv2.GaussianBlur(a[y0 - 20:y1 + 20, x0 - 20:x1 + 20], (0, 0), 17)[20:-20, 20:-20]
    return a
def page(p, phrase, width=1.9, col=YEL, wide=1.0):
    """the real page of the remarks: whole first, then the camera goes to the phrase and the marker runs over it"""
    hit = find(p, phrase); sh_ = sheet(p); im = Image.fromarray(sh_); s = im.width / 595.32; a0 = sh_.astype("float32")
    lines = {}
    for w in hit: k = round(w[2] / 6); lines.setdefault(k, [w[1], w[2], w[3], w[4]]); l = lines[k]; l[2] = max(l[2], w[3]); l[3] = max(l[3], w[4])
    L = [lines[k] for k in sorted(lines)]; tot = sum(l[2] - l[0] for l in L); cy = (L[0][1] + L[-1][3]) / 2 * s; cx = (min(l[0] for l in L) + max(l[2] for l in L)) / 2 * s; G = np.asarray(bg("n"))
    def view(e, arr):
        w1 = im.width * 1.55; w2 = max(im.width * .78 / wide, (L[-1][3] - L[0][1]) * s * 1.9 * W / H); w = w1 + (w2 - w1) * e; k = W / w; x = im.width / 2 + (cx - im.width / 2) * e; yb = min(max(cy, w * H / W * .5 - 60), im.height - w * H / W * .5 + 60) if w * H / W < im.height else im.height / 2
        y = im.height * .3 + (yb - im.height * .3) * e; M = np.float32([[k, 0, W / 2 - x * k], [0, k, H / 2 - y * k]]); m = cv2.warpAffine(np.ones(arr.shape[:2], "float32"), M, (W, H)); o = cv2.warpAffine(arr, M, (W, H), flags=cv2.INTER_AREA if k < .8 else cv2.INTER_CUBIC); return np.clip(o * m[..., None] + G * (1 - m[..., None]), 0, 255).astype("uint8")
    def fr(t, d):
        sp = min(1.0, d / 4.5); done = tot * sm((t - 1.1 * sp) / (1.5 * sp)); a = a0
        if done > 0:
            a = a0.copy(); left = done
            for l in L:
                if left <= 0: break
                x1 = l[0] + min(left, l[2] - l[0]); left -= l[2] - l[0]; b = (slice(int((l[1] - 2) * s), int((l[3] + 2) * s)), slice(int((l[0] - 3) * s), int((x1 + 3) * s))); a[b] *= np.array(col, "float32") / 255
        o = Image.fromarray(view(sm(t / (1.4 * sp)) + .0, a)); dr = ImageDraw.Draw(o); t_ = f"Rex v Nancy Pexton · sentencing remarks, page {p} · Judiciary, OGL v3.0" + (" · injury details blurred by us" if p in HIDE else ""); L_ = F("s", 34).getlength(t_); dr.rounded_rectangle((52, H - 80, 88 + L_, H - 18), 10, fill=(12, 16, 24)); src(dr, t_, WHITE); return np.asarray(o)
    return fr
def note(text, foot="our typography · words from the note read by the judge", hi="", n="41"):
    base = bg("l").copy(); d0 = ImageDraw.Draw(base); x, y, w, h = 250, 90, 1420, 850; m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rounded_rectangle((x + 6, y + 18, x + w + 6, y + h + 18), 54, fill=110); base.paste((40, 50, 70), (0, 0), m.filter(ImageFilter.GaussianBlur(26)))
    d0 = ImageDraw.Draw(base); d0.rounded_rectangle((x, y, x + w, y + h), 54, fill="white"); d0.text((x + 70, y + 46), "Reminders", font=F("b", 72), fill=BLUE); d0.text((x + w - 70, y + 46), n, font=F("b", 72), fill=BLUE, anchor="ra"); d0.line((x + 70, y + 164, x + w - 70, y + 164), fill=(214, 217, 224), width=4)
    fs = 104
    while len(wrap(text, F("b", fs), w - 290)) * fs * 1.2 > h - 230: fs -= 4
    ls = wrap(text, F("b", fs), w - 290); d0.ellipse((x + 74, y + 218, x + 144, y + 288), outline=(120, 126, 138), width=8); src(d0, foot, (92, 102, 120)); N = len(text)
    def fr(t, d):
        o = base.copy(); dr = ImageDraw.Draw(o); k = int(N * min(1, t / min(2.6, max(.8, d * .55)))) if N else 0; yy = y + 200
        for l in ls:
            s_ = l[:max(0, k)]; k -= len(l) + 1; xx = x + 200
            for wd in re.findall(r"\S+\s*", s_): dr.text((xx, yy), wd, font=F("b", fs), fill=RED if nrm(wd) and nrm(wd) in [nrm(q) for q in hi.split()] else INK); xx += F("b", fs).getlength(wd)
            yy += fs * 1.2
        return np.asarray(Image.fromarray(warp(np.asarray(o), 1 + .04 * sm(t / max(d, .1)), .5, .45)))
    return fr
def msg(items, head="", foot="our typography · words as reported from the trial"):
    """items: (side 'l'/'r', text)"""
    base = bg("n").copy(); d0 = ImageDraw.Draw(base); d0.text((W / 2, 84), head, font=F("b", 50), fill=GREY, anchor="ma"); src(d0, foot); f = F("m", 58 if len(items) > 1 else 74); B = []; y = 0
    for s, t in items: ls = wrap(t, f, 1120 if len(items) > 1 else 1300); h = int(len(ls) * f.size * 1.25 + 64); B.append((s, ls, y, h)); y += h + 34
    y0 = 185 + max(0, (H - 300 - y) // 2)
    def fr(t, d):
        o = base.copy(); dr = ImageDraw.Draw(o); gap = min(1.7, (d * .7) / max(1, len(B)))
        for k, (s, ls, yy, h) in enumerate(B):
            e = ease((t - .15 - k * gap) / .35)
            if e <= 0: continue
            w = max(f.getlength(l) for l in ls) + 88; x = 150 if s == "l" else W - 150 - w; Y = y0 + yy + 40 * (1 - e); dr.rounded_rectangle((x, Y, x + w, Y + h), 44, fill=(58, 74, 102) if s == "l" else BLUE)
            for q, l in enumerate(ls): dr.text((x + 44, Y + 26 + q * f.size * 1.25), l, font=f, fill=WHITE)
        return np.asarray(o)
    return fr
def big(text, sub="", back="n", size=0, up=0):
    ls = text.split("|"); fs = size or 300
    while max(F("a", fs).getlength(l.replace("*", "")) for l in ls) > W - 260 or fs * 1.2 * len(ls) > 760: fs -= 6
    B = bg(back); dark = back not in "ly"
    def fr(t, d):
        o = B.copy(); dr = ImageDraw.Draw(o); y = H / 2 - len(ls) * fs * .6 - (50 if sub else 0) - up
        for k, l in enumerate(ls):
            e = ease((t - .05 - k * .28) / .35)
            if e > 0:
                c = l.replace("*", ""); xx = W / 2 - F("a", fs).getlength(c) / 2
                for part in re.findall(r"\*[^*]+\*|[^*]+", l): dr.text((xx, y - fs * .08 + 60 * (1 - e)), part.strip("*"), font=F("a", fs), fill=(YEL if dark else RED) if part[0] == "*" else (WHITE if dark else INK)); xx += F("a", fs).getlength(part.strip("*"))
            y += fs * 1.2
        if sub and t > .7: dr.text((W / 2, y + 46), sub, font=F("s", 46), fill=GREY if dark else (70, 78, 92), anchor="ma")
        return warp(np.asarray(o), 1 + .05 * t / max(d, .1), .5, .5)
    return fr
def clock(time, what, marks=("7.36", "11.36", "12.45", "about 13.45")):
    B = bg("n").copy(); d0 = ImageDraw.Draw(B); d0.text((W / 2, 96), "TUESDAY 10 JUNE 2025", font=F("b", 54), fill=GREY, anchor="ma"); src(d0, "our diagram · times: prosecution, CPS and trial reports"); X0, X1, Y = 200, W - 200, 830
    hr = lambda s: (lambda p: int(p[0]) + int(p[1]) / 60)(s.replace("about ", "").split(".")); px = lambda s: X0 + (hr(s) - 7) / 8 * (X1 - X0); now = marks.index(time)
    def fr(t, d):
        o = B.copy(); dr = ImageDraw.Draw(o); dr.line((X0, Y, X1, Y), fill=(80, 98, 128), width=8); a = px(marks[now - 1]) if now else X0; b = px(time); x = a + (b - a) * sm(t / .9); dr.line((X0, Y, x, Y), fill=YEL, width=8)
        for k, m in enumerate(marks[:now + 1]):
            if k < now or t > .8: dr.ellipse((px(m) - 15, Y - 15, px(m) + 15, Y + 15), fill=YEL if k == now else GREY); dr.text((px(m), Y + (34 if k != 2 or now < 3 else 34)), m, font=F("s", 34), fill=WHITE if k == now else GREY, anchor="ma" if k != 3 else "la")
        fs = 330 if len(time) < 7 else 230; dr.text((W / 2, 400), time, font=F("b", fs), fill=WHITE, anchor="mm"); e = ease((t - .6) / .5)
        if e > 0: dr.text((W / 2, 610 + 30 * (1 - e)), what, font=F("b", 66), fill=YEL, anchor="ma")
        return np.asarray(o)
    return fr
def rows(head, items, back="l", foot="", at=None, say=None, at_s=None):
    """items: (left text, right text, colour key)"""
    if at_s: at_s = [min(at_s[0], 1.0)] + list(at_s[1:])   # never an empty list on screen
    B = bg(back).copy(); d0 = ImageDraw.Draw(B); dark = back != "l"; d0.text((130, 86), head, font=F("a", 92), fill=WHITE if dark else INK); src(d0, foot, GREY if dark else (92, 102, 120)); n = len(items); st = min(230, 700 // n); fs = min(96, int(st * .46))
    while any(F("b", fs).getlength(i[0]) + F("b", fs).getlength(i[1]) > W - 400 for i in items): fs -= 2
    C = {"r": (255, 96, 88) if dark else RED, "g": (96, 214, 150) if dark else (22, 130, 84), "b": BLUE, "y": YEL, "n": WHITE if dark else INK, "": (92, 102, 120) if not dark else GREY}
    def fr(t, d):
        o = B.copy(); dr = ImageDraw.Draw(o); g = min(1.5, d * .72 / n)
        for k, (a, b, c) in enumerate(items):
            e = ease((t - .25 - (at_s[k] - .3 if at_s else at[k] * d if at else k * g)) / .4)
            if e <= 0: continue
            y = 256 + k * st; dr.line((130, y + st - 14, 130 + (W - 260) * e, y + st - 14), fill=(200, 207, 218) if not dark else (60, 78, 108), width=3); dr.text((130 + 40 * (1 - e), y + st / 2 - 12), a, font=F("b", fs), fill=WHITE if dark else INK, anchor="lm")
            if e > .6: dr.text((W - 130, y + st / 2 - 12), b, font=F("b", fs), fill=C[c], anchor="rm")
        return np.asarray(o)
    return fr
def scales(items, sure=False, head="", foot="our picture of the weighing · words from the remarks, a police photo and trial reports", say=None, at_s=None, done=0):
    """items: (side 'l'/'r', text). The left pan (a plan) sinks, the right pan (doubt) pulls it back; the SURE line is never reached"""
    B = bg("n").copy(); d0 = ImageDraw.Draw(B); d0.text((130, 70), head, font=F("a", 92), fill=WHITE); src(d0, foot)
    d0.polygon([(960, 330), (915, 960), (1005, 960)], fill=(70, 90, 124)); d0.rounded_rectangle((760, 950, 1160, 980), 12, fill=(70, 90, 124))
    def fr(t, d):
        o = B.copy(); dr = ImageDraw.Draw(o); n = len(items); T_ = [(-9 if k < done else at_s[k] - .3 if at_s else .3 + k * min(1.6, d * .7 / n)) for k in range(n)]; e = [ease((t - q) / .5) for q in T_]
        L = sum(e[k] for k in range(n) if items[k][0] == "l"); R_ = sum(e[k] for k in range(n) if items[k][0] == "r"); a = max(-.2, min(.2, .055 * L - .075 * R_)); X = 560
        for sg, c in ((-1, RED), (1, BLUE)):
            px, py = 960 + sg * X * math.cos(a), 340 - sg * X * math.sin(a) ; dr.line((960, 340, px, py), fill=(190, 200, 216), width=16); y = py + 330; dr.line((px, py, px - 210, y), fill=(120, 136, 164), width=5); dr.line((px, py, px + 210, y), fill=(120, 136, 164), width=5); dr.rounded_rectangle((px - 260, y, px + 260, y + 26), 13, fill=(190, 200, 216)); yy = y - 74
            for k, (sd, tx) in enumerate(items):
                if (sd == "l") == (sg < 0) and e[k] > 0:
                    f = F("b", 42); w = f.getlength(tx) + 44; h = yy - 260 * (1 - e[k]); dr.rounded_rectangle((px - w / 2, h, px + w / 2, h + 66), 16, fill=c); dr.text((px, h + 32), tx, font=f, fill=WHITE, anchor="mm"); yy -= 74
        dr.ellipse((936, 316, 984, 364), fill=(190, 200, 216))
        if sure:
            q = ease((t - .4) / .6); dr.line((60, 900, 60 + 640 * q, 900), fill=YEL, width=10)
            if q > .6: dr.text((716, 842), "SURE", font=F("a", 84), fill=YEL)
        return np.asarray(o)
    return fr
def bars(a=1, b=1, hot=None, head="WHERE THE COUNT STARTS"):
    """15 against 25 years"""
    B = bg("l").copy(); d0 = ImageDraw.Draw(B); d0.text((130, 80), head, font=F("a", 92), fill=INK); src(d0, "our diagram · Sentencing Act 2020, schedule 21", (92, 102, 120))
    def fr(t, d):
        o = B.copy(); dr = ImageDraw.Draw(o)
        for k, (n, l, c) in enumerate(((25, "knife brought to the scene", RED), (15, "not proved that it was brought", BLUE))):
            y = 300 + k * 320; e = ease((t - .2 - k * .9) / .9); w = 1500 * n / 25 * e; on = hot in (None, n); dr.rounded_rectangle((130, y, 130 + max(20, w), y + 170), 20, fill=c if on else (196, 203, 214)); dr.text((130, y - 14), l, font=F("b", 46), fill=INK if on else (150, 158, 172), anchor="ls")
            if e > .5: dr.text((130 + w - 40, y + 85), f"{int(round(n * e))} years", font=F("a", 104), fill=WHITE, anchor="rm")
        return np.asarray(o)
    return fr
def count(a, b, unit, sub="", back="n", t1=2.2):
    B = bg(back)
    def fr(t, d):
        o = B.copy(); dr = ImageDraw.Draw(o); v = int(round(a + (b - a) * sm((t - .3) / min(t1, d * .6)))); dr.text((W / 2, 470), str(v), font=F("a", 480), fill=YEL if v == b else WHITE, anchor="mm"); dr.text((W / 2, 770), unit, font=F("b", 84), fill=WHITE, anchor="ma")
        if sub and v == b: dr.text((W / 2, 900), sub, font=F("s", 46), fill=GREY, anchor="ma")
        return np.asarray(o)
    return fr
def days(marks, head="JUNE 2025", foot="our calendar"):
    """marks: {day: (label, colour)} in order"""
    B = bg("l").copy(); d0 = ImageDraw.Draw(B); d0.text((130, 70), head, font=F("a", 92), fill=INK); src(d0, foot, (92, 102, 120)); X, Y, cw, ch = 130, 285, 236, 172
    for k, n in enumerate("MON TUE WED THU FRI SAT SUN".split()): d0.text((X + k * cw + cw / 2, 225), n, font=F("b", 34), fill=(110, 120, 138), anchor="ma")
    pos = lambda q: (X + ((q + 5) % 7) * cw, Y + ((q + 5) // 7 - 1) * ch)
    for q in range(2, 23): x, y = pos(q); (y >= Y) and (d0.rounded_rectangle((x + 6, y + 6, x + cw - 6, y + ch - 6), 16, fill="white"), d0.text((x + 24, y + 16), str(q), font=F("b", 46), fill=INK))
    def fr(t, d):
        o = B.copy(); dr = ImageDraw.Draw(o); g = min(1.3, d * .7 / len(marks))
        for k, (q, (l, c)) in enumerate(marks.items()):
            e = ease((t - .3 - k * g) / .35)
            if e > 0:
                x, y = pos(q); dr.rounded_rectangle((x + 6, y + 6, x + cw - 6, y + ch - 6), 16, fill=c); dr.text((x + 24, y + 16), str(q), font=F("b", 46), fill=WHITE)
                for j, s in enumerate(l.split("|")): dr.text((x + 24, y + 78 + j * 36), s, font=F("s", 31), fill=WHITE)
        return np.asarray(o)
    return fr
def quote(text, who, back="n", hi=""):
    f = F("b", 84); ls = wrap(text, f, W - 380)
    while len(ls) > 6: f = F("b", f.size - 6); ls = wrap(text, f, W - 380)
    B = bg(back).copy(); d0 = ImageDraw.Draw(B); d0.text((120, 60), "“", font=F("a", 300), fill=YEL if back != "l" else RED); src(d0, who); dark = back != "l"; H_ = [nrm(x) for x in hi.split()]
    def fr(t, d):
        o = B.copy(); dr = ImageDraw.Draw(o); n = sum(len(l.split()) for l in ls); k = n * min(1, t / max(.8, d * .6)); y = H / 2 - len(ls) * f.size * .62 + 40; i = 0
        for l in ls:
            x = 190
            for w in l.split():
                e = min(1, max(0, k - i)); i += 1
                if e > 0: c = (YEL if dark else RED) if nrm(w) in H_ else (WHITE if dark else INK); b = B.getpixel((min(W - 1, int(x)), int(y))); dr.text((x, y), w, font=f, fill=tuple(int(q * e + p * (1 - e)) for q, p in zip(c, b)))
                x += f.getlength(w + " ")
            y += f.size * 1.24
        return np.asarray(o)
    return fr
def title(sub=""):
    B = bg("n").copy(); lg = Image.open(f"{R}/tools/brand/logo.png").convert("RGBA").resize((230, 230), Image.LANCZOS); B.paste(lg, (W // 2 - 115, 90), lg)
    def fr(t, d):
        o = B.copy(); dr = ImageDraw.Draw(o); e = ease(t / .6); dr.text((W / 2, 370 + 30 * (1 - e)), "PRECINCT ARCHIVE", font=F("a", 170), fill=WHITE, anchor="ma"); dr.line((W / 2 - 330 * e, 620, W / 2 + 330 * e, 620), fill=RED, width=8)
        if t > .5: dr.text((W / 2, 655), sub, font=F("s", 48), fill=GREY, anchor="ma")
        return np.asarray(o)
    return fr
K = dict(pol=pol, place=place, page=page, note=note, msg=msg, big=big, clock=clock, rows=rows, bars=bars, count=count, days=days, quote=quote, title=title, scales=scales)
def cues(text, phrases, speech):
    """start of every shot in seconds: the share of the text before its cue phrase, with pauses at full stops"""
    wt = lambda s: len(s) + 9 * len(re.findall(r"[.?!]", s)) + 4 * s.count(","); T = wt(text); out = []
    for p in phrases:
        if p == "": out.append(0.0); continue
        i = text.lower().find(p.lower()); assert i >= 0, (p, text[:80]); out.append(wt(text[:i]) / T * speech)
    assert out == sorted(out), (phrases, out); return out
def make(a):
    bid, still = a; sys.path.insert(0, V); from plan import PLAN
    beats = {b["id"]: b for b in json.load(open(f"{V}/beats.json"))}; au = json.load(open(f"{V}/audio.json"))["parts"][0] if os.path.exists(f"{V}/audio.json") else None; ids = list(beats); k = ids.index(bid); tx = beats[bid]["text"]
    if au and len(au["starts"]) == len(ids): z = (au["starts"] + [au["end"]])[k + 1]; sp = z - au["starts"][k]
    else: sp = len(tx.split()) / 2.95
    lead = 1.0 if k == 0 else 0; dur = lead + sp + (6.0 if k == len(ids) - 1 else 3.4); sh = PLAN[bid]; cs = json.load(open(f"{V}/cues.json"))[bid] if os.path.exists(f"{V}/cues.json") else cues(tx, [s[0] for s in sh], sp); cs = [0 if c == 0 else c + lead - .12 for c in cs] + [dur]
    CJ = json.load(open(f"{V}/cues.json")) if os.path.exists(f"{V}/cues.json") else {}
    def build(n_, q):
        if q[1] == "days": return days(*q[2:])
        kw = {k_: v for x in q[2:] if isinstance(x, dict) for k_, v in x.items()}
        if CJ.get(f"{bid}/{n_}"): kw["at_s"] = [z_ - CJ[bid][n_] for z_ in CJ[f"{bid}/{n_}"]]
        return K[q[1]](*[x for x in q[2:] if not isinstance(x, dict)], **kw)
    fs = [build(n_, q) for n_, q in enumerate(sh)]
    if still:
        ims = [Image.fromarray(np.asarray(f(max(.05, (cs[i + 1] - cs[i]) * .72 if i + 1 < len(fs) else (sp + lead - cs[i]) * .8), max(1, cs[i + 1] - cs[i])))).resize((480, 270)) for i, f in enumerate(fs)]
        for i, im in enumerate(ims): d = ImageDraw.Draw(im); d.rectangle((0, 0, 110, 24), fill="black"); d.text((4, 3), f"{bid} {cs[i]:.1f}s", font=F("s", 16), fill="white")
        return bid, [np.asarray(i) for i in ims]
    os.makedirs(O, exist_ok=True); p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-threads", "1", "-pix_fmt", "yuv420p", f"{O}b{bid}.mp4"], stdin=subprocess.PIPE); X = .28
    for n in range(int(dur * FPS)):
        t = n / FPS; i = max(j for j in range(len(fs)) if cs[j] <= t); f = np.asarray(fs[i](t - cs[i], max(.6, cs[i + 1] - cs[i] - (3.0 if i + 1 == len(fs) else 0))))
        if i and t - cs[i] < X: e = (t - cs[i]) / X; g = np.asarray(fs[i - 1](t - cs[i - 1], max(.6, cs[i] - cs[i - 1]))); f = cv2.addWeighted(f, e, g, 1 - e, 0)
        p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait(); return bid, None
if __name__ == "__main__":
    cv2.setNumThreads(1); still = "--still" in sys.argv; ids = [x for x in sys.argv[1:] if x[0] != "-"] or [b["id"] for b in json.load(open(f"{V}/beats.json"))]; ims = []
    with ProcessPoolExecutor(4) as ex:
        for bid, im in ex.map(make, [(i, still) for i in ids]):
            if im: ims += im
            else: print("made", bid, flush=True)
    if still:
        for q in range(0, len(ims), 36): c = ims[q:q + 36]; c += [np.zeros_like(c[0])] * (-len(c) % 4); Image.fromarray(np.vstack([np.hstack(c[r:r + 4]) for r in range(0, len(c), 4)])).save(f"/tmp/claude-0/-home-user-Youtube/10d6b4b3-2481-5740-9240-a3fa53757f52/scratchpad/plan{q // 36}.jpg", quality=88)
        print(len(ims), "shots")
