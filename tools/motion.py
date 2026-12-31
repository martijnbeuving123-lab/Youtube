#!/usr/bin/env python3
"""Make archive stills move: 2.5D parallax shots with an archive film grade (CPU only, no AI imagery).

    ~/kvenv/bin/python tools/motion.py <image> <out.mp4> --dur 6 [--mode auto|portrait|depth|flat]
        [--move in|out|left|right|up] [--focus x,y] [--fog 0.0-1.0] [--w 1920 --h 1080]

How it works (the picture itself is never redrawn or generated):
- portrait: the person is cut out (U2Net, tools/models/u2net.onnx), the background behind them is
  filled from its surroundings (OpenCV inpaint) and the two layers move at different speeds, so the
  person floats a few per cent in front of the room. The face is never warped.
- depth: a depth map (MiDaS small, tools/models/midas_small.onnx) shifts near pixels more than far
  ones as the camera drifts: buildings, streets, rooms gain depth.
- flat: a plain slow move (documents, maps).
Every mode adds the house archive grade: temporal grain, gentle flicker, gate weave, vignette, and
optional drifting fog. Models come from GitHub releases (isl-org/MiDaS v2_1, danielgatis/rembg).
"""
import argparse, os, subprocess, sys
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
M = os.path.join(HERE, "models")
_S = {}
# One look per film (edit.json "tone"), so films do not all share one sepia. BGR gains, contrast, black lift, grain.
TONES = {"sepia": ((0.86, 0.95, 1.05), 1.00, 0, 7), "silver": ((1.00, 1.00, 1.00), 1.14, 0, 8), "cold": ((1.10, 1.00, 0.88), 1.10, 0, 6),
         "ember": ((0.72, 0.90, 1.12), 1.08, 0, 7), "green": ((0.90, 1.03, 0.93), 1.08, 4, 9), "faded": ((0.95, 0.98, 1.02), 0.88, 16, 6)}
TONE = "sepia"


def sess(name):
    import onnxruntime as ort
    if name not in _S:
        _S[name] = ort.InferenceSession(os.path.join(M, name), providers=["CPUExecutionProvider"])
    return _S[name]


def norm_in(img, size):
    x = cv2.resize(img, (size, size), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    x = (x - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]
    return x.transpose(2, 0, 1)[None].astype(np.float32)


def depth_map(img):
    s = sess("midas_small.onnx")
    d = s.run(None, {s.get_inputs()[0].name: norm_in(img, 256)})[0][0]
    d = cv2.resize(d, (img.shape[1], img.shape[0]), interpolation=cv2.INTER_CUBIC)
    d = (d - d.min()) / max(1e-6, d.max() - d.min())
    return cv2.GaussianBlur(d, (0, 0), 3)


def subject_mask(img):
    s = sess("u2net.onnx")
    m = s.run(None, {s.get_inputs()[0].name: norm_in(img, 320)})[0][0, 0]
    m = (m - m.min()) / max(1e-6, m.max() - m.min())
    m = cv2.resize(m, (img.shape[1], img.shape[0]), interpolation=cv2.INTER_CUBIC)
    return np.clip((m - 0.35) / 0.3, 0, 1)


def stage(img, W, H, side):
    """A tall portrait on a 16:9 stage: the photo at full height, feathered into a dark blurred copy of itself."""
    h, w = img.shape[:2]
    S = 1600 / h
    p = cv2.resize(img, None, fx=S, fy=S, interpolation=cv2.INTER_LANCZOS4)
    ph, pw = p.shape[:2]; CW = int(ph * W / H)
    bg = cv2.resize(img, (CW, ph), interpolation=cv2.INTER_AREA)
    bg = (cv2.GaussianBlur(bg, (0, 0), 60) * 0.28).astype(np.uint8)
    x0 = {"left": int(CW * 0.12), "right": CW - pw - int(CW * 0.12)}.get(side, (CW - pw) // 2)
    feather = np.ones((ph, pw), np.float32)
    k = int(pw * 0.12)
    ramp = np.linspace(0, 1, k, dtype=np.float32)
    feather[:, :k] *= ramp; feather[:, -k:] *= ramp[::-1]
    feather[-k:, :] *= ramp[::-1][:, None]
    out = bg.astype(np.float32)
    out[:, x0:x0 + pw] = out[:, x0:x0 + pw] * (1 - feather[..., None]) + p * feather[..., None]
    return out.astype(np.uint8)


def fill_frame(img, W, H, focus, side="center"):
    """Crop the image to the frame's aspect around the focus point; never smaller than the frame.
    Tall portraits are staged on a 16:9 background instead of being cropped to the face."""
    h, w = img.shape[:2]
    if w / h < 1.0:
        return stage(img, W, H, side)
    ar = W / H
    if w / h > ar:
        cw, ch = int(h * ar), h
    else:
        cw, ch = w, int(w / ar)
    fx, fy = focus
    x0 = int(np.clip(fx * w - cw / 2, 0, w - cw)); y0 = int(np.clip(fy * h - ch / 2, 0, h - ch))
    return img[y0:y0 + ch, x0:x0 + cw]


def ease(t):
    return t * t * (3 - 2 * t)


def warp(img, scale, dx, dy, W, H):
    """Scale about the centre and shift (in output pixels); returns W x H."""
    h, w = img.shape[:2]
    s = scale * max(W / w, H / h)
    Mx = np.float32([[s, 0, W / 2 - s * w / 2 + dx], [0, s, H / 2 - s * h / 2 + dy]])
    return cv2.warpAffine(img, Mx, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


class Grade:
    def __init__(self, W, H, n, fog, seed):
        self.rng = np.random.default_rng(seed)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        self.vig = np.clip(1.08 - 0.42 * r ** 2.2, 0.35, 1)[..., None]
        self.fog = fog
        if fog > 0:
            f = self.rng.random((H // 40 + 4, W // 40 + 8)).astype(np.float32)
            f = cv2.resize(f, (f.shape[1] * 40, f.shape[0] * 40), interpolation=cv2.INTER_CUBIC)
            self.fogtex = cv2.GaussianBlur(f, (0, 0), 60)
            self.fogtex = (self.fogtex - self.fogtex.min()) / (self.fogtex.max() - self.fogtex.min())
        self.W, self.H, self.n = W, H, n
        self.grains = []
        for _ in range(8):  # a small pool of grain frames, cycled (much faster than one per frame)
            g = self.rng.standard_normal((H // 2, W // 2)).astype(np.float32)
            self.grains.append(cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR)[..., None] * TONES[TONE][3])

    def __call__(self, fr, i):
        f = fr.astype(np.float32)
        if self.fog > 0:
            ox = int(i * 1.2) % (self.fogtex.shape[1] - self.W)
            fg = self.fogtex[0:self.H, ox:ox + self.W][..., None]
            f = f + (fg * 255 - f * 0.2) * 0.22 * self.fog
        f *= 1 + 0.025 * np.sin(i * 1.9) + 0.012 * self.rng.standard_normal()
        f = f * self.vig + self.grains[(i * 3 + int(self.rng.integers(0, 8))) % 8]
        if self.rng.random() < 0.06:  # a passing dust fleck
            x, y = self.rng.integers(0, self.W), self.rng.integers(0, self.H)
            cv2.circle(f, (int(x), int(y)), int(self.rng.integers(1, 3)), (215, 210, 200), -1)
        return np.clip(f, 0, 255).astype(np.uint8)


def render_print(src, out, dur, move, W, H, fps, seed):
    """A print on coloured paper (videos/snyder/colour.py, 30 Dec 2026): <name>.bg.jpg and <name>.fg.png move at different speeds; true colours."""
    two = os.path.exists(src[:-4] + ".fg.png"); bg = cv2.imread(src[:-4] + ".bg.jpg" if two else src); fg = cv2.imread(src[:-4] + ".fg.png", -1) if two else None
    rng = np.random.default_rng(seed); n = max(1, int(dur * fps)); gr = [cv2.resize(rng.integers(0, 9, (H // 2, W // 2, 1), np.uint8), (W, H), interpolation=cv2.INTER_LINEAR) for _ in range(6)]; gr = [cv2.merge([g, g, g]) for g in gr]
    a = fg[..., 3:].astype(np.float32) / 255 if two else None; pm = np.dstack([fg[..., :3].astype(np.float32) * a, a * 255]) if two else None      # premultiplied, so edges stay clean
    h, w = bg.shape[:2]; k = W / 1920; spin = (1 if seed % 2 else -1) * .5; long = min(1.0, dur / 5); dirx, diry = {"left": (1, 0), "right": (-1, 0), "up": (0, -1)}.get(move, (0, 0))
    def M(z, dx, dy, r): m = cv2.getRotationMatrix2D((w / 2, h / 2), r, z * max(W / w, H / h)); m[0, 2] += W / 2 - w / 2 + dx; m[1, 2] += H / 2 - h / 2 + dy; return m
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(n):
        t = i / max(1, n - 1); t = t if dur < 3 else .5 * t + .5 * ease(t); q = t if move != "out" else 1 - t; s = (t - .5) * long
        f = cv2.warpAffine(bg, M(1.045 + .05 * q * long, dirx * 26 * k * s, diry * 18 * k * s, 0), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        if two:
            g = cv2.warpAffine(pm, M(1.0 + .09 * q * long, dirx * 80 * k * s, diry * 50 * k * s, spin * s), (W, H), flags=cv2.INTER_LINEAR); al = 1 - g[..., 3:] / 255
            f = cv2.convertScaleAbs(f * al + g[..., :3])
        p.stdin.write(cv2.subtract(cv2.add(f, gr[i % 6]), (4, 4, 4, 0)).tobytes())
    p.stdin.close(); p.wait()
    return "print"


def render(src, out, dur=6.0, mode="auto", move="in", focus=(0.5, 0.4), fog=0.0, W=1920, H=1080, fps=25, sepia=True, seed=1, side="right", clean=False):
    """clean=True (modern cases): true colours, a plain slow move, no grain, vignette, fog or cut-outs."""
    if os.path.basename(src).startswith("c_"): return render_print(src, out, dur, move, W, H, fps, seed)
    if clean:
        sepia, mode, fog = False, "flat", 0.0
    img = cv2.imread(src)
    if img is None:
        sys.exit(f"cannot read {src}")
    if sepia:
        (cb, cg, cr), con, lift, _ = TONES[TONE]
        g = (cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32) - 118) * con + 118 + lift
        img = np.clip(np.stack([g * cb, g * cg, g * cr], -1), 0, 255).astype(np.uint8)  # BGR: warm
    img = fill_frame(img, W, H, focus, side)
    if max(img.shape[:2]) < 1600:  # upscale small plates before moving them (plain resampling, no AI)
        k = 1600 / max(img.shape[:2])
        img = cv2.resize(img, None, fx=k, fy=k, interpolation=cv2.INTER_LANCZOS4)
    if mode == "auto":
        m = subject_mask(img)
        mode = "portrait" if 0.08 < m.mean() < 0.6 else "depth"
    n = int(dur * fps)
    grade = Grade(W, H, n, fog, seed)
    sx = {"left": 1, "right": -1}.get(move, 0); sy = -1 if move == "up" else 0
    z0, z1 = (1.0, 1.08) if move != "out" else (1.08, 1.0)

    if mode == "portrait":
        m = subject_mask(img)
        hole = (cv2.dilate((m > 0.1).astype(np.uint8), np.ones((25, 25), np.uint8)) * 255)
        small = cv2.resize(img, None, fx=0.25, fy=0.25); hs = cv2.resize(hole, (small.shape[1], small.shape[0]))
        bg = cv2.inpaint(small, hs, 9, cv2.INPAINT_TELEA)
        bg = cv2.GaussianBlur(cv2.resize(bg, (img.shape[1], img.shape[0]), interpolation=cv2.INTER_CUBIC), (0, 0), 6)
        bg = np.where(hole[..., None] > 0, bg, img)
        a = cv2.GaussianBlur(m, (0, 0), 2)[..., None]
    elif mode == "depth":
        d = depth_map(img)
        h, w = d.shape
        xx, yy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))

    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                          "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
                          "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(n):
        t = ease(i / max(1, n - 1))
        wx, wy = (0, 0) if clean else (1.5 * np.sin(i * 0.37), 1.0 * np.cos(i * 0.29))  # gate weave
        if mode == "portrait":
            z = z0 + (z1 - z0) * t
            b = warp(bg, z, sx * 30 * t + wx, sy * 20 * t + wy, W, H)
            fz = z * (1 + 0.035 * t if move != "out" else 1 + 0.035 * (1 - t))
            f = warp(img, fz, sx * 55 * t + wx, sy * 35 * t + wy, W, H)
            al = warp(a, fz, sx * 55 * t + wx, sy * 35 * t + wy, W, H)[..., None]
            fr = (f * al + b * (1 - al)).astype(np.uint8)
        elif mode == "depth":
            amp = 0.035 * w
            shx = (d - 0.5) * amp * (t - 0.5) * (sx if sx else 1)
            shy = (d - 0.5) * amp * 0.3 * (t - 0.5) * (sy if sy else 0)
            r = cv2.remap(img, xx - shx, yy - shy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            fr = warp(r, z0 + (z1 - z0) * t, wx, wy, W, H)
        else:
            fr = warp(img, z0 + (z1 - z0) * t, sx * 40 * t + wx, sy * 30 * t + wy, W, H)
        p.stdin.write((fr if clean else grade(fr, i)).tobytes())
    p.stdin.close(); p.wait()
    return mode


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("out")
    ap.add_argument("--dur", type=float, default=6); ap.add_argument("--mode", default="auto")
    ap.add_argument("--move", default="in"); ap.add_argument("--focus", default="0.5,0.4")
    ap.add_argument("--fog", type=float, default=0.0); ap.add_argument("--w", type=int, default=1920); ap.add_argument("--h", type=int, default=1080)
    ap.add_argument("--no-sepia", action="store_true"); ap.add_argument("--side", default="right")
    a = ap.parse_args()
    fx, fy = map(float, a.focus.split(","))
    print(render(a.src, a.out, a.dur, a.mode, a.move, (fx, fy), a.fog, a.w, a.h, sepia=not a.no_sepia, side=a.side))
