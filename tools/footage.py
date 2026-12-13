#!/usr/bin/env python3
"""Public-domain moving footage from the Library of Congress (films 1894-1930: "not aware of any U.S. copyright").

    python3 tools/footage.py --search "train arriving" [--before 1930]
    python3 tools/footage.py --sheet <loc id> /tmp/sheet.jpg        # contact sheet, one frame every 3 s
    python3 tools/footage.py videos/<slug> <name>=<loc id>@<start>-<end> [...]

Downloads are cached in ~/.cache/footage/<id>.mp4 (whole film, tile.loc.gov is reachable from the cloud; Internet
Archive data nodes are not). Clips go to videos/<slug>/assets/footage/<name>.mp4 (1080p, no sound) and get a
credits.json entry. Most LoC films are American: caption them honestly ("a station, 1897 · illustrative"),
never as the real place or event of the case. tools/render.py grades footage (sepia, grain, vignette) and slows it.
"""
import json, os, subprocess, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
CACHE = os.path.expanduser("~/.cache/footage")


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "PrecinctArchive/1.0 (research)"})
    return urllib.request.urlopen(req, timeout=60).read()


def search(q, before=1930):
    url = f"https://www.loc.gov/film-and-videos/?q={urllib.parse.quote_plus(q)}&dates=1890/{before}&fo=json&c=40"
    d = json.loads(get(url))
    for r in d.get("results", []):
        i = r.get("id", "")
        if "/item/" in i and "afc" not in i:
            print(f"  {i.split('/item/')[1].strip('/'):14} {str(r.get('date','')):6} {r.get('title','')[:90]}")


def item(locid):
    d = json.loads(get(f"https://www.loc.gov/item/{locid}/?fo=json"))
    mp4 = [x.get("url") for res in d.get("resources", []) for f in res.get("files", []) for x in f if str(x.get("url", "")).endswith(".mp4")]
    if not mp4:
        sys.exit(f"{locid}: no mp4")
    return d["item"].get("title", locid), d["item"].get("date", ""), mp4[0]


def fetch(locid):
    os.makedirs(CACHE, exist_ok=True)
    p = f"{CACHE}/{locid}.mp4"
    title, date, url = item(locid)
    if not os.path.exists(p) or os.path.getsize(p) < 1000:
        subprocess.run(["curl", "-sSL", "-o", p, url], check=True)
    return p, title, date


def main():
    import urllib.parse  # noqa
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == "--search":
        before = int(a[a.index("--before") + 1]) if "--before" in a else 1930
        return search(a[1], before)
    if a[0] == "--sheet":
        p, title, _ = fetch(a[1])
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", p, "-vf", "fps=1/3,scale=320:-1,drawtext=text='%{pts\\:hms}':x=5:y=5:fontcolor=red:fontsize=18,tile=6x6", "-frames:v", "1", a[2]], check=True)
        return print(title, "->", a[2])
    vdir = a[0].rstrip("/")
    import credits as cr
    credits = cr.load(vdir)
    os.makedirs(f"{vdir}/assets/footage", exist_ok=True)
    for spec in a[1:]:
        name, rest = spec.split("=", 1)
        locid, rng = rest.split("@")
        t0, t1 = map(float, rng.split("-"))
        p, title, date = fetch(locid)
        out = f"{vdir}/assets/footage/{name}.mp4"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(t0), "-to", str(t1), "-i", p, "-an",
                        "-vf", "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080", "-c:v", "libx264",
                        "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", out], check=True)
        credits[name] = {"title": f"{title} ({date}), film, {t0:.0f}-{t1:.0f} s", "page": f"https://www.loc.gov/item/{locid}/",
                         "license": "No known restrictions on publication (Library of Congress)", "artist": "",
                         "credit": "Library of Congress", "kind": "footage"}
        print(name, "->", out)
    cr.save(vdir, credits)


if __name__ == "__main__":
    import urllib.parse
    main()
