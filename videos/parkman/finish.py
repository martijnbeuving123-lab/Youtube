"""After the render: captions with the real spellings, description with chapters, QA numbers. Run from repo root."""
import json, re, subprocess as sp
V="videos/parkman"; D="deliveries/parkman"
s=open(f"{V}/out/captions.srt").read()
for a,b in {}.items(): s=re.sub(rf"\b{a}\b",b,s)
open(f"{D}/captions.srt","w").write(s)
tl={x["id"]:x["start"] for x in json.load(open(f"{V}/out/timeline.json"))}; ch=json.load(open(f"{V}/edit.json"))["chapters"]
c="\n".join(f"{int(t)//60}:{int(t)%60:02d} {n}" for t,n in ((0 if k=="01" else tl[k],n) for k,n in ch.items()))
F=" ; ".join(f"https://www.loc.gov/item/{i}/" for i in ("2016600201","00694293","00694209","mp76000323","00694263"))
d=open(f"{V}/desc.txt").read().replace("{CH}",c).replace("{FILMS}",F); open(f"{V}/description.txt","w").write(d); print(len(d),"chars\n"+c)

