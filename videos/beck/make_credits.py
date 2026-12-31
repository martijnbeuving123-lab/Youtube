"""Adds a credits.json entry for every picture edit.json uses. Run from repo root after make_edit.py and crops.py."""
import json, os, re, importlib.util
V="videos/beck"; sp=importlib.util.spec_from_file_location("me",f"{V}/make_edit.py"); me=importlib.util.module_from_spec(sp); sp.loader.exec_module(me)
c=json.load(open(f"{V}/credits.json")) if os.path.exists(f"{V}/credits.json") else {}
T="https://archive.org/details/adolfbeck187719000beck"; L="https://archive.org/details/livinglondonitsw01sims"
src=open(f"{V}/crops.py").read(); vol={m[0]:m[1] for m in re.findall(r'\("(\w+)",([12]),\d+,',src)}
der={m[1]:m[0] for m in re.findall(r'cut\("(\w+)","(\w+)"',src)}
for k in sorted({os.path.basename(v)[:-4] for v in me.used if "/img/" in v}):
    root=der.get(k, k[:-2] if k.endswith("_w") else k)
    v=vol.get(root); cap=me.cap(k)
    c[k]={"title":cap.split(" · ")[0]+(" (Trial of Adolf Beck, 1924)" if not v else " (Living London, 1902)"),"page":T if not v else L.replace("w01",f"w0{v}"),"license":"Public domain","artist":"","credit":"Internet Archive"}
json.dump(c,open(f"{V}/credits.json","w"),indent=1,ensure_ascii=False); print(len(c))
