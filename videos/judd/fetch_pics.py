"""Full-size press photographs from the Library of Congress newspaper scans: name -> page, box (fractions of the page)."""
import json, os, subprocess, re
from concurrent.futures import ThreadPoolExecutor as T
D=os.path.dirname(os.path.abspath(__file__)); W='/tmp/w/judd/'
R=json.load(open(W+'det.json')); P=json.load(open(W+'pages2.json'))
N=dict(ruth_dress=1,husb_brother=3,trio=7,sammy=9,kin=14,surrender_group=17,garage=19,surrender=20,stretcher=21,ruth_steps=24,anne_sammy=25,booking=26,face=27,arraign=30,facemap=31,prints=35,after_arrest=41,police_trunk=42,tags=43,phoenix_arrival=45,eating=48,cell_nov=51,clues=53,house=54,arraign2=58,table=61,trial_husband=68,counsel=74,lawyers=76,court_calm=79,jury=85,trial_dark=91,alienists=98,closeup=100,witness=102,collage=104,gallows=107,hand_exam=110,plea=112,cell_dec=117,halloran=118,halloran2=121,yard=124,rocker=128,two_heads=132,stand=138,stand2=140,deathcell=141,standing=158,yard2=164,hearing=167,moods=170,ruth39=180,ruth39b=183,hereiam=188,rope=189)
def g(it):
    n,i=it; r=R[i]; d,pg,sn=r['f'].split('_'); k=[k for k in P if k.endswith(d+':'+pg) and sn in k][0]
    a,b,c,e=r['b']; m=.006; a,b=max(0,a-m),max(0,b-m); c,e=min(1,c+m),min(1,e+m)
    f=f'{D}/sources/pics/{n}.jpg'
    if not os.path.exists(f) or os.path.getsize(f)<20000: subprocess.run(["curl","-s","-m","80","-o",f,f"https://tile.loc.gov/image-services/iiif/{k}/pct:{a*100:.3f},{b*100:.3f},{(c-a)*100:.3f},{(e-b)*100:.3f}/full/0/default.jpg"])
    return n,dict(page=k,date=P[k]['date'],paper=P[k]['t'],box=[a,b,c,e])
os.makedirs(D+'/sources/pics',exist_ok=True)
with T(5) as x: J=dict(x.map(g,N.items()))
json.dump(J,open(D+'/sources/pics.json','w'),indent=1)
