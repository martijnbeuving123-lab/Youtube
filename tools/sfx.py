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


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--len", type=float, required=True); ap.add_argument("--events", required=True)
    a = ap.parse_args()
    out = np.zeros(int(a.len * SR) + SR)
    for e in json.load(open(a.events)):
        k = e["kind"]; d = e.get("dur", 2.0)
        s = {"click": click, "mouse": mouse, "hit": hit, "whoosh": whoosh}.get(k)
        y = s() if s else {"riser": riser, "rumble": rumble, "hiss": hiss}[k](d)
        i = int(e["t"] * SR); y = y * e.get("gain", 1.0)
        out[i:i + len(y)] += y[:len(out) - i]
    out = out / max(1.0, np.abs(out).max() / 0.9)
    sf.write(a.out, np.stack([out, out], 1).astype(np.float32), SR)


if __name__ == "__main__":
    main()
