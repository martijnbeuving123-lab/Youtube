"""credits.json entries for every picture edit.json uses. Run from repo root after make_edit.py."""
import json, os, re, importlib.util
V="videos/parkman"
def load(n): sp=importlib.util.spec_from_file_location(n,f"{V}/{n}.py"); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
me=load("make_edit"); C=load("crops").C
c={k:v for k,v in json.load(open(f"{V}/credits.json")).items() if v.get("kind")=="footage"}; full=json.load(open(f"{V}/credits.json"))
wel={}; orig=dict(re.findall(r'"(\w+)=(\w+:\d+)"',open("/tmp/w/wp.py").read())) if os.path.exists("/tmp/w/wp.py") else {}
orig.update(plan1="knwn3pmg:53",plan2="knwn3pmg:55",plan3="knwn3pmg:58",sitemap="knwn3pmg:73",jawplate="knwn3pmg:105")
IA={"bi":"bostonillustrate00stan","kh":"kingshandbookofb1881king","mh":"memorialhistoryo41wins","hm":"harvardmedicalsc02harr","ga":"sim_ballous-pictorial-drawing-room-companion_1851-05-03_1_1","gb":"sim_ballous-pictorial-drawing-room-companion_1851-08-23_1_17"}
der=dict((b,a) for a,b in re.findall(r'cut\("(\w+)","(\w+)"',open(f"{V}/crops2.py").read()))
for k in sorted({os.path.basename(v)[:-4] for v in me.used if "/img/" in v}):
    r=der.get(k, re.sub(r"_[wf]$","",k)); f=os.path.basename(C[r][0])
    if C[r][0].startswith("/tmp"): page,cr="https://archive.org/details/"+IA[f[:2]],"Internet Archive"
    else: w,p=orig[f].split(":"); page,cr=f"https://wellcomecollection.org/works/{w}/items?canvas={p}","Wellcome Collection"
    c[k]={"title":me.cap(k),"page":page,"license":"Public domain","artist":"","credit":cr}
json.dump(c,open(f"{V}/credits.json","w"),indent=1,ensure_ascii=False); print(len(c))
