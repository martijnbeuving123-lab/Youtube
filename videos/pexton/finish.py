"""After the render: captions with the real spellings, description with chapters and photo credits. Run from repo root."""
import json, re, os
V = "videos/pexton"; D = "deliveries/pexton"; os.makedirs(D, exist_ok=True)
s = open(f"{V}/out/captions.srt").read()
for a, b in {"Deer": "Dhir", "Woss": "Wass", "G P": "GP", "K C": "KC"}.items(): s = re.sub(rf"\b{a}\b", b, s)
open(f"{D}/captions.srt", "w").write(s)
tl = {x["id"]: x["start"] for x in json.load(open(f"{V}/out/timeline.json"))}; e = json.load(open(f"{V}/edit.json")); ch = e["chapters"]
c = "\n".join(f"{int(t)//60}:{int(t)%60:02d} {n}" for t, n in ((0 if k == "01" else tl[k], n) for k, n in ch.items()))
used = {os.path.basename(u)[:-4] for b in e["beats"] for u in b["uses"]}; cr = json.load(open(f"{V}/credits.json"))
by = {}
for k in sorted(used):
    x = cr[k]
    if x["credit"] == "Wikimedia Commons": by.setdefault((re.sub(r" from .*| No machine.*", "", x["artist"]).strip(), x["license"]), []).append({"place_row": "Mornington Place", "place_street": "Mornington Place", "place_tree": "Albert Street and Mornington Place", "crescent": "Mornington Crescent", "crescent_sign": "Mornington Crescent sign", "station": "Mornington Crescent station", "bailey": "Old Bailey (street)", "bailey_roof": "Central Criminal Court", "bailey_sign": "Old Bailey sign", "bailey_street": "Old Bailey from Ludgate Hill", "rcj1": "Royal Courts of Justice", "rcj2": "Royal Courts of Justice"}[k])
p = "- Wikimedia Commons: " + "; ".join(f"{', '.join(dict.fromkeys(v))} by {a} ({l})" for (a, l), v in by.items()) + ". Cropped by us."
d = open(f"{V}/desc.txt").read().replace("{CH}", c).replace("{PLACES}", p); open(f"{V}/description.txt", "w").write(d); print(len(d), "chars\n" + d)
