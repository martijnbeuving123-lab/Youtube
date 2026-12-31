"""Retention gate: stops a slow video before it costs an hour of voice or render (owner, 29 Dec 2026).

    python3 tools/pace_check.py videos/<slug> --script    # after beats.json, before the voice
    python3 tools/pace_check.py videos/<slug>             # after edit.json and the voice, before the render

Why: in all four long videos measured on 29 Dec the biggest loss sat between 0:12 and 1:14, and there the script went from
the hook to biography. beats.json needs, per beat where it applies:
  "scene": "action"   one person doing something, moment by moment, in one place
  "turn": "..."       the new question, find or reversal in this beat, in a few words
Exit code 1 = not good enough. It counts; the judge decides whether a tagged beat really is what it says.
"""
import collections, re, sys
import timing

BIO = re.compile(r"\b(was born|born in|born on|grew up|the (?:eldest|youngest|only) (?:son|daughter|child)|(?:son|daughter) of an?\b|was educated|"
                 r"into an? \w+ family|had lived (?:in|there|here)|was founded|was one of the great|his father was|her father was|"
                 r"population of|(?:he|she|they) (?:had )?married \w+ \w+)", re.I)
YEAR = re.compile(r"\b(1[5-9]\d\d|20[0-3]\d|(?:fif|six|seven|eigh|nine)teen[ -](?:oh[ -]|hundred|[a-z]+ty|[a-z]+teen|ten|eleven|twelve)|twenty[ -](?:oh[ -]|ten|eleven|twelve|[a-z]+teen|twenty))", re.I)


def mmss(t): return f"{int(t) // 60}:{int(t) % 60:02d}"


def intro(rows, edit, script_only):
    """Owner, 31 Dec 2026: 20-30 s of scene, "Welcome to Precinct Archive" with the name on screen, the ask with the bar before 1:00."""
    out = []
    w = next((r for r in rows if re.search(r"welcome to precinct archive", r["text"], re.I)), None)
    a = next((r for r in rows if re.search(r"\blike\b.*\bsubscribe\b", r["text"], re.I)), None)
    def at(r, pat): return r["start"] + r["dur"] * re.search(pat, r["text"], re.I).start() / len(r["text"])
    if not w: out.append('no spoken "Welcome to Precinct Archive"')
    elif not 18 <= (t := at(w, "welcome to")) <= 42: out.append(f"the intro comes at {mmss(t)}; it belongs between 0:20 and 0:40")
    if not a: out.append('no spoken ask with "like" and then "subscribe"')
    elif (t := at(a, r"\bsubscribe\b")) > 60: out.append(f'"subscribe" is spoken at {mmss(t)}; before 1:00')
    elif w and at(w, "welcome to") > t: out.append("the ask comes before the intro; it belongs after it")
    if script_only or not edit: return out
    if w and not any(isinstance(s, dict) and s.get("anim", {}).get("kind") == "title" for s in (w.get("shots") or [w.get("visual")])) and not w.get("title_card"):
        out.append(f'beat {w["id"]} says welcome without the name on screen: add the "title" anim to "shots" ("title_card": true if a ready-made clip holds it)')
    if a and a["id"] not in [c["beat"] for c in edit.get("cta", [])]: out.append(f'the like + subscribe bar is not on beat {a["id"]}: "cta": [{{"beat": "{a["id"]}"}}]')
    if edit.get("outro"): out.append('"outro" is on; the owner makes the end screen')
    return out


def check(vdir, script_only=False):
    _, edit, rows, total, measured = timing.load(vdir)
    bad, end = [], rows[-1]["start"] + rows[-1]["dur"]
    print(f"{len(rows)} beats, {mmss(end)} ({'measured voice' if measured else 'estimate from the word count'})")
    for r in rows:                                                           # 1. no biography while viewers decide
        if r["start"] < 150 and (m := BIO.search(r["text"])): bad.append(f"{mmss(r['start'])} beat {r['id']}: background (\"{m.group(0)}\") before 2:30; move it to where the story needs it")
    first = " ".join(r["text"] for r in rows if r["start"] < 60)
    if (y := len(YEAR.findall(first))) > 1: bad.append(f"first minute: {y} years spoken; one at most")
    sents = [s for s in re.split(r"(?<=[.?!])\s+", " ".join(r["text"] for r in rows if r["start"] < 90)) if s]
    avg = sum(len(s.split()) for s in sents) / len(sents)
    if avg > 12: bad.append(f"first 90 s: {avg:.1f} words per sentence; 12 at most")
    marks = [0.0] + [r["start"] for r in rows if r.get("turn")] + [end]      # 2. something new all the time
    for a, z in zip(marks, marks[1:]):
        lim = 45 if a < 180 else 80
        if z - a > lim: bad.append(f"{mmss(a)}-{mmss(z)}: {z - a:.0f} s without a \"turn\"; {lim} at most")
    bad += intro(rows, edit, script_only)
    runs = []                                                                # 3. action sequences
    for r in rows:
        if r.get("scene") == "action":
            if runs and abs(runs[-1][1] - (r["start"] - float(r.get("pause_before", 0)))) < 0.1: runs[-1][1] = r["start"] + r["dur"]
            else: runs.append([r["start"], r["start"] + r["dur"]])
    act = sum(z - a for a, z in runs)
    if len(runs) < 4: bad.append(f"{len(runs)} action sequences; at least 4")
    if act < 0.3 * end: bad.append(f"action is {100 * act / end:.0f}% of the film; at least 30%")
    if not runs or runs[0][0] > 5: bad.append("the film does not open inside an action scene")
    if not any(min(z, 80) - max(a, 45) >= 15 for a, z in runs): bad.append("no action scene running at 0:45-1:20, where viewers leave")
    if script_only: return bad
    if not edit: return bad + ["no edit.json"]
    open_shots = [(r["start"], r["dur"] / timing.shot_count(r, r["dur"])) for r in rows if r["start"] < 75]      # 4. pictures
    n = sum(timing.shot_count(r, r["dur"]) for r in rows if r["start"] < 75); av = sum(r["dur"] for r in rows if r["start"] < 75) / n
    if av > 3: bad.append(f"first 75 s: a new picture every {av:.1f} s; 3.0 at most (\"pace\": \"fast\", more \"shots\")")
    for t, d in open_shots:
        if d > 4.5: bad.append(f"{mmss(t)}: one picture for {d:.1f} s in the opening; 4.5 at most")
    for r in rows:
        if r.get("scene") == "action" and r.get("pace") != "fast": bad.append(f"beat {r['id']} is action but not \"pace\": \"fast\"")
    import importlib.util                                                    # 5. music
    if importlib.util.find_spec("numpy") is None or importlib.util.find_spec("soundfile") is None: sys.exit("run this with ~/kvenv/bin/python")
    if not any(r.get("mood") for r in rows): return bad + ["no \"mood\" on any beat: the music would be one flat bed"]
    import music
    bed = [r for r in rows if float(r.get("breathe", 0)) >= 1.5 and r["start"] > 75]                         # 5a. room to breathe, a place you can hear
    if len(bed) < 5: bad.append(f"{len(bed)} moments without the narrator (\"breathe\": 1.5-4); at least 5 after the first scene, or it is a lecture")
    if len({r["amb"] for r in rows if r.get("amb") not in (None, "none")}) < 3: bad.append("fewer than 3 places you can hear (\"amb\"); see tools/sfx.py")
    use = collections.Counter(v for r in rows for v in dict.fromkeys(x for x in (r.get("shots") or [r.get("visual")]) + (r.get("uses") or []) if isinstance(x, str) and "assets/img" in x))
    for v, n in use.items():
        if n > 4: bad.append(f"{v} is used in {n} beats; 4 at most")
    segs = music.plan(rows, total); used = {m for _, _, m in segs}
    for a, z, m in segs:
        if z - a > 120 and a < end - 60: bad.append(f"{mmss(a)}: the same music ({m}) for {z - a:.0f} s; 120 at most")
    for m in ("chase", "reveal", "silence"):
        if m not in used: bad.append(f"no \"{m}\" in the score")
    if segs[0][2] not in ("tension", "chase"): bad.append(f"the film opens on {segs[0][2]}; use tension or chase")
    if (c := sum(z - a for a, z, m in segs if m == "calm")) > 0.25 * total: bad.append(f"calm music is {100 * c / total:.0f}% of the film; 25% at most")
    return bad


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1: sys.exit(__doc__)
    problems = check(args[0].rstrip("/"), "--script" in sys.argv)
    for p in problems: print("FAIL ", p)
    print("OK" if not problems else f"{len(problems)} problems: rewrite, do not render"); sys.exit(bool(problems))
