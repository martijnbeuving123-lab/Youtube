"""edit.json: every picture comes in on its word (cues.py + word times from faster-whisper); moods, places, sounds and silences per beat."""
import difflib, json, math, os, re, sys
D=os.path.dirname(os.path.abspath(__file__)); BE=json.load(open(D+'/beats.json')); sys.path.insert(0,D); from cues import CUES
def f(n): return f'assets/cards/{n[2:]}.mp4' if n[:2]=='c:' else f'assets/footage/{n[2:]}.mp4' if n[:2]=='v:' else f'assets/img/c_{n}.jpg'
K=lambda *t,k='step',g=.6: [dict(at=x,kind=k,gain=g) for x in t]; knock=lambda t: [dict(at=t,kind='stamp',gain=.9),dict(at=t+.42,kind='stamp',gain=.9)]
O={
'01':dict(mood='tension',amb='crowd',amb_gain=.45),'02':dict(fx=K(1.4,k='paper')),'90':dict(mood='calm',amb='none',breathe=1.0,title_card=True,fx=K(.1,k='door')),'03':dict(fx=K(.6,1.2,1.8)),'05':dict(mood='dread'),'06':dict(mood='silence',amb='none',breathe=1.6),'07':dict(mood='chase',amb='street'),'08':dict(mood='tension',amb='room',fx=K(6.5,k='door')),'09':dict(),
'10':dict(mood='chase',amb='none',fx=K(2.6,k='shutter')),'11':dict(mood='dread',breathe=1.0),
'12':dict(mood='dread',amb='night',pause_before=1.2,**{'break':'low'}),'13':dict(fx=K(.5,1.0)),'14':dict(mood='tension'),'15':dict(fx=K(1.0,k='door')),'16':dict(amb='night',fx=K(6.2,6.7)),'17':dict(mood='silence',amb='none',breathe=2.4,fx=[dict(at=.5,kind='shutter',gain=.8)]),'18':dict(mood='tension',amb='night',fx=K(4.2,k='door')),'19':dict(mood='dread',amb='train',breathe=1.8),
'20':dict(mood='sorrow',amb='none',pause_before=.8,**{'break':'none'}),'21':dict(mood='dread',amb='night'),
'22':dict(mood='chase',amb='street',pause_before=1.2,**{'break':'riser'}),'23':dict(mood='tension',amb='room'),'24':dict(amb='water',amb_gain=.5),'25':dict(mood='dread',amb='wind'),'26':dict(fx=K(3.6,4.1,k='paper')),'27':dict(mood='tension',amb='street',fx=K(5.4,k='paper')),'28':dict(mood='chase'),'29':dict(mood='reveal',amb='crowd',fx=K(1.6,2.1,2.9,3.3,k='shutter'),breathe=2.2),
'30':dict(mood='calm',amb='crowd',amb_gain=.5),'31':dict(mood='dread',amb='wind'),
'32':dict(mood='tension',amb='room',pause_before=1.2,**{'break':'hit'}),'33':dict(),'34':dict(mood='dread'),'35':dict(mood='tension',amb='crowd',amb_gain=.5),'36':dict(mood='reveal',fx=K(.8,1.6,2.4,k='paper')),'37':dict(mood='dread',amb='room'),'38':dict(mood='tension',breathe=1.5),'39':dict(mood='calm'),'40':dict(mood='dread',amb='clock',amb_gain=.5,breathe=2.0),
'41':dict(mood='dread',amb='wind',pause_before=1.2,fx=K(1.4,k='door'),**{'break':'low'}),'42':dict(mood='tension',amb='street'),'43':dict(mood='chase',amb='crowd',amb_gain=.5),'44':dict(mood='reveal',amb='room'),'45':dict(mood='sorrow'),'46':dict(mood='chase',amb='night'),'47':dict(mood='tension',amb='clock',amb_gain=.5),'48':dict(fx=K(1.0,k='paper')),'49':dict(mood='dread',amb='crowd',amb_gain=.5),'50':dict(mood='silence',amb='none',breathe=2.0),'51':dict(mood='reveal',amb='crowd'),'52':dict(mood='dread',amb='none',breathe=1.5),
'53':dict(mood='sorrow',amb='room',pause_before=1.3,**{'break':'none'}),'54':dict(mood='tension',amb='night',fx=K(.9,k='door')),'55':dict(mood='chase',amb='night',fx=K(8.6,9.2,9.8)),'56':dict(mood='calm',amb='none'),'57':dict(mood='dread',amb='night',breathe=2.4,fx=knock(15.7)),'58':dict(mood='reveal',amb='room',fx=K(.7,k='door')),'59':dict(mood='chase',amb='night',fx=K(.8,k='door')),'60':dict(amb='wind'),'61':dict(mood='calm',amb='none',fx=K(2.0,6.0,k='stamp',g=.4)),'62':dict(mood='tension',amb='night',fx=K(.8,k='door')),
'63':dict(mood='sorrow',amb='room'),'64':dict(mood='tension',amb='room',fx=K(9.0,k='door')),'65':dict(mood='chase',amb='wind',fx=K(.8,k='door')),'66':dict(mood='dread',amb='night'),'67':dict(mood='reveal',amb='none'),'68':dict(mood='tension',amb='water',amb_gain=.35),'69':dict(mood='chase',amb='night',fx=K(.8,k='door'),breathe=1.8),'70':dict(mood='calm',amb='wind',amb_gain=.4),'71':dict(mood='tension',amb='none'),
'72':dict(mood='dread',amb='room',pause_before=1.4,**{'break':'low'}),'73':dict(mood='dread',amb='none',fx=K(1.7,k='door'),breathe=1.8),'74':dict(mood='tension',fx=K(7.0,k='door')),'75':dict(mood='sorrow'),'76':dict(mood='sorrow',amb='wind',amb_gain=.4),'77':dict(mood='dread'),'78':dict(mood='tension',amb='none')}
CAP={'tag1':'The real baggage tags · Daily Alaska Empire, 31 Oct 1931','o_trunks':'Trunks from a Sears catalogue, 1928 · illustrative','d_brother':'Burton McKinnell, her brother · October 1931','face_f':'Winnie Ruth Judd · Washington Times, 26 Oct 1931','trunk':'Police with the trunk · October 1931','clues':'Searching for clues · November 1931','dup_n':'The house in Phoenix, photographed in 2025 · darkened','rails':'Phoenix Union Station today','c:map_la':'','anne_f':'Anne LeRoi','sammy_f':'Hedvig Samuelson','house':'The house, November 1931','v:mail':'A mail train, 1903 · illustrative · Library of Congress','facemap':'The papers "read" her face · Washington Times, 28 Oct 1931','husb_f':'Dr William Judd','lawyers':'Her lawyers · Washington Times, 22 Jan 1932','kin':'Her husband, his sister and her brother · 22 Oct 1931','surrender_w':'The surrender, 23 October 1931 · Evening Star','surrender_f':'Washington Times, 24 October 1931','crowd':'Sightseers at the house, November 1931','garage':'Behind the house · Washington Times, 24 Oct 1931','hallo_f2':'J. J. Halloran · cleared by a judge, January 1933','hand_x':'In jail with a reporter · United Press, 1932','prints':'Fingerprints · Washington Times, 30 Oct 1931','alien':'The doctors at the trial · Evening Star, 29 Jan 1932','trial_h':'With her husband at the trial · 19 January 1932','d_catton':'Dr Joseph Catton · Las Vegas Age, 26 Jan 1932','jury':'The trial jury · Las Vegas Age, 26 Jan 1932','gallows':'The trap at Florence · Washington Times, 11 Feb 1932','bnf_two':'Leaving court after the sentence, 1932 · Agence Mondial, BnF','d_stand':'On the witness stand · 20 January 1933','deathcell':'In her cell at Florence · Evening Star, 7 April 1933','hearing3':'At the sanity hearing · 17 April 1933','d_hearing':'At the sanity hearing · Washington Times, 17 April 1933','deathdoor':'Her husband leaves the death house · 17 April 1933','hospital':'The Arizona State Hospital building, photographed in 2014','d_ruth39':'Washington Daily News, 26 October 1939','here_f':'The night she came back · Evening Star, 31 Oct 1939','d_rope':'A nurse with the rope · Evening Star, 4 February 1952','moods':'Daily Alaska Empire, 24 April 1933','d_judd33':'Winnie Ruth Judd, January 1933','d_bnf':'Leaving court, 1932 · Agence Mondial, BnF','d_yard':'In the prison yard · January 1933','stretcher':'Her hand is treated · Washington Times, 24 Oct 1931','anne_sammy':'Anne LeRoi and Hedvig Samuelson','c:torn':'','d_rocker':'Washington Times, 3 January 1933','booking':'Booked · Washington Times, 26 October 1931'}
CAP={k:v for k,v in CAP.items() if v}
n_=lambda s: re.sub(r'[^a-z0-9]','',s.lower()); Q=D+'/assets/audio/qwen/'; JB={j['id']:j for j in json.load(open(Q+'jobs.json'))} if os.path.exists(Q+'jobs.json') else {}; WD=json.load(open(Q+'words.json')) if os.path.exists(Q+'words.json') else {}
PT=json.load(open(D+'/audio.json'))['parts'] if os.path.exists(D+'/audio.json') else []; SP=[z-a for p in PT for a,z in zip(p['starts'],p['starts'][1:]+[p['end']])]
def when(b):
    T=[m.start() for m in re.finditer(r'\S+',b['text'])]; A=[n_(x) for x in b['text'].split()]; w=WD.get(JB.get(b['id'],{}).get('file'),[]); k0={}; end=w[-1][2] if w else len(b['text'])/17.5
    for o,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,[n_(x[0]) for x in w],autojunk=False).get_opcodes():
        if o=='equal' or i2-i1==j2-j1: k0.update({T[i1+k]:w[j1+k][1] for k in range(i2-i1)})
    k0.setdefault(0,0.0); k0[len(b['text'])]=end; ks=sorted(k0)
    def g(c): a=max(k for k in ks if k<=c); z=min(k for k in ks if k>=c); return k0[a] if a==z else k0[a]+(k0[z]-k0[a])*(c-a)/(z-a)
    return g
seen,out,RF=set(),[],set()
for i,b in enumerate(BE):
    o=O.get(b['id'],{}); at=when(b); S,T,pos=[],[],0
    for c in CUES[b['id']].split('|'):
        s,_,p=c.strip().partition('@'); q=b['text'].lower().find(p.lower(),pos) if p else 0
        if q<0: print('CUE?',b['id'],p); q=pos
        pos=q; t=round(max(0,at(q)-.12),2) if p else 0.0
        if T and t-T[-1]<.85: t=round(T[-1]+.85,2)
        S.append(s); T.append(t)
    fast=b.get('scene')=='action' or b['id'] in ('10','11'); nx=O.get(BE[i+1]['id'],{}).get('pause_before',0) if i<len(BE)-1 else 0; dur=(SP[i] if len(SP)==len(BE) else at(len(b['text'])))+(.45 if i<len(BE)-1 else 4)+o.get('breathe',0)+nx; lim=3.0 if fast else 6.5; S2,T2=[],[]
    while len(T)>1 and T[-1]>dur-.8: S.pop(); T.pop()
    for k,(s,t) in enumerate(zip(S,T)):
        z=T[k+1] if k+1<len(T) else dur; L=lim if s[:2]!='t_' else max(lim,5); m=1 if s[:2] in ('c:','v:') else max(1,math.ceil((z-t)/L-.15))
        if k+1==len(T) and o.get('breathe') and m>1: m-=1
        for q in range(m):
            if q and s[:2] not in ('c:','v:'): S2.append(f'{s}_r{min(q+1,3)}'); RF.add((s,min(q+1,3)))
            else: S2.append(s)
            T2.append(round(t+(z-t)*q/m,2))
    caps={}
    for s in S:
        if s in CAP and s not in seen and b['id']!='90': caps[f(s)]=CAP[s]; seen.add(s)
    e=dict(id=b['id'],visual=f(S[0]),shots=[f(s) for s in S2],at=T2,captions=caps,**o)
    if fast: e['pace']='fast'
    out.append(e)
J=dict(tone='cold',paper='typed',music_db=-17,outro_img='',cta=[{'beat':'90'}],outro=False,beats=out,chapters={'01':'The leaking trunk','12':'The dark house in Phoenix','22':'The hunt for Winnie Ruth Judd','32':'The trial and the wrong hand','41':'A date with the gallows','53':'The Arizona State Hospital','54':'Seven escapes','72':'The letter her lawyer hid','76':'Anne LeRoi and Hedvig Samuelson'})
if __name__=='__main__':
    json.dump(J,open(D+'/edit.json','w'),indent=1,ensure_ascii=False); json.dump(sorted(RF),open(D+'/reframe.json','w')); os.system(os.path.expanduser('~/kvenv/bin/python ')+D+'/reframe.py'); A={s for e in out for s in e['shots']}; print(sum(len(e['shots']) for e in out),'shots; missing',sorted(s for s in A if not os.path.exists(D+'/'+s)))
    from PIL import ImageFont; F=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf',44); print('long',[c for c in CAP.values() if F.getlength(c)>1600]); import collections
    use=collections.Counter(s for e in out for s in dict.fromkeys(e['shots']) if 'assets/img' in s); print('over 4',[k for k,v in use.items() if v>4])
