"""Prints the edit plan: time, picture, caption and the words spoken while it is on screen (for the Gate B judge)."""
import json, sys; sys.path.insert(0, "tools"); import timing
V = "videos/snyder"; ed, R = json.load(open(V + "/edit.json")), timing.load(V)[2]; exec(open(V + "/cues.py").read())
W = json.load(open(V + "/assets/audio/qwen/words.json")); J = {j["id"]: j["file"] for j in json.load(open(V + "/assets/audio/qwen/jobs.json"))}
for i, (e, r) in enumerate(zip(ed["beats"], R)):
    end = (R[i + 1]["start"] if i + 1 < len(R) else r["start"] + r["dur"]) - r["start"]; w = W[J[e["id"]]]; print(f"\n## beat {e['id']}  mood={e.get('mood','')} amb={e.get('amb','')} fx={[x['kind'] for x in e.get('fx', [])]} silence_after={e.get('breathe', 0)}")
    at = e["at"] + [end]
    for s, a, z in zip(e["shots"], at, at[1:]):
        t = r["start"] + a; n = s.split("/")[-1][:-4].replace("c_", "", 1) if isinstance(s, str) else "CARD '" + s["anim"]["text"] + "'"
        print(f"{int(t)//60}:{t%60:04.1f} {z-a:4.1f}s [{n}]" + (f" caption: {e['captions'][s]}" if isinstance(s, str) and s in e["captions"] else "") + "  | " + " ".join(x[0] for x in w if a - .12 <= x[1] < z - .12))
