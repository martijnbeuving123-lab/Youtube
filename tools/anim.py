#!/usr/bin/env python3
"""Animated evidence for the long video and Shorts (our own graphics, CPU only).

    python3 tools/anim.py doc out.mp4 --dur 7 --head "EXHIBIT 22 · GLADSTONE BAG" --lines "line one|line two" \
        [--hi "blood"] [--circle "12 April"] [--foot "source line"]
    python3 tools/anim.py big out.mp4 --dur 3 --text "E. B. K."  [--sub "small line"]
    python3 tools/anim.py title out.mp4 --dur 4 --text "THE CRUMBLES" --sub "Eastbourne · 1924" [--bg clip.mp4]

doc: a typed record on aged paper; the text types on (with a slow push-in), then the --hi phrase gets a red
highlighter sweep and the --circle phrase a hand-drawn red ring. Writes <out>.clicks.json with the times of the
key strokes so the sound pass can lay typewriter clicks on them.
"""
import argparse, json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1920, 1080, 25
MONO = "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf"
MONO_B = "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf"
ANTON = os.path.join(HERE, "fonts", "Anton-Regular.ttf")
BEBAS = os.path.join(HERE, "fonts", "BebasNeue-Regular.ttf")
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
INK = (38, 30, 24); RED = (190, 28, 28); CREAM = (236, 226, 204)


def paper(w, h, seed=3):
    rng = np.random.default_rng(seed)
    base = np.ones((h, w, 3), np.float32) * [214, 201, 172]
    n = rng.standard_normal((h // 4, w // 4)).astype(np.float32)
    n = np.array(Image.fromarray(((n * 20) + 128).clip(0, 255).astype(np.uint8)).resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(3)), np.float32) - 128
    base += n[..., None] * 0.6
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    base *= np.clip(1.05 - 0.25 * r ** 2, 0.6, 1)[..., None]
    for _ in range(6):  # foxing spots
        cx, cy, rr = rng.integers(0, w), rng.integers(0, h), rng.integers(8, 40)
        base[max(0, cy - rr):cy + rr, max(0, cx - rr):cx + rr] *= 0.96
    return Image.fromarray(base.clip(0, 255).astype(np.uint8))


def desk(rng_seed=1):
    a = np.ones((H, W, 3), np.float32) * [22, 19, 16]
    n = np.random.default_rng(rng_seed).standard_normal((H // 8, W // 8)).astype(np.float32)
    n = np.array(Image.fromarray(((n * 30) + 128).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(6)), np.float32) - 128
    a += n[..., None] * 0.25
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def writer(out, n):
    return subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                             "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)


def grain(fr, i, rng):
    a = np.asarray(fr, np.float32)
    g = rng.standard_normal((H // 2, W // 2)).astype(np.float32)
    g = np.repeat(np.repeat(g, 2, 0), 2, 1)[:H, :W]
    a = a * (1 + 0.02 * math.sin(i * 1.9)) + g[..., None] * 6
    return a.clip(0, 255).astype(np.uint8)


def doc(out, dur, head, lines, hi="", circle="", foot=""):
    n = int(dur * FPS); rng = np.random.default_rng(5)
    pw, ph = 1500, 860
    pap = paper(pw, ph)
    fh, fb, ff = ImageFont.truetype(MONO_B, 44), ImageFont.truetype(MONO, 50), ImageFont.truetype(SERIF_I, 30)
    import textwrap  # 14 Dec: lines over ~44 mono characters ran off the card (7 of 83 cards in Maybrick); wrap them
    lines = [w for l in lines for w in (textwrap.wrap(l, 44) or [""])]
    # 28 Dec: short cards were small print on an empty sheet; grow the type to fill it (long cards keep size 50)
    bs = int(min(84, max(50, min((pw - 170) / (0.602 * max([len(l) for l in lines] + [1])), 400 / max(1, len(lines))))))
    step = int(bs * 1.48); fb = ImageFont.truetype(MONO, bs); q = bs / 50
    fh = ImageFont.truetype(MONO_B, int(min(60, (pw - 170) / (0.602 * max(1, len(head)))))); ff = ImageFont.truetype(SERIF_I, 36)
    full = [(head, fh, 70)] + [(l, fb, 0) for l in lines]
    total = sum(len(t) for t, _, _ in full)
    t_type = min(dur * 0.55, 0.045 * total + 0.5)
    clicks = []
    p = writer(out, n)
    d0 = desk()
    for i in range(n):
        t = i / FPS
        k = int(total * min(1, t / t_type))
        page = pap.copy(); d = ImageDraw.Draw(page)
        y = 70; shown = 0; positions = {}
        for j, (txt, f, gap) in enumerate(full):
            vis = txt[:max(0, min(len(txt), k - shown))]; shown += len(txt)
            x = 80
            d.text((x, y), vis, font=f, fill=INK)
            positions[j] = (x, y, f, txt)
            if j == 0:
                d.line((80, y + 78, pw - 80, y + 78), fill=(120, 95, 70), width=3)
            y += 100 if j == 0 else step
            y += gap
        after = t - t_type
        for phrase, kind in ((hi, "hi"), (circle, "circle")):
            if not phrase or after < 0:
                continue
            for j, (x, yy, f, txt) in positions.items():
                if phrase in txt:
                    x0 = x + d.textlength(txt[:txt.index(phrase)], font=f); x1 = x0 + d.textlength(phrase, font=f)
                    prog = min(1, max(0, (after - (0 if kind == "hi" else 0.8)) / 0.7))
                    if kind == "hi" and prog > 0:
                        ov = Image.new("RGBA", page.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
                        od.rectangle((x0 - 6, yy + 4 * q, x0 - 6 + (x1 - x0 + 12) * prog, yy + 60 * q), fill=(205, 40, 40, 90))
                        page = Image.alpha_composite(page.convert("RGBA"), ov).convert("RGB"); d = ImageDraw.Draw(page)
                    if kind == "circle" and prog > 0:
                        cx, cy, rx, ry = (x0 + x1) / 2, yy + 30 * q, (x1 - x0) / 2 + 28, 48 * q
                        pts = [(cx + rx * math.cos(a) + 3 * math.sin(a * 3), cy + ry * math.sin(a)) for a in np.linspace(-2.6, -2.6 + 2 * math.pi * 1.08 * prog, 80)]
                        d.line(pts, fill=RED, width=7, joint="curve")
        if foot:
            d.text((80, ph - 76), foot, font=ff, fill=(110, 90, 70))
        if k < total and i % 2 == 0 and (not clicks or t - clicks[-1] > 0.07):
            clicks.append(round(t, 3))
        z = 1.0 + 0.06 * (t / dur)
        pg = page.resize((int(pw * z * 1.08), int(ph * z * 1.08)), Image.LANCZOS)
        fr = d0.copy()
        sh = Image.new("RGBA", fr.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle(((W - pg.width) // 2 + 18, (H - pg.height) // 2 + 22, (W + pg.width) // 2 + 18, (H + pg.height) // 2 + 22), fill=(0, 0, 0, 140))
        fr = Image.alpha_composite(fr.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(18))).convert("RGB")
        fr.paste(pg, ((W - pg.width) // 2, (H - pg.height) // 2))
        p.stdin.write(grain(fr, i, rng).tobytes())
    p.stdin.close(); p.wait()
    json.dump(clicks, open(out + ".clicks.json", "w"))


def big(out, dur, text, sub=""):
    n = int(dur * FPS); rng = np.random.default_rng(7)
    f = ImageFont.truetype(MONO_B, 220); fs = ImageFont.truetype(SERIF_I, 46)
    p = writer(out, n); d0 = desk(3); clicks = []
    for i in range(n):
        t = i / FPS
        k = int(len(text) * min(1, t / (0.18 * len(text) + 0.2)))
        fr = d0.copy(); d = ImageDraw.Draw(fr)
        s = text[:k]; w = d.textlength(text, font=f)
        d.text(((W - w) / 2, H / 2 - 150), s, font=f, fill=CREAM)
        if sub and k >= len(text):
            ws = d.textlength(sub, font=fs); d.text(((W - ws) / 2, H / 2 + 120), sub, font=fs, fill=(170, 150, 120))
        if k < len(text) and text[k - 1:k].strip() and (not clicks or t - clicks[-1] > 0.15):
            clicks.append(round(t, 3))
        p.stdin.write(grain(fr, i, rng).tobytes())
    p.stdin.close(); p.wait(); json.dump(clicks, open(out + ".clicks.json", "w"))


def title(out, dur, text, sub="", bg=""):
    n = int(dur * FPS); rng = np.random.default_rng(9)
    f = ImageFont.truetype(ANTON, 190); fs = ImageFont.truetype(BEBAS, 64)
    frames = None
    if bg:
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", bg, "-t", str(dur), "-vf", f"scale={W}:{H},fps={FPS}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        frames = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    p = writer(out, n)
    for i in range(n):
        t = i / FPS
        fr = Image.fromarray((frames[min(i, len(frames) - 1)] * 0.45).astype(np.uint8)) if frames is not None else desk(4)
        d = ImageDraw.Draw(fr)
        a = min(1, t / 0.6)
        w = d.textlength(text, font=f)
        col = tuple(int(c * a) for c in CREAM)
        d.text(((W - w) / 2, H / 2 - 140), text, font=f, fill=col)
        if sub:
            ws = d.textlength(sub, font=fs); b = min(1, max(0, (t - 0.5) / 0.6))
            d.rectangle(((W - ws) / 2 - 20, H / 2 + 90, (W + ws) / 2 + 20, H / 2 + 165), fill=tuple(int(c * b) for c in RED))
            d.text(((W - ws) / 2, H / 2 + 92), sub, font=fs, fill=tuple(int(c * b) for c in CREAM))
        p.stdin.write(grain(fr, i, rng).tobytes())
    p.stdin.close(); p.wait()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("kind", choices=["doc", "big", "title"]); ap.add_argument("out")
    ap.add_argument("--dur", type=float, default=6); ap.add_argument("--head", default=""); ap.add_argument("--lines", default="")
    ap.add_argument("--hi", default=""); ap.add_argument("--circle", default=""); ap.add_argument("--foot", default="")
    ap.add_argument("--text", default=""); ap.add_argument("--sub", default=""); ap.add_argument("--bg", default="")
    a = ap.parse_args()
    if a.kind == "doc":
        doc(a.out, a.dur, a.head, [l for l in a.lines.split("|") if l], a.hi, a.circle, a.foot)
    elif a.kind == "big":
        big(a.out, a.dur, a.text, a.sub)
    else:
        title(a.out, a.dur, a.text, a.sub, a.bg)
