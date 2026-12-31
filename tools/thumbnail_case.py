#!/usr/bin/env python3
"""Thumbnail v2 ("case portrait"): one big real face, one real scene, 1-3 big words, one red accent.

    ~/kvenv/bin/python tools/thumbnail_case.py out.jpg --portrait face.jpg --scene scene.jpg \
        --text "THE *BUNGALOW*" [--label "THE CRUMBLES · 1924"] [--circle x,y,r] [--inset object.jpg] [--side right]

Rules it applies (reports/strategy/2026-12-13-research-packaging.md): the face fills ~45-55% of the frame and is
cut out from its own photo (U2Net) so it stands in front of the scene; words are 1-3, huge, cream, with *one word*
in red; blacks are lifted (never pure black, so it does not vanish in dark mode); an optional red circle marks one
real detail on the scene; everything is real archive material, nothing generated.
"""
import argparse, os, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from motion import subject_mask  # noqa: E402

W, H = 1280, 720
CREAM = (255, 240, 200); RED = (235, 32, 32); YELLOW = (255, 214, 64)
ANTON = os.path.join(HERE, "fonts", "Anton-Regular.ttf")
BEBAS = os.path.join(HERE, "fonts", "BebasNeue-Regular.ttf")


VIVID = True
COLOUR = False


def tone(img, warm=True, contrast=1.25, lift=18, cool=False):
    if COLOUR:  # modern cases: the photo's own colours, only a little more contrast
        return np.clip((img.astype(np.float32) - 128) * (1 + (contrast - 1) * 0.5) + 132, 0, 255).astype(np.uint8)
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)
    g = np.clip((g - 128) * contrast + 128, 0, 255)
    g = lift + g * (255 - lift) / 255
    if VIVID:
        # split-tone (no colourisation of anyone's features: one tone ramp for the whole picture)
        t = (g / 255.0)[..., None]
        sh = np.array([62, 44, 20] if cool else [40, 46, 70], np.float32)       # BGR shadows: teal-blue / warm brown
        hi = np.array([150, 205, 255] if not cool else [205, 215, 225], np.float32)  # BGR highlights: amber / cold
        out = sh * (1 - t) + hi * t
        out = out * (0.55 + 0.45 * t) + (g[..., None] * 0.25)
        return np.clip(out * 1.05, 0, 255).astype(np.uint8)
    if warm:
        out = np.stack([g * 0.84, g * 0.94, g * 1.04], -1)
    else:
        out = np.stack([g, g, g], -1)
    return np.clip(out, 0, 255).astype(np.uint8)


def cover(img, w, h, fx=0.5, fy=0.5):
    ih, iw = img.shape[:2]; s = max(w / iw, h / ih)
    r = cv2.resize(img, (int(iw * s + 1), int(ih * s + 1)), interpolation=cv2.INTER_LANCZOS4)
    x0 = int(np.clip(fx * r.shape[1] - w / 2, 0, r.shape[1] - w)); y0 = int(np.clip(fy * r.shape[0] - h / 2, 0, r.shape[0] - h))
    return r[y0:y0 + h, x0:x0 + w]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out"); ap.add_argument("--portrait", required=True); ap.add_argument("--scene", required=True)
    ap.add_argument("--text", required=True); ap.add_argument("--label", default="")
    ap.add_argument("--circle", default=""); ap.add_argument("--inset", default="")
    ap.add_argument("--side", default="right"); ap.add_argument("--scene-focus", default="0.5,0.5"); ap.add_argument("--muted", action="store_true"); ap.add_argument("--framed", action="store_true", help="show the portrait whole and unaltered in a frame (police press photos)"); ap.add_argument("--colour", action="store_true", help="modern cases: keep the real colours")
    ap.add_argument("--face-height", type=float, default=1.05, help="portrait height as a fraction of the frame")
    ap.add_argument("--pcrop", default="", help="crop the portrait first: x0,y0,x1,y1 as fractions (head and shoulders)")
    a = ap.parse_args()

    global VIVID, COLOUR
    VIVID, COLOUR = not a.muted, a.colour
    fx, fy = map(float, a.scene_focus.split(","))
    scene = cv2.imread(a.scene)
    bg = tone(cover(scene, W, H, fx, fy), contrast=1.15, lift=22, cool=True).astype(np.float32)
    bg = cv2.GaussianBlur(bg, (0, 0), 1.2) * 0.62
    # darken the text side a little more, keep detail
    xs = np.linspace(0, 1, W, dtype=np.float32)
    ramp = (0.78 + 0.22 * xs) if a.side == "right" else (1.0 - 0.22 * xs)
    bg *= ramp[None, :, None]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    bg *= np.clip(1.1 - 0.45 * r ** 2, 0.45, 1)[..., None]
    canvas = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)[:, :, ::-1])

    if a.circle:  # red circle on a real detail of the scene, in canvas pixels
        cx, cy, cr = map(int, a.circle.split(","))
        d = ImageDraw.Draw(canvas)
        for k in range(3):
            d.ellipse((cx - cr - k, cy - cr - k, cx + cr + k, cy + cr + k), outline=RED, width=7)

    # the face: cut out, toned, big
    p = cv2.imread(a.portrait)
    if a.pcrop:
        x0, y0, x1, y1 = map(float, a.pcrop.split(","))
        hh, ww = p.shape[:2]; p = p[int(y0 * hh):int(y1 * hh), int(x0 * ww):int(x1 * ww)]
    m = np.ones(p.shape[:2], np.float32) if a.framed else subject_mask(p)
    pt = tone(p, contrast=1.3, lift=10)
    if a.framed:
        a.face_height, pt = 0.86, p
    ph = int(H * a.face_height); s = ph / p.shape[0]
    pt = cv2.resize(pt, (int(p.shape[1] * s), ph), interpolation=cv2.INTER_LANCZOS4)
    mm = cv2.resize(m, (pt.shape[1], ph), interpolation=cv2.INTER_CUBIC)
    mm = cv2.GaussianBlur(mm, (0, 0), 1.5)
    face = Image.fromarray(pt[:, :, ::-1])
    if not a.framed:
        face = face.filter(ImageFilter.UnsharpMask(2, 80, 2))
    alpha = Image.fromarray((np.clip(mm, 0, 1) * 255).astype(np.uint8))
    px = W - face.width + int(face.width * 0.06) if a.side == "right" else -int(face.width * 0.06)
    py = H - ph + int(H * 0.03)
    if a.framed:
        px, py = (W - face.width - 60 if a.side == "right" else 60), (H - ph) // 2
        ImageDraw.Draw(canvas).rectangle((px - 8, py - 8, px + face.width + 8, py + ph + 8), fill=CREAM)
        a_glow = 0.0
    else:
        a_glow = 0.45 if VIVID else 0.55
    # soft rim glow behind the subject
    glow = Image.new("L", canvas.size, 0); glow.paste(alpha, (px, py))
    glow = glow.filter(ImageFilter.GaussianBlur(22))
    canvas = Image.composite(Image.new("RGB", canvas.size, (255, 170, 80) if VIVID else (120, 104, 84)), canvas, glow.point(lambda v: int(v * a_glow)))
    canvas.paste(face, (px, py), alpha)

    if a.inset:
        o = Image.open(a.inset).convert("RGB" if a.colour else "L").convert("RGB")
        o.thumbnail((300, 220)); ox = 40 if a.side == "right" else W - o.width - 40; oy = H - o.height - 40
        d = ImageDraw.Draw(canvas); d.rectangle((ox - 6, oy - 6, ox + o.width + 6, oy + o.height + 6), fill=CREAM)
        canvas.paste(o, (ox, oy))

    d = ImageDraw.Draw(canvas)
    lines = a.text.split("|")
    tx = 56 if a.side == "right" else W // 2 + 20
    maxw = W * 0.52
    size = 170
    f = ImageFont.truetype(ANTON, size)
    while any(d.textlength(l.replace("*", ""), font=f) > maxw for l in lines) and size > 60:
        size -= 6; f = ImageFont.truetype(ANTON, size)
    lh = int(size * 1.02)
    y = (H - lh * len(lines)) // 2 - (20 if a.label else 0)
    if a.label:
        lf = ImageFont.truetype(BEBAS, 46)
        d.rectangle((tx, y - 70, tx + d.textlength(a.label, font=lf) + 24, y - 18), fill=RED)
        d.text((tx + 12, y - 70), a.label, font=lf, fill=CREAM)
    for l in lines:
        x = tx
        for i, part in enumerate(l.split("*")):
            if not part:
                continue
            col = RED if i % 2 == 1 else CREAM
            for ox, oy in ((4, 5), (2, 3)):
                d.text((x + ox, y + oy), part, font=f, fill=(15, 12, 10))
            d.text((x, y), part, font=f, fill=col)
            x += d.textlength(part, font=f)
        y += lh
    canvas.save(a.out, quality=92)
    print(a.out)


if __name__ == "__main__":
    main()
