"""The clock of a video before it is rendered: when each beat starts. Same sums as tools/render.py (keep them equal)."""
import json, math, os

LEAD, GAP, TAIL, OUTRO = 1.0, 0.45, 4.0, 20.0
WPS = 3.1        # spoken words per second of the house narrator, pauses included (measured on videos/pexton, 29 Dec 2026)


def load(vdir):
    """-> (beats of beats.json, edit dict or None, [{id, start, dur, text, ...edit fields}], total seconds, measured?)"""
    beats = json.load(open(f"{vdir}/beats.json"))
    edit = json.load(open(f"{vdir}/edit.json")) if os.path.exists(f"{vdir}/edit.json") else None
    speech = None
    if os.path.exists(f"{vdir}/audio.json"):
        parts = json.load(open(f"{vdir}/audio.json")).get("parts", [])
        speech = [z - a for p in parts for a, z in zip(p["starts"], p["starts"][1:] + [p["end"]])]
        if len(speech) < len(beats): speech = None
    ed = {b["id"]: b for b in edit["beats"]} if edit else {}
    rows, t = [], LEAD
    for i, b in enumerate(beats):
        e = ed.get(b["id"], {})
        t += float(e.get("pause_before", 0))
        d = (speech[i] if speech else len(b["text"].split()) / WPS - GAP) + (GAP if i < len(beats) - 1 else TAIL) + float(e.get("breathe", 0))
        rows.append({**e, **b, "start": t, "dur": d}); t += d
    if edit is None or edit.get("outro", True): t += OUTRO
    return beats, edit, rows, t, speech is not None


def shot_count(b, dur):
    """How many pictures tools/render.py shows in this beat. A ready-made clip (assets/cards/b01.mp4) counts as one picture:
    say how many it holds with "cuts": 6 on the beat."""
    if b.get("cuts"): return int(b["cuts"])
    vs = b.get("shots") or [v for v in (b.get("visual"), b.get("visual2")) if v]
    n = max(1, len(vs))
    if n > 1 and len(b.get("at") or []) == n: return n          # shots placed on the word
    if n == 1 and vs and (isinstance(vs[0], dict) or vs[0].startswith("assets/cards")): return 1
    if b.get("pace") == "fast": return max(n, min(math.ceil(dur / 2.4), int(dur // 1.4) or 1))
    return max(n, min(int(dur // 6.5) + 1 if dur > 7.5 else 1, max(1, int(dur // 3.2))))
