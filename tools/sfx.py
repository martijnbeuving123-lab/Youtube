#!/usr/bin/env python3
"""Synthesised sound design layer (no samples, no licences): typewriter clicks, risers, hits, room rumble, steam hiss.

    python3 tools/sfx.py out.wav --len 61.3 --events events.json

events.json: [{"t": 5.97, "kind": "click"}, {"t": 21.3, "kind": "riser", "dur": 2.0}, {"t": 23.33, "kind": "hit"},
              {"t": 0, "kind": "rumble", "dur": 6}, {"t": 0.5, "kind": "hiss", "dur": 3}, {"t": 33.4, "kind": "whoosh"}]
"""
import argparse, json
import numpy as np
import soundfile as sf

SR = 48000
rng = np.random.default_rng(11)


def env(n, a=0.002, r=0.05):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / r)


def bandnoise(n, lo, hi):
    x = rng.standard_normal(n)
    X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    y = np.fft.irfft(X, n)
    return y / (np.abs(y).max() + 1e-9)


def click():
    n = int(0.06 * SR)
    body = bandnoise(n, 1500, 6000) * env(n, 0.0005, 0.008)
    thock = np.sin(2 * np.pi * 180 * np.arange(n) / SR) * env(n, 0.001, 0.02) * 0.5
    return (body * 0.6 + thock) * rng.uniform(0.6, 1.0)


def mouse():
    """A soft computer-mouse click: button down, then up."""
    n = int(0.16 * SR); y = np.zeros(n)
    for at, g, lo in ((0, 1.0, 1800), (0.085, 0.55, 2600)):
        m = int(0.03 * SR); k = int(at * SR)
        y[k:k + m] += g * (bandnoise(m, lo, 7500) * env(m, 0.0004, 0.0035) + 0.35 * np.sin(2 * np.pi * 950 * np.arange(m) / SR) * env(m, 0.0004, 0.005))
    return y


def riser(d):
    n = int(d * SR); t = np.arange(n) / SR
    f = 200 + 1800 * (t / d) ** 2
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.15
    noise = bandnoise(n, 800, 9000) * 0.5
    return (tone + noise) * (t / d) ** 2.5


def hit():
    n = int(2.5 * SR); t = np.arange(n) / SR
    boom = np.sin(2 * np.pi * (48 + 30 * np.exp(-t * 8)) * t) * np.exp(-t / 0.7)
    crack = bandnoise(n, 100, 4000) * np.exp(-t / 0.08) * 0.5
    return (boom + crack) * 0.9


def rumble(d):
    n = int(d * SR)
    x = np.cumsum(rng.standard_normal(n)); x -= np.convolve(x, np.ones(4800) / 4800, "same")
    x /= np.abs(x).max() + 1e-9
    fade = np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / (0.8 * SR))
    return x * 0.35 * fade


def hiss(d):
    n = int(d * SR); t = np.arange(n) / SR
    return bandnoise(n, 2500, 12000) * 0.25 * np.sin(np.pi * t / d) ** 2


def whoosh():
    n = int(0.9 * SR); t = np.arange(n) / SR
    return bandnoise(n, 300, 5000) * np.sin(np.pi * t / 0.9) ** 3 * 0.35


def _slow(n, rate, lo=0.0, hi=1.0):
    """A slow random curve between lo and hi, `rate` changes per second."""
    k = max(4, int(n / SR * rate) + 4); return lo + (hi - lo) * np.interp(np.linspace(0, k - 1, n), np.arange(k), rng.random(k))


def _scatter(n, per_s, make, lo=0.2, hi=1.0):
    y = np.zeros(n)
    for at in rng.integers(0, n, int(n / SR * per_s)):
        x = make() * rng.uniform(lo, hi); m = min(len(x), n - at); y[at:at + m] += x[:m]
    return y


def _drop():
    m = int(0.02 * SR); return np.sin(2 * np.pi * rng.uniform(1800, 5200) * np.arange(m) / SR) * env(m, 0.0004, 0.003)


def _crack():
    m = int(0.03 * SR); return bandnoise(m, 900, 7000) * env(m, 0.0003, 0.004)


def step():
    n = int(0.22 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 78 * t) * np.exp(-t / 0.035) + 0.35 * bandnoise(n, 400, 3000) * np.exp(-t / 0.02)


def ambience(kind, d):
    """The air of a place under a scene: rain, wind, water, room, street, train, fire, crowd, night, clock, steps. Recreated, so say so in the description."""
    n = int(d * SR); t = np.arange(n) / SR
    if kind == "rain": y = bandnoise(n, 900, 9000) * 0.28 * _slow(n, 0.5, 0.8, 1) + _scatter(n, 60, _drop) * 0.25
    elif kind == "wind": y = bandnoise(n, 120, 520) * _slow(n, 0.45, 0.1, 1) + 0.25 * bandnoise(n, 500, 1300) * _slow(n, 0.6) ** 3
    elif kind == "water": y = bandnoise(n, 150, 900) * _slow(n, 1.1, 0.15, 1) ** 2 + 0.2 * bandnoise(n, 1000, 4500) * _slow(n, 1.6) ** 3
    elif kind == "street": y = bandnoise(n, 50, 260) * _slow(n, 0.3, 0.3, 1) + 0.12 * bandnoise(n, 300, 1800) * _slow(n, 0.8)
    elif kind == "train":
        y = bandnoise(n, 40, 320) * 0.6
        for k in np.arange(0.2, d - 0.3, 0.92):
            for o, g in ((0, 1), (0.17, 0.7)): x = step() * g; i = int((k + o) * SR); m = min(len(x), n - i); y[i:i + m] += 0.7 * x[:m]
    elif kind == "fire": y = bandnoise(n, 80, 600) * 0.35 * _slow(n, 3, 0.5, 1) + _scatter(n, 14, _crack) * 0.8
    elif kind == "crowd": y = sum(bandnoise(n, f, f * 2.2) * _slow(n, r, 0, 1) ** 2 for f, r in ((180, 4), (260, 5), (420, 4.5), (700, 6))) * 0.35
    elif kind == "night": y = 0.3 * bandnoise(n, 60, 300) + 0.10 * np.sin(2 * np.pi * 4100 * t) * (np.sin(2 * np.pi * 17 * t) > 0.3) * (np.sin(2 * np.pi * 0.9 * t) > 0.2)
    elif kind in ("clock", "steps"):
        y = 0.04 * bandnoise(n, 60, 400); k = 0.15
        while k < d - 0.3:
            x = click() * 0.5 if kind == "clock" else step() * rng.uniform(0.6, 1); i = int(k * SR); m = min(len(x), n - i); y[i:i + m] += x[:m]
            k += 1.0 if kind == "clock" else rng.uniform(0.54, 0.62)
    else: y = bandnoise(n, 50, 380) * 0.5                                    # room tone
    y = y * 0.055 / (np.sqrt((y ** 2).mean()) + 1e-9); f = min(int(0.8 * SR), n // 3)
    y[:f] *= np.linspace(0, 1, f); y[n - f:] *= np.linspace(1, 0, f)
    return y


def door():
    n = int(0.7 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 62 * t) * np.exp(-t / 0.09) + 0.6 * bandnoise(n, 120, 1500) * np.exp(-t / 0.05)) * 0.8


def paper():
    n = int(0.5 * SR); return bandnoise(n, 1800, 9000) * _slow(n, 22) ** 2 * np.sin(np.pi * np.arange(n) / n) * 0.35


def shutter():
    y = np.zeros(int(0.25 * SR))
    for at, g in ((0, 1), (0.09, 0.7)): m = int(0.03 * SR); k = int(at * SR); y[k:k + m] += g * bandnoise(m, 1200, 8000) * env(m, 0.0004, 0.006)
    return y * 0.7


def stamp():
    n = int(0.4 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * 95 * t) * np.exp(-t / 0.05) + 0.4 * bandnoise(n, 300, 3500) * np.exp(-t / 0.015)


def low():
    """A single deep swell without a crack: a quieter act change than riser plus hit."""
    n = int(3.2 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * 41 * t) * np.sin(np.pi * t / 3.2) ** 2 * 0.8


AMBIENT = ("rain", "wind", "water", "street", "train", "fire", "crowd", "night", "clock", "steps", "room")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--len", type=float, required=True); ap.add_argument("--events", required=True)
    a = ap.parse_args()
    out = np.zeros(int(a.len * SR) + SR)
    for e in json.load(open(a.events)):
        k = e["kind"]; d = e.get("dur", 2.0)
        s = {"click": click, "mouse": mouse, "hit": hit, "whoosh": whoosh, "door": door, "paper": paper, "shutter": shutter, "stamp": stamp, "step": step, "low": low}.get(k)
        y = s() if s else ambience(k[4:], d) if k.startswith("amb:") else {"riser": riser, "rumble": rumble, "hiss": hiss}[k](d)
        i = int(e["t"] * SR); y = y * e.get("gain", 1.0)
        out[i:i + len(y)] += y[:len(out) - i]
    out = out / max(1.0, np.abs(out).max() / 0.9)
    sf.write(a.out, np.stack([out, out], 1).astype(np.float32), SR)


if __name__ == "__main__":
    main()
