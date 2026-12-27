#!/usr/bin/env python3
"""Animated LIKE + SUBSCRIBE button (owner's decision 2026-12-27), used by render.py and short_story.py.

    ~/kvenv/bin/python tools/cta.py out.mov      # 4 s, transparent, 1920x1080, button lower left

It pops in, LIKE is pressed, SUBSCRIBE is pressed (turns into SUBSCRIBED), and it slides away. Drawn here, no stock.
"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "Anton-Regular.ttf")
DUR = 4.0


def button(t, width=640):
    """The button at time t (0-DUR) as an RGBA image of about `width` px, or None when it is not visible."""
    if not 0 <= t < DUR: return None
    s = 2; w, h = 640 * s, 120 * s
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(FONT, 50 * s)
    liked, subbed = t > 1.3, t > 2.2
    d.rounded_rectangle((0, 0, w - 1, h - 1), 60 * s, fill=(12, 12, 14, 240))
    c = (255, 221, 45, 255) if liked else (255, 255, 255, 255)
    d.rounded_rectangle((42 * s, 54 * s, 56 * s, 92 * s), 4 * s, fill=c)                              # thumb: cuff, hand, thumb
    d.rounded_rectangle((61 * s, 52 * s, 102 * s, 92 * s), 9 * s, fill=c)
    d.polygon([(61 * s, 62 * s), (76 * s, 26 * s), (86 * s, 28 * s), (87 * s, 38 * s), (83 * s, 56 * s), (61 * s, 74 * s)], fill=c)
    d.text((120 * s, 60 * s), "LIKE", font=f, fill=c, anchor="lm")
    d.rounded_rectangle((252 * s, 14 * s, 626 * s, 106 * s), 46 * s, fill=(90, 90, 96, 255) if subbed else (225, 25, 30, 255))
    d.text((439 * s, 60 * s), "SUBSCRIBED" if subbed else "SUBSCRIBE", font=f, fill=(255, 255, 255, 255), anchor="mm")
    k = 1.0
    if t < 0.25: k = 0.6 + 0.45 * t / 0.25                                                            # pop in
    elif t < 0.4: k = 1.05 - 0.05 * (t - 0.25) / 0.15
    for p in (1.3, 2.2):
        if abs(t - p) < 0.12: k = 0.94 + 0.06 * abs(t - p) / 0.12                                     # press
    im = im.resize((int(width * k), int(width * h / w * k)), Image.LANCZOS)
    a = min(1, t / 0.15, (DUR - t) / 0.3)
    if a < 1: im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    return im


def mov(out, W=1920, H=1080, fps=25, cx=430, cy=890, width=640):
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
                           "-c:v", "qtrle", out], stdin=subprocess.PIPE)
    for i in range(int(DUR * fps)):
        fr = Image.new("RGBA", (W, H), (0, 0, 0, 0)); b = button(i / fps, width)
        fr.paste(b, (cx - b.width // 2, cy - b.height // 2)); ff.stdin.write(fr.tobytes())
    ff.stdin.close()
    if ff.wait(): sys.exit("cta.py: ffmpeg failed")


if __name__ == "__main__":
    mov(sys.argv[1])
