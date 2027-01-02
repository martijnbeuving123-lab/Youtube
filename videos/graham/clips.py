"""Newspaper cuttings with the spoken line marked. name: (page key end, phrase, words marked, width in column widths, share of the picture above the line)"""
import os,re,json,glob,subprocess,sys,html,difflib,numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor as T
D=os.path.dirname(os.path.abspath(__file__)); X='/tmp/w/graham/'; O=D+'/sources/clips/'; os.makedirs(O,exist_ok=True); os.makedirs(X+'txt',exist_ok=True)
P=[re.search(r'iiif/(.*)/info.json',open(f).read())[1] for f in glob.glob(D+'/sources/star/*.iiif') if open(f).read()]; KEY={os.path.basename(f)[:-5]:re.search(r'iiif/(.*)/info.json',open(f).read())[1] for f in glob.glob(D+'/sources/star/*.iiif') if open(f).read()}
C=dict(
 t_crash=('1955-11-02_p1','Air Crash Fatal to 44 Probed in Colorado',8,1.5,.35), t_heji=('1955-11-02_p1','tell of hearing explosion',4,1.15,.35), t_saboteur=('1955-11-14_p1','John Gilbert Graham bought a',5,1.15,.35), t_ten=('1955-11-14_p1','is 10 years imprisonment',4,1.15,.45),
 t_life=('1956-04-24_p2','Graham Starts Fight for Life',5,1.25,.35), t_coldly=('1956-04-24_p2','Graham coldly carefully and',4,1.15,.45), t_without=('1956-04-26_p12','Without the confession I',4,1.5,.4), t_gaschamber=('1956-04-26_p12','cant send Graham to the gas chamber',7,1.15,.45), t_airbias=('1956-04-26_p12','Nears Climax',2,1.3,.35),
 t_hisconf=('1956-04-28_p2','Grahams Confession',2,1.25,.4), t_youmean=('1956-04-28_p2','You mean to tell this court',6,1.15,.35), t_yessir=('1956-04-28_p2','Yes sir Graham answered',4,1.15,.45), t_guilty=('1956-05-05_p2','Graham Guilty in Blast',4,1.25,.35), t_innocent=('1956-05-05_p2','reporters Im innocent',3,1.15,.45),
 t_papers=('1956-05-07_p8','Papers Conflict',2,1.25,.35), t_accept=('1956-05-07_p8','I accept the verdict of the jury',7,1.15,.4), t_deathcell=('1956-05-16_p18','Put in Death Cell',4,1.3,.35), t_executed=('1957-01-12_p2','On Plane Is Executed',4,1.25,.35), t_calmest=('1957-01-12_p2','went to death the calmest',5,1.15,.45), t_neverdis=('1957-01-12_p2','Although he never',3,1.15,.45),
 t_medicine=('1955-10-07_p1','66 Air Dead',3,1.4,.35), t_medicine2=('1955-10-07_p1','Medicine Bow Peak',3,1.15,.45))
N=lambda s: re.sub(r'[^a-z0-9]','',html.unescape(s).lower())
def words(k):
    f=X+'txt/'+k.replace(':','_')+'.xml'
    if not os.path.exists(f) or os.path.getsize(f)<5000: subprocess.run(["curl","-s","-m","40","-o",f,"https://tile.loc.gov/storage-services/"+k.replace(':','/')+".xml"])
    s=open(f,errors='ignore').read(); pg=re.search(r'<Page [^>]*>',s)[0]; W,H=[float((re.search(a+r'="([\d.]+)"',pg) or [0,0])[1]) for a in ('WIDTH','HEIGHT')]; L=[]
    if not W: J=json.loads(subprocess.run(['curl','-s','-m','30','https://tile.loc.gov/image-services/iiif/'+k+'/info.json'],capture_output=True).stdout); W,H=J['width'],J['height']
    for li,m in enumerate(re.finditer(r'<TextLine([^>]*)>(.*?)</TextLine>',s,re.S)):
        U=[t for t in re.findall(r'<String [^>]*>',m[2]) if all(re.search(r'\b'+a+'="[^"]*"',t) for a in ('CONTENT','HPOS','VPOS','WIDTH','HEIGHT'))]
        if not U: continue
        fl=lambda t,a: float(re.search(r'\b'+a+r'="([^"]*)"',t)[1]); lx=min(fl(t,'HPOS') for t in U); lw=max(fl(t,'HPOS')+fl(t,'WIDTH') for t in U)-lx
        for t in U:
            v={a:re.search(r'\b'+a+r'="([^"]*)"',t) for a in ('CONTENT','HPOS','VPOS','WIDTH','HEIGHT')}
            L.append((N(v['CONTENT'][1]),*[float(v[a][1]) for a in ('HPOS','VPOS','WIDTH','HEIGHT')],li,lx,lw))
    return L,W,H
def job(n):
    try:
        pk,ph,cnt,cw,up=C[n]; k=KEY[pk]; L,W,H=words(k); L=[w for w in L if w[0]]; q=''.join(N(x) for x in ph.split()); best=(0,)
        for i in range(len(L)):
            if L[i][0][:2]!=q[:2] and difflib.SequenceMatcher(None,L[i][0],q[:len(L[i][0])]).ratio()<.6: continue
            t='';j=i
            while len(t)<len(q) and j<len(L) and j-i<cnt+6: t+=L[j][0]; j+=1
            r=difflib.SequenceMatcher(None,t,q).ratio()
            if r>best[0]: best=(r,i,j)
        r,i,j=best
        if r<.72: return n,f'NOT FOUND {r:.2f}'
        ws=L[i:j]; lines={}
        for w in ws: lines.setdefault(w[5],[]).append(w)
        x0=min(w[6] for w in ws); x1=max(w[6]+w[7] for w in ws); y0=min(w[2] for w in ws); y1=max(w[2]+w[4] for w in ws); colw=x1-x0
        if cw==0: wid=max((x1-x0)*1.06,W*.55); left=(x0+x1)/2-wid/2
        else: wid=max(colw*cw,W/9); left=(x0+x1)/2-wid/2
        left=max(0,min(left,W-wid)); ht=wid*.5625; top=max(0,min((y0+y1)/2-ht*up,H-ht)); f=O+n+'.jpg'
        if not os.path.exists(f) or os.path.getsize(f)<9000: subprocess.run(["curl","-s","-m","60","-o",f,f"https://tile.loc.gov/image-services/iiif/{k}/pct:{left/W*100:.3f},{top/H*100:.3f},{wid/W*100:.3f},{ht/H*100:.3f}/full/0/default.jpg"])
        g=cv2.imread(f,0).astype(np.float32); s=1920/g.shape[1]; g=cv2.resize(g,(1920,1080),interpolation=cv2.INTER_CUBIC); g=cv2.GaussianBlur(g,(0,0),1.0); lo,hi=np.percentile(g,(2,75)); g=np.clip((g-lo)/(hi-lo),0,1); p=np.array([34,26,22.])+(np.array([244,234,210.])-np.array([34,26,22.]))*g[...,None]
        S=1920/wid; m=np.zeros((1080,1920),np.float32)
        for wl in lines.values():
            a=(min(w[1] for w in wl)-left)*S-8; b=(max(w[1]+w[3] for w in wl)-left)*S+8; c=(min(w[2] for w in wl)-top)*S-5; d=(max(w[2]+w[4] for w in wl)-top)*S+5; cv2.rectangle(m,(int(a),int(c)),(int(b),int(d)),1,-1)
        m=cv2.GaussianBlur(m,(0,0),3)[...,None]; p=p*(1-m)+p*np.array([1.0,.86,.28])*m
        cv2.imwrite(D+'/assets/img/'+n+'.jpg',p[...,::-1].clip(0,255).astype(np.uint8),[1,93]); return n,f'{r:.2f}'
    except Exception as e: return n,'ERR '+repr(e)[:90]
if __name__=='__main__':
    t=sys.argv[1:] or list(C)
    with T(4) as e:
        for r in e.map(job,t): 
            if r[1]<'0.9' or not r[1][0].isdigit(): print(*r)
