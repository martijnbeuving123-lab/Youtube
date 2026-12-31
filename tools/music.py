"""Score a video scene by scene (synthesised here: no samples, no licence needed).

    ~/kvenv/bin/python tools/music.py videos/<slug>            # picks a sound that differs from the last films
    ~/kvenv/bin/python tools/music.py videos/<slug> --seed 7   # another take: other instruments, theme, key and tempo

Replaces the old 22-minute pad (owner, 29 Dec 2026: "saaie achtergrondmuziek"). Run it AFTER the voice and edit.json
exist: it follows the real clock of the video, so a mood change lands on the word where the story turns.

Give beats in edit.json a "mood"; it holds until the next beat that names one:
  tension  ticking clock, muted bass pulse, heartbeat: something is about to happen
  chase    drums and a driving ostinato that keep building: a hunt, a flight, a search, a race against time
  dread    low drone, lonely piano notes: we know what is coming and they do not
  reveal   a hit, then wide open chords: the answer, the find, the verdict
  sorrow   slow piano, almost nothing else: the victim
  calm     light pulse: explanation; use it sparingly
  silence  nothing at all: the sentence that must land
Every film has its own sound (owner, 29 Dec 2026: "niet elke keer dezelfde muziek"): the seed chooses the lead instrument, drum, clock, key,
tempo, chords, rhythm and a four-note theme that returns through the film. channel/music-log.csv remembers them; the lead of the last
five films and the key of the last three are never used again. The narrator is the only thing that stays the same.
Writes assets/audio/music.wav and "music" in audio.json. Use "music_db": -17 in edit.json with this score.
"""
import argparse, csv, datetime, hashlib, json, os, sys
import numpy as np
import soundfile as sf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import timing  # noqa: E402

SR = 48000
NOTES = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}
MOODS = ("tension", "chase", "dread", "reveal", "sorrow", "calm", "silence")
# four-chord loops in a minor key (semitones from the tonic); the seed picks one, so videos do not sound alike
PROGS = [[(0, 3, 7), (-4, 0, 3), (3, 7, 10), (-2, 2, 5)], [(0, 3, 7), (5, 8, 12), (-4, 0, 3), (7, 11, 14)],
         [(0, 3, 7), (1, 5, 8), (0, 3, 7), (-2, 2, 5)], [(0, 3, 7), (-2, 2, 5), (-4, 0, 3), (-5, -1, 2)]]
LEADS = ("piano", "guitar", "glass", "cello", "felt", "organ", "harp")
DRUMS = ("deep", "frame", "metal"); TICKS = ("clock", "wood", "none")
OSTS = ([0, 0, 2, 0, 9, 0, 1, 0], [0, 1, 2, 1, 9, 1, 2, 1], [0, 0, 0, 2, 0, 0, 1, 2], [0, 9, 2, 9, 1, 9, 2, 0], [0, 0, 1, 1, 2, 2, 9, 2])     # 0-2 = chord notes, 9 = octave
KICKS = (((0, 1), (1.5, 0.6), (2.5, 0.75)), ((0, 1), (1, 0.5), (2, 0.9), (3.5, 0.6)), ((0, 1), (0.75, 0.6), (1.5, 0.8), (3, 0.7)), ((0, 1), (2, 0.8)))
LOG = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "channel", "music-log.csv")
LEVEL = {"tension": 0.115, "chase": 0.155, "dread": 0.085, "reveal": 0.14, "sorrow": 0.075, "calm": 0.07}   # RMS


class Score:
    def __init__(self, key=None, seed=1):
        self.__dict__.update(traits(seed)); key = key or self.key; self.key = key
        self.rng = np.random.default_rng(seed); self.tonic = 110.0 * 2 ** ((NOTES[key] - 9) / 12)
        self.memo = {}
        n = int(2.2 * SR); t = np.arange(n) / SR
        self.ir = [self._soft(self.rng.standard_normal(n) * np.exp(-t / 0.5), 5) for _ in range(2)]   # two sides of one room
        self.ir = [x / np.sqrt((x ** 2).sum()) for x in self.ir]

    @staticmethod
    def _soft(x, k): return np.convolve(x, np.ones(k) / k, "same")

    def hz(self, semi): return self.tonic * 2 ** (semi / 12)

    def note(self, kind, semi=0):
        """One struck sound, made once and reused."""
        if (kind, semi) in self.memo: return self.memo[kind, semi]
        f = self.hz(semi); two = 2 * np.pi
        if kind == "bass":       # muted low string
            t = np.arange(int(0.45 * SR)) / SR
            y = sum(np.sin(two * f * h * t) / h * np.exp(-t * (6 + 5 * h)) for h in range(1, 7))
        elif kind == "ost":      # short bowed string
            t = np.arange(int(0.24 * SR)) / SR
            y = sum(np.sin(two * f * h * t + h) / h ** 1.2 for h in range(1, 9)) * np.minimum(1, t / 0.012) * np.exp(-t / 0.075)
        elif kind == "piano" and self.lead == "guitar":     # plucked string
            n, p = int(3 * SR), max(2, int(SR / f)); x = self._soft(self.rng.uniform(-1, 1, p), 3); y = np.zeros(n + p); y[:p] = x
            for i in range(p, n + p, p): y[i:i + p] = (0.996 * (0.5 * y[i - p:i] + 0.5 * np.roll(y[i - p:i], 1)))[:len(y) - i]
            y = y[:n] * 2.2
        elif kind == "piano" and self.lead == "glass":      # bowed glass, small bells
            t = np.arange(int(4 * SR)) / SR
            y = sum(g * np.sin(two * 2 * f * h * t) * np.exp(-t * d) for h, g, d in ((1, 1, 0.9), (2.76, 0.35, 2.2), (5.4, 0.15, 5))) * np.minimum(1, t / 0.01) * 0.8
        elif kind == "piano" and self.lead == "cello":      # one bowed note, with vibrato
            t = np.arange(int(3.2 * SR)) / SR; v = 0.00025 * np.minimum(1, t / 0.8) * np.sin(two * 5.1 * t)
            y = sum(np.sin(two * f / 2 * h * (t + v) + h) / h ** 1.35 for h in range(1, 12)) * np.minimum(1, t / 0.25) * np.minimum(1, (3.2 - t) / 1.2) * 0.8
        elif kind == "piano" and self.lead == "felt":       # soft hammered felt
            t = np.arange(int(3 * SR)) / SR; y = (np.sin(two * f * t) + 0.35 * np.sin(two * 2 * f * t) * np.exp(-t * 3) + 0.1 * np.sin(two * 3 * f * t) * np.exp(-t * 6)) * np.exp(-t * 1.3) * np.minimum(1, t / 0.015)
        elif kind == "piano" and self.lead == "organ":      # harmonium
            t = np.arange(int(2.8 * SR)) / SR
            y = sum(g * np.sin(two * f * h * t * (1 + dt)) for h, g in ((1, 1), (2, 0.6), (3, 0.45), (4, 0.25), (6, 0.12)) for dt in (0, 0.0016)) * np.minimum(1, t / 0.15) * np.minimum(1, (2.8 - t) / 0.9) * 0.4
        elif kind == "piano" and self.lead == "harp":
            t = np.arange(int(2.6 * SR)) / SR; y = sum(np.sin(two * f * h * t) / h ** 1.3 * np.exp(-t * (1.6 + 1.1 * h)) for h in range(1, 7)) * 1.2
        elif kind == "piano":
            t = np.arange(int(3.5 * SR)) / SR
            y = sum(np.sin(two * f * h * (1 + 0.0004 * h * h) * t) / h ** 1.6 * np.exp(-t * (0.9 + 0.7 * h)) for h in range(1, 8))
        elif kind == "drum":     # big low drum
            t = np.arange(int(0.9 * SR)) / SR
            if self.drum == "frame": y = (np.sin(two * (88 * t + 0.9 * (1 - np.exp(-t * 30)))) + 0.4 * np.sin(two * 141 * t)) * np.exp(-t / 0.13) + 0.35 * self._soft(self.rng.standard_normal(len(t)), 6) * np.exp(-t / 0.02)
            elif self.drum == "metal": y = 0.8 * np.sin(two * (46 * t + 1.1 * (1 - np.exp(-t * 18)))) * np.exp(-t / 0.25) + 0.22 * sum(np.sin(two * h * t) for h in (311, 487, 742, 1130)) * np.exp(-t / 0.12)
            else: y = np.sin(two * (52 * t + 1.6 * (1 - np.exp(-t * 22)))) * np.exp(-t / 0.22) + 0.25 * self._soft(self.rng.standard_normal(len(t)), 12) * np.exp(-t / 0.03)
        elif kind == "heart":
            t = np.arange(int(0.3 * SR)) / SR
            y = np.sin(two * (46 * t + 0.8 * (1 - np.exp(-t * 30)))) * np.exp(-t / 0.07)
        elif kind == "tick":     # clock
            t = np.arange(int(0.05 * SR)) / SR
            if self.tick == "wood": y = (np.sin(two * 820 * t) + 0.5 * np.sin(two * 1390 * t)) * np.exp(-t / 0.011)
            elif self.tick == "none": y = np.zeros(len(t))
            else: y = (np.sin(two * 2300 * t) + 0.6 * np.sin(two * 3700 * t)) * np.exp(-t / 0.006)
        else:                    # shaker
            t = np.arange(int(0.07 * SR)) / SR; x = self.rng.standard_normal(len(t)); y = (x - self._soft(x, 6)) * np.exp(-t / 0.016) * 0.5
        y = y * np.minimum(1, np.arange(len(y)) / 60); y[-200:] *= np.linspace(1, 0, 200)
        self.memo[kind, semi] = y
        return y

    def pad(self, semis, n, bright=0.25):
        t = np.arange(n) / SR; y = np.zeros(n)
        for s in semis:
            for det in (-0.35, 0.3):
                p = self.rng.uniform(0, 6.28); f = self.hz(s) + det
                y += np.sin(2 * np.pi * f * t + p) + bright * np.sin(4 * np.pi * f * t + p) + bright / 2 * np.sin(6 * np.pi * f * t)
        a = min(n // 2, int(1.2 * SR)); e = np.ones(n); e[:a] = np.linspace(0, 1, a); e[n - a:] = np.linspace(1, 0, a)
        return y * e / len(semis) / 2

    def segment(self, mood, dur):
        """Stereo music of one mood, `dur` seconds plus a tail for the crossfade."""
        n = int(dur * SR); dry, wet = np.zeros(n), np.zeros(n)
        if mood == "silence" or n < SR // 4: return np.zeros((n, 2))
        bpm = self.bpm * {"chase": 1.45, "sorrow": 0.72, "dread": 0.75}.get(mood, 1.0); q = 60 / bpm; bar = 4 * q; prog = self.prog

        def put(buf, at, y, g):
            i = int(at * SR)
            if 0 <= i < n: y = y[:n - i]; buf[i:i + len(y)] += g * y
        nb = int(np.ceil(dur / bar))
        for b in range(nb):
            ch = prog[(b // (1 if mood in ("chase", "reveal") else 2)) % 4]; at = b * bar; rise = (b + 1) / nb
            hold = min(n - int(at * SR), int((bar + 1.2) * SR))
            if hold <= 0: break
            if mood != "tension" or b % 4 == 3:
                g = {"reveal": 0.8, "sorrow": 0.28, "dread": 0.5, "calm": 0.5, "chase": 0.35 * rise, "tension": 0.45}[mood]
                semis = [s - 12 for s in ch] + ([s for s in ch] if mood == "reveal" else [ch[0] - 24] if mood in ("dread", "chase") else [])
                put(wet, at, self.pad(semis, hold, 0.4 if mood == "reveal" else 0.2), g)
            if mood == "tension":
                for k in range(8): put(dry, at + k * q / 2, self.note("bass", ch[0] - 12 + (12 if k == 6 and b % 2 else 0)), 0.55 if k % 4 else 0.8)
                for k in range(8): put(wet, at + k * q / 2, self.note("tick"), 0.05 if k % 2 else 0.10)
                for k in (0, 2): put(dry, at + k * q, self.note("heart"), 0.9); put(dry, at + k * q + 0.24, self.note("heart"), 0.55)
                if b % 4 == 2:                                                       # the film's own theme, first two notes
                    for k, s in enumerate(self.theme[:2]): put(wet, at + (2 + k) * q, self.note("piano", s), 0.24)
            elif mood == "chase":
                pat = [12 if k == 9 else ch[k] - ch[0] for k in self.ost] * 2
                for k in range(16):
                    put(dry, at + k * q / 4, self.note("ost", ch[0] + pat[k]), (0.55 if k % 4 else 0.85) * (0.6 + 0.4 * rise))
                    if b >= 2: put(dry, at + k * q / 4, self.note("shaker"), (0.10 if k % 2 else 0.18) * rise)
                for k in range(8): put(dry, at + k * q / 2, self.note("bass", ch[0] - 12), 0.6)
                for k, g in self.kick + (((3, 0.6), (3.25, 0.7), (3.5, 0.8), (3.75, 0.9)) if b % 4 == 3 else ()):
                    put(wet if k == 0 else dry, at + k * q, self.note("drum"), g * (0.55 + 0.45 * rise))
            elif mood == "dread":
                if b % 4 == 0:                                                       # the whole theme, slow and far away
                    for k, s in enumerate(self.theme): put(wet, at + k * 1.5 * q, self.note("piano", s), 0.45)
                elif b % 4 == 2: put(wet, at + 2.5 * q, self.note("piano", ch[0] + 1), 0.35)
                put(wet, at, self.note("heart"), 0.7)
            elif mood == "reveal":
                if b == 0: put(wet, 0, self.note("drum"), 1.6); put(wet, 0, self.note("piano", ch[0] - 12), 0.9)
                for k, s in enumerate(self.theme if b % 2 == 0 else (ch[0], ch[1], ch[2], ch[1] + 12)): put(wet, at + k * q, self.note("piano", s), 0.42)
                put(wet, at, self.note("drum"), 0.5)
            elif mood == "sorrow":
                for k, s in (zip((0, 1.5, 2.5, 3.5), self.theme) if b % 4 == 0 else ((0, ch[0]), (1.5, ch[2]), (3, ch[1] + 12))): put(wet, at + k * q, self.note("piano", s), 0.6)
            else:
                for k in range(4): put(dry, at + k * q, self.note("bass", ch[0]), 0.35)
                if b % 2 == 0: put(wet, at + 2 * q, self.note("piano", ch[2]), 0.3)
        size = 1 << int(np.ceil(np.log2(n + len(self.ir[0])))); W = np.fft.rfft(wet, size)
        lr = [dry + 0.55 * wet + 0.6 * np.fft.irfft(W * np.fft.rfft(ir, size), size)[:n] for ir in self.ir]
        out = np.stack(lr, 1); out = np.tanh(out * LEVEL[mood] / (np.sqrt((out ** 2).mean()) + 1e-9) * 1.6) / 1.6
        return out

    def mix(self, segs, total):
        """segs: [(start, end, mood)] in seconds, in order."""
        out = np.zeros((int(total * SR) + 1, 2))
        for k, (a, z, mood) in enumerate(segs):
            prev = segs[k - 1][2] if k else "silence"; nxt = segs[k + 1][2] if k + 1 < len(segs) else "silence"
            hard_in = mood in ("reveal", "chase") or k == 0                     # these start on the word
            fin = 0.03 if hard_in else 1.0
            z2 = z - 0.35 if nxt == "reveal" else z if nxt == "silence" else z + 0.8   # half a breath of nothing before a reveal
            y = self.segment(mood, max(0.3, min(z2, total) - a)); fout = min(len(y) // 2, int({"reveal": 0.12, "silence": 0.5}.get(nxt, 1.0) * SR)); fi = min(len(y) // 2, int(fin * SR))
            y[:fi] *= np.linspace(0, 1, fi)[:, None]; y[len(y) - fout:] *= np.linspace(1, 0, fout)[:, None]
            i = int(a * SR); y = y[:len(out) - i]; out[i:i + len(y)] += y
        return np.clip(out, -0.98, 0.98).astype(np.float32)


def traits(seed):
    """Everything that makes one film sound unlike the next, from one number."""
    r = np.random.default_rng([seed, 77]); pick = lambda xs: xs[int(r.integers(len(xs)))]
    scale = (0, 2, 3, 5, 7, 8, 10, 12)
    theme = [int(r.choice((0, 7, 12)))] + [int(r.choice(scale)) for _ in range(2)] + [int(r.choice((0, 3, 7)))]
    if theme[1] == theme[0]: theme[1] = 8 if theme[0] == 7 else 3
    return dict(lead=pick(LEADS), drum=pick(DRUMS), tick=pick(TICKS), ost=pick(OSTS), kick=pick(KICKS), prog=pick(PROGS), theme=theme, bpm=int(r.integers(74, 105)), key=pick(sorted(NOTES)))


def seed_for(name): return int(hashlib.sha1(name.encode()).hexdigest()[:6], 16)


def fresh_seed(slug):
    """A seed whose lead was not used in the last five films and whose key not in the last three."""
    log = [r for r in csv.DictReader(open(LOG)) if r["slug"] != slug] if os.path.exists(LOG) else []
    s = seed_for(slug)
    while (t := traits(s))["lead"] in [r["lead"] for r in log[-5:]] or t["key"] in [r["key"] for r in log[-3:]]: s += 1
    return s


def remember(slug, sc, seed):
    rows = [r for r in csv.DictReader(open(LOG)) if r["slug"] != slug] if os.path.exists(LOG) else []
    rows.append(dict(date=datetime.date.today().isoformat(), slug=slug, seed=seed, lead=sc.lead, drum=sc.drum, tick=sc.tick, key=sc.key, bpm=sc.bpm, theme=" ".join(map(str, sc.theme))))
    with open(LOG, "w", newline="") as f: w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)


def plan(rows, total):
    """Moods of the beats -> segments; a mood holds until the next beat that names one."""
    segs, first = [], next((r.get("mood") for r in rows if r.get("mood")), None)
    if not first: sys.exit('no "mood" in edit.json: give the beats moods first (see the top of tools/music.py)')
    for r in rows:
        m = r.get("mood")
        if m and m not in MOODS: sys.exit(f"beat {r['id']}: unknown mood {m!r}; use one of {', '.join(MOODS)}")
        if not segs: segs.append([0.0, None, m or first])
        elif m and m != segs[-1][2]:
            at = r["start"] - float(r.get("pause_before", 0)); segs[-1][1] = at; segs.append([at, None, m])
    segs[-1][1] = total
    return [tuple(s) for s in segs]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("vdir"); ap.add_argument("--key", choices=NOTES); ap.add_argument("--seed", type=int)
    a = ap.parse_args(); vdir = a.vdir.rstrip("/")
    _, edit, rows, total, measured = timing.load(vdir)
    if not edit or not measured: sys.exit("make the voice (audio.json) and edit.json first: the score follows their clock")
    segs = plan(rows, total)
    for s, z, m in segs: print(f"{int(s) // 60}:{int(s) % 60:02d}  {z - s:5.0f} s  {m}")
    os.makedirs(f"{vdir}/assets/audio", exist_ok=True); slug = os.path.basename(vdir)
    seed = fresh_seed(slug) if a.seed is None else a.seed; sc = Score(a.key, seed)
    print(f"sound of this film: {sc.lead}, {sc.drum} drum, tick {sc.tick}, key {sc.key} minor, {sc.bpm} bpm, theme {sc.theme} (seed {seed})")
    sf.write(f"{vdir}/assets/audio/music.wav", sc.mix(segs, total + 1), SR)
    meta = json.load(open(f"{vdir}/audio.json"))
    meta["music"] = {"file": "music.wav", "source": f"tools/music.py score, {sc.lead}, key {sc.key} seed {seed} (generated)"}
    json.dump(meta, open(f"{vdir}/audio.json", "w"), indent=1); remember(slug, sc, seed)


if __name__ == "__main__":
    main()
