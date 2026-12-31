"""edit.json from plan.py: one composed clip per beat (comps.py), the real pictures it uses, pauses at the acts. Run from repo root."""
import json, sys; sys.path.insert(0, "videos/pexton"); from plan import PLAN
ACTS = {"01": "The reminder", "05": "Two sisters", "13": "Forty-one reminders", "22": "One hour in June", "30": "The dog that went quiet", "36": "The Rolex in her bag", "43": "The Old Bailey verdict", "46": "Fifteen or twenty-five years", "57": "Twenty-two years", "62": "What a reminder is worth"}
B = []
for b in json.load(open("videos/pexton/beats.json")):
    i = b["id"]; e = {"id": i, "visual": f"assets/cards/b{i}.mp4", "uses": sorted({f"assets/img/{s[2]}.jpg" for s in PLAN[i] if s[1] in ("pol", "place")} | {f"assets/img/page{s[2]}.jpg" for s in PLAN[i] if s[1] == "page"})}
    if i in ACTS and i != "01": e["pause_before"] = 1.4
    B.append(e)
json.dump({"look": "modern", "music_db": -23, "chapters": ACTS, "cta": [{"beat": "04"}], "beats": B}, open("videos/pexton/edit.json", "w"), indent=1); print(len(B), "beats", len({u for b in B for u in b["uses"]}), "real pictures")
