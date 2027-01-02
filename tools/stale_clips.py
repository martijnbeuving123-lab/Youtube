#!/usr/bin/env python3
"""Remove the cache key of every beat whose picture or card file is newer than its clip, so render_cached.py makes it again.
render_cached.py only compares the edit and the length; a redrawn card under the same name would keep its old clip.
    python3 tools/stale_clips.py videos/<slug>"""
import json, os, sys
v = sys.argv[1].rstrip("/"); n = []
for b in json.load(open(f"{v}/edit.json"))["beats"]:
    k = f"{v}/assets/build/clip_{b['id']}.key"
    if os.path.exists(k) and any(os.path.getmtime(f"{v}/{s}") > os.path.getmtime(k) for s in b.get("shots", [b["visual"]]) if isinstance(s, str) and os.path.exists(f"{v}/{s}")):
        os.remove(k); n.append(b["id"])
print("stale:", *n)
