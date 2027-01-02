"""edit.json: every picture comes in on its word (cues.py + word times from faster-whisper); moods, places, sounds and silences per beat."""
import difflib, json, math, os, re, sys
D=os.path.dirname(os.path.abspath(__file__)); BE=json.load(open(D+'/beats.json')); sys.path.insert(0,D); from cues import CUES
def f(n): return f'assets/cards/{n[2:]}.mp4' if n[:2]=='c:' else f'assets/casefootage/{n[2:]}.mp4' if n[:2]=='v:' else f'assets/img/c_{n}.jpg'
K=lambda *t,k='step',g=.6: [dict(at=x,kind=k,gain=g) for x in t]; knock=lambda t: [dict(at=t,kind='stamp',gain=.9),dict(at=t+.42,kind='stamp',gain=.9)]
O={
'01':dict(mood='tension',amb='crowd',amb_gain=.5,fx=[dict(at=.45,kind='stamp',gain=.9)]),'03':dict(fx=K(.5,1.1,1.7)),'90':dict(mood='calm',amb='none',breathe=.5,fx=[dict(at=.2,kind='stamp',gain=.8)]),'04':dict(mood='tension',amb='crowd',amb_gain=.4),'05':dict(amb='clock',amb_gain=.7),'06':dict(mood='dread',amb='room',fx=K(2.4,2.9,3.4)+K(4.2,k='door')),'07':dict(mood='tension',amb='crowd',amb_gain=.35),'08':dict(mood='reveal',amb='none',breathe=1.0),'09':dict(mood='dread',fx=K(5.0,k='paper')),
'10':dict(mood='tension',amb='wind',pause_before=.8,**{'break':'none'}),'11':dict(mood='chase',amb='fire'),'12':dict(amb='wind',amb_gain=1.1),'13':dict(mood='dread',amb='fire',amb_gain=.6),'14':dict(mood='tension',amb='none',breathe=1.5),'15':dict(mood='sorrow',amb='wind',breathe=2.4),'16':dict(mood='sorrow',amb='none'),'17':dict(mood='dread',amb='wind',breathe=1.5),
'19':dict(mood='tension',amb='wind',amb_gain=.5,pause_before=.9,**{'break':'low'}),'20':dict(amb='room'),'21':dict(mood='reveal',amb='none'),'22':dict(mood='dread'),'23':dict(mood='tension',amb='room'),'24':dict(mood='silence',amb='none',breathe=1.6),'25':dict(mood='dread',amb='none',fx=K(6.0,k='stamp')),'26':dict(mood='chase',amb='street',amb_gain=.5),'27':dict(amb='none'),'28':dict(mood='calm',breathe=.6),
'67':dict(mood='sorrow',amb='none',pause_before=.6,**{'break':'none'}),'68':dict(mood='silence',amb='none',breathe=2.0),'29':dict(mood='tension',amb='room'),'30':dict(mood='calm',amb='room'),'31':dict(mood='dread',amb='none',breathe=1.2),'32':dict(mood='tension',amb='street',amb_gain=.5),
'33':dict(mood='dread',amb='clock',pause_before=1.2,**{'break':'hit'}),'34':dict(amb='clock',breathe=1.5),'35':dict(mood='tension',amb='clock',amb_gain=.8),'36':dict(fx=K(6.6,k='paper')),'37':dict(mood='tension',amb='clock',fx=K(.9,k='stamp')),'38':dict(fx=K(.9,k='stamp')),'39':dict(mood='dread',amb='clock',amb_gain=.6),'40':dict(mood='silence',amb='clock',breathe=1.0),
'41':dict(mood='chase',amb='night',pause_before=.5,**{'break':'riser'}),'42':dict(fx=K(.9,k='door')),'43':dict(amb='none',fx=K(4.0,k='paper')),'44':dict(amb='none'),'45':dict(mood='tension',amb='clock',fx=K(.9,k='door')+K(7.2,k='door')),'46':dict(mood='dread',amb='clock',amb_gain=.6),'47':dict(mood='silence',amb='clock',breathe=1.4),'48':dict(mood='tension',amb='clock',amb_gain=1.0,fx=K(3.2,5.6,k='door')),'49':dict(mood='silence',amb='clock',amb_gain=.8,breathe=2.6),'50':dict(mood='silence',amb='none',breathe=2.4),
'51':dict(mood='dread',amb='none'),'52':dict(mood='chase',amb='train'),'53':dict(mood='dread',amb='crowd',amb_gain=.35),'54':dict(mood='tension',amb='room',breathe=.8),'55':dict(mood='tension',amb='street',amb_gain=.4,pause_before=1.0,**{'break':'none'}),'56':dict(mood='dread',amb='none',breathe=1.2),'57':dict(mood='chase',amb='street'),'58':dict(amb='crowd',amb_gain=.5),'59':dict(mood='silence',amb='none',breathe=2.0),'60':dict(mood='chase',amb='clock'),'61':dict(mood='reveal',amb='wind',amb_gain=.5),'62':dict(mood='dread',amb='none',fx=K(6.4,k='shutter'),breathe=1.2),
'63':dict(mood='tension',amb='none',pause_before=1.0,fx=K(.3,1.7,k='stamp'),**{'break':'hit'}),'64':dict(mood='dread',breathe=1.3),'65':dict(mood='tension'),'66':dict(mood='calm',amb='room'),'76':dict(mood='sorrow',amb='none',breathe=1.5),'69':dict(mood='tension',amb='crowd',amb_gain=.5),'70':dict(mood='chase',amb='room'),'71':dict(mood='calm',amb='room'),'72':dict(mood='dread',breathe=.8),'73':dict(mood='reveal',amb='none'),'74':dict(mood='silence',amb='none',fx=K(3.0,k='paper')),
'77':dict(mood='dread',amb='none',pause_before=1.0,**{'break':'none'}),'78':dict(mood='silence',amb='none',breathe=2.4),'79':dict(mood='sorrow',amb='none'),'80':dict(mood='dread',amb='steps',amb_gain=.5,breathe=1.4),'81':dict(mood='sorrow',amb='wind',amb_gain=.5,breathe=2.0),'82':dict(mood='reveal',amb='none'),'83':dict(mood='calm')}
ILL='Washington airport, 1941 · illustrative · Library of Congress'
CAP={'weigh':ILL,'hall':ILL,'plane':ILL,'cafe':ILL,'field':ILL,'counter_c':'The words are from Time magazine, 28 November 1955','entrance':ILL,'custsign':'The Denver building where the FBI had its office','half':'Jack Graham · FBI photograph, 1955','wreck':'The wreckage in a Denver warehouse · FBI','ranchnight':'Colorado farmland, darkened · illustrative','supper':'A farm family at supper, 1938 · illustrative','tailnum':'The tail of Flight 629 · FBI','crashfield':'The field near Longmont, Colorado · FBI','t_crash':'Evening Star, 2 November 1955','beet':'A Colorado beet field, 1930s · illustrative','snow':'Illustrative','man':'Jack Graham, photographed by the FBI','beettruck':'Colorado, 1930s · illustrative','tags':ILL,'chutecase':ILL,'denver':'Denver, 1942','typer':'Illustrative','ranch':'Northern Colorado · illustrative','lobby':'The Denver Custom House','corridor':'The Denver Custom House, where the FBI had its office','steno':'Illustrative, 1943','t_medicine':'Evening Star, 7 October 1955','court':'Illustrative, 1943','t_ten':'Evening Star, 14 November 1955','t_airbias':'Evening Star, 26 April 1956','t_saboteur':'Evening Star, 14 November 1955','dicta':'Recording machines, 1941 · illustrative','jurybox':'Illustrative','trial':'Jack Graham in the Denver courtroom, 1956 · from a 1957 television film','trial_b':'Jack Graham in court, 1956','t_life':'Evening Star, 24 April 1956','t_youmean':'Evening Star, 28 April 1956','t_hisconf':'Evening Star, 28 April 1956','judge':'Illustrative, 1943','jurors':'Illustrative, 1943','t_guilty':'Evening Star, 5 May 1956','t_accept':'Evening Star, 7 May 1956','t_calmest':'Evening Star, 12 January 1957','t_executed':'Evening Star, 12 January 1957','secret':'Illustrative, 1943','typist':'Illustrative','range_n':'The mountains of Colorado · illustrative',
'c:l_head':'The FBI log · 13 November 1955','c:l_133':'The FBI log','c:l_schoolwide':'FBI report, November 1955','c:l_prosec':'FBI summary for Washington','c:l_memo':'FBI memorandum · 2:15 a.m. in Washington, 12:15 in Denver','c:l_reason':"Stenographer's notes · FBI file · shortened in the reading",'c:l_denied':'FBI interview notes, 1:33 a.m.','c:gauge':'All her bags together: 87 pounds, 37 over','c:gift':'Our drawing · the paper as he described it','c:map_field':'Our map','c:map_mtn':'Our map','c:firesky':'Our picture','c:twolights':'Our picture','c:lineup':'Our drawing','c:train':'Our drawing','c:roadblock':'Our drawing'}
CAP2={('65','secret'):'Illustrative, 1943'}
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
    fast=b.get('scene')=='action' or b['id'] in ('08','25','45'); nx=O.get(BE[i+1]['id'],{}).get('pause_before',0) if i<len(BE)-1 else 0; dur=(SP[i] if len(SP)==len(BE) else at(len(b['text'])))+(.45 if i<len(BE)-1 else 4)+o.get('breathe',0)+nx; lim=3.0 if fast else 6.5; S2,T2=[],[]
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
    for (i_,n),v in CAP2.items():
        if i_==b['id'] and n in S: caps[f(n)]=v
    e=dict(id=b['id'],visual=f(S[0]),shots=[f(s) for s in S2],at=T2,captions=caps,**o)
    if fast: e['pace']='fast'
    out.append(e)
J=dict(look='modern',tone='faded',paper='file',music_db=-17,sfx_db=-13,outro=False,cta=[{'beat':'90'}],beats=out,chapters={'01':'The suitcase on the scale','10':'United Flight 629 over Longmont','19':'The search in the beet fields','25':'Her son, Jack Gilbert Graham','33':'The FBI log: a Sunday in November','41':'The search of the house','49':'A glass of water','55':'What happened on 1 November 1955','63':'One murder out of forty-four','69':'The trial in Denver','77':'The reason he gave at 1:33 a.m.','81':'Forty-four names'})
for e in out:
    if e['id']=='90': e['title_card']=True
if __name__=='__main__':
    sys.path.insert(0,D+'/../../tools'); import credits as cr; C=cr.load(D); from make_credits import fill; fill(C)
    for e in out:
        for s in e['shots']:
            n=os.path.basename(s)[:-4]
            m=re.match(r'(c_.+)_r\d$',n)
            if m and m[1] in C: C[n]=dict(C[m[1]])
    cr.save(D,C)
    json.dump(J,open(D+'/edit.json','w'),indent=1,ensure_ascii=False); json.dump(sorted(RF),open(D+'/reframe.json','w')); os.system(os.path.expanduser('~/kvenv/bin/python ')+D+'/reframe.py'); A={s for e in out for s in e['shots']}; print(sum(len(e['shots']) for e in out),'shots; missing',sorted(s for s in A if not os.path.exists(D+'/'+s)))
    from PIL import ImageFont; F=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf',44); print('long',[c for c in CAP.values() if F.getlength(c)>1600]); import collections
    use=collections.Counter(s for e in out for s in dict.fromkeys(e['shots']) if 'assets/img' in s); print('avg beat shot',[ (e['id'],len(e['shots'])) for e in out[:10]]); print('over 4',[k for k,v in use.items() if v>4])
