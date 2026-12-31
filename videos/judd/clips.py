"""Newspaper cuttings with the spoken line marked. name: (page key end, phrase, words marked, width in column widths, share of the picture above the line)"""
import os,re,json,glob,subprocess,sys,html,difflib,numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor as T
D=os.path.dirname(os.path.abspath(__file__)); X='/tmp/w/judd/'; P=json.load(open(X+'pages2.json')); O=D+'/sources/clips/'; os.makedirs(O,exist_ok=True)
C=dict(
 t_bodies=('1931102001:1228','in the trunks and she said bodies',7,1.15,.45), t_ocean=('1931102001:1228','ASKED BODIES BE DUMPED IN OCEAN',5,1.3,.35), t_student=('1931102001:1228','STUDENT SAYS SISTER KILLED TWO WOMEN FOUND IN TRUNKS',9,0,.3),
 t_keys=('1931122301:0827','My husband has the keys',5,1.15,.45), t_return=('1932012301:0128','failed to return with keys',5,1.15,.45), t_lights=('1931102101:0499','pushed the light switch and the lights came on',8,1.15,.45),
 t_sorry=('1931102101:0499','Im sorry he said Mrs Judd told him',7,1.15,.4), t_heavy=('1931102101:0499','He was unable to lift it',6,1.15,.45), t_widow=('1931102101:1102','WIDOW DELAYED WHEN QUIZZED IN MURDERS',6,1.4,.25), t_dye=('1931102401:1353','Dyed Dress to Elude Pursuers',5,1.6,.35), t_surrender=('1931102401:1353','MRS JUDD SAYS SHE SHOT TRUNK VICTIMS IN SELF DEFENSE',10,0,.3),
 t_slight=('1931102001:1227','slight and weak as Ruth could',6,1.15,.4), t_mattress=('1931102701:1396','MATTRESS FOUND IN DESERT',4,0,.72), t_tracks=('1931102701:1396','Tire Tracks Clue',3,1.15,.25), t_court=('1932012201:0407','Judd Death Trunks Brought Into Court',6,0,.35),
 t_letter=('1932012601:0140','The letter it was testified was',6,1.15,.3), t_chicken=('1932011801:0343','never even cut up a chicken',6,1.15,.45), t_drank=('1932020501:0463','The only one who drank was',6,1.15,.45), t_indiscreet=('1932020501:0463','innocent though perhaps',3,1.15,.45),
 t_guilty=('1932020901:0214','WOMAN HELD GUILTY',3,0,.3), t_gallows=('1932020901:0040','Faces Death on Gallows by Verdict',6,1.2,.3), t_indict=('1932123001:0334','New Judd Indictment',3,0,.3), t_spared=('1932123101:0867','ASK MRS JUDD BE SPARED GALLOWS',6,0,.3),
 t_prove=('1933012001:0375','You are trying to prove me insane',7,1.15,.45), t_print=('1933012001:0375','a bloody fingerprint',3,1.15,.45), t_talk=('1933040701:0332','verdict would make Mrs',4,1.15,.4), t_ready=('1933033101:0018','she wanted to be ready if she had an opportunity to escape',12,1.15,.4),
 t_hearst=('1933042401:0764','Whats to be Gained by Hanging Ruth Judd',8,1.2,.35), t_threefourths=('1933041301:0608','Only ThreeFourths Vote Required',4,1.2,.35), t_insane=('1933042401:0764','MRS JUDD DECLARED TO BE INSANE',6,0,.3), t_cheer=('1933042401:0764','CROWD CHEERS AS FINDING IS READ',6,1.2,.35), t_remains=('1933042401:0764','Sentence Remains',2,1.2,.3), t_regain=('1933041301:0608','the law provides the death penalty shall be exacted',8,1.15,.45),
 t_bed=('1939102501:0379','Leaves Bed So Arranged as to Give Impression She Is Asleep',10,1.2,.4), t_fifteen=('1939102601:1762','but she would only stay 15 minutes',7,1.15,.4), t_induce=('1939102901:0361','to have her declared sane',5,1.15,.45), t_beauty=('1939102901:0361','she would have a new beauty parlor',7,1.15,.45), t_hereiam=('1939103101:0780','Well here I am she said',6,1.15,.45),
 t_second=('1939120401:0366','Ruth Judd Escapes Second Time',5,1.3,.35), t_jitters=('1939120701:0497','Phoenix has the Judd Jitters',5,1.15,.4), t_border=('1939102901:0361','SEEK RUTH JUDD ON BORDER',5,0,.3), t_joke=('1940011901:0035','Ruth Judd will escape again',5,1.15,.45), t_joke2=('1940011901:0035','APRIL Ruth Judd will escape',5,1.15,.35),
 t_twodoors=('1947051201:0153','which opened two doors',4,1.15,.4), t_conniv=('1947051201:0153','Trunk Killer Caught After Third Escape',6,1.4,.3), t_fourth=('1951113001:0540','Escapes for 4th Time',4,1.2,.4), t_mother=('1951113001:0540','ladder to the head of her mothers bed',8,1.15,.45), t_rope=('1952020401:0159','slid down a 48 foot rope',6,1.15,.45),
 t_imback=('1952020801:0133','Im back',2,1.15,.45), t_sixth=('1952112801:0043','From Hospital for Sixth Time',5,1.2,.4), t_gum=('1952112801:0043','hidden with chewing gum',4,1.15,.45), t_commute=('1952112801:0043','approved the commutation',3,1.15,.45), t_seventh=('1962101001:0730','slipping out an unlocked door',5,1.15,.45), t_fled=('1962101001:0730','Attorney Hints Winnie Judd Fled to',6,1.2,.35),
 t_shame=('1933042401:0764','Its a shame',3,1.15,.4), t_notinsane=('1933042401:0764','Shes not insane',3,1.15,.4), t_maligned=('1933041501:0961','MEN HAVE HUNTED ME LIKE GAME SAYS',6,0,.35), t_suit=('1931102301:1314','ber automatic pistol',3,1.3,.4), t_knew=('1931102001:1228','BROTHER KNEW TRUNKS HELD CORPSES',5,1.5,.5), t_friends=('1952112801:0043','friends said they thought that would bring an end',9,1.15,.35), t_fence=('1962101001:0730','a section of fenced knocked down by freeway',7,1.15,.4))
N=lambda s: re.sub(r'[^a-z0-9]','',html.unescape(s).lower())
def words(k):
    f=X+'txt/'+k.replace(':','_')+'.xml'
    if not os.path.exists(f) or os.path.getsize(f)<5000: subprocess.run(["curl","-s","-m","40","-o",f,"https://tile.loc.gov/storage-services/"+k.replace(':','/')+".xml"])
    s=open(f,errors='ignore').read(); pg=re.search(r'<Page [^>]*>',s)[0]; W,H=[float((re.search(a+r'="([\d.]+)"',pg) or [0,0])[1]) for a in ('WIDTH','HEIGHT')]; L=[]
    if not W: J=json.loads(subprocess.run(['curl','-s','-m','30','https://tile.loc.gov/image-services/iiif/'+k+'/info.json'],capture_output=True).stdout); W,H=J['width'],J['height']
    for li,m in enumerate(re.finditer(r'<TextLine([^>]*)>(.*?)</TextLine>',s,re.S)):
        U=[t for t in re.findall(r'<String [^>]*>',m[2]) if all(a+'="' in t for a in ('CONTENT','HPOS','VPOS','WIDTH','HEIGHT'))]
        if not U: continue
        fl=lambda t,a: float(re.search(r'\b'+a+r'="([^"]*)"',t)[1]); lx=min(fl(t,'HPOS') for t in U); lw=max(fl(t,'HPOS')+fl(t,'WIDTH') for t in U)-lx
        for t in U:
            v={a:re.search(r'\b'+a+r'="([^"]*)"',t) for a in ('CONTENT','HPOS','VPOS','WIDTH','HEIGHT')}
            L.append((N(v['CONTENT'][1]),*[float(v[a][1]) for a in ('HPOS','VPOS','WIDTH','HEIGHT')],li,lx,lw))
    return L,W,H
def job(n):
    try:
        pk,ph,cnt,cw,up=C[n]; k=[k for k in P if k.endswith(pk)][0]; L,W,H=words(k); L=[w for w in L if w[0]]; q=''.join(N(x) for x in ph.split()); best=(0,)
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
