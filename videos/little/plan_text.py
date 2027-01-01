"""edit_plan.txt: per beat the words and what is on screen when, for the judge"""
import json,os
V=os.path.dirname(os.path.abspath(__file__)); E={b['id']:b for b in json.load(open(V+'/edit.json'))['beats']}; o=[]; A=json.load(open(V+'/audio.json'))['parts'][0]; en=A['starts'][1:]+[A['end']]; t=1.0
for b,s,e in zip(json.load(open(V+'/beats.json')),A['starts'],en):
    x=E[b['id']]; t+=x.get('pause_before',0); o.append(f"[{int(t)//60}:{int(t)%60:02d}] {b['id']} | mood {x.get('mood','-')} amb {x.get('amb','-')} breathe {x.get('breathe',0)} {'ACTION' if b.get('scene') else ''}\n  SAYS: {b['text']}\n  SHOWS: "+" | ".join(f"{a}s {os.path.basename(v)[:-4]}"+(f" (caption: {x['captions'][v]})" if v in x.get('captions',{}) else '') for a,v in zip(x['at'],x['shots']))); t+=e-s+.45+x.get('breathe',0)
open(V+'/edit_plan.txt','w').write("\n".join(o)); print(len(o), round(t/60,2))
