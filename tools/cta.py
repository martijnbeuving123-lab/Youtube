#!/usr/bin/env python3
"""LIKE + SUBSCRIBE bar with the channel logo and a real mouse click (owner's decision 2026-12-28; replaces the pop-up button).

    ~/kvenv/bin/python tools/cta.py out.mov      # one run, transparent, 1920x1080, bar lower left

The bar slides in with the logo, channel name and handle. A mouse pointer clicks LIKE and then SUBSCRIBE (turns into
SUBSCRIBED with a bell) at the moment the narrator says those words. Used by render.py, render_cached.py and
short_story.py. Drawn here, except tools/brand/logo.png (the channel's own logo) and Inter (OFL font).
"""
import functools, math, os, subprocess, sys
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
LIKE, SUB, TAIL = 1.3, 2.3, 1.7                       # default click times and how long the bar stays after the last click
S, BW, BH, PX, PY = 2, 980, 168, 70, 90               # supersampling, bar size, room around it for shadow and pointer
BARC, CREAM, GREY, RED = (18, 21, 26), (238, 228, 205), (158, 160, 164), (196, 34, 28)
LX, SX = (478, 634), (650, 952)                       # left and right edge of the like and subscribe buttons


def font(name, size): return ImageFont.truetype(f"{HERE}/fonts/{name}", int(size * S))


def ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3


def smooth(x): x = min(1, max(0, x)); return x * x * x * (x * (6 * x - 15) + 10)


def blank(w, h): return Image.new("RGBA", (int(w * S), int(h * S)), (0, 0, 0, 0))


def thumb(size, colour, filled):
    """Thumbs-up with rounded corners: a solid shape; the outline version is that shape minus a thinner copy."""
    k = 8; n = size * S * k // 4; u = n / 24; m = Image.new("L", (n, n), 0); d = ImageDraw.Draw(m); r = 1.15 * u
    hand = [(8.6, 10.6), (12.6, 3.0), (14.2, 4.0), (13.6, 8.9), (20.0, 8.9), (20.6, 10.6), (18.4, 19.4), (8.6, 19.4)]
    cuff = [(3.4, 10.4), (4.6, 10.4), (4.6, 19.4), (3.4, 19.4)]
    for poly in (hand, cuff):
        p = [(x * u, y * u) for x, y in poly]; d.polygon(p, fill=255); d.line(p + p[:2], fill=255, width=int(2 * r))
        for x, y in p: d.ellipse((x - r, y - r, x + r, y + r), fill=255)
    if not filled: m = ImageChops.subtract(m, m.filter(ImageFilter.GaussianBlur(0.9 * u)).point(lambda v: 255 if v > 246 else 0))
    m = m.resize((size * S, size * S), Image.LANCZOS); im = Image.new("RGBA", m.size, colour + (0,)); im.putalpha(m)
    return im


def bell(size, colour):
    n = size * S * 4; u = n / 24; m = Image.new("L", (n, n), 0); d = ImageDraw.Draw(m)
    d.ellipse((10.4 * u, 2 * u, 13.6 * u, 5.4 * u), fill=255); d.pieslice((5.8 * u, 3.8 * u, 18.2 * u, 16.2 * u), 180, 360, fill=255)
    d.polygon([(5.8 * u, 9.9 * u), (18.2 * u, 9.9 * u), (18.2 * u, 15 * u), (20.4 * u, 18 * u), (3.6 * u, 18 * u), (5.8 * u, 15 * u)], fill=255)
    d.pieslice((9.6 * u, 17 * u, 14.4 * u, 21.8 * u), 0, 180, fill=255)
    m = m.resize((size * S, size * S), Image.LANCZOS); im = Image.new("RGBA", m.size, colour + (0,)); im.putalpha(m)
    return im


def pill(w, fill, icon, text, colour):
    h = 84; im = blank(w, h); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w * S - 1, h * S - 1), h * S // 2, fill=fill)
    f = font("Inter-SemiBold.otf", 33); tw = f.getlength(text); iw = icon.width + 10 * S if icon else 0; x = (w * S - tw - iw) / 2
    if icon: im.alpha_composite(icon, (int(x), (h * S - icon.height) // 2))
    d.text((x + iw, h * S / 2), text, font=f, fill=colour, anchor="lm")
    return im


@functools.lru_cache(None)
def parts():
    base = blank(BW + 2 * PX, BH + 2 * PY); box = (PX * S, PY * S, (PX + BW) * S, (PY + BH) * S)
    sh = Image.new("L", base.size, 0); ImageDraw.Draw(sh).rounded_rectangle([box[0], box[1] + 14 * S, box[2], box[3] + 14 * S], 40 * S, fill=150)
    base.putalpha(sh.filter(ImageFilter.GaussianBlur(20 * S)))                                        # soft shadow
    d = ImageDraw.Draw(base); d.rounded_rectangle(box, 40 * S, fill=BARC + (255,), outline=(74, 72, 68, 255), width=int(1.5 * S))
    lg = Image.open(f"{HERE}/brand/logo.png").convert("RGB"); w = lg.width; e = int(w * 0.052); n = 128 * S       # crop to the ring
    lg = lg.crop((e, e, w - e, w - e)).resize((n, n), Image.LANCZOS); m = Image.new("L", (n * 4, n * 4), 0)
    ImageDraw.Draw(m).ellipse((0, 0, n * 4 - 1, n * 4 - 1), fill=255); base.paste(lg, ((PX + 22) * S, (PY + 20) * S), m.resize((n, n), Image.LANCZOS))
    d.text(((PX + 170) * S, (PY + 66) * S), "Precinct Archive", font=font("InterDisplay-Bold.otf", 36), fill=CREAM, anchor="lm")
    d.text(((PX + 170) * S, (PY + 108) * S), "@precinctarchive", font=font("Inter-SemiBold.otf", 25), fill=GREY, anchor="lm")
    lw, sw = LX[1] - LX[0], SX[1] - SX[0]
    like = [pill(lw, (45, 48, 54), thumb(42, CREAM, False), "Like", CREAM), pill(lw, CREAM, thumb(42, BARC, True), "Like", BARC)]
    sub = [pill(sw, RED, None, "Subscribe", (255, 255, 255)), pill(sw, (45, 48, 54), None, "", CREAM)]
    k = 4; n = 84 * S * k // 4; u = n / 24                                                               # pointer: tip at (3, 2)
    pts = [(3, 2), (3, 18.6), (7.1, 14.9), (9.8, 21.2), (12.7, 20), (10, 13.8), (15.5, 13.4)]; big = Image.new("RGBA", (n * 2, n * 2), (0, 0, 0, 0))
    q = [(x * u * 2, y * u * 2) for x, y in pts]; ImageDraw.Draw(big).polygon(q, fill=(255, 255, 255, 255))
    ImageDraw.Draw(big).line(q + q[:2], fill=(15, 15, 17, 255), width=int(2.6 * u), joint="curve"); cur = big.resize((n, n), Image.LANCZOS)
    shd = Image.new("RGBA", cur.size, (0, 0, 0, 0)); shd.putalpha(cur.getchannel("A").point(lambda v: v * 0.5).filter(ImageFilter.GaussianBlur(4 * S)))
    return base, like, sub, cur, shd


def put(im, x, piece, scale, cy):
    """Paste a button with its left edge at x; `scale` shrinks it around its own centre (the press)."""
    w, h = piece.size; p = piece if scale > 0.999 else piece.resize((int(w * scale), int(h * scale)), Image.LANCZOS)
    im.alpha_composite(p, (int((PX + x) * S + (w - p.width) / 2), int(cy * S - p.height / 2)))


def length(sub=SUB): return sub + TAIL


def button(t, width=640, like=LIKE, sub=SUB):
    """The bar at time t as an RGBA image (with room around it, centred), or None when it is not visible. `width` = the bar."""
    end = length(sub)
    if not 0 <= t < end: return None
    base, L, B, cur, shd = parts(); im = base.copy(); cy = PY + BH / 2
    press = lambda p: 1 - 0.06 * max(0, 1 - abs(t - p) / 0.13)
    mix = lambda a, b, p: Image.blend(a, b, smooth((t - p) / 0.14)) if t > p else a
    put(im, LX[0], mix(L[0], L[1], like), press(like), cy); put(im, SX[0], mix(B[0], B[1], sub), press(sub), cy)
    if t > sub:                                                                                      # "Subscribed" + bell that rings twice
        a = smooth((t - sub - 0.05) / 0.18); g = blank(SX[1] - SX[0], 84); f = font("Inter-SemiBold.otf", 33); tw = f.getlength("Subscribed")
        x = (g.width - tw - 50 * S) / 2; q = t - sub - 0.15
        r = 16 * math.sin(q * 22) * math.exp(-q * 3.2) if q > 0 else 0
        g.alpha_composite(bell(38, CREAM).rotate(r, Image.BICUBIC, center=(19 * S, 6 * S)), (int(x), 22 * S))
        ImageDraw.Draw(g).text((x + 50 * S, 42 * S), "Subscribed", font=f, fill=CREAM, anchor="lm")
        g.putalpha(g.getchannel("A").point(lambda v: int(v * a))); im.alpha_composite(g, ((PX + SX[0]) * S, int((cy - 42) * S)))
    A, P, Q, R = (BW + 30, BH + 78), ((LX[0] + LX[1]) / 2 + 12, BH / 2 + 8), ((SX[0] + SX[1]) / 2 + 30, BH / 2 + 10), (BW + 10, BH + 84)
    if t < like: a, b, k, bow = A, P, (t - max(0.3, like - 0.85)) / (min(0.75, like - 0.35)), 26           # hand-like: slow start, slow stop, slight arc
    elif t < sub: a, b, k, bow = P, Q, (t - like - 0.18) / max(0.2, min(0.65, sub - like - 0.28)), 14
    else: a, b, k, bow = Q, R, (t - sub - 0.45) / 0.8, -10
    k = smooth(k); x = a[0] + (b[0] - a[0]) * k; y = a[1] + (b[1] - a[1]) * k - bow * math.sin(math.pi * k)
    va = ease((t - 0.3) / 0.25) * (1 - smooth((t - sub - 0.8) / 0.4)); c = 1 - 0.14 * max(0, 1 - min(abs(t - like), abs(t - sub)) / 0.12)
    if va > 0:
        for p, (ox, oy) in ((like, P), (sub, Q)):                                                     # thin ring at the click
            if 0 < t - p < 0.4:
                z = (t - p) / 0.4; r = (10 + 40 * ease(z)) * S; o = blank(110, 110); m = 55 * S
                ImageDraw.Draw(o).ellipse((m - r, m - r, m + r, m + r), outline=(255, 255, 255, int(170 * (1 - z))), width=3 * S)
                im.alpha_composite(o, (int((PX + ox) * S - m), int((PY + oy) * S - m)))
        for src, dy in ((shd, 5 * S), (cur, 0)):
            z = src.resize((int(src.width * c), int(src.height * c)), Image.LANCZOS)
            if va < 1: z.putalpha(z.getchannel("A").point(lambda v: int(v * va)))
            im.alpha_composite(z, (int((PX + x) * S - z.width * 0.125), int((PY + y) * S - z.height * 0.083) + dy))
    a = min(ease(t / 0.35), 1 - smooth((t - end + 0.35) / 0.35)); dy = 34 * (1 - ease(t / 0.5)) + 26 * smooth((t - end + 0.35) / 0.35)
    if a < 1: im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    if dy > 0.2: im = ImageChops.offset(im, 0, int(dy * S))
    f = width / BW
    return im.resize((int((BW + 2 * PX) * f), int((BH + 2 * PY) * f)), Image.LANCZOS)


def spoken(words, start=None):
    """(start, like, sub): when the bar starts and the two clicks after that, from [(word, time)] of the spoken ask."""
    ws = [(w.lower().strip(".,;:!?\"'"), t) for w, t in words]; at = {}
    for w, t in ws:                                                        # first "subscribe" and the last "like" before it
        if w == "subscribe": at[w] = t; break
        if w == "like": at[w] = t
    if "like" not in at and "subscribe" not in at: return (start if start is not None else words[0][1] + 0.2), LIKE, SUB
    k = at.get("like", at.get("subscribe", 0) - 1.0) + 0.12; b = max(at.get("subscribe", k + 1.0) + 0.2, k + 0.55)
    s = max(0, k - 1.15); return s, k - s, b - s


def mov(out, W=1920, H=1080, fps=25, cx=520, cy=890, width=860, like=LIKE, sub=SUB):
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
                           "-c:v", "qtrle", out], stdin=subprocess.PIPE)
    for i in range(int(length(sub) * fps)):
        fr = Image.new("RGBA", (W, H), (0, 0, 0, 0)); b = button(i / fps, width, like, sub)
        fr.paste(b, (cx - b.width // 2, cy - b.height // 2)); ff.stdin.write(fr.tobytes())
    ff.stdin.close()
    if ff.wait(): sys.exit("cta.py: ffmpeg failed")


if __name__ == "__main__":
    mov(sys.argv[1])
