"""Is this film (or Short) its own film, or the same template again? (owner, 29 Dec 2026: "geen AI-slop")

    python3 tools/sameness_check.py videos/<slug>        # after beats.json; again after edit.json and the music

Compares the script with the last 10 films: phrases of five words that come back, the same first sentence shape, stock AI phrases.
Compares the look and sound with the last films: colour tone, document style, lead instrument. Also reads shorts/story*/beats.json.
Exit code 1 = rewrite those lines. YouTube calls "templated storylines" inauthentic and does not pay for them.
"""
import collections, csv, glob, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STOCK = [r"little did (?:he|she|they|anyone) know", r"(?:shocked|shook|gripped|stunned) (?:the|a) (?:nation|world|country|city|town|community)", r"chilling", r"a web of", r"dark secrets?",
         r"nothing could have prepared", r"what happened next", r"but that was(?: only)? (?:just )?the beginning", r"in a shocking twist", r"the truth was far", r"sent shockwaves",
         r"would change (?:everything|forever|history)", r"isn't just|is not just|wasn't just|was not just|not only .{3,60} but also", r"stands? as a (?:testament|reminder)", r"serves? as a (?:testament|reminder)",
         r"tapestry", r"haunt(?:s|ed|ing)? (?:the|us|them)", r"let that sink in", r"buckle up", r"dive (?:in|into|deeper)", r"unravel", r"hold on to that", r"remember that (?:word|name|number|detail)", r"(?:it|that) proves nothing at all"]


def words(t): return re.findall(r"[a-z']+", t.lower())
def grams(t, n=5): w = words(t); return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}


def last_films(slug, k=10):
    """The last films by the date their script was committed."""
    out = subprocess.run(["git", "-C", ROOT, "log", "--format=", "--name-only", "--diff-filter=A", "--", "videos/*/beats.json"], capture_output=True, text=True).stdout
    seen = [m.group(1) for l in out.splitlines() if (m := re.fullmatch(r"videos/([^/]+)/beats\.json", l))]
    return [s for s in dict.fromkeys(seen) if s != slug and os.path.exists(f"{ROOT}/videos/{s}/beats.json")][:k]


def text_of(p): return " ".join(b["text"] for b in json.load(open(p)))


def check(vdir):
    slug = os.path.basename(vdir); bad = []; old = last_films(slug); mine = text_of(f"{vdir}/beats.json")
    print("compared with:", ", ".join(old))
    count = collections.Counter(g for s in old for g in grams(text_of(f"{ROOT}/videos/{s}/beats.json")))
    back = sorted((g for g in grams(mine) if count[g] >= 2 and "precinct archive" not in g), key=lambda g: -count[g])
    if len(back) > 12: bad.append(f"{len(back)} five-word phrases already used in two or more of the last films; 12 at most. Worst: " + "; ".join(f'"{g}" ({count[g]}x)' for g in back[:10]))
    files = [f"{vdir}/beats.json"] + sorted(glob.glob(f"{vdir}/shorts/story*/beats.json"))
    for f in files:
        t = text_of(f)
        for p in STOCK:
            for m in re.finditer(p, t, re.I): bad.append(f"{os.path.relpath(f, vdir)}: stock phrase \"{m.group(0)}\"")
    first = " ".join(words(mine)[:3])
    for s in old[:7]:
        if " ".join(words(text_of(f"{ROOT}/videos/{s}/beats.json"))[:3]) == first: bad.append(f"opens with the same words as {s}: \"{first}\"")
    starts = collections.Counter(" ".join(words(x)[:2]) for x in re.split(r"(?<=[.?!])\s+", mine) if len(words(x)) > 3)
    n = max(1, sum(starts.values()))
    for g, c in starts.most_common(3):
        if c > 8 and c / n > 0.05: bad.append(f"{c} sentences begin with \"{g}\": vary them")
    if os.path.exists(f"{vdir}/edit.json"):
        sys.path.insert(0, f"{ROOT}/tools"); src = open(f"{ROOT}/tools/render_cached.py").read()
        ns = {}; exec(src[src.index("def tone_of("):src.index("def master(")], ns)                    # the same rule as the render
        look = lambda s: ns["tone_of"](json.load(open(f"{ROOT}/videos/{s}/edit.json")), s)
        edit = json.load(open(f"{vdir}/edit.json")); tone, paper = ns["tone_of"](edit, slug); prev = [s for s in old if os.path.exists(f"{ROOT}/videos/{s}/edit.json")][:2]
        if edit.get("look") != "modern" and tone in [look(s)[0] for s in prev if '"tone"' in open(f"{ROOT}/videos/{s}/edit.json").read()]: bad.append(f"same colour tone ({tone}) as one of the last two films: set another \"tone\"")
        print(f"look: tone {tone}, documents {paper}")
    log = f"{ROOT}/channel/music-log.csv"
    if os.path.exists(log):
        rows = list(csv.DictReader(open(log))); me = [r for r in rows if r["slug"] == slug]; rest = [r for r in rows if r["slug"] != slug]
        if me and me[0]["lead"] in [r["lead"] for r in rest[-5:]]: bad.append(f"the {me[0]['lead']} already led one of the last five films: take another --seed")
        if me: print(f"music: {me[0]['lead']}, key {me[0]['key']}, {me[0]['bpm']} bpm")
    return bad


if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit(__doc__)
    problems = check(sys.argv[1].rstrip("/"))
    for p in problems: print("FAIL ", p)
    print("OK" if not problems else f"{len(problems)} problems"); sys.exit(bool(problems))
