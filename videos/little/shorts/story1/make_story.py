"""story.json of the Short: real drawings, photographs and film stills; night frames and cards are ours. Run from the repo root."""
import json,os,subprocess,re
V="videos/little/"; I=V+"assets/img/"
def fr(name,src,t,vf=""):
    o=I+f"asis_{name}.jpg"; subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",V+src,"-frames:v","1",*(["-vf",vf] if vf else []),"-q:v","2",o],check=True); return o
F="assets/casefootage/"; C="assets/cards/"
P=dict(man1=fr("man1",F+"fbi_f.mp4",6),man2=fr("man2",F+"fbi_f.mp4",4),man3=fr("man3",F+"fbi_d.mp4",6),road=fr("road",C+"gravred.mp4",0.9,"eq=gamma=1.15"),grass=fr("grass",C+"gravsweep.mp4",1.45),behind=fr("behind",C+"passby.mp4",1.9),torch=fr("torch",C+"torch.mp4",3,"eq=gamma=1.1"),seat=fr("seat",C+"seat.mp4",2.5,"eq=gamma=1.1"),lot=fr("lot",C+"patrol.mp4",3.6,"eq=gamma=1.1"),shelter=fr("shelter",C+"doorshelter.mp4",1.5),note=fr("note",C+"note.mp4",5),thirty=fr("thirty",C+"thirty.mp4",3,"crop=900:690:900:0,pad=900:1500:0:380:0x15171b"),jury=fr("jury",C+"chairs.mp4",5),nails=fr("dna",C+"dna.mp4",5),map93=fr("map93",C+"map_93.mp4",8),cert=fr("frame",C+"frame.mp4",2))
def s(src,c=(.5,.45),z=(1.02,1.14),tag=None,w=1,to=None):
    d=dict(src=P.get(src) or (I+src+".jpg"),c=list(c),z=list(z),w=w)
    if tag: d["tag"]=tag
    if to: d["to"]=list(to)
    return d
W=lambda n,**k: s("w_"+n,**k)
SH={
"1":[W("mary_ann",tag="drawn by the killer · FBI",z=(1.1,1.16),c=(.5,.58),w=1.1),W("atlanta84",z=(1.06,1.12),c=(.5,.55)),W("plant_city",z=(1.2,1.3),c=(.5,.66)),W("savannah84",z=(1.0,1.06),c=(.5,.5)),s("man1",c=(.37,.5),z=(1.0,1.12),tag="Samuel Little · FBI film",w=1.2)],
"2":[s("behind",c=(.5,.5)),s("road",c=(.6,.55),z=(1.0,1.2),tag="our own picture"),s("grass",c=(.55,.55),z=(1.1,1.25))],
"3":[s("grass",c=(.35,.5),z=(1.0,1.15)),s("road",c=(.4,.5),z=(1.1,1.0)),W("west_memphis",c=(.5,.5),z=(1.0,1.12),w=1.3)],
"4":[s("note",c=(.5,.5),z=(1.0,1.1)),s("lot",c=(.5,.65),z=(1.0,1.25)),s("torch",c=(.36,.5),z=(1.0,1.15)),s("seat",c=(.45,.55),z=(1.1,1.2))],
"5":[s("jury",c=(.3,.4),z=(1.0,1.05),to=(.75,.4),w=1.3),s("t84x",c=(.5,.45),z=(1.0,1.15),tag="police photo, 1984 · FBI")],
"6":[s("m75x",tag="police photo, 1975 · FBI"),s("m77x",tag="police photo, 1977 · FBI"),s("thirty",c=(.5,.5),z=(1.0,1.05),w=1.4)],
"7":[s("m85x",tag="prison, 1985 · FBI"),s("m94x",tag="1994 · FBI",z=(1.02,1.2)),s("m95x",tag="Los Angeles, 1995 · FBI")],
"8":[s("nails",c=(.29,.55),z=(1.0,1.08)),s("nails",c=(.71,.55),z=(1.0,1.08)),s("nails",c=(.5,.55),z=(1.25,1.1))],
"9":[s("shelter",c=(.47,.5),z=(1.0,1.15)),s("m94x",z=(1.25,1.45)),s("court_la",c=(.5,.45),z=(1.05,1.15),tag="the court in Los Angeles")],
"10":[s("man2",c=(.37,.5),z=(1.0,1.12),tag="FBI film"),s("map93",c=(.62,.5),z=(1.0,1.1)),W("little_woods"),W("houston"),W("miami71")],
"11":[W("west_memphis",z=(1.0,1.25),tag="FBI: West Memphis drawing",w=1.6),s("missriver2",c=(.5,.5),z=(1.05,1.15),tag="the Mississippi"),s("zena",c=(.5,.5),z=(1.0,1.06),w=1.3)],
"12":[s("grass",c=(.45,.5),z=(1.2,1.05)),s("seat",c=(.5,.55),z=(1.2,1.1)),s("jury",c=(.72,.4),z=(1.05,1.0),to=(.3,.4),w=1.4),s("man3",c=(.43,.5),z=(1.0,1.15))]}
# police photographs: clean crops, colours untouched
import sys; sys.path.insert(0,V); import plates
for n,src in dict(t84x="t84",m75x="m75",m77x="m77",m85x="m85",m94x="m94",m95x="m95").items():
    im=plates.M[src]; h=1560; im=im.resize((int(im.width*h/im.height),h)); bg=plates.Image.new("RGB",(max(1080,im.width),1920),(16,18,22)); bg.paste(im,((bg.width-im.width)//2,345)); bg.save(I+n+".jpg",quality=92)
from PIL import Image,ImageDraw
z=Image.open(P["jury"]).convert("RGB").crop((0,0,200,120)).resize((1080,1920)).copy(); d=ImageDraw.Draw(z); f=plates.chalk.F(230)
for k,x in enumerate(("ZENA","JONES")): d.text((540,820+k*270),x,font=f,fill=(236,234,226),anchor="mm")
z.save(I+"asis_zena.jpg",quality=93); P["zena"]=I+"asis_zena.jpg"
for v in SH.values():
    for q in v: q["src"]=P["zena"] if q["src"]==I+"zena.jpg" else q["src"]
J=dict(speed=1.14,cta="3",hits=["1","6","11"],heads=[dict(line="1",text="HE DREW THE *WOMEN*|HE SAID HE *KILLED*"),dict(line="2",text="*LAURIE*|GOT AWAY"),dict(line="3",text="WHO GOT HER|*NAME* BACK?"),dict(line="5",text="THE JURY|*COULDN'T AGREE*"),dict(line="8",text="WHAT FINALLY|*CAUGHT* HIM"),dict(line="11",text="SHE GOT HER|*NAME* BACK"),dict(line="12",text="WOULD YOU|*BELIEVE* HER?")],shots=SH,moods={"1":"dread","2":"tension","4":"chase","5":"dread","8":"chase","10":"dread","11":"reveal","12":"tension"},amb={"2":"night","12":"room"},fx={"2":[dict(at=1.9,kind="door")],"4":[dict(at=.3,kind="door")],"9":[dict(at=.6,kind="door")],"10":[dict(at=3.6,kind="paper")]})
json.dump(J,open(V+"shorts/story1/story.json","w"),indent=1,ensure_ascii=False); print(sum(len(v) for v in SH.values()),"shots; missing",[x["src"] for v in SH.values() for x in v if not os.path.exists(x["src"])])
