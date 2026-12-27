"""After the render: captions with the real spellings, description with chapters, QA numbers. Run from repo root."""
import json, re, subprocess as sp
V="videos/beck"; D="deliveries/beck"
s=open(f"{V}/out/captions.srt").read()
for a,b in {"Mayssonyay":"Meissonier","Avery":"Avory","Myer":"Meyer"}.items(): s=re.sub(rf"\b{a}\b",b,s)
open(f"{D}/captions.srt","w").write(s)
tl={x["id"]:x["start"] for x in json.load(open(f"{V}/out/timeline.json"))}; ch=json.load(open(f"{V}/edit.json"))["chapters"]
c="\n".join(f"{int(t)//60}:{int(t)%60:02d} {n}" for t,n in ((0 if k=="01" else tl[k],n) for k,n in ch.items()))
F="https://www.loc.gov/item/00694263/ ; https://www.loc.gov/item/00694209/ ; https://www.loc.gov/item/00694293/ ; https://www.loc.gov/item/mp76000025/"
d=open(f"{V}/desc.txt").read().replace("{CH}",c).replace("{FILMS}",F); open(f"{V}/description.txt","w").write(d); print(len(d),"chars\n"+c)
