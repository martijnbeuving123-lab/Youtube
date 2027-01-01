"""edit.json: every picture comes in on its word (cues.py + word times from faster-whisper); moods, places, sounds and silences per beat."""
import difflib, json, math, os, re, sys
D=os.path.dirname(os.path.abspath(__file__)); BE=json.load(open(D+'/beats.json')); sys.path.insert(0,D); from cues import CUES
def f(n): return f'assets/cards/{n[2:]}.mp4' if n[:2]=='c:' else f'assets/casefootage/{n[2:]}.mp4' if n[:2]=='v:' else f'assets/img/c_{n}.jpg'
K=lambda *t,k='step',g=.6: [dict(at=x,kind=k,gain=g) for x in t]; knock=lambda t: [dict(at=t,kind='stamp',gain=.9),dict(at=t+.42,kind='stamp',gain=.9)]
O={
'01':dict(mood='tension',amb='night'),'03':dict(fx=[]),'90':dict(mood='calm',amb='none',breathe=.8),'04':dict(mood='tension',amb='none',fx=K(1.0,k='door')),'05':dict(mood='dread',amb='night'),'06':dict(fx=K(.3,k='door')+K(4.0,4.6)),'07':dict(mood='tension'),'08':dict(mood='silence',amb='none',breathe=1.3),'09':dict(mood='chase',amb='night'),'10':dict(mood='dread',fx=K(.3,k='shutter')),'11':dict(mood='tension',amb='room',pause_before=.6,**{'break':'none'}),'12':dict(mood='silence',amb='none',breathe=1.8),
'13':dict(mood='chase',amb='none',fx=K(3.1,k='shutter')),'14':dict(mood='dread',breathe=.8),
'15':dict(mood='tension',amb='room',pause_before=1.2,**{'break':'low'}),'15r':dict(mood='silence',amb='none',breathe=1.0),'16':dict(mood='sorrow',amb='none',breathe=2.0),'17':dict(mood='reveal',breathe=1.6),
'19':dict(mood='chase',amb='night',pause_before=1.0,fx=K(9.3,9.9,10.5),**{'break':'riser'}),'20':dict(mood='dread'),'21':dict(mood='tension',amb='none',fx=K(11.0,k='stamp')),'22':dict(mood='chase',fx=K(.1,2.6,4.0,5.0,k='shutter')),'22b':dict(mood='calm',amb='street',amb_gain=.5),'23':dict(mood='dread',amb='water'),'24':dict(mood='chase',amb='night'),'25':dict(mood='tension',amb='crowd',amb_gain=.4),'26':dict(mood='chase',amb='none',fx=K(6.9,9.2,k='door')),'27':dict(amb='street',amb_gain=1.2),'28':dict(mood='silence',amb='none',breathe=2.0),
'30':dict(mood='sorrow',amb='water',amb_gain=.6),'31':dict(amb='wind',breathe=1.8),'32':dict(mood='tension',amb='room'),'33':dict(mood='dread'),'34':dict(mood='tension',amb='none',pause_before=.8,**{'break':'none'}),'35':dict(mood='silence',amb='clock',breathe=1.6),'36':dict(mood='chase',amb='street',amb_gain=.6),'37':dict(mood='tension',amb='night'),'38':dict(mood='dread',amb='room',fx=K(11.0,k='shutter')),
'39':dict(mood='calm',amb='none',pause_before=.8,**{'break':'none'}),'40':dict(mood='sorrow',breathe=1.5),
'41':dict(mood='chase',amb='street',pause_before=1.2,fx=K(9.2,9.45,9.7,9.95,k='stamp',g=.8),**{'break':'hit'}),'42':dict(mood='sorrow',breathe=1.8),'43':dict(mood='dread'),'44':dict(mood='tension',amb='clock',amb_gain=.5,breathe=1.2),
'46':dict(mood='chase',amb='room',pause_before=1.2,**{'break':'riser'}),'47':dict(mood='tension'),'48':dict(fx=K(4.2,k='paper')),'49':dict(mood='chase',amb='street',fx=K(1.5,k='door')+K(3.1,3.7,4.3)),'50':dict(mood='reveal',amb='none',breathe=1.0),'51':dict(mood='tension',amb='room'),
'52':dict(mood='dread',amb='room',pause_before=1.0,fx=K(6.3,6.9,7.5),**{'break':'low'}),'53':dict(mood='tension',breathe=1.0),'54':dict(mood='dread',amb='clock'),'55':dict(mood='reveal',amb='none',breathe=1.0),'56':dict(mood='sorrow',amb='room'),'57':dict(mood='silence',amb='none',breathe=2.2),
'58':dict(mood='calm',amb='room',pause_before=1.2,fx=K(8.0,9.0,10.0,k='paper'),**{'break':'none'}),'59':dict(mood='dread',amb='wind',amb_gain=.6),'60':dict(mood='chase',amb='room'),'61':dict(mood='tension'),'62':dict(mood='silence',amb='none',breathe=1.8),'63':dict(mood='dread',amb='room'),'64':dict(mood='reveal',fx=K(2.3,k='paper')),'65':dict(mood='chase',amb='none',fx=K(20.0,k='paper')),'66':dict(mood='dread',amb='room'),'67r':dict(mood='silence',amb='none'),'67b':dict(mood='sorrow',breathe=1.5),
'68':dict(mood='reveal',amb='none'),'69':dict(mood='calm'),'70':dict(mood='tension',fx=K(9.5,k='paper')),'71':dict(mood='dread',breathe=1.2),
'72':dict(mood='sorrow',amb='water',pause_before=1.0,**{'break':'none'}),'73':dict(mood='silence',amb='none',breathe=1.6),'74':dict(mood='reveal',breathe=1.6),'75':dict(mood='sorrow'),'75b':dict(amb='wind',amb_gain=.5),
'76':dict(mood='tension',amb='room',pause_before=.8,**{'break':'low'}),'77':dict(mood='silence',amb='none',breathe=1.8),'78':dict(mood='reveal'),'79':dict(mood='dread'),'80':dict(mood='sorrow',amb='none',breathe=1.5),'81':dict(amb='night',amb_gain=.5,breathe=1.6),'82':dict(mood='tension',amb='none'),'83':dict(mood='sorrow',breathe=1.2),'84':dict(mood='calm')}
CAP={'ft84':'Samuel Little, 1984 · FBI','sd94c':'San Diego, Highway 94 · aerial, darkened','t84':'Police photograph, 1984 · FBI','five':'Police photographs, 1966-1984 · FBI','v:fbi_a':'Filmed interview · FBI','v:fbi_d':'Filmed interview · FBI','little_woods_p':'His drawing · published by the FBI','lw1':'Little Woods, New Orleans, 1973 · U.S. National Archives','sunset':'Sunset Hills, Missouri · photographed in 1991','m77':'Pascagoula police, 11 August 1977 · FBI','passign':'Pascagoula, Mississippi','ingalls':'The shipyard at Pascagoula · U.S. Navy','recon':'Reconstruction by Carl Koppelman · CC BY-SA 4.0','pasbridge':'Pascagoula at night','gautier':'The family cemetery at Gautier, Mississippi','m85':'California prison photograph, 14 August 1985 · FBI','harbor':'Los Angeles','court':'The criminal courts building, Los Angeles','fm94':'Samuel Little, 1994 · FBI','m95':'Los Angeles police, 24 February 1995 · FBI','fbi':'FBI headquarters, Washington','wise':'Wise County, Texas','west_memphis_p':'His drawing, listed by the FBI under West Memphis','river':'The Mississippi','clara':'Clara Birdlong · reconstruction by Carl Koppelman, and his drawing','c:grass':'Our own pictures, where there are none','c:torch':'','wall_a':'Drawings by Samuel Little · published by the FBI','m73':'Cincinnati, 26 May 1973 · FBI','album':'FBI','timeline':'Booking photographs, 1966-1995 · FBI','c:map_93':'The places we could put on a map','sd94a':'San Diego · aerial, darkened','wall_all':'Drawings published by the FBI · tip line 1-800-225-5324'}
CAP.update({'sd94a':'San Diego · aerial, darkened','sd94c':'San Diego, Highway 94 · aerial, darkened','la1':'South Los Angeles, photographed later','t74':'Photographed in 1974 · FBI','sunset2':'Sunset Hills, Missouri · photographed in 1989','river2':'The Mississippi at Memphis','c:gravred':'Drawn by us: no photograph exists'}); CAP.pop('c:grass'); CAP.pop('river',0)
CAP2={('57','v:fbi_c'):'From a later FBI interview film',('76','v:fbi_e'):'From a later FBI interview film',('61','v:fbi_d'):'From a later FBI interview film',('63','v:fbi_c'):'From a later FBI interview film',('39','c:ninethree'):'By one account',('82','c:ninethree'):'By one account',('60','v:fbi_b'):'From a later FBI interview film',('62','v:fbi_f'):'From a later FBI interview film',('77','v:fbi_d'):'From a later FBI interview film',('75','clara'):'Clara Birdlong · reconstruction by Carl Koppelman, CC BY-SA 4.0'}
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
    fast=b.get('scene')=='action' or b['id'] in ('10','22'); nx=O.get(BE[i+1]['id'],{}).get('pause_before',0) if i<len(BE)-1 else 0; dur=(SP[i] if len(SP)==len(BE) else at(len(b['text'])))+(.45 if i<len(BE)-1 else 4)+o.get('breathe',0)+nx; lim=3.0 if fast else 6.5; S2,T2=[],[]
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
        if s in CAP and s not in seen and True: caps[f(s)]=CAP[s]; seen.add(s)
    for (i_,n),v in CAP2.items():
        if i_==b['id'] and n in S: caps[f(n)]=v
    e=dict(id=b['id'],visual=f(S[0]),shots=[f(s) for s in S2],at=T2,captions=caps,**o)
    if fast: e['pace']='fast'
    out.append(e)
J=dict(look='modern',music_db=-17,outro=False,cta=[{'beat':'90'}],beats=out,chapters={'01':'She played dead','11':'Nine to three','15':'The drawings of Samuel Little','19':'The women who got away','34':'On trial for murder, 1984','41':'Los Angeles, 1987','46':'The cold case detective','52':'Leila McClain in court','58':'The Texas Ranger and the confessions','72':'A family sees the drawing','76':'The question from Florida'})
for e in out:
    if e['id']=='90': e['title_card']=True
    if 'real' in e['visual']: e['shots']=e['shots'][:1]; e['at']=e['at'][:1]
if __name__=='__main__':
    sys.path.insert(0,D+'/../../tools'); import credits as cr; C=cr.load(D); U='https://www.fbi.gov/video-repository/vicap-samuel-little-confession-new-orleans-1982.mp4/view'
    for e in out:
        for s in e['shots']:
            n=os.path.basename(s)[:-4]
            if 'casefootage' in s: C[n]=dict(title='Samuel Little Confession: New Orleans, Louisiana, 1982',page=U,license='Public domain (U.S. government publication)',artist='',credit='FBI',kind='casefootage')
            m=re.match(r'(c_.+)_r\d$',n)
            if m and m[1] in C: C[n]=dict(C[m[1]])
    cr.save(D,C)
    json.dump(J,open(D+'/edit.json','w'),indent=1,ensure_ascii=False); json.dump(sorted(RF),open(D+'/reframe.json','w')); os.system(os.path.expanduser('~/kvenv/bin/python ')+D+'/reframe.py'); A={s for e in out for s in e['shots']}; print(sum(len(e['shots']) for e in out),'shots; missing',sorted(s for s in A if not os.path.exists(D+'/'+s)))
    from PIL import ImageFont; F=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf',44); print('long',[c for c in CAP.values() if F.getlength(c)>1600]); import collections
    use=collections.Counter(s for e in out for s in dict.fromkeys(e['shots']) if 'assets/img' in s); print('avg beat shot',[ (e['id'],len(e['shots'])) for e in out[:10]]); print('over 4',[k for k,v in use.items() if v>4])
