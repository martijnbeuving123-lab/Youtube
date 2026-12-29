#!/usr/bin/env python3
"""Make a vertical Short (1080x1920) that is its OWN mini story, not a cut from the long video (owner, 2026-12-27).

    ~/kvenv/bin/python tools/voiceover.py videos/<slug>/shorts/storyN      # speaks beats.json (house narrator)
    ~/kvenv/bin/python tools/short_story.py videos/<slug>/shorts/storyN out/shortN.mp4 [--stills]

storyN/beats.json: [{"id": "1", "text": "one spoken line"}, ...]  the first line IS the hook; the WHOLE case in 45-58 s (about 140-185 words).
storyN/story.json:
{ "speed": 1.08,
  "heads": [{"line": "1", "text": "WHY DID HE|*TASTE* IT?"}, {"line": "7", "text": "THE *ANSWER*"}],
  "shots": {"1": [{"src": "videos/x/assets/img/a.jpg", "c": [0.5, 0.3], "z": [1.6, 1.9], "tag": "illustrative"}, ...]},
  "cta": "3",
  "hits": ["1", "7"],
  "moods": {"1": "tension", "4": "chase", "7": "reveal"}, "amb": {"2": "water"}, "fx": {"5": [{"at": 0.4, "kind": "door"}]} }

The music is the sound of the long film of the same case (channel/music-log.csv), so a Short never sounds like last week's.
amb / fx: the air of a place under a line and single sounds (kinds in tools/sfx.py).

moods: the music per line, held until the next one (list in tools/music.py); without it: tension, then reveal at the second head.

heads: the question stays on screen from the first frame until the line that answers it; "|" = new line, *word* = yellow.
shots: per line, shown in order for equal time (optional "w": weight). Aim for a new picture every 1-2 seconds.
cta: the line that says "like and subscribe"; the bar's mouse pointer clicks on exactly those words (tools/cta.py).
c = centre (0-1), z = zoom from/to (1 = whole height or width fills the frame). "src": "hold" is not allowed: no static shots.
"tag": small honest label for a picture that is not the case itself. Real pictures only, in their own colours.
Pure pictures plus voice, word-by-word captions, a score that turns with the story, and hits; no end card, so the last line loops into the first.
--stills also writes a contact sheet (<out>.sheet.jpg): 0.2 s, 1 s, 2 s, 3 s first, then the rest of the Short.
"""
import argparse, csv, json, os, re, subprocess, sys
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageEnhance, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE); sys.path.insert(0, HERE)
import cta, music, sfx  # noqa: E402
W, H, FPS, SR = 1080, 1920, 30, 48000
ANTON = f"{HERE}/fonts/Anton-Regular.ttf"
WHITE, YELLOW, DARK = (255, 255, 255), (255, 221, 45), (10, 10, 12)


def crop(im, z, c):
    iw, ih = im.size
    s = max(W / iw, H / ih) * z
    w, h = W / s, H / s
    x = min(max(c[0] * iw - w / 2, 0), iw - w); y = min(max(c[1] * ih - h / 2, 0), ih - h)
    return im.resize((W, H), Image.BICUBIC, box=(x, y, x + w, y + h))


def load(p):
    im = Image.open(p if os.path.isabs(p) else f"{REPO}/{p}").convert("RGB")
    if os.path.basename(p).startswith("asis_"): return im   # police press photos and our own plates: colours stay exactly as they are
    im = ImageOps.autocontrast(im, cutoff=0.5, preserve_tone=True)
    return ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.08)).enhance(1.15)


def head_img(text):
    rows = [re.findall(r"\*[^*]+\*|[^*]+", r) for r in text.split("|")]
    size = 150
    while True:
        f = ImageFont.truetype(ANTON, size)
        if max(f.getlength(r.replace("*", "")) for r in text.split("|")) <= W - 200: break
        size -= 4
    lh = int(size * 1.22); img = Image.new("RGBA", (W, lh * len(rows) + 50), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    wide = max(f.getlength(r.replace("*", "")) for r in text.split("|"))
    d.rounded_rectangle(((W - wide) / 2 - 40, 0, (W + wide) / 2 + 40, img.height - 1), 26, fill=DARK + (232,))
    for i, r in enumerate(rows):
        x = (W - sum(f.getlength(p.strip("*")) for p in r)) / 2
        for p in r:
            d.text((x, 14 + i * lh), p.strip("*"), font=f, fill=YELLOW if p[0] == "*" else WHITE); x += f.getlength(p.strip("*"))
    return img


def pauses(x, sr):
    """(middle, end) of every silence of 0.12 s or more in one spoken line, in seconds."""
    f = int(0.01 * sr); lev = np.array([np.sqrt((x[k:k + f] ** 2).mean()) for k in range(0, len(x) - f, f)])
    q = lev < max(0.004, 0.06 * np.percentile(lev, 95)); out, k = [], 0
    while k < len(q):
        j = k
        while j < len(q) and q[j]: j += 1
        if j - k >= 12 and k > 0 and j < len(q): out.append(((k + j) / 200, j / 100))
        k = max(j, k + 1)
    return out


def words_of(text, t0, t1, ps):
    """Word times by length, pinned to the real pauses at punctuation; captions of at most 3 words that never cross a stop."""
    ws = text.split(); wt = [len(w) + 2 + (5 if w[-1] in ".?!" else 3 if w[-1] in ",;:" else 0) for w in ws]
    pos = np.concatenate([[0], np.cumsum(wt)]) / sum(wt) * (t1 - t0) + t0; anchors = [(0, t0)]
    for n in [i + 1 for i, w in enumerate(ws[:-1]) if w[-1] in ".?!,;:"]:
        near = [p for p in ps if p[1] > anchors[-1][1] + 0.15 and abs(p[1] - pos[n]) < 0.7]
        if near: anchors.append((n, min(near, key=lambda p: abs(p[1] - pos[n]))[1]))
    anchors.append((len(ws), t1)); out, grp = [], []
    for (n0, a0), (n1, a1) in zip(anchors, anchors[1:]):
        for i in range(n0, n1):
            grp.append((ws[i], a0 + (pos[i] - pos[n0]) / (pos[n1] - pos[n0]) * (a1 - a0)))
            if len(grp) == 3 or ws[i][-1] in ".?!,;:":
                out.append(grp); grp = []
    return out + ([grp] if grp else [])


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("dir"); ap.add_argument("out"); ap.add_argument("--stills", action="store_true")
    a = ap.parse_args(); spec = json.load(open(f"{a.dir}/story.json")); beats = json.load(open(f"{a.dir}/beats.json"))
    au = json.load(open(f"{a.dir}/audio.json"))["parts"][0]; speed = float(spec.get("speed", 1.08)); gap = 0.14
    raw, sr = sf.read(f"{a.dir}/assets/audio/{au['file']}", dtype="float32"); ends = au["starts"][1:] + [au["end"]]
    tmp = f"{a.out}.vo.wav"; os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    parts, line, quiet, t = [], {}, {}, 0.0
    for b, s, e in zip(beats, au["starts"], ends):                 # retime: drop the long gaps between lines
        w = raw[int(s * sr):int((e - 0.35) * sr)]
        quiet[b["id"]] = [((t + m) / speed, (t + n) / speed) for m, n in pauses(w, sr)]
        line[b["id"]] = (t / speed, (t + len(w) / sr) / speed); parts += [w, np.zeros(int(gap * sr), "float32")]
        t += len(w) / sr + gap
    sf.write(tmp + ".raw.wav", np.concatenate(parts), sr)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp + ".raw.wav", "-af", f"atempo={speed}", "-ar", str(SR), tmp], check=True)
    vo, _ = sf.read(tmp, dtype="float32"); dur = len(vo) / SR
    ids = [b["id"] for b in beats]; begin = {i: line[i][0] for i in ids}
    stop = {i: (begin[ids[n + 1]] if n + 1 < len(ids) else dur) for n, i in enumerate(ids)}

    shots, cache = [], {}
    for i in ids:
        ss = spec["shots"][i]; tot = sum(s.get("w", 1) for s in ss); x = begin[i]
        for s in ss:
            d = (stop[i] - begin[i]) * s.get("w", 1) / tot; shots.append((x, x + d, s)); x += d
            cache.setdefault(s["src"], None)
    cache = {p: load(p) for p in cache}
    longest = max(b - a_ for a_, b, _ in shots)
    print(f"{dur:.1f}s, {len(shots)} shots, average {dur / len(shots):.2f}s, longest {longest:.2f}s")
    if longest > 2.6: print("WARNING: a shot is longer than 2.6 s")
    if not 42 <= dur <= 59: print("WARNING: aim for 45-58 s: the whole case, nothing extra")
    if (n := len(beats[0]["text"].split())) > 13: print(f"WARNING: the hook has {n} words; 13 at most")

    if spec.get("cta"):
        b = next(b for b in beats if b["id"] == spec["cta"])
        cta_at, cta_like, cta_sub = cta.spoken([w for g in words_of(b["text"], *line[b["id"]], quiet[b["id"]]) for w in g])

    bed = np.zeros(len(vo), "float32")
    def add(y, at, g):
        n0 = max(0, int(at * SR)); y = np.asarray(y, "float32")[:max(0, len(bed) - n0)]; bed[n0:n0 + len(y)] += g * y
    for x, _, s in shots[1:]: add(sfx.whoosh(), x - 0.08, 0.05)
    for i in spec.get("hits", []): add(sfx.hit(), begin[i], 0.30)
    for i in spec.get("hits", [])[1:]: add(sfx.riser(1.6), begin[i] - 1.6, 0.10)
    if spec.get("cta"):
        for x in (cta_at + cta_like, cta_at + cta_sub): add(sfx.mouse(), x, 0.35)
    moods = spec.get("moods") or {ids[0]: "tension", **({spec["heads"][1]["line"]: "reveal"} if len(spec["heads"]) > 1 else {})}
    segs = [[begin[i] if n else 0.0, dur, moods[i]] for n, i in enumerate(i for i in ids if i in moods)]     # tools/music.py: a score, not a drone
    for p, q in zip(segs, segs[1:]): p[1] = q[0]
    for i, k in spec.get("amb", {}).items(): add(sfx.ambience(k, stop[i] - begin[i] + 0.4), begin[i], 0.55)
    for i, xs in spec.get("fx", {}).items():
        for x in xs: add(getattr(sfx, x["kind"])(), begin[i] + float(x["at"]), float(x.get("gain", 0.25)))
    slug = os.path.basename(os.path.dirname(os.path.dirname(os.path.abspath(a.dir)))); log = {}
    if os.path.exists(music.LOG): log = {r["slug"]: int(r["seed"]) for r in csv.DictReader(open(music.LOG))}
    seed = int(spec.get("seed", log.get(slug, music.seed_for(slug)))); print("music:", music.traits(seed)["lead"], "seed", seed)
    add(music.Score(spec.get("key"), seed).mix(segs, dur).mean(1), 0, float(spec.get("music", 0.16)))
    sf.write(tmp, np.clip(vo * 0.95 + bed, -1, 1), SR)

    heads = spec["heads"]; hs = [(begin[h["line"]], head_img(h["text"])) for h in heads]
    if os.environ.get("DEBUG"): print(quiet)
    caps = [g for b in beats for g in words_of(b["text"], *line[b["id"]], quiet[b["id"]])]
    cap_t = [(g[0][1], caps[n + 1][0][1] if n + 1 < len(caps) else dur, g) for n, g in enumerate(caps)]
    fc = ImageFont.truetype(ANTON, 104); ft = ImageFont.truetype(ANTON, 40)

    def frame(t):
        s0, s1, s = next(((p, q, r) for p, q, r in shots if p <= t < q), shots[-1]); p = (t - s0) / max(0.01, s1 - s0)
        z0, z1 = s.get("z", [1.0, 1.15]); punch = 0.10 * max(0, 1 - (t - s0) / 0.18)
        c0 = s.get("c", [0.5, 0.5]); c1 = s.get("to", c0)
        img = crop(cache[s["src"]], z0 + (z1 - z0) * p + punch, [c0[0] + (c1[0] - c0[0]) * p, c0[1] + (c1[1] - c0[1]) * p])
        d = ImageDraw.Draw(img)
        ht, h = [x for x in hs if x[0] <= t + 1e-6][-1]
        k = 1 + 0.12 * max(0, 1 - (t - ht) / 0.2) if ht > 0 else 1
        if k > 1: h = h.resize((int(h.width * k), int(h.height * k)))
        img.paste(h, ((W - h.width) // 2, 170), h)
        for a_, b_, g in cap_t:
            if a_ <= t < b_:
                txt = " ".join(w for w, _ in g).upper(); f = fc
                while f.getlength(txt) > W - 150: f = ImageFont.truetype(ANTON, f.size - 4)
                x = (W - f.getlength(txt)) / 2; now = max(n for n, (_, wt) in enumerate(g) if wt <= t)
                for n, (w, _) in enumerate(g):
                    d.text((x, 1270), w.upper(), font=f, fill=YELLOW if n == now else WHITE, stroke_width=9, stroke_fill=DARK)
                    x += f.getlength(w.upper() + " ")
        b = cta.button(t - cta_at, 880, cta_like, cta_sub) if spec.get("cta") else None
        if b: img.paste(b, (490 - b.width // 2, 1130 - b.height // 2), b)   # left of centre: clear of the app's own buttons
        if s.get("tag"):
            d.rectangle((40, 1440, 64 + ft.getlength(s["tag"]), 1502), fill=DARK); d.text((52, 1444), s["tag"], font=ft, fill=WHITE)
        return img

    if a.stills:
        ts = [0.05, 1, 2, 3] + [p + (q - p) * 0.6 for p, q, _ in shots if p > 3]
        cells = [frame(min(x, dur - 0.05)).resize((270, 480)) for x in ts]; n = 8
        sh = Image.new("RGB", (n * 276, -(-len(cells) // n) * 486), WHITE)
        for j, c in enumerate(cells): sh.paste(c, (j % n * 276, j // n * 486))
        sh.save(a.out + ".sheet.jpg", quality=88)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", tmp, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", a.out], stdin=subprocess.PIPE)
    for i in range(int(dur * FPS)): ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait()
    for p in (tmp, tmp + ".raw.wav"): os.remove(p)
    sys.exit(ff.returncode)


if __name__ == "__main__":
    main()
