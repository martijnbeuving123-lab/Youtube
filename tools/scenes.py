#!/usr/bin/env python3
"""Render the animated HyperFrames scenes for a video.

    python3 tools/scenes.py videos/<slug>            # render every scene in scenes.json
    python3 tools/scenes.py videos/<slug> --only a,b # just these names
    python3 tools/scenes.py --list                   # show the scene types

videos/<slug>/scenes.json:
  [{"name": "cf_crippen", "scene": "casefile", "image": "assets/img/crippen.jpg",
    "kicker": "CASE FILE", "title": "HAWLEY HARVEY CRIPPEN",
    "subtitle": "Homeopath. Hilldrop Crescent, London.", "note": "Arrested at sea, 31 July 1910"}, ...]

Each scene becomes videos/<slug>/assets/motion/<name>.mp4 (1920x1080, 25 fps, 8 s).
Use it in edit.json as "visual": "assets/motion/<name>.mp4"; render.py holds the last frame
when the beat is longer than 8 s. Images are graded sepia here, the same as render.py does.

Template: tools/hyperframes/index.html. HyperFrames CLI pinned below, telemetry off, no account.
"""
import json, os, shutil, subprocess, sys
from PIL import Image, ImageOps

HF_VERSION = "0.10.10"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "tools", "hyperframes")
LAUNCHER = os.path.join(ROOT, ".claude", "skills", "hyperframes", "scripts", "plugin-cli.mjs")
TYPES = {
    "casefile": "photo of a person or place + kicker, title (name), subtitle, note (typed strip). Needs image.",
    "date":     "big date or year (title) + place or event (subtitle).",
    "quote":    "words revealed one by one on paper (title = the quote) + subtitle (who said it, when).",
    "chapter":  "act title: kicker ('PART II'), title (act name).",
    "timeline": "kicker + items 'YEAR|text;YEAR|text' (2-5 events).",
    "document": "archive scan (newspaper, letter, record) pushed into a detail + red box + note. "
                "Needs image; focus 'x,y,zoom' with x,y 0-1 of the spot to read.",
}
NEEDS_IMAGE = {"casefile", "document"}


def grade(src, dst, sepia=True):
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    im.thumbnail((2000, 2000))
    if sepia:
        g = ImageOps.autocontrast(ImageOps.grayscale(im), cutoff=1)
        im = ImageOps.colorize(g, black=(18, 14, 10), white=(238, 226, 200), mid=(128, 112, 90))
    im.save(dst, quality=93)


def cli(proj, *args):
    env = dict(os.environ, HYPERFRAMES_NO_TELEMETRY="1", DO_NOT_TRACK="1")
    r = subprocess.run(["node", LAUNCHER, "--cli-version", HF_VERSION, *args], cwd=proj, env=env,
                       capture_output=True, text=True)
    out = (r.stdout + r.stderr).replace("npm notice", "")
    if r.returncode:
        sys.exit(f"HyperFrames failed ({' '.join(args[:2])}):\n{out[-3000:]}")
    return out


def main():
    if "--list" in sys.argv:
        for k, d in TYPES.items():
            print(f"{k:9} {d}")
        return
    vdir = os.path.abspath(sys.argv[1].rstrip("/"))
    scenes = json.load(open(f"{vdir}/scenes.json"))
    only = set(sys.argv[sys.argv.index("--only") + 1].split(",")) if "--only" in sys.argv else None
    if only:
        scenes = [s for s in scenes if s["name"] in only]
    proj = f"{vdir}/assets/build/hf"
    shutil.rmtree(proj, ignore_errors=True)
    shutil.copytree(TEMPLATE, proj)
    os.makedirs(f"{vdir}/assets/motion", exist_ok=True)

    rows = []
    for s in scenes:
        if s["scene"] not in TYPES:
            sys.exit(f"{s['name']}: unknown scene type {s['scene']} (see --list)")
        row = {k: str(v) for k, v in s.items()}
        if s["scene"] in NEEDS_IMAGE:
            if not s.get("image") or not os.path.exists(f"{vdir}/{s['image']}"):
                sys.exit(f"{s['name']}: image missing: {s.get('image')}")
            local = f"assets/in_{s['name']}.jpg"
            grade(f"{vdir}/{s['image']}", f"{proj}/{local}", sepia=s.get("grade", True) is not False)
            row["image"] = local
        else:
            row["image"] = "assets/photo.jpg"
            if not os.path.exists(f"{proj}/assets/photo.jpg"):
                Image.new("RGB", (16, 16), (14, 12, 11)).save(f"{proj}/assets/photo.jpg")
        row.pop("grade", None)
        rows.append(row)
    if not os.path.exists(f"{proj}/assets/photo.jpg"):
        Image.new("RGB", (16, 16), (14, 12, 11)).save(f"{proj}/assets/photo.jpg")
    json.dump(rows, open(f"{proj}/rows.json", "w"), indent=1)

    cli(proj, "lint")
    print(f"rendering {len(rows)} scene(s) with HyperFrames {HF_VERSION} ...", flush=True)
    cli(proj, "render", "--batch", "rows.json", "--output", "renders/{name}.mp4",
        "--fps", "25", "--quality", "looks", "--quiet")

    bad = []
    for row in rows:
        src, dst = f"{proj}/renders/{row['name']}.mp4", f"{vdir}/assets/motion/{row['name']}.mp4"
        if not os.path.exists(src):
            bad.append(row["name"]); continue
        probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                "stream=width,height:format=duration", "-of", "json", src],
                               capture_output=True, text=True).stdout
        p = json.loads(probe)
        w, h = p["streams"][0]["width"], p["streams"][0]["height"]
        if (w, h) != (1920, 1080) or float(p["format"]["duration"]) < 7.5:
            bad.append(row["name"]); continue
        shutil.move(src, dst)
        print(f"  ok  assets/motion/{row['name']}.mp4")
    if bad:
        sys.exit(f"failed scenes: {', '.join(bad)}")


if __name__ == "__main__":
    main()
