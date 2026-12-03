#!/usr/bin/env python3
"""Gate before the full render: are HyperFrames scenes and Wikimedia images really used?

    python3 tools/check_visuals.py videos/<slug>

render.py runs this itself before a full render and stops when it fails
(owner's decision, 3 Dec 2026). Rules:
  - at least MIN_MOTION beats use an animated HyperFrames scene (assets/motion/*.mp4,
    made by tools/scenes.py from scenes.json), and every act opening is a 'chapter' scene;
  - scenes.json uses at least 3 different scene types, including a casefile and a timeline;
  - at least MIN_ARCHIVE beats show a real archive image (assets/img or a casefile/document
    scene built on one), found via the Wikimedia search connector;
  - every archive image used has its source and licence in credits.json;
  - no run of more than MAX_STATIC_RUN static cards in a row.
"""
import json, os, re, sys

MIN_MOTION = 12
MIN_ARCHIVE = 10
MAX_STATIC_RUN = 4


def check(vdir):
    errs = []
    edit = json.load(open(f"{vdir}/edit.json"))
    beats = edit["beats"]
    scenes = json.load(open(f"{vdir}/scenes.json")) if os.path.exists(f"{vdir}/scenes.json") else []
    by_name = {s["name"]: s for s in scenes}
    credits = json.load(open(f"{vdir}/credits.json")) if os.path.exists(f"{vdir}/credits.json") else {}
    credited = {f"assets/img/{k}.jpg" for k in credits}

    motion = [b for b in beats if b["visual"].startswith("assets/motion/")]
    if len(motion) < MIN_MOTION:
        errs.append(f"only {len(motion)} beats use a HyperFrames scene (need {MIN_MOTION}+); "
                    "turn static cards into scenes in scenes.json and run tools/scenes.py")
    for b in motion:
        name = os.path.splitext(os.path.basename(b["visual"]))[0]
        if name not in by_name:
            errs.append(f"beat {b['id']}: {b['visual']} is not in scenes.json")
        elif not os.path.exists(f"{vdir}/{b['visual']}"):
            errs.append(f"beat {b['id']}: {b['visual']} not rendered yet (python3 tools/scenes.py {vdir})")

    types = {s["scene"] for s in scenes}
    if len(types) < 3 or not {"casefile", "timeline"} <= types:
        errs.append(f"scenes.json uses {sorted(types) or 'no'} scene types; need 3+ incl. casefile and timeline")

    for b in beats:
        cap = b.get("caption", "")
        if re.match(r"^[IVX]+\s+·", cap):
            errs.append(f"beat {b['id']}: act opening '{cap}' is a caption; make it a 'chapter' scene")

    archive, missing = 0, set()
    for b in beats:
        v = b["visual"]
        if v.startswith("assets/img/"):
            archive += 1
            if v not in credited:
                missing.add(v)
        elif v.startswith("assets/motion/"):
            s = by_name.get(os.path.splitext(os.path.basename(v))[0], {})
            if s.get("scene") in ("casefile", "document") and s.get("image"):
                archive += 1
                if s["image"] not in credited:
                    missing.add(s["image"])
    if archive < MIN_ARCHIVE:
        errs.append(f"only {archive} beats show an archive image (need {MIN_ARCHIVE}+); "
                    "search more with the Wikimedia connector (mcp__wikimedia__wikimedia_search_images)")
    for m in sorted(missing):
        errs.append(f"{m} has no entry in credits.json (download it with tools/commons_get.py)")

    run = 0
    for b in beats:
        run = run + 1 if b["visual"].startswith("assets/cards/") else 0
        if run > MAX_STATIC_RUN:
            errs.append(f"beat {b['id']}: more than {MAX_STATIC_RUN} static cards in a row")
            run = 0
    return errs, len(motion), archive


def main():
    vdir = sys.argv[1].rstrip("/")
    errs, n_motion, n_archive = check(vdir)
    print(f"visual check: {n_motion} HyperFrames scenes, {n_archive} archive images")
    if errs:
        print("FAILED:\n  - " + "\n  - ".join(errs))
        sys.exit(1)
    print("ok")


if __name__ == "__main__":
    main()
